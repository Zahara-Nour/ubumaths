---
title: Écarts, lot typst-formules-2 (V370, V371)
date: 2026-12-24
status: correctif écrit, PR ouverte
---

# Lot `typst-formules-2` : formules fausses au PDF, justes à l'écran

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : phase 0 validée par David (« je te suis »), correctif, tests, doc et revue faits ; PR ouverte.
- **Prochaine action** : CI verte → merge, puis clore le lot (barrer V370 et V371 au registre,
  `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien.
- **Pièges** : `\neq` devient lui-même `!=` plus loin dans la fonction → traiter le `!=` de l'auteur avant.
- **Worktree** : `../ubumaths-wt-ecarts-typst-formules-2`, branche `fix/ecarts-typst-formules-2`.

## Phase 0 : comportements attendus (posée le 2026-12-24, validée par David le même jour)

- **Nominal, V371** : `4!=24` s'imprime « 4! = 24 », comme à l'écran, avec ou sans espace.
- **Nominal, V370** : `\vec{u}\,'` s'imprime avec une petite apostrophe en haut, comme à l'écran.
- **Limite** : `\vec{u}_1\,'` : l'apostrophe reste sur le vecteur, elle ne descend pas sur l'indice.
- **Inchangé** : `\neq` s'imprime « ≠ » ; `f'(x)` et `\vec{u}'` ne bougent pas.

## Causes (constatées par une compilation réelle)

- V371 : `!=` arrive tel quel dans Typst, qui y lit « différent de ». Remède : `! =`.
- V370 : `\,` devient `thin`, et l'apostrophe qui suit n'a plus rien à quoi s'accrocher : Typst
  l'imprime en grand sur la ligne. Remède : lui donner une base vide (`thin ""'`).

## Mesures (2026-12-24)

- Empreinte avant/après de 41 966 passages entre `$` du dépôt : seuls changent ceux qui portent
  `!=` ou `\,'`. Aucune vraie formule LaTeX n'écrivait `!=` pour « ≠ ».
- Les phrases touchées des sept annales, compilées en PDF par le vrai générateur : justes.
  `~x!=2~` (écriture maison des fiches) reste « ≠ ».
- Revue `code-reviewer` : aucun défaut ; aucun appelant ne convertit deux fois la même valeur.
- Consigne `4!\;=24` retirée de `data/annales-bac/README.md`.
