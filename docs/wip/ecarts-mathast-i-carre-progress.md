---
title: Lot d'écarts mathast-i-carre (V411)
date: 2026-12-27
status: en cours
---

# Lot `mathast-i-carre` : i² dans une fraction

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : cause trouvée, correction relue (Opus), suites mathAST vertes, PR ouverte.
- **Prochaine action** : CI verte, merge, puis clore V411 au registre et le lot dans `ecarts-lots.md`.
- **En attente de David** : rien (ordre des termes déjà tranché par D64).
- **Pièges** : `tidy` n'applique pas i² = −1, c'est `expand.ts` (`withValuesComputed`) qui le fait.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-i-carre`, `fix/ecarts-mathast-i-carre`.

## Constat

Développer calculait i² comme facteur direct d'un terme (`(x + 2i)²`), pas au numérateur d'une
fraction : `(x + i/2)²` gardait `i²/4`, `(1/2 + (√3/2)i)²` gardait `3i²/4`, `(x + i/2)³` gardait
`i³/8`, et `(x + i/y)²` gardait `i²/y²`.

## Comportement attendu

Le même que sans fraction : i² = −1 calculé, puis les termes sans i d'abord (D64).

- `(1/2 + (√3/2)i)²` → `−1/2 + (√3/2)i`
- `(x + i/2)²` → `x² − 1/4 + ix`

## Revue (Opus, 2026-12-27)

- Régression de la première version, corrigée : elle calculait aussi les racines du numérateur, et
  `√(1+√5)²` ou `√2√6` ne se réduisaient plus avec les autres termes. Seules les puissances de i
  sont calculées désormais (`imaginary-powers.ts`, partagé avec `without-steps.ts`).
- `i³` seul est calculé aussi (`(ix)³` → `−ix³`).
- Laissés, déjà là avant : i² au dénominateur (`((e^{ix} − e^{−ix})/(2i))²`) et `√2√6` non calculé
  dans une fraction (`((√6 + √2)/4)²`). Inscrits au registre à la clôture du lot.
