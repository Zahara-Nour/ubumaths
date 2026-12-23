---
title: Lot d'écarts calculatrice-exposant — exposant de plusieurs chiffres au clavier
date: 2026-12-23
status: en cours
---

# Lot `calculatrice-exposant` (V357)

## Reprendre ici

_Mis à jour le 2026-12-23, PR ouverte._

- **État** : corrigé, relu (`code-reviewer`), vérifié à l'écran dans la calculatrice (Chrome).
- **Prochaine action** : merger, puis clore le lot (registre, `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien avant le `deploy:prod`.
- **Pièges** : `NaturalField` sert aussi à la console de l'Atelier ; `smartSuperscript` y est coupé,
  c'est `leaveNumberExponent` qui fait redescendre. Les cartes de l'Atelier (`DefinitionField`) ont
  un autre champ, non touché.
- **Worktree / branche** : `../ubumaths-wt-ecarts-calculatrice-exposant`, `fix/ecarts-calculatrice-exposant`.

## Écart

- V357 · calculatrice · `2^20` tapé au clavier affiche « 2²0 » (champ et historique), calcul juste.

## Mesure (2026-12-23, `NaturalField` dans Chromium, clavier physique)

MathLive (`smartSuperscript`) sort de l'exposant dès le premier chiffre.

| Tapé     | LaTeX du champ aujourd'hui | `smartSuperscript` coupé |
| -------- | -------------------------- | ------------------------ |
| `2^20`   | `2^20` (affiché 2²0)       | `2^{20}`                 |
| `2^0,5`  | `2^0{,}5` (affiché 2⁰,5)   | `2^{0,5}`                |
| `x^2+1`  | `x^2+1`                    | `x^{2+1}`                |
| `x^2=4`  | `x^2=4`                    | `x^{2=4}`                |
| `3^2/4`  | `\frac{3^2}{4}`            | `3^{\frac24}`            |
| `e^2x`   | `e^2x`                     | `e^{2x}`                 |
| `2^-3+1` | `2^{-3+1}`                 | `2^{-3+1}`               |
| `x^n+1`  | `x^{n+1}`                  | `x^{n+1}`                |

Touches de la calculatrice (`press`) : elles insèrent sans passer par `smartSuperscript` (lu dans
le code, pas mesuré).

## Phase 0

**Question 1 (tranchée : A, David, 2026-12-23)** : comment sort-on de l'exposant au clavier ?

- **A (recommandée)** : un nombre entier ou à virgule, avec ou sans signe, reste en haut ; ce qui
  suit (`+`, `=`, `×`, `/`, une lettre…) redescend tout seul. `2^20+1` → 2²⁰ + 1, `2^-3+1` →
  2⁻³ + 1. Exposant avec une lettre (`x^n+1`) : inchangé, on sort par →.
- **B** : tout reste en haut jusqu'à la flèche →. `x^2+1` tapé d'une traite donne x²⁺¹.

Conséquences de A, vues au codage : `^2` puis un chiffre continue l'exposant (`2^23` = 2²³, avant
2²3) ; `e^-2x` donne e⁻² x (avant e⁻²ˣ), comme `e^2x` donnait déjà e² x.
