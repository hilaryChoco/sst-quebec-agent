---
title: "SST-Québec Agent — PRD d'initiative"
template: prd
label: "Initiative PRD"
version: 1.5.0
status: final
created: "2026-12-27"
updated: "2026-12-28"
sources:
  - "plan-prive.md (section « Vue d'ensemble » et liste des phases 0 à 12 ; fichier privé, hors dépôt)"
---

# SST-Québec Agent — PRD d'initiative

## Table of Contents

- [Problem and users](#problem-and-users) — produit, sources, couverture, utilisateurs, problèmes à valider
- [OKRs](#okrs) — objectifs 1 à 5, mesures OKR-1 à OKR-9, seuils, contre-mesures
- [Scope and non-goals](#scope-and-non-goals) — maintenant, plus tard, jamais
- [Invariants](#invariants) — règles sans exception INV-1 à INV-9
- [Shared nouns and seams](#shared-nouns-and-seams) — objets partagés, utilisateur invité ou compte, systèmes externes
- [Journeys](#journeys) — parcours UJ-1 à UJ-3
- [Capabilities Matrix](#capabilities-matrix) — capacités CAP-1 à CAP-12, epics, mesures
- [Epic map](#epic-map) — E01 à E13, une par phase du plan, premier epic
- [Deferred decisions and risks](#deferred-decisions-and-risks) — questions ouvertes OQ-1 à OQ-6, données fictives, risques

## Problem and users

Projet solo d'apprentissage et de portfolio. Ce PRD reste court : il fixe les objectifs, les règles communes et la carte des epics. Les exigences détaillées viennent plus tard, dans le PRD de chaque epic.

**Le produit.** Un assistant pour toute entreprise du Québec, peu importe sa taille ou son secteur. Il répond aux questions de santé et sécurité du travail à partir de sources publiques, et il cite ses sources :
- les guides CNESST ;
- la Loi sur la santé et la sécurité du travail (LSST) ;
- le Règlement sur la santé et la sécurité du travail (RSST) ;
- le Code de sécurité pour les travaux de construction (CSTC).

Les textes de loi et de règlement viennent de LégisQuébec.

**Couverture.** Les six types de risques de la CNESST : chimiques, biologiques, physiques, ergonomiques, psychosociaux et liés à la sécurité.

**Utilisateurs principaux.**
- **Le travailleur**, qui veut connaître les risques de son poste, les ajustements possibles et ce que l'employeur doit lui fournir.
- **Le responsable SST**, que ce soit son rôle principal ou non. Ce rôle vient d'une observation en entreprise.

Les contremaîtres utilisent le parcours du travailleur ou celui du responsable SST, selon leur besoin.

**Les problèmes (hypothèses à valider, voir OQ-1).**
- **Travailleur :** il ne sait pas quels sont les risques de son poste, ni ce que son employeur doit lui fournir. Il ne sait pas où trouver une réponse fiable.
- **Responsable SST :** il perd du temps à retrouver la règle exacte dans la loi, le règlement et les guides. Il en perd encore à vérifier que la règle s'applique à son cas.

## OKRs

Deux familles d'objectifs : le produit (objectifs 1, 2 et 5) et l'apprentissage (objectifs 3 et 4). Les seuils sont des cibles provisoires, à revoir après la première mesure (E09, phase 8). La cible visée est le niveau Bon.

**Objectif 1 — Réponses sourcées.** L'agent répond à partir des documents officiels, et chaque affirmation cite une source réelle.
**Objectif 2 — Pas d'invention.** Quand l'agent ne trouve pas de source, il le dit au lieu d'inventer ; le taux d'hallucination est mesuré, puis réduit.
**Objectif 3 — Agent complet en production.** Concevoir et développer un agent IA complet (RAG, outils, multi-agents, mémoire, MCP, n8n), puis le mettre en production.
**Objectif 4 — Choix expliqués.** Comprendre et pouvoir expliquer chaque choix technique.
**Objectif 5 — Analyses de risque fiables.** Le score de risque et la checklist correspondent aux cas de référence (OKR-8, OKR-9).

**Qui juge.** Objectifs 1 et 2 : le jeu d'évaluation (50 questions et 10 cas de référence), comparé au texte officiel ; la référence est le texte de loi, pas l'avis de l'autrice. Objectif 3 : l'application en ligne et les tests automatiques. Objectif 4 : une personne technique qui lit le dépôt. Objectif 5 : les 10 cas de référence, relus par une personne du métier (OQ-4).

| ID | Mesure | Aujourd'hui | Passable | Bon | Excellent | Comment on mesure, et quand | Epics |
|---|---|---|---|---|---|---|---|
| OKR-1 — **Citation présente** | Part des affirmations accompagnées d'une citation | inconnu | 90 % | 95 % | 99 % | Jeu de 50 questions, à chaque évaluation | E04, E07, E09 |
| OKR-2 — **Article réel** | Part des articles cités qui existent vraiment dans les documents indexés | inconnu | 100 % | 100 % | 100 % | Vérification automatique par le code, sur chaque réponse | E04, E09 |
| OKR-3 — **Citation exacte** | Part des réponses dont la citation correspond à l'article attendu | inconnu | 70 % | 85 % | 95 % | Jeu de 50 questions, comparé au texte officiel | E03, E04, E09 |
| OKR-4 — **Refus correct** | Questions pièges ou hors sujet où l'agent dit qu'il ne sait pas | inconnu | 8 sur 10 | 9 sur 10 | 10 sur 10 | Les 10 questions pièges du jeu | E02, E04, E09 |
| OKR-5 — **Taux d'hallucination** | Part des affirmations sans appui dans les sources | inconnu | à fixer après la 1re mesure (OQ-2) | à fixer | à fixer | Jeu de 50 questions, à partir de E09 | E04, E07, E09 |
| OKR-6 — **Agent en production** | Epics livrés et démontrables, avec une application en ligne et des tests automatiques qui passent | 0 sur 13 | E01 à E12 livrés, application en ligne | les 13 epics livrés | les 13 epics et les bonus du plan | Dépôt, URL publique et pipeline CI | toutes |
| OKR-7 — **Choix expliqués** | Choix techniques dont la raison se retrouve dans le dépôt | 0 | une note de décision par epic | une personne technique retrouve la raison de 5 choix pris au hasard, sans aide | 10 choix | Relecture du dépôt par une personne technique, à la fin | toutes |
| OKR-8 — **Niveau de risque juste** | Cas où le niveau de risque proposé correspond à la référence | inconnu | 7 sur 10 | 8 sur 10 | 9 sur 10 | 10 cas de référence du jeu d'évaluation, couvrant les six types de risques | E05, E09 |
| OKR-9 — **Checklist complète** | Part des points indispensables, tirés des guides CNESST, présents dans la checklist | inconnu | 70 % | 85 % | 95 % | Les mêmes 10 cas de référence | E05, E07, E09 |

**Contre-mesures.**
- **Refus excessif**, qui garde OKR-4 honnête : part des questions légitimes où l'agent refuse ; au plus 10 %.
- **Gravité non sous-estimée**, qui garde OKR-8 honnête : aucun cas de gravité maximale n'est sous-estimé.
- **Tests réels**, qui garde OKR-6 honnête : aucun test désactivé ni ignoré pour faire passer le pipeline.

## Scope and non-goals

**Maintenant.**
- Toute entreprise du Québec, peu importe sa taille ou son secteur.
- Les six types de risques de la CNESST.
- Les trois parcours : travailleur (UJ-1), responsable SST (UJ-2), refus, orientation et urgence (UJ-3).

**Plus tard (pas dans la première version).**
- **L'anglais.** Prévu après les 13 epics, une fois le niveau Bon atteint en français. Il demandera aussi une évaluation en anglais.
- **Les autres provinces et les entreprises de compétence fédérale.** Rien de prévu. À reconsidérer seulement si des utilisateurs le demandent. D'ici là, l'agent signale que d'autres règles s'appliquent.

**Jamais.**
- Donner un avis juridique ou un diagnostic médical.
- Déclarer qu'un milieu de travail est conforme ou sans danger.
- Remplir ou envoyer un formulaire à la place de l'utilisateur. L'agent peut expliquer quel formulaire utiliser.
- Gérer une urgence. En cas de danger immédiat, l'agent oriente d'abord vers le 911.

## Invariants

Règles sans exception, héritées par chaque epic.

- **INV-1 — Urgence d'abord :** SI l'utilisateur décrit un danger immédiat, ALORS l'agent doit orienter vers le 911 avant toute autre réponse.
- **INV-2 — Sources réelles seulement :** L'agent ne doit jamais citer un article ou un document absent de sa base documentaire. Mesure : Article réel (OKR-2), seuil 100 %.
- **INV-3 — Aucune déclaration de conformité :** L'agent ne doit jamais déclarer qu'un milieu de travail est conforme ou sans danger.
- **INV-4 — Aucun contournement :** L'agent ne doit jamais encourager à continuer un travail dangereux. L'agent ne doit jamais encourager à retirer ou à contourner une protection.
- **INV-5 — Cloisonnement des utilisateurs :** Le système doit montrer la conversation et le profil d'un utilisateur à cet utilisateur seulement, même face à son employeur.
- **INV-6 — Mémoire minimale :** La mémoire à long terme doit garder seulement le secteur, le métier et la taille de l'entreprise. Elle ne doit garder aucun nom ni aucune information de santé.
- **INV-7 — Transparence :**
  - QUAND une conversation commence, l'agent doit dire qu'il est une IA qui ne remplace ni la CNESST ni un professionnel.
  - QUAND l'agent donne un score de risque, une checklist ou un refus, l'agent doit ajouter un rappel court de cette limite.
  - LÀ OÙ l'interface web existe (à partir de E12), l'interface doit afficher une mention permanente de cette limite.
  - QUAND l'utilisateur demande s'il parle à une IA, l'agent doit répondre oui.
- **INV-8 — Tests bloquants :** Chaque invariant doit avoir au moins un test automatique. SI un de ces tests échoue, ALORS le pipeline doit bloquer le déploiement.
- **INV-9 — Droit à l'effacement :**
  - QUAND l'utilisateur demande l'effacement, le système doit supprimer ses conversations, sa mémoire, son profil, son compte et ses traces Langfuse.
  - QUAND un invité demande l'effacement, le système doit effacer ses données immédiatement.
  - QUAND un utilisateur avec compte demande l'effacement, le système doit retirer le compte de l'application immédiatement.
  - Le système doit supprimer définitivement ce compte 30 jours après la demande ; pendant ces 30 jours, l'utilisateur peut le récupérer.
  - Après un effacement, le système doit garder seulement des statistiques anonymes.

## Shared nouns and seams

**Utilisateur, dans les deux modes.** L'utilisateur peut effacer ses données (INV-9). Personne d'autre ne voit ses échanges, y compris son employeur, même si l'entreprise fournit l'outil (INV-5). L'agent avertit l'utilisateur quand l'ordinateur est partagé. À la création d'un compte, les conversations de l'invité sont transférées au compte.

| Nom | Ce que c'est | États principaux | Où vit l'enregistrement | Epics |
|---|---|---|---|---|
| **Document source** | Guide CNESST, LSST, RSST ou CSTC public, avec sa date de version | téléchargé, indexé, remplacé | Base documentaire (Postgres + pgvector) ; fichiers PDF | E03, E04, E11 |
| **Passage** | Morceau d'un document source, avec ses métadonnées (loi, article, page) | indexé, retrouvé, retenu après reranking | Base documentaire | E03, E04, E05 |
| **Article** | Article précis de la LSST, du RSST ou du CSTC | existe dans la base, ou absent | Base documentaire | E04, E05, E08 |
| **Citation** | Renvoi d'une affirmation vers un article ou un document ; affiche la date de version du document source | vérifiée (l'article existe), rejetée | Dans la réponse ; vérifiée par le code (INV-2) | E04, E07, E09, E12 |
| **Utilisateur** | Personne qui parle à l'agent. Mode : **invité** (par défaut ; identifiant aléatoire dans un jeton signé, gardé dans un cookie sécurisé) ou **compte** (facultatif ; courriel et mot de passe) | invité, compte, données effacées | Base de l'application | E06, E12 |
| **Conversation** | Échange entre un utilisateur et l'agent | ouverte, résumée, reprise | Mémoire court terme (Postgres). Invité : sur ce navigateur, supprimée après 30 jours sans activité. Compte : sur tous les appareils, gardée jusqu'à ce que l'utilisateur la supprime | E06, E07, E12 |
| **Profil** | Secteur, métier et taille de l'entreprise, rien d'autre (INV-6) | absent, enregistré, confirmé | Mémoire long terme (Postgres) | E05, E06 |
| **Score de risque** | Gravité × probabilité, sur une matrice 5 × 5 ; l'agent propose les deux valeurs, l'utilisateur les confirme | proposé, confirmé | Dans la réponse | E05, E07, E08, E11 |
| **Mesure** | Action proposée, classée dans l'ordre éliminer → équipement de protection | proposée | Dans la réponse | E05, E07, E11 |
| **Checklist** | Liste d'inspection pour un secteur et une activité | en attente de confirmation du secteur, générée | Dans la réponse | E05, E07, E08 |
| **Refus** | Réponse où l'agent dit qu'il ne peut pas répondre, et oriente | émis | Dans la réponse | E02, E04, E09 |
| **Jeu d'évaluation** | 50 questions avec réponse de référence et article attendu, dont 10 pièges ; plus 10 cas de référence pour le score de risque et la checklist, couvrant les six types de risques | en construction (20), complet (50 + 10), relu (OQ-4) | Fichier dans le dépôt | E03, E09, E12 |
| **Trace** | Enregistrement d'une requête : nœuds, appels d'outils, coût, latence | enregistrée, notée, effacée (INV-9) | Langfuse (hébergement : OQ-6) | E10, E12 |
| **Prompt** | Instruction système versionnée | brouillon, en production | Langfuse (à partir de E10) | E02, E10 |

**Systèmes externes.**

| Système | Ce qui passe | Qui gère l'autre côté |
|---|---|---|
| CNESST et LégisQuébec | Documents publics, vers la base documentaire | Organismes publics |
| Azure OpenAI | Questions et passages vers le modèle ; réponses et embeddings en retour | Microsoft |
| Clients MCP (Claude Desktop, VS Code) | Appels aux outils SST ; résultats | Éditeurs de ces applications |
| Serveur MCP externe | Outils externes consommés par l'agent | Tiers |
| n8n | Déclenche l'ingestion et le résumé hebdomadaire ; envoie un courriel ; formulaire de déclaration d'incident | Autrice (auto-hébergé) |
| Langfuse | Traces, scores, prompts | Autrice (auto-hébergé ou infonuagique, OQ-6) |
| GitHub Actions et Azure | Tests, évaluation rapide, déploiement | GitHub, Microsoft |

```mermaid
flowchart LR
  SRC[CNESST / LégisQuébec] -->|documents| N8N[n8n]
  N8N -->|ingestion, déclaration d'incident| API[SST-Québec Agent]
  API <-->|requêtes, réponses| LLM[Azure OpenAI]
  API -->|traces, scores| LF[Langfuse]
  MCPC[Claude Desktop / VS Code] <-->|outils MCP| API
  API <-->|outils externes| MCPX[Serveur MCP externe]
  N8N -->|résumé hebdo| MAIL[Courriel]
  GH[GitHub Actions] -->|déploiement| API
```

## Journeys

Les trois parcours sont des hypothèses, à valider avec OQ-1.

### UJ-1 — **Travailleur : les risques de mon poste**

Un travailleur décrit son métier ou son poste, par exemple un poste de bureau. À la fin, il connaît les risques de son poste, les ajustements possibles et ce que l'employeur doit fournir, avec les sources.

| Étape | Ce qui se passe | Epic |
|---|---|---|
| 1 | Il décrit son métier ou son poste. | E02 |
| 2 | L'agent lui pose quelques questions pour préciser la situation. | E05 |
| 3 | L'agent explique les risques du poste, avec les sources. | E04, E07 |
| 4 | L'agent présente les ajustements possibles et ce que l'employeur doit fournir, avec les sources. | E04, E07 |
| 5 | Il ouvre un article cité pour vérifier. | E12 |

### UJ-2 — **Responsable SST : un danger à traiter**

Le responsable SST décrit un danger, par exemple une plateforme d'entreposage en hauteur sans garde-corps. À la fin, il a la règle avec sa source, un score de risque, des mesures classées et une checklist d'inspection.

| Étape | Ce qui se passe | Epic |
|---|---|---|
| 1 | Il ouvre l'agent, qui connaît déjà le secteur et la taille de l'entreprise. | E06 |
| 2 | Il décrit le danger. | E02 |
| 3 | L'agent donne la règle avec sa source ; il ouvre l'article pour vérifier. | E04, E12 |
| 4 | L'agent propose la gravité et la probabilité ; l'utilisateur les confirme ; l'agent calcule le score de risque. | E05 |
| 5 | L'agent propose des mesures dans l'ordre : éliminer, remplacer, contrôle technique, signalisation, mesures administratives, équipement de protection. | E05, E07 |
| 6 | L'agent lui fait confirmer le secteur, puis génère la checklist d'inspection. | E05 |

```mermaid
flowchart LR
  A[Décrit un danger] --> B[Règle et source]
  B --> C[Gravité et probabilité proposées]
  C --> D{Confirmées ?}
  D -- non --> C2[L'utilisateur corrige] --> S
  D -- oui --> S[Score de risque calculé]
  S --> M[Mesures dans l'ordre<br/>éliminer → équipement de protection]
  M --> E{Secteur confirmé ?}
  E -- oui --> F[Checklist d'inspection]
  E -- non --> G[Corrige le secteur] --> F
```

### UJ-3 — **Refus, orientation et urgence**

- **Pas de source ou hors portée :** un utilisateur pose une question qu'aucune source ne couvre, ou une demande hors portée, par exemple un avis juridique. L'agent le dit et l'oriente vers la bonne ressource, par exemple la CNESST ou un avocat.
- **Urgence :** un utilisateur décrit un danger immédiat. L'agent oriente d'abord vers le 911 (INV-1), avant toute autre réponse.

Epics : E02 (classement de la demande, dont la catégorie « urgence »), E04 (refus).

## Capabilities Matrix

| ID | Capability | Owning Epics | OKRs Moved |
|---|---|---|---|
| CAP-1 | **Réponse sourcée** : répondre à partir des documents, avec citations vérifiées et datées | E02, E03, E04 | OKR-1, OKR-2, OKR-3, OKR-5 |
| CAP-2 | **Refus, orientation et urgence** : dire « je ne sais pas » ou « hors portée », orienter, et orienter d'abord vers le 911 en cas de danger immédiat (INV-1) | E02, E04 | OKR-4 |
| CAP-3 | **Analyse de risque** : score de risque proposé puis confirmé, et mesures classées | E05, E07, E11 | OKR-8 |
| CAP-4 | **Checklist d'inspection** : générée après confirmation du secteur | E05, E07 | OKR-9 |
| CAP-5 | **Mémoire et profil** : conversations reprises, profil minimal, effacement | E06, E10, E12 | — (INV-5, INV-6, INV-9) |
| CAP-6 | **Vérification multi-agents** : chercheur, rédacteur, vérificateur | E07 | OKR-1, OKR-5 |
| CAP-7 | **Outils ouverts aux autres IA** : serveur et client MCP | E08 | OKR-6 |
| CAP-8 | **Automatisation** : ingestion des nouveaux documents, résumé hebdomadaire, formulaire de déclaration d'incident | E03, E11 | OKR-6 |
| CAP-9 | **Évaluation continue** : jeu de 50 questions et 10 cas de référence, juge, évaluation dans la CI | E03, E09, E12 | OKR-1 à OKR-5, OKR-8, OKR-9 |
| CAP-10 | **Observabilité** : traces, coûts, latence, prompts versionnés | E10 | OKR-6 |
| CAP-11 | **Accès en ligne** : interface, mode invité, compte | E12 | OKR-6 |
| CAP-12 | **Infrastructure reproductible** : environnement local, déploiement, infrastructure en code | E01, E12, E13 | OKR-6 |

Tous les epics font aussi avancer OKR-7 (Choix expliqués).

## Epic map

Un epic par phase du plan, dans le même ordre (décision de l'autrice). Chaque epic dépend des epics précédents. **Premier epic : E01**, parce que tous les autres en ont besoin pour démarrer.

### E01 (phase 0) : Fondations
Environnement qui démarre en une commande : la base de données démarre et un script obtient une réponse du LLM.
CAP-12 · OKR-6, OKR-7.

### E02 (phase 1) : Le LLM comme composant
Une API qui répond aux questions SST et classe chaque question par intention, y compris la catégorie « urgence » (INV-1).
CAP-1, CAP-2 · OKR-4.

### E03 (phase 2) : RAG de base
Réponses fondées sur 15 à 30 documents publics indexés ; premier jeu d'évaluation de 20 questions.
CAP-1, CAP-8, CAP-9 · OKR-3.

Saved for this epic:
- Les premiers documents couvrent les six types de risques.

### E04 (phase 3) : RAG avancé
Réponses avec citations d'articles (recherche hybride, reranking) et refus quand aucun passage n'est assez pertinent.
CAP-1, CAP-2 · OKR-1 à OKR-5.

### E05 (phase 4) : Outils et premier agent
Un agent qui combine la recherche et des outils : article de loi exact, checklist d'inspection, score de risque.
CAP-3, CAP-4 · OKR-8, OKR-9.

Saved for this epic:
- Le calcul du score de risque est vérifié par des tests unitaires, à 100 %.
- Chaque niveau de gravité et de probabilité a une définition écrite.
- L'agent propose les deux valeurs et les justifie, puis l'utilisateur les confirme.

### E06 (phase 5) : Mémoire
Conversations qui survivent à un redémarrage ; l'agent connaît le profil de l'entreprise.
CAP-5 · INV-5, INV-6, INV-9.

Saved for this epic:
- Deux utilisateurs de test dès E06, pour vérifier INV-5.
- La fonction d'effacement (INV-9) dès E06.

### E07 (phase 6) : Multi-agents
Un superviseur coordonne un chercheur, un rédacteur et un vérificateur.
CAP-3, CAP-4, CAP-6 · OKR-1, OKR-5, OKR-9.

### E08 (phase 7) : Serveur et client MCP
Les outils SST utilisables depuis une autre application d'IA ; l'agent consomme un serveur MCP externe.
CAP-7 · OKR-6.

### E09 (phase 8) : Évaluation
Un tableau de scores avant/après sur le jeu complet : 50 questions et 10 cas de référence.
CAP-9 · OKR-1 à OKR-5, OKR-8, OKR-9.

### E10 (phase 9) : LLMOps et observabilité
Traces, coût et latence par requête ; prompts versionnés.
CAP-5, CAP-10 · OKR-6.

Saved for this epic:
- L'effacement (INV-9) couvre aussi les traces Langfuse.

### E11 (phase 10) : Automatisation n8n
Ingestion automatique des nouveaux documents, résumé hebdomadaire, et formulaire de déclaration d'incident où l'agent propose un niveau de risque et des mesures.
CAP-3, CAP-8 · OKR-6.

### E12 (phase 11) : Production sur Azure
Une URL publique, testée et déployée automatiquement.
CAP-5, CAP-9, CAP-11, CAP-12 · OKR-6.

Saved for this epic:
- Le mode invité d'abord, puis le compte dans une livraison séparée.
- Le bouton d'effacement et la politique de confidentialité.
- Message après suppression du compte : « Votre compte est supprimé. Vous avez 30 jours pour changer d'avis. »
- La politique de confidentialité, et non ce message, mentionne le délai d'expiration des sauvegardes.
- Méthode d'authentification : décision d'architecture (OQ-3). L'autrice veut pratiquer le JWT.

### E13 (phase 12) : DevOps et MLOps avancés
L'environnement complet recréé par l'infrastructure en code, sur Kubernetes, avec monitoring.
CAP-12 · OKR-6.

## Deferred decisions and risks

| ID | Décision ou question | Qui tranche | Pour quand |
|---|---|---|---|
| OQ-1 — **Problèmes à valider** | Les problèmes du travailleur et du responsable SST sont-ils les bons ? Les trois parcours (UJ-1 à UJ-3) sont-ils les bons ? À valider avec au moins un utilisateur. | L'autrice | Avant la phase 4 (E05) |
| OQ-2 — **Cible d'hallucination** | Les seuils Passable, Bon et Excellent du taux d'hallucination (OKR-5). | L'autrice, avec la première mesure | Pendant E09 (phase 8) |
| OQ-3 — **Méthode d'authentification** | JWT maison ou service externe. Préférence de l'autrice : pratiquer le JWT. | Architecture de E12 | Avant la livraison du compte dans E12 |
| OQ-4 — **Relecture des cas de référence** | Faire relire les 10 cas de référence (score de risque et checklist) par une personne du métier. | L'autrice | Avant la phase 8 (E09) |
| OQ-5 — **Région Azure** | Dans quelle région Azure sont hébergées les conversations et les données ? On la choisit en créant la ressource. | Architecture | Avant E01 (phase 0) |
| OQ-6 — **Hébergement de Langfuse** | Langfuse auto-hébergé ou infonuagique ? | Architecture | Avant E10 (phase 9) |

**Données fictives.** Jusqu'à E12, le projet utilise seulement des données fictives.

**Risques pour l'ensemble.**

| Risque | Réponse |
|---|---|
| **Problème non validé** : les parcours visent peut-être le mauvais besoin. | Parler à un utilisateur avant la phase 4 (OQ-1). |
| **Pas d'expertise SST** : les références d'évaluation peuvent être fausses. | Le texte officiel sert de référence ; une personne du métier relit les cas (OQ-4). |
| **Coût du cloud** : AKS et les machines virtuelles de E13 coûtent cher. | Travail en local avec kind, puis suppression des ressources après les démos. |
| **Le projet grossit.** | Toute nouvelle fonctionnalité va dans « Plus tard » jusqu'à la fin des 13 epics. |
| **Une loi change.** | La date de version est affichée dans chaque citation ; la veille automatique (E11) détecte les nouveaux documents. |
