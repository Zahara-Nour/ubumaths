---
title: Lot d'écarts atelier-suites — journal
date: 2026-12-04
status: fini
---

# Lot d'écarts `atelier-suites`

## Reprendre ici

_Mis à jour le 2026-12-04, après #3652._

- **État** : lot fini. V161, V167, V176, V177 clos au registre (#3652) ; V211 (cas voisin de V161,
  antérieur) inscrit, « À ranger » dans `ecarts-lots.md`. · **Prochaine action** : aucune.
- **En attente de David** : rien. · **Worktree / branche** : retirés par `pr:merger`.

## Historique

- 2026-12-04 : V206 rangé dans `mathast-integrales`, V208 dans `mathast-commandes`, V209 dans
  `mathast-divers`, V207 porté par `registre-reference` ; lot `atelier-suites` pris.
- Sonde (`runInput`, une session par cas) :
  - V161 : `u(n+1) = (-1)^n u(n) + 2^n` → carte en erreur, `u(3)` refusé ; avec `*` : 5.
  - V167 : `s(n) = 1/n` → objet `firstIndex: 0`.
  - V176 : `u(n) = 2n+1` réglée au rang 3 → `u(1)` = 3 ; récurrente réglée de même : refus
    « v(1) n'existe pas : la suite commence au rang 3. »
  - V177 : `u(n+1) = 2u(n) + 1` puis `u = 3` → définition remplacée par `3`, sans phrase.
- 2026-12-04 : tests rouges puis correctifs, commit 59ab01b115.
  - V161 : le parseur maison (Pratt et RD) refusait `2^n x` (« Multiple letters in exponent »),
    la carte le lit en syntaxe maison, la ligne de calcul en LaTeX. Une espace après la lettre
    de l'exposant le ferme ; `2^xy` reste refusé. Test `exponent-sign-stacked` qui assertait
    le refus de `2^x y` réécrit.
  - V167 : `build` (`object-memory.ts`) pose `firstRankOf` pour une explicite ; `update` garde
    le plus grand des deux rangs.
  - V176 : `withRecurrenceTerms` refuse un rang sous `state.firstRanks` d'une explicite.
  - V177 : `computeInput` refuse `u = 3` quand u est récurrente.

## Revue Opus (2026-12-04)

Quatre points : (1) le rang trouvé tout seul pour `1/n` restait quand la formule changeait →
`#keptFirstIndex` ; (2) rang perdu à l'enregistrement (rang 0 non rangé, recalculé à la relecture)
→ la carte refuse un rang d'explicite sous son premier terme, une récurrence relue sans rang part
de 0 ; (3) V176 ne voyait que les rangs écrits en chiffres → `computedRank` ; (4) `(-1)^n 2^n`
refusée, antérieur → V211 au registre. Tests ajoutés dans `ecarts-atelier-suites.test.ts`.
