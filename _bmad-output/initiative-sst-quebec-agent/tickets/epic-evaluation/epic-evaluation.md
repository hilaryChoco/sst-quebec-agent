---
type: epic
title: "E09 (phase 8) : Évaluation"
parent: initiative-sst-quebec-agent
covers: [E09, CAP-9]
okrs: [OKR-1, OKR-2, OKR-3, OKR-4, OKR-5, OKR-8, OKR-9, OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions: []
after: [epic-serveur-client-mcp]
refined: false
risk: medium
---

<!-- Fiche minimale (refined: false). Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. -->

# E09 (phase 8) : Évaluation

## Description

Un tableau de scores avant/après sur le jeu complet : 50 questions et 10 cas de référence. Epic E09 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacités CAP-9.

## Outcome

Un tableau de scores avant/après sur le jeu complet : 50 questions et 10 cas de référence.

## OKRs

Seuils et méthodes de mesure : [PRD, section OKRs](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Le PRD fait foi.

| ID | Titre court |
| --- | --- |
| OKR-1 | Citation présente |
| OKR-2 | Article réel |
| OKR-3 | Citation exacte |
| OKR-4 | Refus correct |
| OKR-5 | Taux d'hallucination |
| OKR-8 | Niveau de risque juste |
| OKR-9 | Checklist complète |
| OKR-7 | Choix expliqués |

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

## Done when

- Le jeu complet (50 questions et 10 cas de référence) s'exécute et produit un tableau avant/après.
- Les seuils d'OKR-5 sont fixés à partir de la première mesure (OQ-2).
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : Traces, coûts et prompts versionnés (E10).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E09

## Notes

- Open question: OQ-2 — Seuils d'OKR-5 ; l'autrice, avec la première mesure ; pendant E09.
- Open question: OQ-4 — Relecture des 10 cas de référence par une personne du métier ; l'autrice ; avant E09.
- Waits on architecture because: aucune exigence ni story avant l'architecture avec Winston (décision du 2026-12-28).
