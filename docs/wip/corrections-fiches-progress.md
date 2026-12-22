# Chantier corrections-fiches — la correction d'une fiche ne se lit plus avant sa libération

## Reprendre ici

- **État** : phase 0 **validée par David le 2026-12-22** (B1 à B8, et Q1 : liens sans compte inclus). PR 1 en cours.
- **Prochaine action** : PR 1 (lecture par le serveur, aucun accès retiré), tests d'abord.
- **En attente de David** : rien ; après la PR 1, `deploy:prod` à sa demande, avant la PR 2.
- **Pièges** : la migration de la PR 2 retire un accès dont le code en prod dépend : `deploy:prod` de la PR 1 **avant**
  `db:migrate`. Une version illisible ne donne pas d'erreur (RLS), seulement un contenu absent.
- **Worktree** : `ubumaths-wt-corrections-fiches`, branche `feat/corrections-fiches`.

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
