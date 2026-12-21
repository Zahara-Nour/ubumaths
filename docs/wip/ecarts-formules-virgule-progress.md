# Lot `formules-virgule` (V345)

## Reprendre ici

_Mis à jour le 2026-12-21._

- **État** : phase 0 posée à David, rien codé.
- **Prochaine action** : selon sa réponse, corriger le rendu (`toLocaleDecimal`, `src/lib/utils/french-math.ts`) ou l'écriture des énoncés.
- **En attente de David** : la question de phase 0 (journal, 2026-12-21).
- **Pièges** : une virgule nue entre chiffres n'est pas toujours décimale : ensembles `\{1,2,3\}`, couples `(1,6)`, intervalles `[0,1)` dans les énoncés existants.
- **Worktree** : `../ubumaths-wt-ecarts-formules-virgule`, branche `fix/ecarts-formules-virgule`.

## Journal

### 2026-12-21 — relevé

V345 confirmé dans le code : `toLocaleDecimal` ne reconnaît comme décimal que le point (`0.05`) ou la virgule LaTeX `{,}` ; une virgule nue (`0,05`) est laissée telle quelle (LaTeX lui met une espace après : « 0, 05 ») et les chiffres qui la suivent sont groupés comme un entier (`0,12345` → `0,12\,345`).

Énoncés de la base locale (`exercise_versions`) : environ 800 formules avec `{,}`, environ 100 avec une virgule nue entre deux chiffres. Parmi ces 100, la plupart sont des décimaux (`h(x)=-0,05x^2+1,8x+2`, `1,08^n`, `30723,13162`), quelques-unes des listes : `\Omega=\{1,2,3,4,5,6\}`, `A=\{2,4,6\}`, couples de dés `(1,6)`, intervalle `[0,1)`.

Question de phase 0 posée à David : corriger au rendu (virgule nue entre chiffres = décimale), ou réécrire les énoncés.
