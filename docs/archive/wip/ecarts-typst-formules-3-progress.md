---
title: Écarts, lot typst-formules-3 (V372 à V410)
date: 2026-12-26
status: fini (#4671, 2026-12-26)
---

# Lot `typst-formules-3` : formules justes à l'écran, fausses au PDF

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : fini, #4671 mergée. Les 20 écarts sont corrigés ; au registre, ils attendent le `deploy:prod`.
- **Prochaine action** : aucune (`V414`, `\!`, est dans le lot `typst-formules-4`).
- **En attente de David** : `deploy:prod`, puis barrer les 20 lignes.
- **Pièges** : polices du corrigé modifiées → changer leur `?v=` (`correction-fonts.ts`), la grasse comprise.
- **Worktree** : `../ubumaths-wt-ecarts-typst-formules-3`, branche `fix/ecarts-typst-formules-3`.

## Phase 0 : comportements attendus (validée par David le 2026-12-26)

- **V374** : `\varphi`, `\varepsilon`, `\vartheta`, `\varpi`, `\varrho`, `\varsigma` s'impriment ; le PDF ne casse plus. `\phi` et `\epsilon` ne changent pas.
- **V372, V396** : `v_nu_n` s'imprime vₙuₙ ; `n\dbinom{n}{n}` s'imprime n suivi du coefficient.
- **V373** : `\phantom{=}` laisse un blanc de la largeur du signe (`\hphantom` aussi).
- **V386, V402** : `\lfloor`, `\rfloor` (et `\lceil`, `\rceil`) deviennent les crochets de partie entière ; `\vec{\imath}`, `\vec{\jmath}` un i et un j sans point sous la flèche.
- **V403** : `x^23` s'imprime x²3, comme à l'écran ; `x^{23}` ne change pas.
- **V406** : `\\\frac` dans une matrice : deux lignes, fraction entière.
- **V404** : `\cfrac` : tous les étages en taille normale. Même règle pour une `\dfrac` dans une `\dfrac`.
- **V391, V394, V405** : dans un `align*`, binômes, intégrales et fractions en grand, quel que soit le signe de relation. `\dbinom` et `\displaystyle\int` en grand partout. `\binom` au fil du texte ou dans une fraction reste petit (comme à l'écran).
- **V409** : étiquette de tableau en `\dfrac` : taille normale.
- **V381** : deux égalités par ligne : deux colonnes séparées.
- **V410** : le signe = sur la même ligne que le reste, dans tout `align*`.
- **V380, V383, V407** : dans les corrigés, le chapeau couvre l'angle et la flèche tout le vecteur, comme dans l'énoncé.
- **V378** : jamais de coupure avant le trait d'union de « y-coordinate ».
- **V408** : jamais de coupure dans « km/s ».

## Constats

- V374 touche les six lettres `var…`, pas deux. V410 touche presque tout `align*`, vecteurs ou non.
- V391 : à l'écran, `\binom` dans une fraction est petit aussi ; seuls `align*` et `\dbinom` sont faux.
- V381 : aucun `align*` du dépôt n'a deux égalités par ligne (11 799 regardés).
- V404 : 364 formules de 124 fichiers du dépôt ont une `\dfrac` dans une `\dfrac`.
- V403 : aucune vraie formule du dépôt n'écrit un exposant de deux chiffres sans accolades.
- Essais compilés : U+2060 empêche les coupures de V378 et V408 ; l'alignement natif de Typst (`&`) pose bien le signe = et sépare les colonnes.
