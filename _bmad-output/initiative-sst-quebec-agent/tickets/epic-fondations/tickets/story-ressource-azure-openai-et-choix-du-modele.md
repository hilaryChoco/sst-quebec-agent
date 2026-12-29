---
id: 6
type: story
title: "Ressource Azure OpenAI et choix du modèle"
parent: epic-fondations
covers: [E01-REQ-03, E01-REQ-23, E01-REQ-24, E01-REQ-25, E01-REQ-26]
okrs: [OKR-7]
invariants: []
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [5]
refined: false
hitl: true
risk: medium
---

# Ressource Azure OpenAI et choix du modèle

## Description

La ressource Azure OpenAI (Foundry) existe dans Canada Est. Elle porte un modèle de conversation en Global Standard, choisi selon le quota réel, et text-embedding-3-small en mode Régional. L'autrice crée la ressource et les déploiements dans Azure, à la main.

## Requirements

- **E01-REQ-23 — Ressource Azure OpenAI :** La ressource Azure OpenAI (Foundry) doit se trouver dans Canada Est.
- **E01-REQ-24 — Mode Global :** Le modèle de conversation doit être déployé en mode Global Standard.
- **E01-REQ-25 — Choix selon le quota :** La note de décision doit consigner le modèle de conversation choisi et le quota observé dans l'abonnement.
- **E01-REQ-26 — Embeddings :** Le modèle text-embedding-3-small, version 1, doit être déployé en mode Standard (Régional) dans Canada Est.
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.

## Invariants & Boundaries

- Binding invariants : aucun pour cette story.
- Must not change : l'alerte de budget de la story 5 reste active.
- Hors story : le code qui appelle les modèles (story 7) ; les autres ressources Azure (E12).
- Must not change : aucune clé ni aucun point de terminaison n'entre dans le dépôt.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-23 | Propriétés de la ressource | Région : Canada Est | Portail ou Azure CLI |
| E01-REQ-24 | Liste des déploiements de la ressource | Le modèle de conversation a le type Global Standard | Portail ou Azure CLI |
| E01-REQ-25 | Lire la note de décision | Le modèle choisi, sa version, le quota observé (jetons par minute), les modèles écartés et la date | Relecture |
| E01-REQ-26 | Liste des déploiements de la ressource | text-embedding-3-small, version 1, type Standard, région Canada Est | Portail ou Azure CLI |
| E01-REQ-03 | Lire la note de décision | La ressource et les deux déploiements ont un AD-n | Relecture |

Verify: La liste des déploiements de la ressource montre les deux modèles avec leur type, et la note de décision consigne le modèle choisi et le quota observé.

## Documentation à lire avant de commencer

- doc — https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability (modèles offerts par région et type de déploiement)
- doc — https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types (Global Standard et Standard)
- doc — https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits (quotas et niveaux)
- doc — https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments (créer la ressource et les déploiements avec Azure CLI)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section AD-2 (modèle, options écartées, choix du modèle précis), section AD-4 (embeddings), section Explicitly deferred decisions

## Notes

- Assumption: Le choix du modèle de conversation suit AD-2 : un modèle récent offert en Global Standard, dont le retrait n'arrive pas pendant le projet. gpt-4o et gpt-4.1-mini sont exclus (retrait le 2027-04-14).
- Assumption: E02 peut revoir le modèle (AD-2 reporte le choix à E01 et E02). Un changement passe par la configuration, sans changer le code.
