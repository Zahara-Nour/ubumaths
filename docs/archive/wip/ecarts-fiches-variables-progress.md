# Lot ecarts-fiches-variables — les formules d'un exercice à valeurs tirées (L237)

## Reprendre ici

_Mis à jour le 2026-12-23 : lot clos (#4478, #4483), journal archivé._

- **État** : L237 corrigé et en prod (0.172.0, migration `20261223083932` jouée).
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Reste au registre** : L247 (`exercises.variables`, `variant_config.parameter_overrides`).
- **Worktree** : aucun.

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

## Revues de la PR 1 (2026-12-23)

- `code-reviewer` : aucun défaut. `security-auditor` : aucun bloquant.
- Corrigé : les indices ne partent plus (le PDF ne les imprime pas, leur texte peut porter une formule) ; liste blanche
  des clés de l'exercice transmises.
- Laissé tel quel : si le tirage échoue (exercice mal écrit), le visiteur voit l'énoncé brut, comme le prof. Il ne
  reçoit ni variables ni correction.

## À couvrir par la PR 2 (audit du 2026-12-23)

1. `get_worksheet_by_share_token` et `get_course_worksheet_by_share_token` : retirer `shared`, `variations` et
   `variables` en entier, en gardant un objet `exercise` non nul (sinon la fiche s'imprime vide).
2. Ne pas filtrer dans `worksheet_reader_payload` : elle sert aussi les sujets d'évaluation passée (B3).
3. `exercises.variables` (ancien format) : lisible par l'élève en appel direct, vide d'après l'ADR 0044, mais l'API de
   création l'accepte encore. Compter en prod, puis décider avec David.
4. `api/student/worksheets/[assignmentId]` : retirer `variables` du `select` (lu, jamais transmis).

## PR 2 (2026-12-23)

- Points 1, 2 et 4 faits ; point 3 ouvert (prod illisible). Liste blanche des clés (`without_exercise_content`).
- Tests d'intégration : 9 rouges sans la migration, verts avec (14 fichiers, 825 tests).
- `code-reviewer` : aucun défaut de code. `security-auditor` : rien de bloquant, personne ne gagne d'accès.
- Laissé tel quel : `variant_config.parameter_overrides` part encore par un lien ; aucun code ne le lit ni ne l'écrit,
  mais l'API l'accepte (`validation/worksheets.ts`).
- Un exercice public d'une fiche reste lisible par tous, correction comprise : c'est le sens de « public ».
