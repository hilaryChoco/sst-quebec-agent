---
id: 1
type: spike
title: "Tester Python 3.13"
parent: epic-fondations
covers: [E01-REQ-01, E01-REQ-02, E01-REQ-03]
okrs: [OKR-7]
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: []
refined: false
hitl: true
risk: low
---

# Tester Python 3.13

## Description

Question : toutes les bibliothèques Python de la liste Stack de l'architecture s'installent-elles sous Python 3.13 ? La réponse fixe la version de Python du projet. La story 2 (squelette) attend cette réponse. Elle va dans la note de décision de E01, que ce spike crée.

## Approach

1. L'autrice installe Python 3.13 par uv, dans un dossier jetable hors du dépôt.
2. L'autrice ajoute chaque bibliothèque Python de la liste Stack, à la version de l'architecture.
3. L'autrice note, pour chaque bibliothèque, le résultat : installée, ou l'erreur obtenue.
4. SI une bibliothèque échoue, ALORS l'autrice refait l'essai sous Python 3.12 pour la liste complète.
5. L'autrice crée la note de décision de E01 et y écrit AD-10 : la version retenue et sa raison.
6. L'autrice supprime le dossier jetable. Durée maximale : une séance.

## Acceptance Criteria

1. **Liste complète :** Chaque bibliothèque Python de la liste Stack a un résultat d'installation sous Python 3.13. (E01-REQ-01)
   Verify: Le tableau des résultats dans `docs/decisions/E01-fondations.md` compte une ligne par bibliothèque Python de la liste Stack.
2. **Repli :** SI une bibliothèque échoue sous Python 3.13, ALORS la note consigne l'essai sous Python 3.12 et retient 3.12. (E01-REQ-02)
   Verify: La note nomme la bibliothèque en échec, l'erreur, et le résultat sous 3.12 ; sinon, elle dit « aucun échec ».
3. **Décision consignée (OKR-7) :** La note de décision de E01 existe et contient AD-10 : la version de Python retenue, sa raison et l'option écartée. (E01-REQ-03)
   Verify: `docs/decisions/E01-fondations.md` contient une entrée AD-10 avec une règle, une raison et une option écartée, comme les AD de l'architecture.
4. **Dépôt intact :** Le dépôt ne contient aucun fichier du dossier jetable.
   Verify: `git status` montre seulement la note de décision comme nouveau fichier.
5. **Accord de l'autrice :** L'autrice confirme la version retenue avant de commencer la story 2.
   Verify: La note de décision porte la date de la décision.

## Documentation à lire avant de commencer

- doc — https://docs.astral.sh/uv/concepts/python-versions/ (installer et choisir une version de Python avec uv)
- doc — https://docs.astral.sh/uv/concepts/projects/dependencies/ (ajouter des dépendances)
- doc — architecture, section Stack : la liste des bibliothèques et leurs versions ; ne retenir que les lignes Python (ni Node.js, ni React, ni les outils d'infrastructure)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section Stack (ligne Python), section Consistency conventions (Décisions)

## Notes

- Assumption: sentence-transformers entraîne PyTorch, gros téléchargement. Prévoir le temps et l'espace disque.
- Assumption: Les bibliothèques sont seulement installées, pas importées ni testées. Une simple importation de chacune peut être ajoutée si l'autrice le souhaite.
