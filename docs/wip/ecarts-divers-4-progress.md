---
title: Lot d'écarts divers-4
date: 2026-12-20
status: en cours
---

# Lot d'écarts `divers-4`

## Reprendre ici

- **État** : phase 0 validée par David (« je te suis », 2026-12-20). Corrigés et commités :
  L196, L197, V290, V306, V308, V309, V334, C71, E109, T51, L226, L206 (attente élargie, échec
  non reproduit en local). L207 laissé : cause dans vitest (voir journal), à déplacer.
- **Prochaine action** : V335 + V336 (photo-finish) après la réponse de David ; vérifs à l'écran
  (export des compétences, démineur, Grand Prix, Descente, suppression de compte) ; revue ; PR.
- **En attente de David** : règle de V335 en individuelle (1 foulée = encolure, 2 = longueur,
  3+ = plusieurs ; ma 1re proposition rendait « encolure » impossible).
- **Pièges** : la course individuelle s'arrête au premier arrivé (second ≥ 1 foulée derrière).
- **Worktree** : `../ubumaths-wt-ecarts-divers-4`, branche `fix/ecarts-divers-4`.

## Écarts du lot

L196, L197, V290, V306, V308, V309, E109, L206, L207, C71, V334, V335, V336, T51, L226.

## Journal

### 2026-12-20

- Vérification de chaque écart dans le code : tous présents (seed avec les codes 2-089, 2-096,
  2-097 ; `teamLabel.toLowerCase()` ; `gapText` en part de piste ; photo-finish en `grid-cols-2`).
- Phase 0 envoyée (8 points) ; David : « je te suis ». Point 7 (V290) : (a) retirer le bouton.
- V335 : ma règle « même nombre de foulées = encolure » est impossible en individuelle (course
  arrêtée au premier arrivé) ; nouvelle règle reposée à David.
- L196 : codes 2-096 → 2-301 ; le seed ne tague plus qu'un point (2-301) : un modèle a au plus un
  point par programme, pris sur son nœud (trigger `question_template_points_check_rules`). Seed
  rejoué en transaction annulée sur la base locale : question, série et point créés.
- L197 : `splitFrontmatter` dédoublonne `couvre:` (test).
- L226 : `checkTemplate` retire `created_at`, `updated_at`, `created_by` avant le schéma strict
  (test rouge sans le correctif).
- V306 : lignes triées au chargement (`loadClassCompetenceExport`), symbole « insuffisante » 🔴
  partout (◯ = pas évalué), docs système à jour.
- E109 : élèves distincts, lus page par page (base locale : 21 parties, 7 élèves).
- T51 : 48 s en local, dont 46 s de tirages (7 234 modèles × 6 graines) → 12 paquets.
- L206 : non reproduit (4 passages verts) ; attentes portées de 2 s à 10 s, attente après
  « Annuler ».
- L207 : reproduit. `route.fulfill` de `@vitest/browser-playwright` (fabrique de mock de
  `$app/navigation`, servie en parallèle à 8 fichiers qui la simulent) ; vert avec
  `--no-file-parallelism` (88 tests, pas d'erreur). Fabrique synchrone par `await vi.hoisted`
  refusée (syntaxe). Laissé hors du lot.
