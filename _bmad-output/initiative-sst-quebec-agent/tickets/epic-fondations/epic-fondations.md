---
type: epic
title: "E01 (phase 0) : Fondations"
parent: initiative-sst-quebec-agent
covers: [E01, CAP-12]
okrs: [OKR-6, OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md
companions:
  - _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md
after: []
status: in-progress
refined: true
risk: medium
---

<!-- Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. L'architecture fait foi pour AD-1 à AD-9 et la liste Stack. Les exigences sont en français : « doit » tient lieu de « shall », « QUAND » de « WHEN », « SI … ALORS » de « IF … THEN ». -->

# E01 (phase 0) : Fondations

## Description

Environnement qui démarre en une commande : la base de données démarre et un script obtient une réponse du LLM. L'epic prépare aussi l'abonnement Azure (budget, région), la CI et AGENTS.md. Epic E01 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacité CAP-12 ; décisions de l'[architecture](../../arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md) (AD-1, AD-2, AD-4, AD-5, AD-7).

## Outcome

Environnement qui démarre en une commande : la base de données démarre et un script obtient une réponse du LLM.

## OKRs

Seuils et méthodes de mesure : [PRD, section OKRs](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Le PRD fait foi.

| ID | Titre court | Stories |
| --- | --- | --- |
| OKR-6 | Agent en production | 3 (CI, tests réels) |
| OKR-7 | Choix expliqués | 1 à 7 (note de décision), 8 (relecture) |

## Invariants

Tous les invariants du PRD s'appliquent. Texte qui fait foi : [PRD, section Invariants](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#invariants).

- **INV-1** — Urgence d'abord
- **INV-2** — Sources réelles seulement
- **INV-3** — Aucune déclaration de conformité
- **INV-4** — Aucun contournement
- **INV-5** — Cloisonnement des utilisateurs
- **INV-6** — Mémoire minimale
- **INV-7** — Transparence
- **INV-8** — Tests bloquants
- **INV-9** — Droit à l'effacement

E01 ne produit aucune réponse aux utilisateurs. Il met en place le mécanisme de INV-8 : la CI bloque la fusion (story 3). Les autres invariants sont testés à partir de E02.

## Requirements

Sources : architecture (AD-n, Stack, Consistency conventions, Arborescence) et décisions de l'autrice du 2026-12-28 (Notes).

- **E01-REQ-01 — Test de Python 3.13 :** Avant le squelette, l'autrice doit installer chaque bibliothèque Python de la liste Stack dans un environnement Python 3.13 jetable. (Stack)
- **E01-REQ-02 — Repli sur 3.12 :** SI une bibliothèque de la liste Stack ne s'installe pas sous Python 3.13, ALORS le projet doit utiliser Python 3.12. (Stack)
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.
- **E01-REQ-04 — Projet uv :** Le dépôt doit contenir un projet uv qui fixe la version de Python retenue par le test de E01-REQ-01.
- **E01-REQ-05 — Verrou des dépendances :** Le dépôt doit versionner le fichier `uv.lock` du projet. (Stack)
- **E01-REQ-06 — Lint local :** QUAND l'autrice lance ruff par uv, ruff doit réussir sur tout le dépôt, sauf `_bmad/` et `.claude/`.
- **E01-REQ-07 — Premier test :** QUAND l'autrice lance pytest par uv, pytest doit exécuter au moins un test qui réussit.
- **E01-REQ-08 — pre-commit :** QUAND l'autrice fait un commit, pre-commit doit lancer ruff par uv sur les fichiers modifiés.
- **E01-REQ-09 — Arborescence :** Le dépôt doit suivre l'arborescence du plan, avec les écarts listés par l'architecture. (Arborescence)
- **E01-REQ-10 — Secrets :** Le dépôt ne doit versionner aucun fichier `.env` ni aucun secret. (Configuration)
- **E01-REQ-11 — CI à chaque push :** QUAND un push arrive sur une pull request, GitHub Actions doit exécuter ruff, pytest et import-linter. (AD-5)
- **E01-REQ-12 — Sens des dépendances :** import-linter doit vérifier l'ordre des couches de l'architecture pour les modules de `app` qui existent déjà. (AD-5)
- **E01-REQ-13 — Pull request brouillon :** À la fin de la story CI, une pull request en brouillon doit relier la branche de l'epic à `main`.
- **E01-REQ-14 — CI obligatoire :** SI une vérification de la CI échoue, ALORS GitHub doit bloquer la fusion dans `main`. (INV-8)
- **E01-REQ-15 (OKR-6) — Tests réels :** La CI doit réussir sans aucun test désactivé ni ignoré. (PRD, contre-mesure « Tests réels »)
- **E01-REQ-16 — Base en une commande :** QUAND l'autrice lance `docker compose up`, Docker Compose doit démarrer PostgreSQL 18.
- **E01-REQ-17 — Version de pgvector :** La base locale doit offrir l'extension pgvector en version 0.8.7, comme Azure. (Stack)
- **E01-REQ-18 — Écart de version :** SI aucune image ne fournit pgvector 0.8.7 avec PostgreSQL 18, ALORS la note de décision doit consigner la version retenue.
- **E01-REQ-19 — Compte Azure :** L'autrice doit disposer d'un compte et d'un abonnement Azure avant la première ressource.
- **E01-REQ-20 — Alerte de budget :** L'abonnement doit porter une alerte de budget, au montant fixé par l'autrice, avant sa première ressource. (AD-7)
- **E01-REQ-21 — Accès à Canada Est :** Avant la première ressource, la note de décision doit consigner si l'abonnement peut créer PostgreSQL flexible et Container Apps dans Canada Est. (AD-1)
- **E01-REQ-22 — Plan B :** SI Canada Est refuse ces ressources à l'abonnement, ALORS la note de décision doit consigner Canada Central et l'évaluation Loi 25 exigée. (AD-1)
- **E01-REQ-23 — Ressource Azure OpenAI :** La ressource Azure OpenAI (Foundry) doit se trouver dans Canada Est. (AD-2)
- **E01-REQ-24 — Mode Global :** Le modèle de conversation doit être déployé en mode Global Standard. (AD-2)
- **E01-REQ-25 — Choix selon le quota :** La note de décision doit consigner le modèle de conversation choisi et le quota observé dans l'abonnement. (AD-2)
- **E01-REQ-26 — Embeddings :** Le modèle text-embedding-3-small, version 1, doit être déployé en mode Standard (Régional) dans Canada Est. (AD-4)
- **E01-REQ-27 — Configuration :** La configuration doit lire les noms de modèles, les types de déploiement, la dimension et les secrets depuis l'environnement ou le `.env`. (AD-2, AD-4, Configuration)
- **E01-REQ-28 — Aucun nom de modèle :** Le code du paquet `app` ne doit contenir aucun nom de modèle. (AD-2)
- **E01-REQ-29 — Valeur manquante :** SI une valeur obligatoire de la configuration manque, ALORS la configuration doit échouer avec un message qui nomme cette valeur.
- **E01-REQ-30 — Réponse du modèle :** QUAND l'autrice lance le script d'essai, le script doit afficher une réponse du modèle de conversation.
- **E01-REQ-31 — Vecteur :** QUAND l'autrice lance le script d'essai, le script doit afficher la taille d'un vecteur d'embeddings, égale à 1536. (AD-4)
- **E01-REQ-32 — Faux modèle :** Les tests automatiques doivent utiliser un faux modèle et réussir sans clé Azure.
- **E01-REQ-33 — Rien côté serveur :** L'appel au modèle ne doit utiliser aucune fonction d'Azure OpenAI qui garde les conversations côté serveur. (AD-3)
- **E01-REQ-34 — Texte fictif :** Le script d'essai doit envoyer seulement un texte fictif, sans renseignement personnel. (AD-3)
- **E01-REQ-35 — AGENTS.md :** AGENTS.md doit décrire les outils, les commandes et les règles du projet.
- **E01-REQ-36 — Clone neuf :** QUAND une personne suit le README sur un clone neuf, la base locale et le script d'essai doivent fonctionner sans étape absente du README.
- **E01-REQ-37 (OKR-7) — Relecture :** La relecture finale de la note de décision doit trouver la raison de chaque choix technique de E01.

## Story Coverage Matrix

| Story | Tranche | Requirements Covered | Binding Invariants | OKRs Moved |
| --- | --- | --- | --- | --- |
| **1** | Tester Python 3.13 (spike) | E01-REQ-01, E01-REQ-02, E01-REQ-03 | — | OKR-7 |
| **2** | Squelette du dépôt | E01-REQ-03, E01-REQ-04 à E01-REQ-10 | — | OKR-7 |
| **3** | CI GitHub Actions | E01-REQ-03, E01-REQ-11 à E01-REQ-15 | INV-8 | OKR-6, OKR-7 |
| **4** | Base locale en une commande | E01-REQ-03, E01-REQ-16 à E01-REQ-18 | — | OKR-7 |
| **5** | Préparer l'abonnement Azure | E01-REQ-03, E01-REQ-19 à E01-REQ-22 | — | OKR-7 |
| **6** | Ressource Azure OpenAI et choix du modèle | E01-REQ-03, E01-REQ-23 à E01-REQ-26 | — | OKR-7 |
| **7** | Premier appel au LLM | E01-REQ-03, E01-REQ-27 à E01-REQ-34 | INV-8 | OKR-7 |
| **8** | AGENTS.md et relecture de la note | E01-REQ-35 à E01-REQ-37 | — | OKR-7 |

## Done when

- Une seule commande démarre l'environnement local et la base de données.
- Un script obtient une réponse du LLM depuis cet environnement.
- GitHub Actions exécute ruff et pytest à chaque pull request, et ils passent.
- AGENTS.md décrit les outils, les commandes et les règles du projet.
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : API de questions-réponses et classement par intention (E02).
- Non-goal : service API dans Docker Compose (ajouté par E02).
- Non-goal : schémas `rag`, `memory` et `app`, et migrations Alembic (E03, AD-6).
- Non-goal : ressources Azure autres que Azure OpenAI (PostgreSQL, Container Apps, Key Vault : E12).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).
- Touch point : Azure OpenAI — ressource, modèle de conversation et embeddings créés ici, consommés à partir de E02 ; owner : epic-fondations.

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E01
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, sections AD-1, AD-2, AD-4, AD-5, AD-7, Stack, Structural seed and operations, Explicitly deferred decisions

## Notes

- Decision: 2026-12-28 — OQ-5 est réglée pour E01 par AD-1 : les ressources qui stockent des données sont dans Canada Est, avec Canada Central en plan B. La ligne OQ-5 de la fiche d'initiative n'est pas modifiée par ce raffinage.
- Decision: 2026-12-28 — Aucun PRD d'epic, aucun travail UX et aucune architecture d'epic : le PRD et l'architecture suffisent, E01 n'a pas d'écran.
- Decision: 2026-12-28 — Python 3.13, comme le dit l'architecture, au lieu de 3.12 (plan) ; repli sur 3.12 selon le test de la story 1.
- Decision: 2026-12-28 — 8 petites stories, une par séance, à la demande de l'autrice, au lieu des 1 à 3 grosses stories habituelles de la méthode.
- Decision: 2026-12-28 — Ordre : les quatre stories sans Azure d'abord (Python 3.13, squelette, CI, base locale), puis abonnement, ressource Azure OpenAI, premier appel, AGENTS.md. L'alerte de budget précède toute ressource.
- Decision: 2026-12-28 — La création du compte Azure, l'alerte de budget et la vérification de Canada Est forment une seule story.
- Decision: 2026-12-28 — Pas de service API dans Docker Compose pour E01 : FastAPI arrive dans E02.
- Decision: 2026-12-28 — Seules les bibliothèques de E01 entrent dans le projet. Les autres servent au test de Python 3.13 et arrivent à leur phase.
- Decision: 2026-12-28 — La note de décision vit dans `docs/decisions/E01-fondations.md`, numérotée à partir de AD-10. Chaque story concernée la complète à sa fin ; la story 8 la relit seulement.
- Decision: 2026-12-28 — Story CI : une pull request en brouillon pour l'epic à la fin, pour que la CI tourne à chaque push. La règle « CI obligatoire » est activée après sa première exécution. import-linter couvre seulement les modules qui existent déjà.
- Decision: 2026-12-28 — Les tests automatiques utilisent un faux modèle, sans clé. Le vrai appel est un script lancé à la main.
- Decision: 2026-12-28 — Un epic = une branche = une pull request (décision de l'initiative) : les 8 stories partagent la branche `feat/phase-0-fondations`.
- Decision: 2026-12-28 — Les stories 1 à 7 complètent toutes la note de décision. L'autrice les fait une à la fois, dans l'ordre : aucun `after` n'est ajouté pour ce fichier partagé.
- Decision: 2026-12-30 — Ruff et pre-commit excluent `_bmad/` et `.claude/` : ce sont des outils BMAD, pas le code du projet. E01-REQ-06 est précisée ; la CI (story 3) garde la même exclusion.
- Decision: 2026-12-30 — pre-commit lance ruff par uv, avec des crochets locaux : la version de ruff vient de `uv.lock`, à un seul endroit. E01-REQ-08 est précisée.
- Open question: Un abonnement d'essai gratuit permet-il les budgets, et son quota Azure OpenAI (niveau 0) suffit-il ? L'autrice ; pendant la story 5.
