---
id: 2
type: story
title: "Squelette du dépôt"
parent: epic-fondations
covers: [E01-REQ-03, E01-REQ-04, E01-REQ-05, E01-REQ-06, E01-REQ-07, E01-REQ-08, E01-REQ-09, E01-REQ-10]
okrs: [OKR-7]
invariants: []
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [1]
refined: true
hitl: false
risk: low
---

# Squelette du dépôt

## Description

Le projet uv, ruff, pytest avec un premier test, pre-commit et l'arborescence du plan sont en place sur la version de Python retenue par la story 1. Les stories suivantes ajoutent leur code dans cette arborescence.

## Requirements

- **E01-REQ-04 — Projet uv :** Le dépôt doit contenir un projet uv qui fixe la version de Python retenue par le test de E01-REQ-01.
- **E01-REQ-05 — Verrou des dépendances :** Le dépôt doit versionner le fichier `uv.lock` du projet.
- **E01-REQ-06 — Lint local :** QUAND l'autrice lance ruff par uv, ruff doit réussir sur tout le dépôt, sauf `_bmad/` et `.claude/`.
- **E01-REQ-07 — Premier test :** QUAND l'autrice lance pytest par uv, pytest doit exécuter au moins un test qui réussit.
- **E01-REQ-08 — pre-commit :** QUAND l'autrice fait un commit, pre-commit doit lancer ruff par uv sur les fichiers modifiés.
- **E01-REQ-09 — Arborescence :** Le dépôt doit suivre l'arborescence du plan, avec les écarts listés par l'architecture.
- **E01-REQ-10 — Secrets :** Le dépôt ne doit versionner aucun fichier `.env` ni aucun secret.
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.

## Invariants & Boundaries

- Binding invariants : aucun pour cette story.
- Must not change : la version de Python retenue par la story 1.
- Hors story : la CI (story 3), Docker Compose (story 4), `app/config.py` et `app/llm.py` (story 7). Seules les dépendances de E01 entrent dans le projet.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-04 | Lire le fichier de version de Python et `requires-python` | La version retenue par la story 1 | Lecture des fichiers |
| E01-REQ-05 | `git ls-files` | `uv.lock` est listé | CLI |
| E01-REQ-06 | Lancer ruff (lint et vérification du format) par uv à la racine | Aucune erreur ; aucun fichier de `_bmad/` ni de `.claude/` n'est vérifié | CLI |
| E01-REQ-07 | Lancer pytest par uv | Au moins 1 test réussi, 0 échec | CLI |
| E01-REQ-08 | Commit d'un fichier Python avec une erreur ruff | Le commit est refusé, ruff nomme l'erreur | Essai manuel |
| E01-REQ-08 | Lancer pre-commit sur un fichier Python de `_bmad/` ou de `.claude/` | Ruff ne signale rien et ne modifie pas le fichier | CLI |
| E01-REQ-08 | Lire la configuration de pre-commit | Crochets locaux qui lancent ruff par uv ; aucune version de ruff n'y est écrite | Lecture du fichier |
| E01-REQ-09 | Comparer les dossiers créés à l'arborescence du plan et aux écarts de l'architecture | Chaque dossier de la phase 0 existe ; aucun écart non listé | Relecture |
| E01-REQ-10 | Créer un `.env` de test, puis `git status` | Le `.env` n'apparaît pas | CLI |
| E01-REQ-03 | Lire la note de décision | L'exclusion de `_bmad/` et `.claude/`, l'arborescence limitée à la phase 0 et pre-commit (version et raison) ont un AD-n (AD-12 à AD-14), comme tout autre choix de la story | Relecture |

Verify: Sur un clone du dépôt, ruff et pytest réussissent par uv, et un commit avec une erreur ruff est refusé par pre-commit.

## Documentation à lire avant de commencer

- doc — https://docs.astral.sh/uv/guides/projects/ (créer un projet uv, `pyproject.toml`, `uv.lock`)
- doc — https://docs.astral.sh/uv/concepts/projects/dependencies/ (dépendances de développement)
- doc — https://docs.astral.sh/ruff/configuration/ (configurer ruff dans `pyproject.toml`)
- doc — https://docs.pytest.org/en/stable/getting-started.html (premier test pytest)
- doc — https://pre-commit.com/ (installer pre-commit, écrire sa configuration ; section « Repository local hooks » pour les crochets locaux)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section Structural seed and operations (Arborescence et écarts au plan), section Stack (uv, Ruff, pytest), section Consistency conventions
- plan — plan-prive.md, section « Structure du dépôt GitHub » (fichier privé, hors dépôt)

## Notes

- Decision: 2026-12-30 — Les dossiers des phases suivantes sont créés à leur phase. La phase 0 se limite à `app/` et `tests/`, plus les fichiers de la racine. Écart voulu avec le plan, qui crée tout dès la phase 0 : Git ne versionne pas les dossiers vides.
- Decision: 2026-12-30 — pre-commit et le projet utilisent la même version de ruff (0.17.8 dans la liste Stack), lue dans `uv.lock` seulement. Voir les Notes de l'epic.
- Decision: 2026-12-30 — Ruff et pre-commit excluent `_bmad/` et `.claude/`. Voir les Notes de l'epic.
- Decision: 2026-12-30 — pre-commit est absent de la liste Stack : sa version et sa raison sont consignées dans la note de décision.
- Decision: 2026-12-30 — L'autrice écrit elle-même AD-12, AD-13 et AD-14 dans la note de décision.
