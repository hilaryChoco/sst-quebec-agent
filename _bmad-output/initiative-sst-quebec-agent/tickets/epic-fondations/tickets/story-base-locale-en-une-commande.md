---
id: 4
type: story
title: "Base locale en une commande"
parent: epic-fondations
covers: [E01-REQ-03, E01-REQ-16, E01-REQ-17, E01-REQ-18]
okrs: [OKR-7]
invariants: []
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [2]
refined: false
hitl: false
risk: low
---

# Base locale en une commande

## Description

`docker compose up` démarre PostgreSQL 18 avec pgvector, dans la même version que sur Azure (0.8.7). Cette base sert à E03 et aux epics suivants.

## Requirements

- **E01-REQ-16 — Base en une commande :** QUAND l'autrice lance `docker compose up`, Docker Compose doit démarrer PostgreSQL 18.
- **E01-REQ-17 — Version de pgvector :** La base locale doit offrir l'extension pgvector en version 0.8.7, comme Azure.
- **E01-REQ-18 — Écart de version :** SI aucune image ne fournit pgvector 0.8.7 avec PostgreSQL 18, ALORS la note de décision doit consigner la version retenue.
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.

## Invariants & Boundaries

- Binding invariants : aucun pour cette story.
- Hors story : le service API (E02), les profils Langfuse et n8n (E10, E11), les schémas `rag`, `memory`, `app` et les migrations (E03, AD-6).
- Must not change : les identifiants de la base ne sont pas versionnés en clair. Ils viennent du `.env` non versionné (story 2, E01-REQ-10).

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-16 | `docker compose up` sur un poste sans conteneur du projet | Le service PostgreSQL démarre ; `SELECT version();` affiche PostgreSQL 18 | CLI |
| E01-REQ-17 | `CREATE EXTENSION vector;`, puis lecture de la version installée de l'extension | Version 0.8.7 | Requête SQL |
| E01-REQ-18 | Aucune étiquette d'image avec pgvector 0.8.7 et PostgreSQL 18 | La note de décision consigne la version retenue, l'écart avec Azure et sa raison | Relecture |
| E01-REQ-03 | Lire la note de décision | L'image et la version de pgvector retenues ont un AD-n | Relecture |

Verify: Après `docker compose up`, une connexion à la base active l'extension `vector` et affiche sa version : 0.8.7, ou la version consignée dans la note de décision.

## Documentation à lire avant de commencer

- doc — https://docs.docker.com/compose/gettingstarted/ (démarrage rapide de Docker Compose)
- doc — https://docs.docker.com/reference/compose-file/services/ (définir un service ; liens vers les variables d'environnement et les volumes)
- doc — https://hub.docker.com/r/pgvector/pgvector/tags (étiquettes de l'image `pgvector/pgvector`)
- doc — https://github.com/pgvector/pgvector (activer l'extension, versions)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section Stack (PostgreSQL, pgvector extension), section Structural seed and operations (Environnements, `docker-compose.yml` avec profils)

## Notes

- Open question: Le 2026-12-28, la première page des étiquettes de `pgvector/pgvector` montre `1.0.0-pg18` et `pg18`, mais pas de 0.8.x avec PostgreSQL 18. Les autres pages n'ont pas été lues. Si aucune étiquette ne convient, l'autrice choisit dans cette story : construire une image avec pgvector 0.8.7, ou garder 1.0.0 et consigner l'écart (E01-REQ-18).
