# Lot ecarts-fiches-variables — les formules d'un exercice à valeurs tirées (L237)

## Reprendre ici

_Mis à jour le 2026-12-23, PR 1 en cours._

- **État** : phase 0 validée (David, 2026-12-23) ; PR 1 codée, tests unitaires verts.
- **Prochaine action** : revues, rendu à l'écran, PR 1 ; puis écrire la migration (PR 2).
- **En attente de David** : rien avant le `deploy:prod` qui livrera la PR 1.
- **Pièges en cours** : la migration (PR 2) ne se joue qu'après le `deploy:prod` qui livre la PR 1, sinon le PDF
  d'un lien imprime `{{a}}` au lieu d'un nombre.
- **Worktree / branche** : `../ubumaths-wt-ecarts-fiches-variables`, `fix/ecarts-fiches-variables`.

## Constat (lecture du code, 2026-12-23)

- **L237 nomme la mauvaise colonne.** Le tirage (`generateExerciseInstance`) ne lit que `shared.variables` et
  `variations[].variables`, rangées dans `exercise_versions`. `exercises.variables` (racine) est l'ancien format : le
  tirage ne la lit pas, le formulaire ne l'écrit pas, et l'ADR 0044 note 0 exercice en prod.
- **Élève avec compte** : plus de fuite trouvée. Depuis #4442, `exercise_versions` ne s'ouvre plus par une fiche, et
  `/api/student/worksheets/[assignmentId]` ne renvoie que l'énoncé résolu.
- **Liens sans compte (cahier, cours)** : la fuite est là. `without_corrections` et `forVisitor` retirent la correction,
  pas les variables ; le navigateur les reçoit pour tirer les valeurs (`buildWorksheetCopy`, `PdfPreview`). Un appel
  direct aux deux fonctions de la base les donne aussi.
- **Non vérifié** : les comptes en prod (MCP Supabase refusé, session sans jeton). « Aucun exercice distribué
  concerné » vient du registre (2026-12-22).

## Question d'accès

- **Qui ne pourra plus lire** : le porteur d'un lien sans compte, les formules des valeurs tirées, sauf sujet
  d'évaluation passée.
- **Qui pourra lire de plus** : personne.

## Comportements attendus (validés par David le 2026-12-23)

- **B1** Lien, exercice à valeurs tirées : le PDF montre les mêmes nombres et les mêmes cadres qu'aujourd'hui.
- **B2** Lien : ni la page ni la base ne donnent les formules.
- **B3** Sujet d'évaluation passée (cahier) : énoncé et correction, inchangé.
- **B4** Exercice sans valeurs tirées : inchangé.
- **B5** Élève avec compte, prof : inchangé.
- **B6** Contenu illisible : une erreur, jamais un énoncé avec `{{a}}`.

## Découpage proposé

1. **PR 1, code** : `forVisitor` calcule la copie sur le serveur et n'envoie que l'énoncé déjà rempli, sans variables ni autres versions
   (le lecteur d'un lien ne choisit ni la langue ni le niveau).
2. `deploy:prod` (à la demande de David).
3. **PR 2, migration** : les deux fonctions de lien rendent la fiche sans variables. Tests d'intégration rouges sans elle.

Revue des deux PR : `code-reviewer` + `security-auditor`.
