---
title: Lot d'écarts atelier-suites — journal
date: 2026-12-04
status: en cours
---

# Lot d'écarts `atelier-suites`

## Reprendre ici

_Mis à jour le 2026-12-04, phase 0 validée._

- **État** : lot réservé (f9a881774d) ; les quatre écarts sondés par `runInput`, tous présents.
- **Phase 0 validée** (David, 2026-12-04, « je valide ») : V161 lire `(-1)^n u(n)` comme avec
  `*` (u(3) = 5) ; V167 carte « à partir du rang 1 » quand le terme de rang 0 n'existe pas ;
  V176 explicite réglée au rang 3 : `u(1)` refusé, même phrase que la récurrente ; V177 a) :
  `u = 3` sur une suite récurrente refusé sans rien changer (« u est une suite : pour changer
  sa relation, écris u(n+1) = … ; son premier terme se règle sur sa carte. »).
- **Prochaine action** : tests rouges (par `runInput`), puis correctifs, un écart à la fois.
- **En attente de David** : rien.
- **Pièges en cours** : `registre-reference` travaille sur `.tangente` (V207) : pas les mêmes
  fichiers, à revérifier avant la PR.
- **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-suites` · `fix/ecarts-atelier-suites`.

## Historique

- 2026-12-04 : V206 rangé dans `mathast-integrales`, V208 dans `mathast-commandes`, V209 dans
  `mathast-divers`, V207 porté par `registre-reference` ; lot `atelier-suites` pris.
- Sonde (`runInput`, une session par cas) :
  - V161 : `u(n+1) = (-1)^n u(n) + 2^n` → carte en erreur, `u(3)` refusé ; avec `*` : 5.
  - V167 : `s(n) = 1/n` → objet `firstIndex: 0`.
  - V176 : `u(n) = 2n+1` réglée au rang 3 → `u(1)` = 3 ; récurrente réglée de même : refus
    « v(1) n'existe pas : la suite commence au rang 3. »
  - V177 : `u(n+1) = 2u(n) + 1` puis `u = 3` → définition remplacée par `3`, sans phrase.
