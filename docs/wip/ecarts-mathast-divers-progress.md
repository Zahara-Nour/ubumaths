---
title: Lot d'écarts mathast-divers
date: 2026-12-25
status: en cours — PR 1 en revue, V34 attend David
---

# Lot `mathast-divers`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : PR 1 prête sur la branche (M39, L15, L25, L66, L72), tests verts, revue Opus lancée. V102 et L68 déjà clos.
- **Prochaine action** : lire la revue, ouvrir la PR 1 ; puis V34 dès la réponse de David, puis V78, V79, V83, V87, V97, L67.
- **En attente de David** : V34, une somme avec i et des lettres range-t-elle d'abord les termes sans i (`x + iy`, `x + 3 + iy`, `x² + ix`) ? Posée le 2026-12-25, pas tranchée.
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
