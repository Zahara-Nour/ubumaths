# Lot `rls-lecture-2` : journal

## Reprendre ici

- **État** : écarts vérifiés (tous vrais), phase 0 posée à David le 2026-12-21, rien codé.
- **Prochaine action** : selon les réponses, tests d'intégration rouges, puis migration (T48, L229)
  et correctif de `record-attempt.ts` (L221).
- **En attente de David** : Q1 (T48), Q2 (L221), Q3 (L229), ci-dessous.
- **Pièges** : L221 contredit une décision de David (#504, 2026-09-28, « option A ») ; le test
  `carte-de-cours.test.ts` la fixe. Ne rien coder sur L221 sans sa réponse.
- **Worktree** : `../ubumaths-wt-ecarts-rls-lecture-2`, branche `fix/ecarts-rls-lecture-2`.

## Constat (vérifié dans le code, 2026-12-21)

### T48 et L229 : `curriculum_point_reference_counts`

- Dernière définition : `20261212122048_chapter_template_points.sql` (7 compteurs, pas
  `student_beasts`). `grant execute … to authenticated` depuis `20260831093000`, aucune garde.
- **Aucun appel dans l'appli** (`src/`, `scripts/`) : seuls les blocs de suppression des migrations
  (rôle `postgres`) et `tests/integration/chapter-template-points.test.ts` (client service) s'en
  servent. Sa jumelle `curriculum_referenced_points` est supprimée depuis `20261022080000`.
- `student_beasts.point_id` : `on delete set null`. Les blocs de suppression des migrations récentes
  (`20261129104855`, `20261130101520`, `20261220085603`) testent `student_beasts` à part, à la main.

### L221 : `POST /api/skill-attempts`

- `record-attempt.ts` lit le modèle avec le client service, sans filtre de statut. **Voulu** :
  décision de David du 2026-09-28 (#504, « option A ») : un modèle repassé en brouillon pendant la
  série garde la trace de l'élève. Fixé par `carte-de-cours.test.ts` (« carte repassée en
  brouillon : trace gardée ») ; le brouillon n'entre pas dans le paquet Programme.
- Effet relevé : un brouillon **jamais publié** est accepté aussi, si l'élève connaît son UUID.
- `question_templates` n'a pas de colonne qui dise « a été publié un jour ».

## Phase 0 (posée le 2026-12-21)

- **Q1 (T48)** : retirer à `authenticated` le droit d'appeler la fonction (seuls les migrations et
  le client service s'en servent), plutôt qu'une garde prof dans son corps.
- **Q2 (L221)** : refuser un brouillon (404) contredit #504. Un tri « déjà reçu par l'élève » (fiche
  FSRS existante) ne tient pas : la fiche naît à la première réponse, le cas de #504 serait refusé.
  Proposition : garder #504 et clore L221 (UUID impossible à deviner, l'élève n'écrit que dans son
  propre compte, il n'apprend que les points d'un brouillon).
- **Q3 (L229)** : compter `student_beasts` dans la fonction ; un point qui porte une Bête ne se
  supprime plus sans le voir.
