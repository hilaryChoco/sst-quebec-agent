---
id: 5
type: story
title: "Préparer l'abonnement Azure"
parent: epic-fondations
covers: [E01-REQ-03, E01-REQ-19, E01-REQ-20, E01-REQ-21, E01-REQ-22]
okrs: [OKR-7]
invariants: []
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [1]
refined: false
hitl: true
risk: medium
---

# Préparer l'abonnement Azure

## Description

L'autrice crée son compte Azure et l'alerte de budget avant toute ressource, puis vérifie que l'abonnement peut créer PostgreSQL flexible et Container Apps dans Canada Est. Toute la story se fait à la main, dans le portail ou avec Azure CLI. Elle ne crée aucune ressource.

## Requirements

- **E01-REQ-19 — Compte Azure :** L'autrice doit disposer d'un compte et d'un abonnement Azure avant la première ressource.
- **E01-REQ-20 — Alerte de budget :** L'abonnement doit porter une alerte de budget, au montant fixé par l'autrice, avant sa première ressource.
- **E01-REQ-21 — Accès à Canada Est :** Avant la première ressource, la note de décision doit consigner si l'abonnement peut créer PostgreSQL flexible et Container Apps dans Canada Est.
- **E01-REQ-22 — Plan B :** SI Canada Est refuse ces ressources à l'abonnement, ALORS la note de décision doit consigner Canada Central et l'évaluation Loi 25 exigée.
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.

## Invariants & Boundaries

- Binding invariants : aucun pour cette story.
- Must not change : l'abonnement ne contient aucune ressource à la fin de la story. La première ressource arrive à la story 6.
- Must not change : aucun identifiant d'abonnement, aucune clé et aucun courriel n'entre dans le dépôt public.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-19 | Connexion à Azure CLI ou au portail | L'abonnement est listé et actif | `az account show` ou portail |
| E01-REQ-20 | Portail Azure, Cost Management, Budgets | Un budget sur l'abonnement, avec au moins une alerte par courriel | Portail |
| E01-REQ-20 (ordre) | Liste des ressources de l'abonnement au moment de créer le budget | Aucune ressource | Portail ou `az resource list` |
| E01-REQ-21 | Fournisseurs PostgreSQL et Container Apps enregistrés ; régions offertes à l'abonnement | La note dit, pour chacun, si Canada Est est offert, avec la date et la méthode de vérification | Azure CLI, puis relecture de la note |
| E01-REQ-22 | Canada Est absent pour l'un des deux | La note consigne Canada Central et l'évaluation Loi 25 exigée avant de vraies données (E12) | Relecture |
| E01-REQ-03 | Lire la note de décision | Le type d'abonnement retenu et le résultat de Canada Est ont un AD-n | Relecture |

Verify: Le portail Azure montre l'alerte de budget sur un abonnement sans ressource, et la note de décision consigne le résultat de la vérification de Canada Est.

## Documentation à lire avant de commencer

- doc — https://azure.microsoft.com/en-us/pricing/free-services (compte gratuit et services gratuits)
- doc — https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets (créer un budget et ses alertes ; un nouvel abonnement peut attendre jusqu'à 48 heures)
- doc — https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/resource-providers-and-types (enregistrer un fournisseur, voir ses régions)
- doc — https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/overview (régions de PostgreSQL flexible)
- doc — https://learn.microsoft.com/en-us/azure/container-apps/overview (Container Apps)
- doc — https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits (quotas d'Azure OpenAI selon le type d'abonnement ; à lire avant de choisir l'abonnement)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section AD-1 (À vérifier au début de E01, Plan B), section AD-7 (Rule — coût), section Explicitly deferred decisions

## Notes

- Open question: Selon la documentation des quotas lue le 2026-12-28, un abonnement d'essai gratuit reste au niveau 0, sans hausse possible. La page des budgets ne nomme pas l'essai gratuit parmi les offres prises en charge. L'autrice décide dans cette story : essai gratuit ou paiement à l'utilisation.
- Assumption: Le montant du budget peut rester hors du dépôt public. La note dit seulement que l'alerte existe.
