---
title: Lot d'écarts revisions-paquets (V296, L200)
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot d'écarts `revisions-paquets`

## Reprendre ici

- **État** : lot réservé (2026-12-19), les deux écarts vérifiés dans le code, toujours là. Phase 0
  posée à David (V296, L200). Rien codé.
- **Prochaine action** : à la réponse de David, tests rouges puis correctif (V296 : lecture par lots
  `fetchInChunks` dans `loadChapterDecks` et `loadDeckStats` ; L200 : « attribué » = au moins une
  ligne de `srs_deck_assignments`).
- **En attente de David** : réponse à la phase 0 (ci-dessous).
- **Pièges** : `loadDeckStats` a le même `.in()` sur tous les modèles (même défaut que V296, même
  fichier). Garder le plafond `MAX_DECK_TEMPLATES` après le découpage.
- **Worktree** : `../ubumaths-wt-ecarts-revisions-paquets`, branche `fix/ecarts-revisions-paquets`.

## Vérification des écarts (2026-12-19)

- **V296** : toujours là. `src/lib/server/srs/chapter-deck.ts`, `loadChapterDecks` lit
  `question_templates` par `.in('id', allIds)` avec tous les modèles des chapitres. Même forme dans
  `loadDeckStats` (`srs_card_stats`, `.in('card_reference_id', …)`) juste en dessous.
- **L200** : toujours là. `dashboard/teacher/srs/decks/+page.server.ts:72` et `:102` lisent
  `deck.is_assigned` du paquet source ; l'API d'attribution ne le pose jamais sur la source
  (`api/srs/decks/[id]/assign/+server.ts:393`, commentaire explicite).

## Phase 0 (posée le 2026-12-19)

Voir le message à David ; réponse à recopier ici.
