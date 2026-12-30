---
type: initiative
title: "SST-Québec Agent"
okrs: [OKR-1, OKR-2, OKR-3, OKR-4, OKR-5, OKR-6, OKR-7, OKR-8, OKR-9]
sources:
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
companions:
  - _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
after: []
risk: medium
---

<!-- Le PRD fait foi. Cette fiche cite les identifiants (OKR-N, INV-N, CAP-N, OQ-N) avec un titre court et un lien ; les seuils, contre-mesures et textes des invariants ne sont pas recopiés ici. -->

# SST-Québec Agent

## Description

Un assistant pour toute entreprise du Québec qui répond aux questions de santé et sécurité du travail à partir des sources publiques (guides CNESST, LSST, RSST, CSTC) et cite ses sources. Projet solo d'apprentissage et de portfolio, livré en 13 epics, un par phase du plan. Détail : [PRD d'initiative](prd-sst-quebec-agent/prd-sst-quebec-agent.md).

## Outcome

Le travailleur et le responsable SST obtiennent des réponses sourcées, des refus honnêtes et des analyses de risque fiables, servis par un agent complet en production ; la cible est le niveau Bon de chaque OKR.

## OKRs

Seuils, méthodes de mesure et contre-mesures : [PRD, section OKRs](prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs). Le PRD fait foi.

| ID | Titre court | Epics |
| --- | --- | --- |
| OKR-1 | Citation présente | E04, E07, E09 |
| OKR-2 | Article réel | E04, E09 |
| OKR-3 | Citation exacte | E03, E04, E09 |
| OKR-4 | Refus correct | E02, E04, E09 |
| OKR-5 | Taux d'hallucination | E04, E07, E09 |
| OKR-6 | Agent en production | toutes |
| OKR-7 | Choix expliqués | toutes |
| OKR-8 | Niveau de risque juste | E05, E09 |
| OKR-9 | Checklist complète | E05, E07, E09 |

