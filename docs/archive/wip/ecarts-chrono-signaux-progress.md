---
title: Lot d'écarts chrono-signaux
date: 2026-12-25
status: terminé
---

# Lot d'écarts `chrono-signaux`

## Reprendre ici

- **État** : lot fini ; L270 corrigé par #4622 et barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree / branche** : retirés après le merge.

## Journal

- **2026-12-25, L270** : `scripts/durees/chrono.mjs` pose ses écoutes SIGTERM et SIGHUP avant de
  lancer la commande. Preuve dans `scripts/__tests__/durees-noter.test.ts` : un préchargement envoie
  SIGTERM à l'instant où `spawn` rend la main. Rouge sans le correctif (`null` au lieu de 143, le
  message vu en CI sur #4618), vert avec.
- L'écoute SIGINT reste après le lancement : Ctrl-C atteint tout le groupe, et la poser avant ferait
  ignorer un Ctrl-C reçu avant que la commande existe.
