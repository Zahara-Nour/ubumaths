---
title: Lot d'écarts mathast-i-carre (V411)
date: 2026-12-27
status: clos (#4710, 2026-12-27)
---

# Lot `mathast-i-carre` : i² dans une fraction

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : lot fini, #4710 mergée le 2026-12-27, V411 clos. Restes au registre : V426, V427.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : `tidy` n'applique pas i² = −1, c'est `expand.ts` (`withValuesComputed`) qui le fait.
- **Worktree / branche** : retirés.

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
  dans une fraction (`((√6 + √2)/4)²`). Au registre : V427 et V426.
