---
id: 8
type: story
title: "AGENTS.md et relecture de la note de décision"
parent: epic-fondations
covers: [E01-REQ-35, E01-REQ-36, E01-REQ-37]
okrs: [OKR-7]
invariants: []
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [3, 4, 7]
refined: false
hitl: false
risk: low
---

# AGENTS.md et relecture de la note de décision

## Description

AGENTS.md décrit les outils, les commandes et les règles du projet, et la relecture confirme que la note de décision explique chaque choix de E01. Un clone neuf démarre en suivant seulement le README. Cette story clôt E01 ; la pull request peut ensuite sortir du brouillon.

## Requirements

- **E01-REQ-35 — AGENTS.md :** AGENTS.md doit décrire les outils, les commandes et les règles du projet.
- **E01-REQ-36 — Clone neuf :** QUAND une personne suit le README sur un clone neuf, la base locale et le script d'essai doivent fonctionner sans étape absente du README.
- **E01-REQ-37 (OKR-7) — Relecture :** La relecture finale de la note de décision doit trouver la raison de chaque choix technique de E01.

## Invariants & Boundaries

- Binding invariants : aucun pour cette story.
- Must not change : la note de décision. Cette story la relit seulement. SI un choix manque, ALORS il retourne à la story qui l'a pris.
- Must not change : AGENTS.md et le README restent publics. Ils ne contiennent rien de `plan-prive.md` sur les entrevues ou la recherche d'emploi, ni secret, ni identifiant d'abonnement.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-35 | Lire AGENTS.md | Les outils (uv, ruff, pytest, pre-commit, import-linter, Docker Compose), les commandes pour installer, tester et démarrer, et les règles du projet (langue, conventions, sens des dépendances, aucun secret) | Relecture |
| E01-REQ-36 | Clone neuf dans un dossier vide, avec un `.env` rempli à partir de `.env.example` | En suivant seulement le README : `docker compose up` démarre la base, et le script d'essai affiche une réponse et la taille 1536 | Essai manuel |
| E01-REQ-37 | Liste des choix techniques de E01 (Python, ruff, CI, image pgvector, abonnement, région, modèles, configuration) | Chaque choix a un AD-n dans la note, avec sa raison | Relecture, liste cochée dans la pull request |

Verify: Sur un clone neuf, en suivant seulement le README, la base démarre et le script d'essai répond. La note de décision donne la raison de chaque choix de E01.

## Documentation à lire avant de commencer

- doc — https://agents.md/ (format d'AGENTS.md : Markdown simple, aucun champ obligatoire)
- doc — architecture, sections Consistency conventions et Structural seed and operations : les règles à reprendre dans AGENTS.md

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements, section Done when
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section Consistency conventions, section Structural seed and operations (Arborescence et écarts au plan : AGENTS.md)
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section OKRs (OKR-7)

## Notes

- Assumption: L'autrice écrit AGENTS.md elle-même. Le skill BMAD `bmad-project-context` peut ensuite le relire, si elle le souhaite.
