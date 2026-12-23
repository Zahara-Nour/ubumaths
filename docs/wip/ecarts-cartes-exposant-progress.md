---
title: Lot d'écarts cartes-exposant — exposant de plusieurs chiffres dans une carte
date: 2026-12-23
status: en cours
---

# Lot `cartes-exposant` (V359)

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : V359 corrigé, testé, vu à l'écran dans Chrome (x¹² + 3x) ; PR ouverte, merge par
  `pnpm pr:merger`.
- **Prochaine action** : après le merge, dans `docs/` sur `main` : V359 « en attente de David
  (`deploy:prod`) » au registre, lot retiré de `ecarts-lots.md`, ce journal archivé.
- **En attente de David** : le prochain `deploy:prod`.
- **Pièges** : l'ordre des écouteurs de `DefinitionField` compte (sortir de l'exposant avant que
  l'espace ne cherche « sur » ou « pour »).
- **Worktree** : `../ubumaths-wt-ecarts-cartes-exposant`, branche `fix/ecarts-cartes-exposant`.

## Écart

- V359 · Atelier (cartes) · `x^12` tapé au clavier dans une carte affiche « x¹2 », rangé juste.

## Règle

Celle de V357, tranchée par David le 2026-12-23 : un nombre reste entier en haut (signe et virgule
compris), la suite redescend seule ; un exposant avec une lettre se quitte par →.

## Fait

- `src/lib/atelier/leave-exponent.ts` : `leaveNumberExponent` sorti de `NaturalField`, partagé.
- `DefinitionField` : `smartSuperscript` coupé, sortie de l'exposant à la frappe (toutes les cartes).
- Test au vrai clavier : `exposant-carte.svelte.test.ts` (9 rouges avant le code).
- Le « ^ » perdu du premier essai (`x12+3x`) ne se reproduit pas : trois frappes dans Chrome et
  deux en Playwright donnent `x^{12}+3x`. Cause inconnue.
- Relevé hors lot : V360 (`0,5+1` refusé dans la carte d'une valeur).
