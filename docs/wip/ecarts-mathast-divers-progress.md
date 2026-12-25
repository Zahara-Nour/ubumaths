---
title: Lot d'écarts mathast-divers
date: 2026-12-25
status: en cours — sonde faite, écarts sans décision en premier
---

# Lot `mathast-divers`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : lot ouvert, 12 écarts encore vrais (V102 et L68 déjà clos au registre).
- **Prochaine action** : écarts sans décision (M39, L72, L25, L15, L67, L66), puis phase 0 des bugs visibles, une question à la fois.
- **En attente de David** : phase 0 de V34, V78, V79, V83, V87, V97 (rien de posé encore).
- **Pièges** : V87, l'ordre `√2 − 1 − √3` suit Q14 (décision du 2026-10-26), seule la phrase de l'étape est fausse ; V78, `x/x` gardé sur la ligne suit S3 (2026-10-23).
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-divers`, `fix/ecarts-mathast-divers`.

## Sonde du 2026-12-25 (avant tout code)

| Écart | Saisie                                     | Réponse aujourd'hui                                             |
| ----- | ------------------------------------------ | --------------------------------------------------------------- |
| V34   | `.simplifier x+iy`, `a+ib`                 | `iy + x`, `ib + a`, étape « On range par degré décroissant »    |
| V78   | `.developper x(1/x − 1)`                   | `−x + x/x` ; bouton `−x + 1, pour x ≠ 0`                        |
| V79   | `.developper √x³·√x` (et simplifier)       | `(√x)⁴`                                                         |
| V83   | `.simplifier x(−eˣ)e`                      | `−e x eˣ` ; `x eˣ e` donne pourtant `x e^{x+1}`                 |
| V87   | `.simplifier √2 − √3 − 1`                  | `√2 − 1 − √3`, étape « par puissances décroissantes de x »      |
| V97   | `toCustom` de `(1/2)ˣ eˣ`, `2ˣ eˣ`, `aᵇ c` | `(1/2)^xe^x`, `2^xe^x`, `a^bc` : `parseCustom` refuse les trois |
| L67   | `.simplifier 1/(1/x) + 1/(1/x)`            | inchangé ; bouton `2x, pour x ≠ 0`                              |
