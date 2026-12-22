---
title: Lot verifs-czar-webkit (E120)
date: 2026-12-22
status: fini (#4437, 2026-12-22)
---

# Lot `verifs-czar-webkit` (E120)

## Reprendre ici

_Mis à jour le 2026-12-22, après #4437._

- **État** : lot fini, #4437 mergé.
- **Prochaine action** : aucune ; la nuit suivante rejoue `czar-demo.spec.ts` sous Safari et iPhone.
- **En attente de David** : `deploy:prod`, puis barrer E120 au registre.
- **Worktree / branche** : retirés.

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
