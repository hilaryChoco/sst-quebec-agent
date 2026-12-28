---
type: epic
title: "E12 (phase 11) : Production sur Azure"
parent: initiative-sst-quebec-agent
covers: [E12, CAP-5, CAP-9, CAP-11, CAP-12]
okrs: [OKR-6, OKR-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions: []
after: [epic-automatisation-n8n]
refined: false
risk: high
---

<!-- Fiche minimale (refined: false). Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants. -->

# E12 (phase 11) : Production sur Azure

## Description

Une URL publique, testée et déployée automatiquement. Epic E12 de la [carte des epics du PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) ; capacités CAP-5, CAP-9, CAP-11, CAP-12.

## Outcome

Une URL publique, testée et déployée automatiquement.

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

- L'application répond sur une URL publique.
- Le pipeline CI teste et déploie automatiquement, et bloque si un test d'invariant échoue (INV-8).
- L'interface affiche la mention permanente de limite (INV-7).
- Une note de décision dans le dépôt explique les choix techniques de l'epic (OKR-7).
- Chaque invariant touché par l'epic a un test automatique bloquant (INV-8).

## Boundaries

- Non-goal : Infrastructure en code sur Kubernetes (E13).
- Non-goal : les éléments « Plus tard » et « Jamais » du [PRD](../../prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

## References

- parent — _bmad-output/initiative-sst-quebec-agent/initiative-sst-quebec-agent.md, section Capabilities
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Epic map, E12

## Notes

- Decision: 2026-12-28 — (PRD, Saved for this epic) Le mode invité d'abord, puis le compte dans une livraison séparée.
- Decision: 2026-12-28 — (PRD, Saved for this epic) Le bouton d'effacement et la politique de confidentialité.
- Decision: 2026-12-28 — (PRD, Saved for this epic) Message après suppression du compte : « Votre compte est supprimé. Vous avez 30 jours pour changer d'avis. »
- Decision: 2026-12-28 — (PRD, Saved for this epic) La politique de confidentialité, et non ce message, mentionne le délai d'expiration des sauvegardes.
- Decision: 2026-12-28 — (PRD, Saved for this epic) Méthode d'authentification : décision d'architecture (OQ-3). L'autrice veut pratiquer le JWT.
- Open question: OQ-3 — Méthode d'authentification (JWT maison ou service externe) ; architecture de E12 ; avant la livraison du compte.
- Waits on architecture because: aucune exigence ni story avant l'architecture avec Winston (décision du 2026-12-28).
