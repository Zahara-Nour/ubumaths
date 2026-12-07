# Traduction anglaise des évaluations — journal

## Reprendre ici

_Mis à jour le 2026-12-07, après #3747._

- **État** : #3747 mergée (anglais obligatoire, `evaluation:traduire`) ; worktree retiré · **Prochaine action** : aucune côté Claude · **En attente de David** : `! pnpm evaluation:traduire data/evaluations/probabilites-1spe --publier` depuis le dépôt principal, puis clore (journal archivé) · **Pièges en cours** : `scripts/evaluations` hors typecheck (vérifié à part par `tsgo`) · **Worktree / branche** : aucun (retirés)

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
