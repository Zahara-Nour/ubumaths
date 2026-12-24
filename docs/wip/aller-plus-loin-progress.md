# Chantier aller-plus-loin — exercices hors programme et fiche « Pour aller plus loin »

## Reprendre ici

_Mis à jour le 2026-12-24, après #4532 (PR 1 mergée)._

- **État** : catégorie de fiche « Pour aller plus loin » livrée sur `main`, pas encore déployée. PR 2 pas commencée.
- **Prochaine action** : PR 2, tests d'abord, selon § Plan de la PR 2.
- **En attente de David** : rien (accès de la PR 2 tranchés). Au pilote : sa liste des grands classiques de « Suites ».
- **Pièges** : la ligne `exercises` est lue par les élèves, la note du prof va dans une table à part.
  `create or replace view exercise_levels` : garder `with (security_invoker = true)`, sinon la vue contourne la RLS.
  « Approfondissement » = points facultatifs du BO, « Classique » = format d'exercice.
  `vitest-browser-svelte` : `await render(…)`, sinon le pre-push refuse.
- **Worktree / branche** : à créer pour la PR 2 (celui de la PR 1 est retiré).

## But

Donner aux élèves demandeurs des exercices qui dépassent le programme de leur classe (préparer l'année
suivante, savoir-faire d'anciens programmes, recherche), sans brouiller les fiches au programme.

## Décisions (David, 2026-12-24)

| Sujet                   | Décision                                                                                                |
| ----------------------- | ------------------------------------------------------------------------------------------------------- |
| Où vont ces exercices   | Une **fiche séparée** « Pour aller plus loin », par chapitre qui s'y prête                              |
| Qui la voit             | **Toute la classe**, en libre accès dans le chapitre, marquée facultative                               |
| Rangement dans la fiche | **Par but** : « Vers la Terminale » (l'année suivante du niveau), « Au-delà du programme »              |
| Grands classiques       | Critère : les outils du programme suffisent → fiche **Applications** ; sinon → « Pour aller plus loin » |

Aller plus loin est un rapport entre l'exercice et la classe, pas une propriété de l'exercice : un
exercice de Terminale donné en 1re reste un exercice de Terminale.

## Phase 0 — comportements validés (David, 2026-12-24)

**Exercice**

1. Case **« Hors programme »**, avec une note facultative visible par le prof seul (« programme de 2012 »).
2. Case cochée : niveau choisi à la main par « Possible aussi en… » ; l'avertissement « pas encore relié » disparaît.
3. Case cochée sans niveau : enregistrement refusé, message clair.
4. Un exercice hors programme ne porte aucun point du programme (il ne compte jamais dans le suivi) ; cocher
   la case sur un exercice qui en a demande de les retirer d'abord.
5. Un exercice de l'année suivante **n'est pas** hors programme : il garde son niveau calculé.
6. Tag **« grand classique »**, indépendant de la case, avec une mention visible par l'élève sur l'exercice.

**Fiche « Pour aller plus loin »**

7. Nouvelle catégorie de fiche ; mention « Facultatif : pas exigible cette année » à l'écran et sur le PDF.
8. Deux sections : « Vers la Terminale » (ou l'année suivante) et « Au-delà du programme ».
9. Dans le chapitre : rangée après les autres fiches, ouverte à toute la classe ; dans « Mon travail »
   seulement si elle est donnée à des élèves choisis.

**Fiche Applications**

10. Deux ou trois grands classiques par chapitre, faisables avec les outils du programme, d'après une liste
    validée par David.

**Évaluation écrite**

11. Y ajouter un exercice hors programme affiche un avertissement, sans bloquer.

## Question d'accès (PR 2, tranchée par David le 2026-12-24)

Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? La case « Hors programme » se lit avec l'exercice (élève
compris) ; la **note**, par l'auteur de l'exercice et l'admin seulement, donc hors de la ligne `exercises`.

## Plan de la PR 2 (relevé du code, 2026-12-24)

- **Base** : `exercises.off_programme` (faux par défaut), refusé sans niveau dans `extra_grades` (comportement 3) ;
  table de la note (une ligne par exercice, RLS auteur et admin) ; refus dans les deux sens entre la case et
  `exercise_curriculum_points` (4), messages sans accent (PostgREST) ; vue `exercise_levels` : hors programme → aucun
  niveau calculé ni nœud signalé, les niveaux viennent de `extra_grades` (2).
- **À relire avant le SQL** : la recherche filtrée (`20261221221812`, `20261222150345`), qui lit le niveau.
- **Code** : `src/lib/exercises/level.ts`, `src/lib/server/exercise-levels.ts`, `ExerciseForm`, `ExerciseLevelField`,
  `ExerciseLevelWarning`, Zod (`validation/exercises.ts`, `validation/backup.ts`, `exercises/validation.ts`), sauvegarde
  (`admin/exercise-backup.ts` et `-placement.ts`), `exercise-import-export.ts`, API `teacher/curriculum/exercise-tags`.
- **Écran** : mention « Grand classique » pour l'élève d'après le tag (6) ; avertissement à l'ajout dans une évaluation (11).
- **Revue** : `code-reviewer` + `security-auditor` (RLS). ADR 0058 à amender, `CONTEXT.md` à compléter.

## Découpage

- [x] **PR 1** — catégorie de fiche, mention à l'écran et au PDF, rangement dans le chapitre (7, 8, 9)
- [ ] **PR 2** — case, note, niveau, points, tag « grand classique », avertissement en évaluation (1 à 6, 11)
- [ ] **Pilote** — « Suites » en 1re spé : liste des grands classiques, fiche « Pour aller plus loin » (10) ; relecture de David
- [ ] Autres chapitres, après la relecture du pilote ; sort des sections « Pour aller plus loin » existantes

## Journal

### PR 1 — catégorie de fiche (#4532, 2026-12-24)

- `going_further` dans `worksheets.category`. Mention par `optionalNotice` : page de l'élève, fiche ouverte par un
  lien (cours, cahier de texte), PDF (tous styles, copie du prof comprise). Rien sur Réponses et Corrigé.
- Tests rouges avant le code et la migration (base : 23514), verts après.
- **Rang dans le chapitre** (comportement 9) : aucun code. Une fiche ajoutée se met déjà en dernier, et l'ordre du plan
  reste celui du prof ; une fiche ajoutée plus tard passe donc après, à déplacer à la main.
- **Sections** (comportement 8) : posées à la rédaction de la fiche (pilote), pas créées d'office.
- Revues : sécurité sans finding bloquant ; code, un oubli corrigé (les deux pages ouvertes par un lien).
