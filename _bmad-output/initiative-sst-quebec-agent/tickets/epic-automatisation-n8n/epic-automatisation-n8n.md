---
type: epic
title: "E11 (phase 10) : Automatisation n8n"
parent: initiative-sst-quebec-agent
covers: [E11, CAP-3, CAP-8]
okrs: [OKR-6, OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions: []
after: [epic-llmops-observabilite]
refined: false
risk: medium
---

<!-- Fiche minimale (refined: false). Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. -->

# E11 (phase 10) : Automatisation n8n

## Description

Ingestion automatique des nouveaux documents, résumé hebdomadaire, et formulaire de déclaration d'incident où l'agent propose un niveau de risque et des mesures. Epic E11 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacités CAP-3, CAP-8.

## Outcome

Ingestion automatique des nouveaux documents, résumé hebdomadaire, et formulaire de déclaration d'incident où l'agent propose un niveau de risque et des mesures.

## OKRs

Seuils et méthodes de mesure : [PRD, section OKRs](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Le PRD fait foi.

| ID | Titre court |
| --- | --- |
| OKR-6 | Agent en production |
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

- Un nouveau document publié est ingéré sans intervention.
- Le résumé hebdomadaire est envoyé par courriel.
- Le formulaire de déclaration d'incident reçoit un niveau de risque et des mesures proposés par l'agent.
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : Déploiement public sur Azure (E12).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E11

## Notes

- Waits on architecture because: aucune exigence ni story avant l'architecture avec Winston (décision du 2026-12-28).
