---
title: Lot d'écarts palotins
date: 2026-12-19
status: corrigé, PR à ouvrir
---

# Lot d'écarts `palotins` (V310, V311)

## Reprendre ici

- **État** : V310 et V311 corrigés (commit `fix(palotins)`), test de la modale vert, rendu de la page prof vu (`pnpm voir`). Revue `code-reviewer` en cours, puis PR.
- **Prochaine action** : PR, `pnpm pr:merger <n>`, puis clore le lot (registre barré, `fait (#PR, date)`, journal archivé).
- **En attente de David** : rien (phase 0 tranchée le 2026-12-19 : « je te suis »).
- **Pièges** : libellé du niveau = `lore.buddy.level` (« Tour de panse », `src/lib/config/lore.ts`). Refus du serveur impossible à provoquer depuis l'écran (bouton grisé sans gidouilles) : la preuve de V311 est le test de composant.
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
- Phase 0 validée par David (« je te suis ») : « Tour de panse moy. » ; message du serveur à l'élève, message général sans corps lisible.
- Test `ChangePalotinModal.svelte.test.ts` rouge (409, 400), puis vert après correction. `readApiErrorMessage` écarté : son repli « Erreur 502 » contredit la décision.
- Rendu vu : « Tour de panse moy. 9.3 » sur les cartes de classe, 0 erreur de console.
