---
title: Écarts, lot typst-formules-2 (V370, V371)
date: 2026-12-24
status: phase 0 posée, réponse de David attendue
---

# Lot `typst-formules-2` : formules fausses au PDF, justes à l'écran

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : les deux défauts sont reproduits en PDF, causes trouvées, remèdes essayés à la main dans
  le compilateur. Aucun code écrit.
- **Prochaine action** : phase 0 validée → tests rouges, puis correctif dans `convertLatexToTypstMath`
  (`src/lib/ubumark/generators/typst-generator.ts`).
- **En attente de David** : valider la phase 0 ci-dessous.
- **Pièges** : `\neq` devient lui-même `!=` plus loin dans la fonction → traiter le `!=` de l'auteur avant.
- **Worktree** : `../ubumaths-wt-ecarts-typst-formules-2`, branche `fix/ecarts-typst-formules-2`.

## Phase 0 : comportements attendus (posée le 2026-12-24)

- **Nominal, V371** : `4!=24` s'imprime « 4! = 24 », comme à l'écran, avec ou sans espace.
- **Nominal, V370** : `\vec{u}\,'` s'imprime avec une petite apostrophe en haut, comme à l'écran.
- **Limite** : `\vec{u}_1\,'` : l'apostrophe reste sur le vecteur, elle ne descend pas sur l'indice.
- **Inchangé** : `\neq` s'imprime « ≠ » ; `f'(x)` et `\vec{u}'` ne bougent pas.

## Causes (constatées par une compilation réelle)

- V371 : `!=` arrive tel quel dans Typst, qui y lit « différent de ». Remède : `! =`.
- V370 : `\,` devient `thin`, et l'apostrophe qui suit n'a plus rien à quoi s'accrocher : Typst
  l'imprime en grand sur la ligne. Remède : lui donner une base vide (`thin ""'`).

## Après le correctif

- Regarder en PDF les annales de prod citées au registre (V370 : quatre ; V371 : deux).
- Retirer de `data/annales-bac/README.md` le contournement `4!\;=24`.
