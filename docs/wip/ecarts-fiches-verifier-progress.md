---
title: Lot d'écarts fiches-verifier (L271, C72)
date: 2026-12-25
status: en cours
---

# Lot `fiches-verifier`

## Reprendre ici

- **État** : L271 et C72 corrigés sur `fix/ecarts-fiches-verifier`, une seule PR.
- **Prochaine action** : merger la PR, puis clore le lot (registre, `ecarts-lots.md`, archivage).
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree** : `../ubumaths-wt-ecarts-fiches-verifier`.

## Fait

- **L271** : la garde « mots découpés » passe dans `scripts/fiches/mots-decoupes.ts` et ignore les
  lettres d'un `overline(a b c d)`. Un vrai mot découpé à côté reste signalé (test rouge avant).
- **C72** : les 58 sorties de `fiche:verifier` de `classiques-tspe-denombrement/plus-loin` ne sont
  plus suivies (`git rm --cached`). Le `.gitignore` du dossier les couvrait déjà ; aucun autre
  dossier de `data/fiches` n'a de sortie suivie.