Contre-mesures (refus excessif, gravité non sous-estimée, tests réels) : voir le [PRD, section OKRs](prd-sst-quebec-agent/prd-sst-quebec-agent.md#okrs).

## Capabilities

Définitions complètes : [PRD, section Capabilities Matrix](prd-sst-quebec-agent/prd-sst-quebec-agent.md#capabilities-matrix).

| ID | Capacité | Epics | OKRs |
| --- | --- | --- | --- |
| CAP-1 | Réponse sourcée | E02, E03, E04 | OKR-1, OKR-2, OKR-3, OKR-5 |
| CAP-2 | Refus, orientation et urgence | E02, E04 | OKR-4 |
| CAP-3 | Analyse de risque | E05, E07, E11 | OKR-8 |
| CAP-4 | Checklist d'inspection | E05, E07 | OKR-9 |
| CAP-5 | Mémoire et profil | E06, E10, E12 | — (INV-5, INV-6, INV-9) |
| CAP-6 | Vérification multi-agents | E07 | OKR-1, OKR-5 |
| CAP-7 | Outils ouverts aux autres IA (MCP) | E08 | OKR-6 |
| CAP-8 | Automatisation | E03, E11 | OKR-6 |
| CAP-9 | Évaluation continue | E03, E09, E12 | OKR-1 à OKR-5, OKR-8, OKR-9 |
| CAP-10 | Observabilité | E10 | OKR-6 |
| CAP-11 | Accès en ligne | E12 | OKR-6 |
| CAP-12 | Infrastructure reproductible | E01, E12, E13 | OKR-6 |

Les 13 epics, dans l'ordre de construction : [PRD, section Epic map](prd-sst-quebec-agent/prd-sst-quebec-agent.md#epic-map) et [tickets/tickets.toml](tickets/tickets.toml).

| ID | Epic | Dossier | Capacités |
| --- | --- | --- | --- |
| E01 | Fondations (phase 0) | epic-fondations | CAP-12 |
| E02 | Le LLM comme composant (phase 1) | epic-llm-composant | CAP-1, CAP-2 |
| E03 | RAG de base (phase 2) | epic-rag-base | CAP-1, CAP-8, CAP-9 |
| E04 | RAG avancé (phase 3) | epic-rag-avance | CAP-1, CAP-2 |
| E05 | Outils et premier agent (phase 4) | epic-outils-premier-agent | CAP-3, CAP-4 |
| E06 | Mémoire (phase 5) | epic-memoire | CAP-5 |
| E07 | Multi-agents (phase 6) | epic-multi-agents | CAP-3, CAP-4, CAP-6 |
| E08 | Serveur et client MCP (phase 7) | epic-serveur-client-mcp | CAP-7 |
| E09 | Évaluation (phase 8) | epic-evaluation | CAP-9 |
| E10 | LLMOps et observabilité (phase 9) | epic-llmops-observabilite | CAP-5, CAP-10 |
| E11 | Automatisation n8n (phase 10) | epic-automatisation-n8n | CAP-3, CAP-8 |
| E12 | Production sur Azure (phase 11) | epic-production-azure | CAP-5, CAP-9, CAP-11, CAP-12 |
| E13 | DevOps et MLOps avancés (phase 12) | epic-devops-mlops | CAP-12 |

## Invariants

Règles sans exception, héritées par chaque epic. Texte qui fait foi : [PRD, section Invariants](prd-sst-quebec-agent/prd-sst-quebec-agent.md#invariants).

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

- Les 13 epics E01 à E13 sont livrés et démontrables, avec une URL publique et un pipeline CI qui passe (OKR-6, niveau Bon du PRD).
- Le tableau de scores de E09 atteint le niveau Bon du PRD pour OKR-1 à OKR-4, OKR-8 et OKR-9, et OKR-5 a des seuils fixés (OQ-2).
- Chaque invariant INV-1 à INV-9 a au moins un test automatique qui bloque le déploiement en cas d'échec (INV-8).
- Une personne technique retrouve dans le dépôt la raison de choix techniques pris au hasard, au niveau Bon du PRD (OKR-7).
- Les contre-mesures du PRD sont respectées au moment de la mesure finale.

## Boundaries

Liste qui fait foi : [PRD, section Scope and non-goals](prd-sst-quebec-agent/prd-sst-quebec-agent.md#scope-and-non-goals).

- Non-goal (plus tard) : l'anglais.
- Non-goal (plus tard) : les autres provinces et les entreprises de compétence fédérale.
- Non-goal (jamais) : avis juridique ou diagnostic médical ; déclaration de conformité ; remplir ou envoyer un formulaire à la place de l'utilisateur ; gestion d'une urgence.
- Touch point : CNESST et LégisQuébec — documents publics consommés ; owner : epic-rag-base, epic-automatisation-n8n.
- Touch point : Azure OpenAI — modèle et embeddings consommés ; owner : epic-fondations.
- Touch point : serveur MCP externe — outils consommés ; owner : epic-serveur-client-mcp.

## References

- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Shared nouns and seams
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section Journeys

## Notes

- Decision: 2026-12-28 — Les 13 epics sont repris tels quels de la carte des epics du PRD, dans le même ordre ; chacun dépend du précédent.
- Decision: 2026-12-28 — Le PRD fait foi pour les seuils OKR, les contre-mesures et le texte des invariants ; les fiches citent les identifiants avec un lien, sans recopier les valeurs. Les gabarits BMAD prévoient une copie verbatim ; écart voulu par l'autrice.
- Decision: 2026-12-28 — Aucune story avant l'architecture avec Winston ; les 13 fiches d'epic restent `refined: false`.
- Decision: 2026-12-28 — OKR-4 est porté par E02, E04 et E09 ; le tableau des OKRs du PRD est corrigé pour suivre la carte des epics.
- Decision: 2026-12-28 — Façon de travailler : un epic = une branche = une pull request, sauf E12 et E13, découpés en plusieurs pull requests.
- Decision: 2026-12-28 — L'autrice écrit elle-même le cœur agentique ; bmad-build sert seulement au code répétitif.
- Open question: OQ-1 — Problèmes et parcours UJ-1 à UJ-3 à valider avec au moins un utilisateur ; l'autrice ; avant E05.
- Open question: OQ-2 — Seuils Passable, Bon et Excellent d'OKR-5 ; l'autrice, avec la première mesure ; pendant E09.
- Open question: OQ-3 — Méthode d'authentification (JWT maison ou service externe) ; architecture de E12 ; avant la livraison du compte.
- Open question: OQ-4 — Relecture des 10 cas de référence par une personne du métier ; l'autrice ; avant E09.
- Decision: 2026-12-30 — OQ-5 fermée : les données sont stockées dans Canada Est, avec Canada Central en plan B. Voir l'[architecture, AD-1](arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md#invariants-and-decisions). Le modèle peut traiter les questions hors du Canada (AD-2).
- Decision: 2026-12-30 — OQ-6 fermée : Langfuse est auto-hébergé, sur une machine virtuelle partagée avec n8n dans Canada Est. Voir l'[architecture, AD-7](arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md#invariants-and-decisions).
