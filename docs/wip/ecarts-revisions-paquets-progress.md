---
title: Lot d'écarts revisions-paquets (V296, L200)
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot d'écarts `revisions-paquets`

## Reprendre ici

- **État** : V296 corrigé et commité (`b3a5020dcc`, lecture par lots des séries, modèles et fiches),
  vu à l'écran (eleve01 : ses chapitres s'affichent). L200 : phase 0 rouverte (voir plus bas).
- **Prochaine action** : réponse de David sur L200, puis code L200, `check:incremental`, revue,
  PR unique.
- **En attente de David** : L200, (a) au sens strict ou suivre le dessin de la page (cadenas).
- **Pièges** : la page cache déjà « Modifier » / « Supprimer » quand `isAssigned` ; corriger
  `isAssigned` seul les fait donc disparaître.
- **Worktree** : `../ubumaths-wt-ecarts-revisions-paquets`, branche `fix/ecarts-revisions-paquets`,
  serveur 5179.

## Vérification des écarts (2026-12-19)

- **V296** : toujours là. `src/lib/server/srs/chapter-deck.ts`, `loadChapterDecks` lit
  `question_templates` par `.in('id', allIds)` avec tous les modèles des chapitres. Même forme dans
  `loadDeckStats` (`srs_card_stats`, `.in('card_reference_id', …)`) juste en dessous.
- **L200** : toujours là. `dashboard/teacher/srs/decks/+page.server.ts:72` et `:102` lisent
  `deck.is_assigned` du paquet source ; l'API d'attribution ne le pose jamais sur la source
  (`api/srs/decks/[id]/assign/+server.ts:393`, commentaire explicite).

## Phase 0 (posée le 2026-12-19)

- **V296** (validé par David, « je te suis ») : lecture par lots, écran inchangé ; les fiches de
  mémoire aussi ; le plafond reste une erreur explicite. Fait en plus : les séries aussi par lots
  (même lecture, même fonction ; eleve01 en a 100).
- **L200** (validé : (a) + phrase dans la confirmation de suppression) : « attribué » = au moins une
  ligne de `srs_deck_assignments` ; « Modifier » / « Supprimer » gardés ; confirmation : « Les élèves
  gardent leur copie ; seule la liste des attributions sera effacée. »
- **L200 rouverte** : la page cache « Modifier » / « Supprimer » quand le paquet est attribué, avec
  un badge cadenas (`+page.svelte:210`, `:250`). Son dessin voulait donc un paquet attribué
  verrouillé ; l'API ne le verrouille pas (le verrou vise les copies). Question posée à David.
