---
type: epic
title: "E10 (phase 9) : LLMOps et observabilité"
parent: initiative-sst-quebec-agent
covers: [E10, CAP-5, CAP-10]
okrs: [OKR-6, OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions: []
after: [epic-evaluation]
refined: false
risk: medium
---

<!-- Fiche minimale (refined: false). Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. -->

# E10 (phase 9) : LLMOps et observabilité

## Description

Traces, coût et latence par requête ; prompts versionnés. Epic E10 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacités CAP-5, CAP-10.

## Outcome

Traces, coût et latence par requête ; prompts versionnés.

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

- Chaque requête produit une trace avec coût et latence.
- Les prompts système sont versionnés.
- L'effacement supprime aussi les traces Langfuse (INV-9).
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : Automatisation n8n (E11).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E10

## Notes

- Decision: 2026-12-28 — (PRD, Saved for this epic) L'effacement (INV-9) couvre aussi les traces Langfuse.
- Open question: OQ-6 — Hébergement de Langfuse (auto-hébergé ou infonuagique) ; architecture ; avant E10.
- Waits on architecture because: aucune exigence ni story avant l'architecture avec Winston (décision du 2026-12-28).
