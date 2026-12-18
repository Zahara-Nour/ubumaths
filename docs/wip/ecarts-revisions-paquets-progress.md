---
title: Lot d'écarts revisions-paquets (V296, L200)
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot d'écarts `revisions-paquets`

## Reprendre ici

- **État** : V296 et L200 corrigés sur la branche, vus à l'écran (eleve01 : chapitres affichés ;
  prof : « Decks Attribués » 2, badges, mention sur la page de modification). Revues code et
  sécurité : rien de bloquant. PR ouverte.
- **Prochaine action** : CI verte → `pnpm pr:merger`, puis clore le lot (registre, `ecarts-lots.md`,
  archive du journal).
- **En attente de David** : rien.
- **Pièges** : `isAssigned` = copie d'élève (lecture seule) ; `assignmentCount` = paquet source
  attribué. `pnpm doc:captures` refait TOUTES les images d'une doc : restaurer celles hors sujet.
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
- **L200, réponse de David (2026-12-19)** : (a), avec la ligne sur la page de modification
  (« Les élèves qui l'ont déjà reçu gardent l'ancienne version. »).

## Fait

- V296 : `chapter-deck.ts`, séries, modèles et fiches lus par `fetchInChunks` ; tests (339 modèles).
- L200 : `src/lib/server/srs/deck-assignments.ts` (`countDeckAssignments`, compte `head` par
  paquet) ; liste des paquets (badge, compteur, « Voir les attributions », confirmation de
  suppression) ; page de modification (mention). Titres de carte en `flex-wrap` (le badge
  repoussait le menu ⋮ hors de la carte).
- Revue `code-reviewer` (Sonnet) et `security-auditor` : aucun finding bloquant ; mineur gardé tel
  quel : une requête de compte par paquet (un prof en a peu).
- Doc : `docs/systeme/srs.md` (module, comportement, capture refaite, pistes V296/L200 retirées).
