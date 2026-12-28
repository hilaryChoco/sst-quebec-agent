---
type: epic
title: "E06 (phase 5) : Mémoire"
parent: initiative-sst-quebec-agent
covers: [E06, CAP-5]
okrs: [OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions: []
after: [epic-outils-premier-agent]
refined: false
risk: high
---

<!-- Fiche minimale (refined: false). Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. -->

# E06 (phase 5) : Mémoire

## Description

Conversations qui survivent à un redémarrage ; l'agent connaît le profil de l'entreprise. Epic E06 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacités CAP-5.

## Outcome

Conversations qui survivent à un redémarrage ; l'agent connaît le profil de l'entreprise.

## OKRs

Seuils et méthodes de mesure : [PRD, section OKRs](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Le PRD fait foi.

| ID | Titre court |
| --- | --- |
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

- Une conversation reprend après un redémarrage.
- Deux utilisateurs de test ne voient jamais les données l'un de l'autre (INV-5).
- L'effacement supprime les données d'un utilisateur (INV-9).
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : Coordination multi-agents (E07).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E06

## Notes

- Decision: 2026-12-28 — (PRD, Saved for this epic) Deux utilisateurs de test dès E06, pour vérifier INV-5.
- Decision: 2026-12-28 — (PRD, Saved for this epic) La fonction d'effacement (INV-9) dès E06.
- Waits on architecture because: aucune exigence ni story avant l'architecture avec Winston (décision du 2026-12-28).
