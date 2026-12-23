---
title: Lot d'écarts tortue-minutage (L243)
date: 2026-12-23
status: PR à ouvrir
---

# Lot `tortue-minutage`

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : correctif écrit et prouvé, PR à merger. · **Prochaine action** : merger, puis clore le lot (registre, `ecarts-lots.md`, archivage de ce journal). · **En attente de David** : rien. · **Pièges en cours** : aucun. · **Worktree / branche** : `../ubumaths-wt-ecarts-tortue-minutage`, `fix/ecarts-tortue-minutage`.

## L243 : test de minutage instable

- **Cause** : le test cliquait « Tout de suite » pendant la vraie pause de 600 ms. Clic plus lent
  (CI chargée) : l'animation est finie, le bouton désactivé, le clic attend jusqu'au délai de 15 s.
- **Reproduit** en local avec 700 ms de retard après « Lancer » : même rouge. « Pause au départ »,
  dans le même fichier, tombait aussi (même cause, corrigé avec).
- **Correctif** (test seul, composant inchangé) : horloge de l'animation figée
  (`vi.useFakeTimers`), avancée à la main ; fin du chargement de Blockly attendue avant « Lancer ».
- **Preuves** (casses faites dans `TortueBacASable.svelte`, puis retirées) : vert avec les mêmes 700 ms de retard ; rouge si la pause est raccourcie de 100 ms ou
  si « Tout de suite » n'affiche plus le tracé.
