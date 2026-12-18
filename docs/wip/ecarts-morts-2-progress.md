---
title: Chantier ecarts-morts-2
date: 2026-12-19
status: en cours
---

# Chantier `ecarts-morts-2`

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : M62, M64, M76, M77, M79 faits et M78 pour sa part de code (commit 3525269a39, pas encore de
  PR) ; check:incremental 0 erreur, cliquet tenu, tests ciblés verts (3406).
- **Prochaine action** : selon la réponse de David, M78 (contenus) et M63 ; puis revue code-reviewer, PR.
- **En attente de David** : (1) M63, retirer `buddy_skins` + `equipped_skin_id` = migration
  destructive ; (2) M78, les répliques jamais jouées (thèmes, cartes VIP, séries, anecdotes, accueil
  au-delà du 1er) : les retirer ou les garder pour plus tard ?
- **Pièges** : prod non lisible par le MCP Supabase (jeton manquant) : nombre de lignes de
  `buddy_skins` inconnu.
- **Worktree** : `../ubumaths-wt-ecarts-morts-2`, branche `fix/ecarts-morts-2`.

## Lot

M62, M79, M63, M64, M76, M77, M78 (code mort, lot sans décision sauf M63, `docs/wip/ecarts-lots.md`).

## Journal

### 2026-12-19

- **M79** : les trois `*.woff2.backup` et le commentaire MathLive 0.111.1 de `dev/cadres` sont déjà
  corrigés sur `main` ; reste `search.ts`, commun avec M62.
- **M62 / M79** : `src/lib/utils/search.ts` n'a aucun appelant (`sanitizeSearchQuery` déjà rendue
  privée par le lot morts-utilitaires, `validateSearchQuery` jamais importée) : fichier retiré,
  `utilitaires-et-demos.md` mis à jour.
- **M76** : les plafonds `POISSON_MAX_LAMBDA`, `STUDENT_MAX_DF`, `CHI_SQUARED_MAX_DF` retirés (la
  borne unique reste `POST_BAC_MAX_PARAMETER` du parseur, qui sert aussi aux lois à deux
  paramètres) ; commentaire de `fit.ts` corrigé. `.stats` garde son s tiré de la variance :
  `sampleSummary` prend une liste brute, la série de `.stats` peut porter des effectifs
  (commentaire ajouté).
- **M77** : `valeur` et `nombreDeTours` de la tortue passent par `valeurNombre` et `nombreDeTours`
  de `blockly/lecture.ts`.
- **M78 (code)** : `XP_SOURCES.corrected_retry` et `isCorrectedRetry` retirés (doc palotins : ligne
  du barème retirée). Les contenus jamais joués attendent David.
- **M64** : `GROQ_MODEL` retiré (`env.ts`, `.env.example`, `tuteur-ia.md`) ; le modèle reste écrit
  dans `api/chat/+server.ts`.
- **M63** : non codé, migration destructive (question à David).
- **M78 (contenus)** : David (2026-12-19) : `streak_*`, `theme_*`, `vip_card_*` retirés (et de
  `CONTEXT_EXPRESSION_MAP`) ; anecdotes et accueil gardés, ligne dans `futurs-chantiers.md`.
- **M63** : prod lue : 18 lignes dans `buddy_skins` (6 emplacements par Palotin, images jamais
  faites), aucune tenue portée. Migration en attente du go de David, sur une branche à part.
- Revue `code-reviewer` (Sonnet) : rien de bloquant ; doc du tuteur complétée (deux modèles). Note :
  L101 (suspendu avec le tuteur) parle du réglage `GROQ_MODEL`, retiré ici : à voir par David.
