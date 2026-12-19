---
title: Lot d'écarts palotins
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot d'écarts `palotins` (V310, V311)

## Reprendre ici

- **État** : les deux écarts vérifiés, toujours vrais (2026-12-19). Phase 0 posée à David, rien codé.
- **Prochaine action** : sur réponse de David, tests d'abord (rouges), puis correction, une seule PR.
- **En attente de David** : phase 0 de V310 (libellé) et de V311 (messages d'erreur).
- **Pièges** : libellé du niveau = `lore.buddy.level` (« Tour de panse », `src/lib/config/lore.ts`).
- **Worktree** : `../ubumaths-wt-ecarts-palotins`, branche `fix/ecarts-palotins`.

## Écarts

- **V310** : `src/routes/(protected)/dashboard/teacher/gamification/buddies/+page.svelte:76`,
  « Niv. moy. {avgLevel} » sur la carte de classe du prof.
- **V311** : `src/lib/components/buddy/ChangePalotinModal.svelte:70`, le `catch` jette le
  message du serveur et affiche toujours « Erreur lors du changement de Palotin ». Messages du
  serveur (`src/routes/api/student/buddy/change/+server.ts`) : 404 « Aucun Palotin choisi »,
  400 « Palotin déjà choisi », 400 « N gidouilles nécessaires pour changer de Palotin »,
  409 « Palotin modifié entre-temps, réessaie », 500 « Erreur lors du changement de Palotin ».

## Journal

### 2026-12-19

- Lot ouvert par `pnpm ecarts lancer` (réservation et worktree déjà faits). Écarts vérifiés.
