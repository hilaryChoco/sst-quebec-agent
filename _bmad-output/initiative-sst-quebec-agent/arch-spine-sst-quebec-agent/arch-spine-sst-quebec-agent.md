---
title: "SST-Québec Agent — Architecture de l'initiative"
template: arch-spine
label: "Architecture Spine"
version: 1.0.0
status: final
created: "2026-12-28"
updated: "2026-12-28"
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
  - "plan-prive.md (sections « Architecture et rôle de chaque outil » et « Structure du dépôt GitHub » ; fichier privé, hors dépôt)"
---

# SST-Québec Agent — Architecture de l'initiative

## Table of Contents

- [Context and inherited invariants](#context-and-inherited-invariants) — PRD, OKR, invariants, noms partagés
- [Coupling radar](#coupling-radar) — notes « Saved for this epic » qui touchent plusieurs epics
- [Design paradigm and boundaries](#design-paradigm-and-boundaries) — monolithe modulaire, sens des dépendances
- [AI and probabilistic boundaries](#ai-and-probabilistic-boundaries) — code ou modèle, replis
- [Invariants and decisions](#invariants-and-decisions) — AD-1 à AD-9 : région, modèles, masquage, Postgres, Langfuse, garde-fous, format de réponse
- [Consistency conventions](#consistency-conventions) — nommage, identifiants, dates, erreurs, configuration
- [Stack](#stack) — versions vérifiées le 2026-12-28
- [Structural seed and operations](#structural-seed-and-operations) — environnements, opérations, arborescence et écarts au plan, entités
- [Contract index](#contract-index) — contrats partagés entre epics
- [Capability map](#capability-map) — epic → module → décisions
- [Explicitly deferred decisions](#explicitly-deferred-decisions) — ce qui attend un epic
- [Open questions](#open-questions) — questions encore ouvertes

## Context and inherited invariants

Fiche d'initiative : [SST-Québec Agent](../initiative-sst-quebec-agent.md). Exigences : [PRD d'initiative](../prd-sst-quebec-agent/prd-sst-quebec-agent.md), qui fait foi pour les OKR, les invariants et les noms partagés. Projet neuf : aucun code existant à reprendre. Les outils du plan sont imposés par l'autrice, pour les apprendre.

- **OKR :** OKR-1 à OKR-9 et les contre-mesures, avec leurs seuils, sont dans le [PRD, section OKRs](../prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Comme dans la fiche d'initiative, les seuils ne sont pas recopiés ici. Seule exception : AD-4 cite le niveau Bon de Citation exacte (OKR-3) comme critère de révision.
- **Invariants :** urgence d'abord (INV-1), sources réelles (INV-2), aucune déclaration de conformité (INV-3), aucun contournement (INV-4), cloisonnement (INV-5), mémoire minimale (INV-6), transparence (INV-7), tests bloquants (INV-8), droit à l'effacement (INV-9). Texte : [PRD, section Invariants](../prd-sst-quebec-agent/prd-sst-quebec-agent.md#invariants).
- **Noms partagés :** Document source, Passage, Article, Citation, Utilisateur, Conversation, Profil, Score de risque, Mesure, Checklist, Refus, Jeu d'évaluation, Trace, Prompt. Définitions : [PRD, section Shared nouns and seams](../prd-sst-quebec-agent/prd-sst-quebec-agent.md#shared-nouns-and-seams).
- **Données fictives** jusqu'à l'évaluation Loi 25 dans E12 (AD-3).

## Coupling radar

Notes « Saved for this epic » du PRD qui touchent plusieurs epics :

| Note (epic) | Signal transversal | Réglé par |
|---|---|---|
| Score de risque proposé, justifié, puis confirmé (E05) | Pause du graphe en attente de l'utilisateur, reprise après redémarrage (E06), affichage (E12) | AD-8 (pauses), AD-9 (question de confirmation) |
| Deux utilisateurs de test dès E06 (E06) | Identité de l'utilisateur transmise au cœur bien avant l'authentification de E12 | AD-6 (propriété), convention « identité » |
| Effacement dès E06 (E06), étendu aux traces (E10) | Un seul rail d'effacement, enrichi à chaque epic | AD-6, AD-7 |
| Mode invité, puis compte ; bouton d'effacement (E12) | Transfert des conversations de l'invité vers le compte (PRD) | AD-6 (`app.conversations`) ; détail reporté à E12 |
| Politique de confidentialité ; délai d'expiration des sauvegardes (E12) | Contenu accumulé par plusieurs décisions | AD-1 (sauvegardes), AD-3 (traitement hors Canada, surveillance des abus) |
| Méthode d'authentification, préférence JWT (E12, OQ-3) | Jeton signé pour l'invité et le compte | Reporté à E12 |
| Calcul du score testé à 100 % ; définitions écrites des niveaux (E05) | Propre à E05 | — |
| Premiers documents couvrant les six types de risques (E03) | Propre à E03 | — |

## Design paradigm and boundaries

Monolithe modulaire : un seul paquet Python, deux portes (AD-5). Les flèches montrent le sens des dépendances.

```mermaid
flowchart TD
  UI[Interface React] -->|HTTP| API[Porte FastAPI]
  N8N[n8n] -->|HTTP, clé| API
  MCPC[Client MCP local] --> MCP[Porte serveur MCP]
  TESTS[Tests et évaluation] --> GUARDS
  API --> GUARDS[app.guards : enveloppe]
  API --> ERASE[app.erasure : effacement]
  GUARDS --> AG[app.agents : graphe LangGraph]
  MCP --> TOOLS
  AG --> TOOLS[app.tools]
  AG --> RAG[app.rag]
  AG --> MEM[app.memory]
  ERASE --> MEM
  TOOLS --> DATA[(Postgres + pgvector, Canada Est)]
  RAG --> DATA
  MEM --> DATA
  AG -->|masqué, app.masking| LLM[Azure OpenAI, Global]
  RAG -->|masqué, app.masking| EMB[Embeddings, Régional Canada Est]
  TOOLS -.->|rappel INV-7| CONTRACTS[app.contracts]
  GUARDS -.->|rappel INV-7| CONTRACTS
```

L'API, les tests et l'évaluation passent par `app.guards`, qui appelle les agents. Le serveur MCP appelle directement `app.tools`. Le texte du rappel de INV-7 vit dans `app.contracts`, la couche la plus basse, pour que les outils et l'enveloppe l'utilisent tous les deux (AD-5).

## AI and probabilistic boundaries

| Étape | Déterministe (code) | Probabiliste (modèle) | Repli |
|---|---|---|---|
| Détection d'urgence (INV-1) | Règles | Classement de E02 | Règles seules ; une fausse alerte vaut mieux qu'un oubli |
| Recherche | Recherche hybride, contrôle du modèle d'embeddings (AD-4) | Embeddings | Refus |
| Rédaction | — | Graphe d'agents | Message fixe « service indisponible » |
| Citations (INV-2) | Existence de l'article et appartenance aux passages retrouvés | Appui réel de l'affirmation : vérificateur de E07 (OKR-5) | Une réécriture, puis refus |
| Conformité et contournement (INV-3, INV-4) | Liste de formulations | Petit modèle de contrôle | Une réécriture, puis refus |
| Score de risque | Calcul gravité × probabilité | Proposition des deux valeurs | L'utilisateur confirme |
| Transparence (INV-7) | Ajout du rappel | — | — |
| Accès aux conversations (INV-5) | Contrôle de propriété (AD-6) | — | — |

Règles : AD-2 et AD-3 (ce qui sort, et où c'est traité), AD-8 (enveloppe et disjoncteurs).

## Invariants and decisions

### AD-1 — Région des données : Canada Est (OQ-5)

- **Binds:** all (ressources créées dès E01, production en E12, recréées en E13)
- **Prevents:** des données stockées hors Québec, qui demanderaient une évaluation au regard de la Loi 25 avant d'y mettre de vraies données.
- **Rule:** Toutes les ressources qui **stockent** des données sont créées dans Canada Est : PostgreSQL (avec pgvector), stockage, Key Vault, Container Apps, Container Registry, Application Insights et la machine virtuelle de Langfuse et n8n (AD-7).
- **Rule:** Les sauvegardes restent dans Canada Est. Aucune réplication vers une autre région.
- **Why:** Les données stockées restent au Québec, ce qui évite l'évaluation exigée par la Loi 25 pour un hébergement hors Québec.
- **Options écartées :** Canada Central (hors Québec, donc évaluation requise) ; région américaine (hors Canada, difficile à défendre avec le cloisonnement des utilisateurs, INV-5).
- **Limite acceptée :** Canada Est n'a pas de zones de disponibilité. Une panne de la région arrête le service.
- **À vérifier au début de E01 :** l'abonnement peut créer PostgreSQL et Container Apps dans Canada Est.
- **Plan B :** Canada Central. SI ce plan B est utilisé, ALORS l'évaluation Loi 25 doit être faite avant d'utiliser de vraies données (E12).
- **Portée :** cette décision couvre ce qui est **stocké**, pas l'endroit où le modèle **traite** les questions (voir AD-2). Ne pas écrire « les conversations restent au Québec » : le modèle peut traiter les questions hors du Canada.

### AD-2 — Modèle de conversation : déploiement Global, ressource dans Canada Est

- **Binds:** all (E01 crée la ressource ; E02 et suivants appellent le modèle)
- **Prevents:** un projet bloqué par le retrait des seuls modèles régionaux offerts au Canada.
- **Rule:** La ressource Azure OpenAI (Foundry) est créée dans Canada Est. Le modèle de conversation est déployé en mode **Global Standard**.
- **Rule:** Le nom du modèle et le type de déploiement sont dans la configuration. Le code ne contient aucun nom de modèle.
- **Why:** En mode Régional, Canada Est offre seulement gpt-4o (2024-11-20, « Legacy ») et gpt-4.1-mini (« Deprecated »). Les deux sont retirés le 2027-04-14. Leurs remplaçants (gpt-5.1, gpt-5-mini) ne sont pas offerts en mode Régional au Canada.
- **Options écartées :**
  - Régional dans Canada Est : modèles retirés le 2027-04-14, sans remplaçant au Canada.
  - Régional dans Canada Central : aucun modèle offert. Canada Central n'apparaît dans aucun tableau Standard/Regional de la page officielle (vérifié le 2026-12-28).
  - Régional aux États-Unis (East US 2, gpt-5.1) : traitement aux États-Unis, sans avantage sur le mode Global pour la Loi 25.
  - Data Zone : n'existe pas pour le Canada (US, UE et Asie-Pacifique seulement).
  - Provisioned (capacité réservée) : coût fixe mensuel hors de portée d'un projet solo.
- **Stocké et traité :**
  - Le modèle ne garde pas les questions ni les réponses : Microsoft le décrit comme sans état.
  - En mode Global, les questions et les réponses **peuvent être traitées dans n'importe quelle région** où le modèle est déployé.
  - Les données au repos créées par le service restent dans la géographie de la ressource (Canada), y compris le magasin de la surveillance des abus.
- **Limite de INV-5 et INV-9 — surveillance des abus :**
  - La surveillance des abus de Microsoft peut **conserver des questions et des réponses signalées** pour un examen humain.
  - Ces données sont gardées dans la géographie de la ressource (Canada).
  - Des employés autorisés de Microsoft peuvent les lire.
  - Microsoft ne publie aucune durée de conservation.
  - Notre fonction d'effacement (INV-9) ne peut pas supprimer ces copies. Le cloisonnement (INV-5) ne s'applique pas à ces examinateurs.
  - La surveillance modifiée exige une admissibilité « Limited Access ». Elle ne sera plus offerte pour les modèles publiés à partir du 2027-01-15. Le projet ne la demande pas.
  - Le masquage de AD-3 réduit ce que ces copies peuvent contenir.
- **Choix du modèle précis :** reporté au début de E01 et E02, selon le quota réel de l'abonnement (voir les décisions reportées).
- **Sources (consultées le 2026-12-28) :**
  - [Disponibilité par région](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) (mise à jour le 2026-10-19)
  - [Types de déploiement](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types)
  - [Calendrier de retrait](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) (mis à jour le 2026-12-16)
  - [Données, confidentialité et sécurité](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) et [Surveillance des abus](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/abuse-monitoring) (mises à jour le 2026-12-15)

### AD-3 — Ce qui sort vers le modèle, Langfuse et les journaux

- **Binds:** all (dès E02 pour le modèle, dès E10 pour Langfuse)
- **Prevents:** des renseignements personnels qui quittent le Canada ou restent dans des copies que l'effacement (INV-9) ne peut pas atteindre.
- **Rule:** Avant chaque envoi au modèle, à Langfuse et à Application Insights, le code (`app.masking`) masque les noms, les courriels et les numéros de téléphone.
- **Rule:** Des règles (expressions régulières) masquent les courriels et les numéros de téléphone.
- **Rule:** Un outil de détection d'entités masque les noms en français. Le choix de l'outil (par exemple Presidio avec spaCy) se fait dans E02.
- **Limite :** le masquage des noms est imparfait. Un nom rare ou ambigu peut passer.
- **Rule:** Un petit jeu de cas mesure le masquage (noms, courriels, téléphones). E02 publie le résultat de cette mesure.
- **Rule:** Le code n'envoie aucun identifiant d'utilisateur au modèle.
- **Rule (E11) :** Le formulaire de déclaration d'incident peut contenir des noms. n8n ne conserve pas les données d'exécution de ce flux. SI n8n doit les conserver, ALORS l'effacement (INV-9) les couvre.
- **Rule:** Le projet n'utilise aucune fonction d'Azure OpenAI qui garde les conversations côté serveur. Les fonctions exclues sont les réponses stockées de la Responses API, les fils (Threads) d'Assistants et les complétions stockées. L'historique reste dans notre Postgres (AD-1).
- **Rule:** La politique de confidentialité (E12) mentionne le traitement possible hors du Canada et la surveillance des abus de Microsoft.
- **Rule:** Le projet utilise seulement des données fictives jusqu'à la fin de l'évaluation Loi 25, faite dans E12.
- **Why:** En mode Global, le traitement peut se faire hors du Canada (AD-2). Ce qu'on n'envoie pas ne peut pas être conservé ailleurs.

### AD-4 — Embeddings : text-embedding-3-small, mode Régional dans Canada Est

- **Binds:** E03 (écrit les vecteurs), E04 (cherche), E11 (ajoute des documents), E09 (évalue)
- **Prevents:** des vecteurs incompatibles dans la même base, et une réindexation accidentelle.
- **Rule:** Le modèle d'embeddings est text-embedding-3-small, version 1, 1536 dimensions, déployé en mode **Standard (Régional)** dans Canada Est.
- **Rule:** Le nom du modèle, sa version et le nombre de dimensions sont dans la configuration.
- **Rule:** Chaque passage enregistre le nom et la version du modèle qui a produit son vecteur.
- **Rule:** Les questions et les passages utilisent toujours le même modèle. SI le modèle de la question ne correspond pas à celui des passages, ALORS le code refuse la recherche.
- **Rule:** Le masquage de AD-3 s'applique aux questions avant leur embedding.
- **Why:** Le calcul se fait au Canada. L'index HNSW accepte 1536 dimensions sans astuce. La recherche hybride et le reranker de E04 compensent la précision. Le modèle reste disponible jusqu'au 2028-02-09.
- **Options écartées :**
  - text-embedding-3-large en Régional : 3072 dimensions, au-delà de la limite de l'index HNSW ; il faudrait réduire les dimensions ou utiliser un type compressé.
  - text-embedding-3-small en mode Global : les questions pourraient sortir du Canada sans raison, puisque le mode Régional fonctionne ici.
  - Modèle libre dans notre conteneur : hors du plan, et un conteneur plus lourd.
- **Critère de révision :** SI la mesure Citation exacte (OKR-3) reste sous le niveau Bon (85 %) après E04, ALORS on teste text-embedding-3-large en dimensions réduites et on compare les deux sur le jeu d'évaluation.
- **Vérifié le 2026-12-28 :** l'index HNSW de pgvector accepte jusqu'à 2 000 dimensions pour le type `vector` et 4 000 pour `halfvec` ([README de pgvector](https://github.com/pgvector/pgvector)). Les 1536 dimensions passent.

### AD-5 — Un seul paquet Python, deux portes (FastAPI et MCP)

- **Binds:** all
- **Prevents:** un point d'entrée qui contourne les garde-fous des invariants (INV-1, INV-2, INV-7).
- **Rule:** Le paquet `app/` contient le cœur : RAG, outils, agents, mémoire et garde-fous. FastAPI (`app/main.py`) et le serveur MCP (`mcp_server/`) sont deux portes qui appellent les mêmes fonctions du cœur.
- **Rule:** Les garde-fous vivent dans le cœur, pas dans les portes. Par exemple, l'outil de score de risque renvoie lui-même le rappel de INV-7.
- **Rule:** Le texte du rappel de INV-7 vit dans `app.contracts`. Les outils l'attachent à leur résultat. L'enveloppe (`app.guards`) l'ajoute aux réponses du graphe. Les outils, placés sous `app.guards`, n'importent jamais `app.guards`.
- **Rule:** Le sens des dépendances suit l'ordre des couches de la section [Structural seed and operations](#structural-seed-and-operations). L'API passe par `app.guards`, qui appelle les agents. Le serveur MCP appelle `app.tools`. Le cœur n'importe jamais FastAPI ni MCP.
- **Rule:** GitHub Actions vérifie le sens des dépendances à chaque pull request, par exemple avec import-linter.
- **Rule:** Les tests et l'évaluation appellent le cœur par `app.guards`, comme l'API, sans raccourci.
- **Rule:** n8n passe seulement par l'API HTTP. n8n n'écrit jamais directement dans Postgres.
- **Rule:** La route `/ingest` exige une clé, gardée dans Key Vault.
- **Rule:** `/ingest` accepte seulement les documents des domaines autorisés : CNESST et LégisQuébec.
- **Rule:** SI `/ingest` refuse un document, ALORS le système consigne le refus.
- **Why:** Un seul code à tester, et les garde-fous s'appliquent à toutes les entrées.
- **Options écartées :**
  - Serveur MCP qui appelle l'API par HTTP : un aller-retour de plus, deux services et une authentification entre les deux, pour peu de gain.
  - Plusieurs services (RAG, agents, outils) : chaque frontière ajoute des contrats et des pannes, sans effet sur les OKR.
- **Limite de MCP :** Le client MCP externe rédige la réponse finale. Les invariants sont garantis sur ce que nos outils renvoient, pas sur ce que le client en fait.
- **Rule (E08) :** Le serveur MCP tourne seulement en local, sans données d'utilisateurs.

### AD-6 — Postgres : une base, trois schémas

- **Binds:** E03, E04, E06, E11, E12
- **Prevents:** des données personnelles mêlées aux données publiques, une migration qui modifie les tables de LangGraph, et un effacement incomplet (INV-9).
- **Rule:** La base a trois schémas :
  - `rag` : documents, passages et vecteurs publics ;
  - `memory` : tables du checkpointer et du Store de LangGraph ;
  - `app` : utilisateurs, comptes et propriété des conversations.
- **Rule:** Alembic gère les migrations de `rag` et de `app`. Alembic ne touche jamais au schéma `memory`. LangGraph crée et gère ses propres tables.
- **Rule:** Le schéma `rag` ne contient aucune donnée d'utilisateur. Les questions vivent seulement dans les conversations.
- **Rule:** Les tables de LangGraph sont indexées par `thread_id`, sans `user_id`. Le projet ne les modifie pas.
- **Rule:** La table `app.conversations` relie chaque `thread_id` à un `user_id`. Cette table fait foi pour la propriété d'une conversation.
- **Rule:** Avant de lire ou de reprendre une conversation, le cœur vérifie que le `thread_id` appartient à l'utilisateur.
- **Rule:** SI un utilisateur tente d'ouvrir la conversation d'un autre utilisateur, ALORS le cœur refuse l'accès.
- **Rule:** Un test fait cette tentative et vérifie le refus. Ce test doit réussir (INV-5, INV-8).
- **Rule:** Dans le Store, l'espace de noms du profil contient le `user_id`.
- **Rule:** L'effacement supprime les fils de conversation par les fonctions de LangGraph, pas en SQL direct.
- **Rule:** Une tâche quotidienne supprime deux choses : les conversations d'invités inactives depuis 30 jours, et les comptes dont le délai de 30 jours est passé (INV-9).
- **Why:** Les données personnelles sont dans deux endroits connus (`memory` et `app`). L'effacement sait où chercher.
- **Options écartées :**
  - Un seul schéma `public` : tables publiques et personnelles mélangées ; l'effacement et les migrations risquent de toucher la mauvaise table.
  - Deux bases : deux connexions et deux configurations, pour un gain faible.
- **À vérifier dans E06 :**
  - comment placer les tables de LangGraph dans le schéma `memory` ;
  - quelle fonction de LangGraph supprime un fil.

### AD-7 — Langfuse auto-hébergé, sur une machine virtuelle partagée avec n8n (OQ-6)

- **Binds:** E10, E11, E12, E13
- **Prevents:** des traces stockées hors du Canada, et une application qui dépend d'un outil d'observation.
- **Rule:** En local (E10, E11), Langfuse et n8n tournent avec Docker Compose.
- **Rule:** Dès E12, Langfuse et n8n tournent sur une machine virtuelle dans Canada Est, créée avec Bicep et Docker Compose. E13 recrée la même installation avec Ansible.
- **Rule:** Le masquage de AD-3 s'applique avant chaque envoi à Langfuse.
- **Rule:** Langfuse n'est pas exposé sur Internet. Seule notre API y écrit.
- **Rule:** L'effacement (INV-9) supprime les traces par l'API de Langfuse.
- **Rule — l'application fonctionne même si la machine est éteinte :**
  - SI une trace ne peut pas être envoyée, ALORS la trace est perdue. L'envoi ne bloque ni ne ralentit la réponse.
  - Les prompts ont une copie dans le dépôt (`app/prompts/`). SI Langfuse ne répond pas, ALORS le cœur utilise cette copie.
  - Une demande d'effacement est enregistrée dans le schéma `app`. Le système la réessaie jusqu'à ce que les traces soient supprimées.
- **Rule:** Les traces sont conservées 30 jours.
- **Rule:** La tâche quotidienne de AD-6 supprime les traces de plus de 30 jours. La suppression automatique de Langfuse semble réservée à la version payante.
- **Rule — coût :**
  - La machine s'arrête automatiquement chaque soir.
  - L'arrêt **désalloue** la machine. Une machine seulement éteinte reste facturée.
  - L'alerte de budget Azure est créée au début de E01, avant la première ressource. L'autrice fixe le montant.
- **Rule — taille :** Pour Docker Compose sur une seule machine, le guide de Langfuse demande au moins 4 cœurs, 16 Go de mémoire et 100 Go de disque.
- **Why:** Les traces restent au Canada, et l'effacement reste sous notre contrôle.
- **Options écartées :**
  - Langfuse Cloud (UE) : traces en Irlande, donc un deuxième transfert hors Canada à évaluer ; limites de volume du plan gratuit ; la partie Ansible de E13 perd son sens.
  - Langfuse Cloud pendant E10 et E11, puis auto-hébergé : régions isolées, donc un nouveau compte et une migration des prompts ; deux installations pour une seule fonction.
- **Limites acceptées :**
  - Langfuse auto-hébergé demande six composants. Docker Compose n'offre ni haute disponibilité ni sauvegardes.
  - Pendant que la machine est arrêtée, les traces sont perdues et les flux n8n ne s'exécutent pas.
- **À décider plus tard :** avec de vrais utilisateurs, la machine devra rester allumée.
- **À vérifier dans E10 :** la suppression automatique des traces dans la version gratuite auto-hébergée.
- **Sources (consultées le 2026-12-28) :**
  - [Régions de données](https://langfuse.com/security/data-regions)
  - [Auto-hébergement](https://langfuse.com/docs/self-hosting)

### AD-8 — Les garde-fous : une enveloppe de code autour du graphe

- **Binds:** E02, E04, E05, E06, E07, E08, E09, E12
- **Prevents:** des invariants réimplémentés à chaque version du graphe, oubliés une fois, ou confiés au modèle.
- **Rule:** Chaque réponse suit ce flux : vérification de l'entrée → graphe d'agents → vérification de la sortie. L'enveloppe ne change pas quand le graphe change (E05, puis E07).
- **Rule:** Le graphe rend une réponse structurée : une liste d'affirmations, et chaque affirmation porte ses citations (AD-9).
- **Entrée — urgence (INV-1) :**
  - Des règles détectent l'urgence. Le classement par le modèle (E02) s'y ajoute.
  - SI les règles ou le modèle détectent une urgence, ALORS le message du 911 sort en premier.
  - Les règles fonctionnent même si Azure OpenAI est en panne.
  - On préfère une fausse alerte à un oubli.
  - Le jeu de tests contient des urgences sans mot-clé évident.
- **Sortie — articles réels (INV-2) :**
  - Le code vérifie que chaque article cité existe dans le schéma `rag`.
  - Le code vérifie aussi que l'article fait partie des passages retrouvés pour cette question.
  - Le code ne retire jamais une phrase d'une réponse : retirer une phrase peut changer le sens d'une consigne.
  - SI une citation est invalide, ALORS l'agent réécrit la réponse une seule fois. SI la réécriture échoue, ALORS l'agent refuse.
  - **Limite :** l'existence d'un article ne prouve pas qu'il appuie l'affirmation. Ce contrôle revient au vérificateur de E07, et OKR-5 le mesure.
- **Sortie — conformité et contournement (INV-3, INV-4) :**
  - Le code vérifie une liste de formulations interdites.
  - Un petit modèle contrôle aussi la réponse, pour attraper les négations et les reformulations.
  - SI le contrôle doute ou tombe en panne, ALORS l'agent réécrit la réponse une fois, puis refuse.
  - Les tests contiennent un jeu de cas pièges.
- **Sortie — transparence (INV-7) :** Le code ajoute le rappel quand la réponse contient un score de risque, une checklist ou un refus.
- **Affichage progressif :**
  - Aucun texte non vérifié n'est affiché.
  - L'interface diffuse les étapes en cours, puis la réponse vérifiée.
  - Seul le message du 911 s'affiche immédiatement.
  - Dans E02, l'affichage mot par mot dans le terminal reste un exercice local. L'API ne diffuse jamais le texte du modèle mot par mot.
- **Confirmations de l'utilisateur (secteur, gravité, probabilité) :**
  - Ce sont des pauses du graphe, pas des réponses finales.
  - L'attente de l'utilisateur ne compte pas dans la limite de temps.
  - Le texte de la question posée à l'utilisateur passe aussi par le contrôle de sortie.
- **Disjoncteurs** (valeurs de départ, à revoir dans E09) :
  - au plus 2 retours du vérificateur vers le chercheur ;
  - au plus 8 appels d'outils par question ;
  - au plus 60 secondes de traitement par question ;
  - un plafond de jetons par question.
  - SI un disjoncteur saute, ALORS l'agent refuse au lieu de boucler.
- **Modèle en panne :**
  - L'agent affiche un message fixe : « service indisponible, consultez la CNESST ».
  - Le chemin d'urgence reste actif.
- **Why:** Une règle sans exception doit être vérifiée par du code, et testable sans le modèle (INV-8).
- **Options écartées :**
  - Garde-fous dans les prompts et dans le vérificateur de E07 : probabiliste ; rien ne protège avant E07 ; impossible de garantir 100 % pour OKR-2.
  - Garde-fous comme premier et dernier nœuds du graphe : chaque nouveau graphe doit les inclure ; un oubli en E07 casse un invariant.

### AD-9 — Le format de la réponse : modèles Pydantic dans `app/contracts/`

- **Binds:** E02, E04, E05, E07, E08, E09, E12
- **Prevents:** un format de réponse inventé par chaque epic, et des invariants impossibles à vérifier sur du texte libre.
- **Rule:** Les modèles Pydantic de `app/contracts/` sont la seule source du format. L'API publie le schéma OpenAPI. Les types TypeScript de React sont générés à partir de ce schéma (E12).
- **Rule:** Un champ indique la sorte de réponse. L'API et React lisent ce champ pour savoir quoi afficher.
- **Rule:** Les sortes de contenu sont :
  - affirmations (avec leurs citations) ;
  - score de risque ;
  - mesures de prévention, chacune avec son rang dans la hiérarchie (éliminer → équipement de protection) ;
  - checklist ;
  - question de confirmation ;
  - refus ;
  - urgence ;
  - panne.
- **Rule:** Le texte est une liste d'affirmations. Chaque affirmation porte ses citations.
- **Rule:** Une phrase sans contenu factuel (salutation, transition) est marquée comme telle. Le calcul de OKR-1 ne la compte pas.
- **Rule:** Une citation contient au minimum le document, l'article ou la page, la date de version et le lien vers la source.
- **Rule:** Le refus, l'urgence et la panne sont des sortes de réponse à part, pas du texte.
- **Rule:** Les étapes diffusées pendant l'attente forment un contrat séparé de la réponse finale (AD-8).
- **Rule:** Le format porte une version. Un changement incompatible augmente la version. L'évaluation de E09 est rejouée sur le nouveau format.
- **Rule:** Les anciennes conversations restent lisibles quand la version du format change.
- **Rule:** Les outils MCP (E08) renvoient les mêmes modèles, rappels de INV-7 compris (AD-5).
- **Why:** Une seule source, déjà utilisée par FastAPI et LangChain, et des types TypeScript générés.
- **Options écartées :**
  - Texte libre avec citations en Markdown : fragile ; INV-2 impossible à appliquer de façon fiable.
  - JSON Schema comme source : un outil de génération de plus pour le Python, moins lisible, pour un seul client TypeScript.
- **Reporté :** les champs exacts de chaque sorte de contenu sont fixés par l'architecture de l'epic qui la crée.

## Consistency conventions

| Sujet | Convention |
|---|---|
| Langue | Code, identifiants, noms de fichiers, tables et colonnes en anglais. Textes destinés aux utilisateurs, prompts et documents du projet en français. |
| Noms Python | Modules et fonctions en `snake_case`, classes en `PascalCase`. Un modèle de contrat se termine par son rôle : `ChatResponse`, `Citation`, `ProgressStep`. |
| Noms SQL | Tables au pluriel en `snake_case`, préfixées par leur schéma : `rag.passages`, `app.conversations` (AD-6). Clé primaire `id`. Clé étrangère `<entité>_id`. |
| Identifiants | UUID v4 générés par l'application pour les utilisateurs, les conversations (`thread_id`) et les demandes d'effacement. Les identifiants d'article gardent le format officiel de la loi (par exemple « RSST, art. 12 »). |
| Dates | UTC en base et dans les traces, format ISO 8601. Heure de Montréal seulement à l'affichage. La date de version d'un document source est une date sans heure. |
| Identité | Le cœur reçoit un `user_id` déjà authentifié par la porte. Le cœur ne lit jamais l'identité dans le corps d'une requête ni dans un texte du modèle. |
| Erreurs de l'API | Une seule enveloppe d'erreur pour toutes les routes, avec un code stable et un message en français. Une panne du modèle n'est pas une erreur HTTP : c'est une réponse de sorte « panne » (AD-9). L'enveloppe suit la RFC 9457 (« problem details »). |
| Configuration | Toute valeur qui change selon l'environnement vit dans `app/config.py` (pydantic-settings) : noms de modèles, types de déploiement, dimensions, disjoncteurs (AD-2, AD-4, AD-8). Les secrets viennent de Key Vault en production et d'un fichier `.env` non versionné en local. |
| Journaux | Journaux structurés en JSON, envoyés à Application Insights en production. Le masquage de AD-3 s'applique aussi aux journaux. Aucun journal ne contient un texte de conversation en clair. |
| Prompts | Un fichier par prompt dans `app/prompts/`, avec un numéro de version. Langfuse en garde la version active ; le dépôt garde la copie de secours (AD-7). |
| Migrations | Une migration Alembic par changement de `rag` ou de `app`, jamais de modification manuelle en production (AD-6). |
| Tests | Chaque invariant a un dossier de tests nommé d'après lui (`tests/invariants/test_inv_1_*.py`, etc.). Ces tests n'appellent pas le modèle (AD-8, INV-8). |
| Décisions (OKR-7) | Une décision d'architecture porte un identifiant `AD-n`, jamais réutilisé. Les décisions propres à un epic vivent dans l'architecture de cet epic et continuent la numérotation au-dessus du plus grand `AD-n` existant. |

## Stack

Versions vérifiées le **2026-12-28** sur le registre ou la documentation officielle de chaque outil (PyPI, npm, publications GitHub, Microsoft Learn, endoflife.date pour les cycles de Python, PostgreSQL et Node.js). Règle : ce sont les versions de départ de E01. `uv.lock` et `package-lock.json` les figent ensuite. Une mise à jour majeure passe par une pull request.

| Nom | Version | Rôle (phase) | Note |
|---|---|---|---|
| Python | 3.13 (3.13.18) | Langage | 3.14 et 3.15 existent. 3.13 est choisi pour la compatibilité de PyTorch, RAGAS et sentence-transformers. Au début de E01, on installe toutes les bibliothèques de cette liste. SI une bibliothèque ne s'installe pas, ALORS on passe à 3.12. |
| uv | 0.14.0 | Dépendances | |
| FastAPI | 0.170.1 | Porte HTTP (1, 11) | |
| Uvicorn | 0.58.0 | Serveur ASGI | |
| Pydantic | 2.14.4 | Contrats (AD-9) | |
| pydantic-settings | 2.16.4 | Configuration | |
| openai (SDK) | 3.76.1 | Client Azure OpenAI, sous langchain-openai | |
| LangChain | 1.7.1 | Briques RAG (1 à 3) | |
| langchain-core | 1.9.7 | | |
| langchain-openai | 1.8.11 | Modèle et embeddings Azure | |
| langchain-postgres | 0.0.19 | Magasin de vecteurs, si utilisé (E03) | Version 0.x : l'API peut changer. La recherche hybride de E04 peut demander du SQL écrit à la main. |
| LangGraph | 1.3.6 | Graphe d'agents (4 à 6) | |
| langgraph-checkpoint-postgres | 3.3.0 | Checkpointer et Store (5) | |
| PostgreSQL | 18 (18.7 sur Azure) | Base unique (AD-6) | 19 est en préversion sur Azure. |
| pgvector (extension) | 0.8.7 | Vecteurs | Version offerte par Azure pour PostgreSQL 18. La version amont est 1.0.0 : l'image Docker locale doit utiliser 0.8.7 pour que le local corresponde à la production. |
| pgvector (Python) | 0.3.6 | Types pgvector pour psycopg | langchain-postgres 0.0.19 exige une version < 0.4 (AD-11). |
| psycopg | 3.3.11 | Pilote PostgreSQL | |
| Alembic | 1.20.1 | Migrations de `rag` et `app` (AD-6) | Hors plan, ajouté par AD-6. |
| sentence-transformers | 6.3.0 | Reranker cross-encoder (3) | Le modèle de reranking est choisi dans E04. |
| mcp (SDK Python) | 2.4.1 | Serveur et client MCP (7) | |
| RAGAS | 0.4.4 | Évaluation (8) | Version 0.x. |
| Langfuse (serveur) | 4.106.0 | Traces, prompts, scores (9) | Le serveur v3 est déprécié. |
| langfuse (SDK Python) | 5.3.0 | | Exige un serveur 4.59.0 ou plus récent. |
| n8n | 2.50.20 | Automatisation (10) | |
| Node.js | 26 LTS (26.15.1) | Outils de l'interface | |
| React | 19.3.1 | Interface (11) | |
| Vite | 8.4.6 | Construction de l'interface | |
| TypeScript | 7.1.2 | | Compatibilité avec openapi-typescript à vérifier dans E12. |
| openapi-typescript | 7.13.0 | Types générés depuis OpenAPI (AD-9) | Hors plan, ajouté par AD-9. |
| Ruff | 0.17.8 | Lint et format | |
| pytest | 9.2.0 | Tests | |
| import-linter | 2.18 | Sens des dépendances (AD-5) | Hors plan, ajouté par AD-5. |
| Bicep | 0.50.24 | Infrastructure Azure (11) | |
| Terraform | 1.17.3 | Infrastructure (12) | |
| Helm | 4.3.3 | Chart Kubernetes (12) | |
| kind | 0.33.0 | Kubernetes local (12) | |
| ansible-core | 2.22.1 | Machine de Langfuse et n8n (12) | Exige Python 3.13 ou plus récent sur le poste de contrôle. Voir les questions ouvertes. |
| Kubernetes (AKS) | — | (12) | Version choisie dans E13, parmi celles qu'AKS prend en charge à ce moment-là. |

## Structural seed and operations

### Environnements

| Environnement | Ce qui tourne | Données |
|---|---|---|
| Local | Docker Compose : API, PostgreSQL 18 + pgvector 0.8.7 ; Langfuse et n8n sous un profil Compose séparé | Fictives |
| CI (GitHub Actions) | Ruff, pytest (dont les tests d'invariants), import-linter, évaluation rapide | Fictives |
| Production (Canada Est, dès E12) | Container Apps (API) ; Container Registry ; PostgreSQL flexible ; Key Vault ; Storage ; Application Insights ; machine virtuelle pour Langfuse et n8n (AD-7) ; Azure OpenAI (AD-2, AD-4) | Fictives jusqu'à l'évaluation Loi 25 (AD-3) |
| Kubernetes (E13) | kind en local, puis AKS pour les démos, supprimé après (risque « coût du cloud » du PRD) | Fictives |

### Opérations

- **Sauvegardes :** sauvegardes automatiques de PostgreSQL dans Canada Est, sans réplication (AD-1). Sauvegardes de la machine de Langfuse et n8n : reporté à E12.
- **Disponibilité :** aucune zone de disponibilité ; une panne de Canada Est arrête le service (AD-1). Aucun objectif de disponibilité chiffré : projet de portfolio.
- **Coût :** alerte de budget Azure créée au début de E01, avec un montant fixé par l'autrice ; arrêt avec désallocation chaque soir de la machine de Langfuse et n8n (AD-7) ; plafond de jetons par question (AD-8) ; suppression de AKS après les démos.
- **Barrières avant déploiement :** les tests d'invariants bloquent le déploiement (INV-8). L'évaluation rapide tourne à chaque pull request. Son seuil bloquant est fixé dans E09 (reporté).
- **Mesure des OKR :** l'évaluation (E09) mesure OKR-1 à OKR-5, OKR-8 et OKR-9 sur le jeu d'évaluation. Langfuse (E10) mesure coût et latence par requête.

### Arborescence et écarts au plan

L'arborescence part de la section « Structure du dépôt GitHub » du plan. Seuls les écarts sont listés ici, avec leur raison. Tout le reste est repris tel quel.

| Écart | Raison |
|---|---|
| Ajout de `app/contracts/` | Format de la réponse et des étapes diffusées (AD-9). |
| Ajout de `app/guards/` | Enveloppe de vérification de l'entrée et de la sortie (AD-8). |
| Ajout de `app/masking/` | Masquage avant le modèle, Langfuse et les journaux (AD-3). Couche basse : les agents, le RAG et les journaux l'utilisent. |
| Ajout de `app/tracing/` | Client Langfuse unique : envoi des traces sans bloquer la réponse, lecture des prompts avec copie de secours, suppression des traces (AD-7). |
| Ajout de `app/erasure/` | Effacement des conversations, du profil, du compte et des traces (AD-6, AD-7). Couche au-dessus de `app.memory`, dont il utilise les fonctions de suppression. |
| Ajout de `migrations/` (Alembic) | Migrations de `rag` et `app` (AD-6). |
| `app/main.py` reste une porte | Le cœur n'importe jamais FastAPI (AD-5). Le contrat d'import-linter traite `app.main` comme la couche des portes. |
| Ajout de `tests/invariants/` | Un test par invariant (INV-8). |
| Ajout de `eval/risk_cases.jsonl` | Les 10 cas de référence du score de risque et de la checklist sont séparés des 50 questions (`eval/dataset.jsonl`). |
| `docker-compose.yml` avec profils | `docker compose up` démarre seulement l'API et PostgreSQL, ce qui tient la promesse « une commande » de E01. Langfuse v4 ajoute plusieurs services lourds (AD-7), placés sous un profil. |
| `infra/main.bicep` crée aussi la machine virtuelle | Langfuse et n8n en production dès E12 (AD-7). |
| Ajout de `AGENTS.md` à la racine | Critère « Terminé quand » de E01 : outils, commandes et règles. |
| `.github/workflows/ci.yml` vérifie aussi le sens des dépendances | AD-5 (import-linter). En E12, il génère aussi les types TypeScript (AD-9). |

Ordre des couches, de la plus haute à la plus basse, vérifié par import-linter (AD-5). Une couche importe seulement les couches placées sous elle.

1. `app.main`, `mcp_server` (portes)
2. `app.guards`, `app.erasure` (indépendants l'un de l'autre)
3. `app.agents`
4. `app.tools`, `app.rag`, `app.memory`
5. `app.llm`, `app.masking`, `app.tracing` (client Langfuse)
6. `app.contracts`, `app.config`

L'API passe par `app.guards` pour les réponses et par `app.erasure` pour l'effacement. `app.erasure` atteint les traces par `app.tracing`. Le serveur MCP appelle `app.tools` directement. Les outils trouvent le texte du rappel de INV-7 dans `app.contracts`.

### Entités principales

Noms et relations seulement. Les colonnes sont fixées par l'architecture de chaque epic.

```mermaid
erDiagram
  DOCUMENT ||--o{ PASSAGE : "découpé en"
  DOCUMENT ||--o{ ARTICLE : "contient"
  ARTICLE ||--o{ PASSAGE : "couvert par"
  USER ||--o{ CONVERSATION : "possède (app.conversations)"
  CONVERSATION ||--|| THREAD : "thread_id (memory, LangGraph)"
  USER ||--o| PROFILE : "espace de noms du Store"
  USER ||--o{ ERASURE_REQUEST : "demande"
```

Schémas : `rag` (DOCUMENT, ARTICLE, PASSAGE), `memory` (THREAD, PROFILE ; tables de LangGraph), `app` (USER, CONVERSATION, ERASURE_REQUEST).

## Contract index

Les contrats eux-mêmes vivent dans le code ou dans l'architecture de l'epic propriétaire. Cet index pointe seulement vers eux.

| Contrat | Statut | Epic propriétaire | Emplacement prévu |
|---|---|---|---|
| Réponse finale (sortes de contenu, citations, version) | à créer | E02 (créé), enrichi par E04, E05, E07 | `app/contracts/` (AD-9) |
| Étapes diffusées pendant l'attente | à créer | E02 | `app/contracts/` (AD-8, AD-9) |
| Métadonnées d'un passage (dont le modèle d'embeddings) | à créer | E03 | `rag.passages`, migration Alembic (AD-4) |
| Route `/ingest` (clé, domaines autorisés, refus consignés) | à créer | E03 (manuel), utilisée par E11 | Schéma OpenAPI de l'API (AD-5) |
| Outils MCP | à créer | E08 | `mcp_server/` ; mêmes modèles que `app/contracts/` (AD-9) |
| Format du jeu d'évaluation et des cas de référence | à créer | E03 (20 questions), complété par E09 | `eval/dataset.jsonl`, `eval/risk_cases.jsonl` |
| Propriété des conversations et effacement | à créer | E06, étendu par E10 et E12 | `app.conversations`, `app/erasure/` (AD-6, AD-7) |
| Jeu de cas du masquage | à créer | E02 | `tests/` (AD-3) |
| Types TypeScript de l'interface | à créer | E12 | Générés depuis OpenAPI (AD-9) |

## Capability map

| Epic | Capacités | Modules principaux | Décisions et conventions |
|---|---|---|---|
| E01 Fondations | CAP-12 | `app/config.py`, `app/llm.py`, `docker-compose.yml`, `AGENTS.md`, `ci.yml` ; alerte de budget Azure | AD-1, AD-2, AD-5, AD-7 (budget) ; Stack |
| E02 Le LLM comme composant | CAP-1, CAP-2 | `app/main.py`, `app/contracts/`, `app/guards/` (urgence), `app/masking/`, `app/prompts/` | AD-3, AD-8, AD-9 |
| E03 RAG de base | CAP-1, CAP-8, CAP-9 | `app/rag/`, `migrations/`, `eval/dataset.jsonl` | AD-4, AD-5 (`/ingest`), AD-6 |
| E04 RAG avancé | CAP-1, CAP-2 | `app/rag/retriever.py`, `app/guards/` (citations) | AD-4, AD-8 |
| E05 Outils et premier agent | CAP-3, CAP-4 | `app/tools/`, `app/agents/single_agent.py` | AD-8 (pauses, disjoncteurs), AD-9 |
| E06 Mémoire | CAP-5 | `app/memory/`, `app/erasure/`, `app.conversations` | AD-6 |
| E07 Multi-agents | CAP-3, CAP-4, CAP-6 | `app/agents/multi_agent.py` | AD-8 (vérificateur, retours), AD-9 |
| E08 Serveur et client MCP | CAP-7 | `mcp_server/` | AD-5 (local seulement), AD-9 |
| E09 Évaluation | CAP-9 | `eval/` | AD-8 (révision des disjoncteurs), AD-9 (version) |
| E10 LLMOps et observabilité | CAP-5, CAP-10 | `app/prompts/`, `app/tracing/`, `docker-compose.yml` (profil) | AD-3, AD-7 |
| E11 Automatisation n8n | CAP-3, CAP-8 | `n8n/workflows/` | AD-3 (formulaire d'incident), AD-5 (`/ingest`), AD-7 |
| E12 Production sur Azure | CAP-5, CAP-9, CAP-11, CAP-12 | `frontend/`, `infra/main.bicep`, `deploy.yml` | AD-1, AD-3 (évaluation Loi 25), AD-6, AD-7, AD-9 |
| E13 DevOps et MLOps avancés | CAP-12 | `infra/terraform/`, `deploy/`, `ansible/`, `terraform.yml` | AD-1, AD-7 |

## Explicitly deferred decisions

| Décision reportée | Epic | Déclencheur |
|---|---|---|
| Vérifier que l'abonnement peut créer PostgreSQL et Container Apps dans Canada Est (AD-1) | E01 | Début de E01 |
| Modèle de conversation précis, en mode Global (AD-2) | E01, E02 | Quota réel de l'abonnement, vu au début de E01 |
| Évaluation Loi 25 (traitement hors Canada, surveillance des abus) avant toute vraie donnée (AD-3) | E12 | Avant la livraison du mode invité |
| Revenir au mode Régional si Microsoft offre un modèle récent en Régional au Canada (AD-2) | E12 | Nouvelle version de la page de disponibilité |
| Outil de détection des noms en français pour le masquage, par exemple Presidio avec spaCy (AD-3) | E02 | Début de E02 |
| Conservation ou non des données d'exécution du formulaire d'incident dans n8n (AD-3) | E11 | Conception du flux |
| Schéma `memory` pour LangGraph et fonction de suppression d'un fil (AD-6) | E06 | Début de E06 |
| Où s'exécute la tâche quotidienne d'effacement (AD-6). Contrainte : la suppression des conversations et des comptes ne doit pas dépendre de la machine de Langfuse et n8n, qui s'arrête chaque soir (AD-7). | E12 | Architecture de E12 |
| Suppression automatique des traces dans la version gratuite de Langfuse (AD-7) | E10 | Début de E10 |
| Machine de Langfuse et n8n allumée en permanence (AD-7) | E12 | Arrivée de vrais utilisateurs |
| Accès de l'autrice à l'interface Langfuse sans exposition sur Internet (AD-7) | E12 | Création de la machine virtuelle |
| Sauvegardes de la machine de Langfuse et n8n (AD-7) | E12 | Création de la machine virtuelle |
| Seuil bloquant de l'évaluation rapide dans la CI | E09 | Première mesure complète |

## Open questions

- **Ansible sous Windows :** de mémoire, Ansible ne s'exécute pas nativement sous Windows comme poste de contrôle. Il faudra probablement WSL ou un exécuteur GitHub Actions. À vérifier par l'autrice avant E13.
- **Reranker dans le conteneur :** sentence-transformers entraîne PyTorch, ce qui alourdit l'image et le temps de réponse sur Container Apps (processeur seulement). À mesurer dans E04 au regard de la limite de 60 secondes (AD-8).
- **Méthode d'authentification (OQ-3) :** reportée à l'architecture de E12. Préférence de l'autrice : JWT.
