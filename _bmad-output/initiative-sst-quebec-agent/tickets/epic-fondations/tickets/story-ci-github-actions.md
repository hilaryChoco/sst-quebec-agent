---
id: 3
type: story
title: "CI GitHub Actions"
parent: epic-fondations
covers: [E01-REQ-03, E01-REQ-11, E01-REQ-12, E01-REQ-13, E01-REQ-14, E01-REQ-15]
okrs: [OKR-6, OKR-7]
invariants: [INV-8]
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [2]
refined: false
hitl: true
risk: medium
---

# CI GitHub Actions

## Description

Chaque push sur la pull request en brouillon de l'epic lance ruff, pytest et import-linter, et une CI en échec bloque la fusion dans `main`. L'autrice ouvre la pull request en brouillon et active la règle « CI obligatoire » sur GitHub après la première exécution.

## Requirements

- **E01-REQ-11 — CI à chaque push :** QUAND un push arrive sur une pull request, GitHub Actions doit exécuter ruff, pytest et import-linter.
- **E01-REQ-12 — Sens des dépendances :** import-linter doit vérifier l'ordre des couches de l'architecture pour les modules de `app` qui existent déjà.
- **E01-REQ-13 — Pull request brouillon :** À la fin de la story CI, une pull request en brouillon doit relier la branche de l'epic à `main`.
- **E01-REQ-14 — CI obligatoire :** SI une vérification de la CI échoue, ALORS GitHub doit bloquer la fusion dans `main`.
- **E01-REQ-15 (OKR-6) — Tests réels :** La CI doit réussir sans aucun test désactivé ni ignoré.
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.

## Invariants & Boundaries

- Binding invariants : `INV-8` (Tests bloquants) — cette story pose le mécanisme qui bloque la fusion.
- Must not change : la configuration de ruff et de pytest de la story 2. La CI lance les mêmes commandes qu'en local.
- Hors story : l'évaluation rapide (seuil fixé dans E09), le déploiement (`deploy.yml`, E12), la génération des types TypeScript (E12).
- Ordre dans la story : (1) écrire le workflow, (2) ouvrir la pull request en brouillon, (3) voir la première exécution réussir, (4) activer la règle « CI obligatoire » sur `main`.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-11 | Push d'un commit sur la branche de l'epic | Une exécution de la CI apparaît sur la pull request, avec ruff, pytest et import-linter | Onglet « Checks » de la pull request |
| E01-REQ-12 | Contrat import-linter lancé sur le dépôt actuel | Le contrat réussit et ne nomme que des modules de `app` qui existent | CLI et journal de la CI |
| E01-REQ-12 (échec) | Import temporaire d'une couche haute depuis une couche basse, dans une branche d'essai | import-linter échoue et nomme l'import | CLI, puis annulation de l'essai |
| E01-REQ-13 | Liste des pull requests du dépôt | Une pull request brouillon de `feat/phase-0-fondations` vers `main` | `gh pr list` ou GitHub |
| E01-REQ-14 | Push d'une erreur ruff volontaire | La CI échoue et le bouton de fusion est bloqué | GitHub, puis annulation du commit |
| E01-REQ-15 | Recherche des marques `skip` et `xfail` dans `tests/` ; résumé de pytest dans la CI | Aucune marque ; 0 test ignoré dans le résumé | CLI et journal de la CI |
| E01-REQ-03 | Lire la note de décision | Les choix de cette story (déclencheurs, contrat import-linter, règle de branche) ont un AD-n | Relecture |

Verify: Sur la pull request brouillon, la CI passe. Un push avec une erreur ruff fait échouer la CI, et GitHub refuse la fusion.

## Documentation à lire avant de commencer

- doc — https://docs.astral.sh/uv/guides/integration/github/ (uv dans GitHub Actions)
- doc — https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions (syntaxe d'un workflow, déclencheur `pull_request`)
- doc — https://import-linter.readthedocs.io/en/stable/contract_types/layers/ (contrat de couches)
- doc — https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests (pull requests en brouillon)
- doc — https://cli.github.com/manual/gh_pr_create (ouvrir une pull request en brouillon avec `gh`)
- doc — https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches (vérifications obligatoires avant la fusion)
- doc — https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets (même règle, version « ruleset »)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section AD-5 (import-linter), section Structural seed and operations (Environnements, ordre des couches), section Stack (import-linter)
- prd — _bmad-output/initiative-sst-quebec-agent/prd-sst-quebec-agent/prd-sst-quebec-agent.md, section OKRs (contre-mesure « Tests réels »), section Invariants (INV-8)

## Notes

- Assumption: GitHub ne propose une vérification comme obligatoire qu'après sa première exécution ; d'où l'ordre de la story.
- Assumption: Le contrat import-linter grandit à chaque epic, quand un module de l'ordre des couches apparaît.
- Open question: Pull request brouillon ouverte depuis la branche actuelle `feat/phase-0-fondations`. L'autrice confirme ce nom de branche avant l'ouverture.
