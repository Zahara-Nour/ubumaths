---
title: Chantier ecarts-morts-2
date: 2026-12-19
status: clos (#4264 ; M63 gardé, décision de David)
---

# Chantier `ecarts-morts-2`

## Reprendre ici

_Mis à jour le 2026-12-19, chantier clos._

- **État** : clos. M62, M64, M76, M77, M78, M79 faits (#4264) · **M63** clos sans code : David
  garde `buddy_skins` et `equipped_skin_id` pour de futures tenues (`futurs-chantiers.md`) ·
  anecdotes et répliques d'accueil des Palotins gardées (`futurs-chantiers.md`) · **Worktree /
  branche** : aucun.
- **Pour David** : L101 (suspendu avec le tuteur) parle du réglage `GROQ_MODEL`, retiré par #4264.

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
- **Clôture** : #4264 mergée ; M63 gardé (David : « je préfère garder »).
