---
title: Lot verifs-czar-webkit (E120)
date: 2026-12-22
status: en cours
---

# Lot `verifs-czar-webkit` (E120)

## Reprendre ici

_Mis à jour le 2026-12-22, avant la PR._

- **État** : cause trouvée, correctif et test sur la branche.
- **Prochaine action** : ouvrir la PR, merger, clore E120 et le lot.
- **En attente de David** : rien.
- **Pièges en cours** : WebKit interdit de jour ; la nuit suivante rejoue `czar-demo.spec.ts` sous Safari et iPhone.
- **Worktree / branche** : `../ubumaths-wt-ecarts-verifs-czar-webkit`, `fix/ecarts-verifs-czar-webkit`.

## Constat (2026-12-22)

Le Czar tombé n'est pas seulement « au-dessus » du bouton : sous WebKit, il est décalé de 242 px vers
la droite. Dans `CzarEnd.svelte`, le cadre animé (`h-full`, sans largeur) d'un svg `h-full w-auto` reçoit
une largeur de 0 (484 px sous Chromium) ; centré, il laisse le dessin déborder sur la colonne de texte.
Mesuré sur une page minimale dans les deux moteurs, sans capture.

- **Correctif** : `aspect-[210/310]` sur le cadre ; mêmes positions dans les deux moteurs. L'écran est
  partagé avec la vraie bataille, victoire et défaite.
- **Autres emplacements** (bataille, fenêtre de lancement, page de l'élève) : mêmes mesures dans les deux
  moteurs, rien à corriger.
- **Test** : le clic sur « Rejouer » de `czar-demo.spec.ts`, rouge sous WebKit la nuit du 2026-12-21.
