---
title: Lot d'écarts atelier-suites — journal
date: 2026-12-04
status: en cours
---

# Lot d'écarts `atelier-suites`

## Reprendre ici

_Mis à jour le 2026-12-04, à l'ouverture._

- **État** : lot réservé (f9a881774d) ; les quatre écarts sondés par `runInput`, tous présents.
- **Prochaine action** : réponses de phase 0, puis tests rouges et correctifs.
- **En attente de David** : phase 0 de V161, V167, V176, V177 (V177 : refuser ou accepter `u = 3`).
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
