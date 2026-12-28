---
type: epic
title: "E05 (phase 4) : Outils et premier agent"
parent: initiative-sst-quebec-agent
covers: [E05, CAP-3, CAP-4]
okrs: [OKR-8, OKR-9, OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions: []
after: [epic-rag-avance]
refined: false
risk: high
---

<!-- Fiche minimale (refined: false). Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. -->

# E05 (phase 4) : Outils et premier agent

## Description

Un agent qui combine la recherche et des outils : article de loi exact, checklist d'inspection, score de risque. Epic E05 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacités CAP-3, CAP-4.

## Outcome

Un agent qui combine la recherche et des outils : article de loi exact, checklist d'inspection, score de risque.

## OKRs

Seuils et méthodes de mesure : [PRD, section OKRs](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Le PRD fait foi.

| ID | Titre court |
| --- | --- |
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

- L'agent appelle les outils article exact, checklist d'inspection et score de risque.
- Le parcours UJ-2 se déroule de bout en bout, de la règle à la checklist.
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : Mémoire des conversations et profil (E06).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E05

## Notes

- Decision: 2026-12-28 — (PRD, Saved for this epic) Le calcul du score de risque est vérifié par des tests unitaires, à 100 %.
- Decision: 2026-12-28 — (PRD, Saved for this epic) Chaque niveau de gravité et de probabilité a une définition écrite.
- Decision: 2026-12-28 — (PRD, Saved for this epic) L'agent propose les deux valeurs et les justifie, puis l'utilisateur les confirme.
- Open question: OQ-1 — Problèmes et parcours UJ-1 à UJ-3 à valider avec au moins un utilisateur ; l'autrice ; avant E05.
- Waits on architecture because: aucune exigence ni story avant l'architecture avec Winston (décision du 2026-12-28).
