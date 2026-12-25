---
title: Lot d'écarts mathast-divers
date: 2026-12-25
status: en cours — PR 1 (#4640) en CI, V34 codé, V78 attend David
---

# Lot `mathast-divers`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : PR 1 = #4640 (M39, L15, L25, L66, L72), CI en cours, `pnpm pr:merger` lancé. V34 codé sur `fix/ecarts-mathast-visibles` (partie de la branche de #4640), pas encore relu. V102 et L68 déjà clos.
- **Prochaine action** : #4640 mergée → barrer M39, M80 (même fonction, lot `mathast-divers-2`), L15, L25, L66, L72 au registre ; puis V78 dès la réponse de David, puis V79, V83, V87, V97, L67, dans la même PR 2 ; revue Opus avant de l'ouvrir.
- **En attente de David** : V78, posée le 2026-12-25. Tranché : V34 (2026-12-25), les termes sans i d'abord, avec des lettres aussi.
- **Pièges** : V87, l'ordre `√2 − 1 − √3` suit Q14 (décision du 2026-10-26), seule la phrase de l'étape est fausse ; V78, `x/x` gardé sur la ligne suit S3 (2026-10-23).
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-visibles`, `fix/ecarts-mathast-visibles`.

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

## PR 1 : écarts sans décision

- L25 : exposants lus jusqu'à 1000 (16 avant), coefficient de 100 chiffres au plus. La revue avait trouvé un gel sur `((3x)^{1000})^{1000} + x` : corrigé, testé.
- L72 : autant de tours que de fractions, 20 au plus (l'Atelier vérifie le domaine à chaque étape : environ 6 s pour 20 fractions, 2,5 s avant).
- L66 : la revue a comparé 1 034 expressions à `main`, aucun bouton ne perd ses étapes.
- L15 : avertissement en console seulement s'il restait des règles à appliquer.

## PR 2 : bugs visibles

- V34 : `splitByImaginaryUnit` (`tidy/order.ts`), étape propre `tidy-without-i-first`. `ix − 2` devient `−2 + ix` (un témoin le fixait dans l'autre sens). `.developper` garde son ordre.
- Vu en passant, à traiter avec V87 : l'explication de `tidy-number-first` parle d'un produit (« x × 3 = 3x ») alors que l'étape range une somme (`√2 + 1` → `1 + √2`).
