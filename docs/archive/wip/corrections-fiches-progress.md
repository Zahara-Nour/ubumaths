# Chantier corrections-fiches — la correction d'une fiche ne se lit plus avant sa libération

## Reprendre ici

_Mis à jour le 2026-12-22 : chantier clos, journal archivé._

- **État** : PR 1 (#4439) en prod (0.169.0) ; PR 2 (#4442) mergée, migration `20261222131834` jouée en prod.
- **Vérifié en prod** : policies et droits par colonne ; deux fiches par lien de cahier, sans correction, PDF affiché pour l'une.
- **Vérifié en local, élève fictif** : non libérée ou coupée, énoncés sans correction, 0 ligne propre au corrigé sur 70 dans
  le navigateur ; libérée, 69 sur 70 et onglet « Correction ». Appel direct à la base : 0 version lue.
- **Prochaine action** : aucune. Le code de la PR 2 part au prochain `deploy:prod` (403 au lieu de 500 sur `/exercice/[slug]`).
- **En attente de David** : rien. Page élève non ouverte en prod, liens de cours non rejoués (aucun ne mène à une fiche lisible).
- **Restes au registre** : L237 (variables), L238 (sauvegarde admin), L239 (badge « Corrections disponibles »).
- **Worktree** : aucun.

## Constat (code et prod en lecture seule, 2026-12-22)

- **Élève avec compte** : la policy « Read versions of readable exercises » ouvre `exercise_versions` dès que la ligne
  d'`exercises` est lisible, donc par une fiche distribuée. La page et sa route (`/api/student/worksheets/[assignmentId]`)
  filtrent bien la correction ; seul l'appel direct à l'API de la base la donne.
- **Liens sans compte (neuf)** : `get_course_worksheet_by_share_token` (cours) et `get_worksheet_by_share_token` (cahier)
  rendent les `variations` entières, `solution_md` et `answers_md` compris. Les pages `/cours/[token]/fiche/[id]` et
  `/cahier/[token]/fiche/[id]` les transmettent au navigateur : le PDF ne montre pas la correction, les données de la
  page la contiennent. Lu dans le code et les fonctions, pas rejoué sur une page.
- **Champs à cacher** : `solution_md` et `answers_md`, à la racine d'une variation et dans ses `translations`, et les
  mêmes dans `shared` (vide en prod aujourd'hui).
- **Prod** : 12 distributions, toutes des fiches d'exercices : 9 corrections libérées, 3 coupées (`show_corrections`
  faux), aucune en attente. 125 exercices distribués, dont 9 publics. Aucun exercice donné seul. 2 liens de cours et
  2 liens de cahier actifs.
- **Cadres de réponse** : leur hauteur s'estime d'après la correction. La route élève la calcule déjà côté serveur ; pour
  les liens sans compte, le calcul se fait dans le navigateur et doit passer au serveur.

- **Tuteur (trouvé en codant la PR 1)** : `tutor_conversations.exercise_correction` recopiait la correction dans une ligne
  que l'élève lit en entier (650 lignes sur 651 en prod). L'acceptation T18 (2026-10-13) supposait la correction déjà
  dans le navigateur, faux avant libération. PR 1 : plus écrite, plus dans l'export de compte. PR 2 : anciennes lignes
  à fermer à la lecture de l'élève, sans les effacer.

## Question d'accès

- **Qui ne pourra plus lire** : l'élève, le contenu brut (énoncé et correction) d'un exercice qu'il n'a que par une fiche.
  Il lit l'énoncé par la page, et la correction quand elle est libérée. Avec Q1 : le porteur d'un lien, la correction.
- **Qui pourra lire de plus** : personne.

## Comportements attendus (validés par David le 2026-12-22)

- **B1** Fiche distribuée, correction non libérée ou coupée : l'élève voit l'énoncé ; ni la page ni la base ne donnent la correction.
- **B2** Correction libérée : l'élève la voit sur la page et dans son PDF, comme aujourd'hui.
- **B3** Correction reprise par le prof, ou masquée pour un exercice : elle disparaît de la page, et la base ne la donne pas.
- **B4** Exercice public, ou donné seul : inchangé, même s'il est aussi dans une fiche.
- **B5** Ancien membre d'une classe : relit ses fiches comme aujourd'hui, mêmes règles de correction.
- **B6** Prof : inchangé.
- **B7** Sujet d'évaluation passée (cahier) : énoncé et correction, inchangé.
- **B8** Panne de lecture : une erreur, jamais une fiche vide ni une correction montrée par défaut.

## Question à David (réponse le 2026-12-22 : oui)

- **Q1** Traiter aussi les liens sans compte (cours et cahier) dans ce chantier ? Proposé : **oui**. La correction n'est
  plus transmise, sauf sujet d'évaluation passée (B7) ; le PDF garde les mêmes cadres de réponse.

## Découpage proposé

1. **PR 1, code** : après contrôle d'accès, le serveur lit le contenu des versions avec le client service ; cadres des
   liens calculés côté serveur. Aucun accès retiré.
2. `deploy:prod` (à la demande de David).
3. **PR 2, migration** : `exercise_versions` lisible par l'auteur, si l'exercice est public ou donné seul, plus par une
   fiche ; fonctions des liens sans correction. Tests d'intégration rouges sans elle.

Revue des deux PR : `code-reviewer` + `security-auditor`.

## À couvrir par la PR 2 (audit du 2026-12-22)

1. `exercise_versions` : lisible par l'auteur, si l'exercice est public (branche à part, `anon` compris) ou donné seul. Ne
   pas réutiliser `student_has_exercise_access(uuid)`, qui inclut les fiches.
2. `latest_exercise_versions` et `search_exercises` : droits de l'appelant, fermées par le point 1 ; à tester.
3. `get_course_worksheet_by_share_token` et `get_worksheet_by_share_token` (par `worksheet_reader_payload`) : sans
   `solution_md` ni `answers_md`, traductions et `shared` compris, sauf évaluation passée (B7).
4. `tutor_conversations.exercise_correction` : 650 anciennes lignes. La RLS ne masque pas une colonne : droit par colonne
   (il touche aussi prof et admin) ou déplacement. Rien d'effacé sans David.
5. `get_student_exercises` : rend le contenu d'une assignation « public » sans vérifier l'auteur (aucune en prod) ; à
   aligner sur `student_has_exercise_access`.
6. `worksheet_instances.instance_data` : lisible par l'élève, prévue pour porter la solution ; table vide.
7. Variables d'un exercice paramétré : la formule d'une variable peut donner la réponse, par un lien ou par
   `exercises.variables`. Aucun exercice distribué concerné aujourd'hui.

`get_exercise_by_share_token` (partage volontaire d'un exercice par le prof) donne la correction : hors B1 à B8.

## Revues de la PR 1 (2026-12-22)

- `security-auditor` : aucun bloquant. Appelants du client service désormais comptés par un test
  (`line-contents-appelants.test.ts`).
- `code-reviewer` : un défaut réel, prouvé par un test puis corrigé : sans la clé `solution_md`, le PDF d'un lien imprimait
  `{{a}}` au lieu d'une valeur tirée. La correction part donc vide, pas absente.

## PR 2 : ce qui est fait (2026-12-22)

- Points 1 à 6 de « À couvrir » faits par `20261222131834_corrections_fiches_base.sql` ; preuves dans
  `tests/integration/corrections-fiches-base.test.ts`. Point 7 (variables) : inscrit au registre (L237).
- **Point 4, choix fait** : droit de lecture par colonne sur `tutor_conversations.exercise_correction` (et sur
  `worksheet_instances.instance_data`). Prof et admin ne la lisent plus par l'API ; aucun écran ne l'affichait. Rien
  d'effacé.
- `security-auditor` et `code-reviewer` : aucun bloquant. Corrigé : `/exercice/[slug]` d'un exercice reçu par une fiche
  aurait répondu 500 au lieu de 403.
