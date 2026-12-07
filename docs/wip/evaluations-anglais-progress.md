# Traduction anglaise des évaluations — journal

## Reprendre ici

_Mis à jour le 2026-12-07, avant la PR de l'anglais de la 2de._

- **État** : #3747 mergée ; anglais de l'évaluation de probabilités écrit en prod par David et vérifié (simulation : « déjà traduit, à l'identique ») ; évaluation « fonctions affines » de 2de mise au format `data/evaluations/fonctions-affines-2nde/` avec sa traduction, simulation verte (14 écritures) · **Prochaine action** : PR, CI, merge · **En attente de David** : après le merge, `! pnpm evaluation:traduire data/evaluations/fonctions-affines-2nde --publier`, puis clôture du chantier · **Pièges en cours** : `scripts/evaluations` hors typecheck · **Worktree / branche** : `ubumaths-wt-evaluation-fonctions-affines-anglais` / `feat/evaluation-fonctions-affines-anglais`

## Demande de David (2026-12-07)

« Vérifier que les exercices ont bien une traduction anglaise ; le rajouter dans le script et
ajouter la traduction anglaise des exercices que l'on vient de mettre en prod. »

## Ce qui est fait

- Plan : `description_en`, `title_en` (sujets, exercices), fichiers `en/` et `sol-en/` obligatoires
  (`plan.ts`, 18 tests).
- `contenu.ts` : contenu écrit en base, partagé par `creer` et `traduire` (variation avec
  `translations.en`, `exercises.translations.en.title`, `worksheets.translations.en`).
- `traduire.ts` : retrouve chaque sujet par son titre, vérifie que le français en base est celui
  du dossier (arrêt sinon, prouvé sur une copie altérée), n'écrase jamais une traduction
  différente, remet tout comme avant en cas d'échec.
- `verifier.ts` : formules et PDF anglais (0 problème, 0 débord, pages relues).
- Les formules et la numérotation de l'anglais sont identiques au français, décimales mises à part
  (comparaison scriptée).

## Hors périmètre, signalé à David

- L'évaluation « fonctions affines » de 2de (2026-12-02) n'a pas d'anglais non plus.
- `creer.ts` : les types générés exigent `worksheet_version_id` à l'insertion d'une ligne de fiche
  (rempli par la base à l'exécution) ; erreur de type héritée du script de 2de, invisible au
  typecheck.

## Fonctions affines, 2de (demandé par David le 2026-12-07)

- Français repris tel quel de `data/fiches/eval-fonctions-affines-2nde` (identique à la base :
  vérifié par la simulation de `traduire`).
- Anglais britannique du secondaire : « linear function », « gradient », « y-intercept »,
  « image » et « preimage » ; coordonnées `(0, 3)`. Formules et blocs de courbe identiques au
  français, descriptions mises à part (comparaison scriptée). 155 formules × 2 sans problème,
  0 débord, pages relues.
