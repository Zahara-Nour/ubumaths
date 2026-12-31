---
rubrique: contenus
couvre:
  - 'src/lib/components/exercises/**'
  - 'src/lib/server/{exercises,exercise-search,exercise-assignments,exercise-import-export,exercise-share-tokens,resource-tags,exercise-versions-access}.ts'
  - 'src/lib/server/validation/{exercises,exercise-mastery,image-upload,tags,exercise-versions}.ts'
  - src/lib/exercises/edited-version.ts
  - src/lib/server/exercise-notions.ts
  - src/lib/server/exercise-themes.ts
  - src/lib/server/exam-papers.ts
  - src/lib/server/exercise-levels.ts
  - src/lib/server/exercise-filter-options.ts
  - src/lib/exercises/filters.ts
  - src/lib/exercises/level.ts
  - src/lib/exercises/off-programme.ts
  - src/lib/exercises/great-classic.ts
  - src/lib/server/exercise-off-programme.ts
  - 'src/routes/api/exam-papers/**'
  - 'src/lib/types/exercise-*.ts'
  - 'src/routes/api/exercises/**'
  - 'src/routes/api/teacher/exercises/**'
  - 'src/routes/api/admin/exercises/**'
  - 'src/routes/api/student/exercise-mastery/**'
  - 'src/routes/api/tags/**'
  - 'src/routes/(protected)/dashboard/teacher/contenu/exercices/**'
  - 'src/routes/(protected)/dashboard/teacher/contenu/{+layout.svelte,+page.server.ts}'
  - 'src/lib/components/{TagBadgeSelector,GradeBadgeSelector}.svelte'
  - 'src/routes/(protected)/dashboard/student/exercises/**'
  - 'src/lib/components/student/exercises/**'
  - 'src/lib/server/student-exercise.ts'
  - 'src/routes/(public)/exercice/**'
  - 'scripts/annales/**'
verifie: 2026-12-08
---

# Les exercices rédigés par le prof

> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Un **exercice** est un exercice **rédigé par le prof**, comme dans un manuel : un énoncé, une
solution détaillée, et autour, si le prof le veut, les réponses seules, des aides et des ressources
(vidéo, lien, GeoGebra…). À l'écran, il s'appelle une **Corvée**. Ce n'est pas un modèle de
question : l'élève n'y tape pas de réponse, et rien n'est corrigé par la machine.

Un exercice sert surtout à remplir les **fiches** ([fiches-et-pdf](fiches-et-pdf.md)), mais il vit
aussi seul : le prof le donne à des élèves, le cite dans le cahier de texte ou un chapitre, le
partage par un lien, ou le rend public.

Ce qu'un exercice peut porter :

- **Plusieurs niveaux de guidage** : la même situation rédigée « Guidée » (en petites questions),
  « Intermédiaire » ou « Autonome » (une seule question ouverte), ou sous un nom choisi par le prof,
  dix au plus. Le niveau que reçoit un élève se choisit en distribuant la fiche. Chaque niveau peut
  avoir sa version anglaise, imprimée dans les fiches en anglais.
- **Des valeurs tirées** : un exercice écrit avec des variables change de nombres d'une copie à
  l'autre. Selon l'exercice, toute la classe a les mêmes nombres, chaque élève les siens, ou l'élève
  en tire de nouveaux quand il veut (« Nouveau problème »).
- **Des versions** : version 1, 2, 3… Le prof retouche un exercice après l'avoir testé en classe
  sans changer les fiches déjà données : chaque fiche garde la version qu'elle a prise. Hors des
  fiches, c'est toujours la plus récente qui s'affiche.
- **Des notions** : le prof range l'exercice sur une ou plusieurs notions du programme,
  dans l'ordre où il les ajoute, puis coche les points du programme qu'il travaille. Un
  exercice peut rester hors programme : la liste le marque « Non rangée ».
- **Des thèmes** : ce dont parle l'exercice, comme le dirait un prof qui le feuillette
  (« Logarithme », « Convexité »), choisis dans une liste fermée de 59 thèmes en 10 groupes.
  Plusieurs par exercice. Les notions de l'exercice en **proposent** ; le prof coche.
- **Une source** : un **sujet d'examen** (« Bac 2025 Métropole juin J1 ») et le numéro de
  l'exercice dans ce sujet, ou un texte libre (« Manuel de 3e, p. 42 »). Avec un sujet, le texte de
  la source s'écrit tout seul : « Bac 2025 Métropole juin J1 · exercice 2 ».
- **Sa visibilité** : un exercice est **privé** (seuls les élèves à qui on l'a donné, et ceux qui
  ont un lien de partage, l'ouvrent) ou **public** (tout le monde, par son adresse). Un exercice
  public peut en plus être **affiché sur Google**.

<!-- capture: /dashboard/teacher/contenu/exercices compte=prof -->

![La « Banque de Corvées » du prof : filtres, exercices non rangés, catégories et niveaux](images/exercice-liste.webp)

### Comment s'en servir

**Le prof — écrire un exercice** (menu « Mes contenus », onglet « Corvées », page « Banque de
Corvées ») :

1. « Nouvelle Corvée ». En haut, « Import LaTeX » reprend un exercice écrit en LaTeX (l'énoncé, et
   la solution si le fichier la sépare).
2. Carte « Métadonnées » : titre (et « Titre en anglais »), source, catégorie (Technique,
   Application, Synthèse, Recherche ; [ADR 0058](../adr/0058-classement-des-exercices.md)), format
   (Classique, QCM, Vrai ou faux), tags, le **niveau** et les cases « Corvée publique » et
   « Afficher sur Google ». Le niveau ne se coche plus : il se **calcule** d'après les points du
   programme cochés plus bas, à défaut d'après les notions où l'exercice est rangé (le premier
   niveau où tout a été vu ; parfois deux à la fois, « 1ère Spé · 1ère techno »). Un exercice au
   programme de deux filières (Terminale spé et complémentaires) reçoit les points des deux, à
   condition que chacune couvre **tout** l'exercice : il a alors les deux niveaux. Seule l'exception
   se choisit à la main : « Possible aussi en… », pour un approfondissement voulu ou un exercice
   hors programme. Une notion sans aucun point du programme (« hors programme ou pas encore
   relié »), ou des notions sans niveau commun, font paraître un avertissement au-dessus des
   métadonnées, même repliées. Les badges de niveau des listes suivent le niveau calculé et
   « Possible aussi en… » ; un exercice qui n'a ni l'un ni l'autre n'a pas de badge.
3. Carte « Niveaux de guidage » : un onglet par niveau (« Guidée » d'abord) ; « + » en ajoute un
   vide, l'icône de copie duplique celui qui est affiché. Dans chaque niveau : « Énoncé »,
   « Solution », « Réponses (sans détail) » (imprimées dans le PDF « Réponses » des fiches), les
   variables et les « Aides (hints) », en français et en anglais.
4. Plus bas, repliées : « Variables partagees » (communes à tous les niveaux), « Ressources
   complementaires », « Fonctions generiques ».
5. « Créer la Corvée », puis « Mettre à jour » à chaque retouche (ou Ctrl+S).

**Le prof — retrouver un exercice** (« Banque de Corvées », carte « Filtres ») : les filtres se
combinent, puis « Tamiser ». **Recherche** (titre, source ou énoncé, sans tenir compte des accents ni
des majuscules) ; **Notion** (taper un mot propose les notions avec leur chemin, « Parcourir
l'arbre » les choisit une à une ; une notion compte aussi ses sous-notions, deux notions = les deux à
la fois) ; **Thèmes** (cochés dans leur groupe : deux thèmes d'un même groupe = l'un ou l'autre, deux
groupes = les deux) ; **Niveau** (les exercices faisables à ce niveau, ceux de ce niveau même en
tête ; « Seulement ce qui est nouveau à ce niveau » écarte ceux d'avant ; « Sans niveau » montre ceux
qu'il faut encore relier au programme) ; **Catégorie**, **Format** ; **Source** (Bac, Concours…,
puis l'année et le centre du sujet, ou « Sans source ») ; **Correction** (« Sans correction » : la
liste des exercices dont un niveau de guidage n'a pas de solution) ; **Pas encore donné à** (une classe
active : cache ce qu'elle a déjà eu, par une fiche distribuée, un exercice donné à la classe ou publié
dans un de ses chapitres ; donné à quelques élèves choisis ne compte pas). L'adresse de la page garde les
filtres : la recharger ou l'envoyer redonne la même liste. Sans résultat, « Retirer les filtres ».
Les mêmes filtres servent dans une fiche, au bouton « Ajouter des Corvées » (l'entonnoir les déplie).

**Le prof — la page d'un exercice** (icône « Modifier » de la liste) :

- **« Hors programme »**, sous le niveau : à cocher pour un exercice qui n'est plus au programme
  d'aucune classe. On choisit alors soi-même son niveau dans « Possible aussi en… » (un au moins),
  et une « Note pour toi » facultative (« programme de 2012 »), que les élèves ne voient jamais.
  L'avertissement « pas encore relié » disparaît. S'il porte des points du programme, les retirer
  d'abord. Le tag « grand classique », lui, s'affiche à l'élève sur l'exercice.
- **La barre des versions**, au-dessus du formulaire : quelle version on regarde, combien de fiches
  l'utilisent, et lesquelles (« Utilisée par : … »). « Mettre à jour » modifie la version affichée,
  sur place. Pour une vraie retouche sans toucher les fiches déjà données : « Nouvelle version »
  (avec une note : « question b) reformulée après le test en 2de 3 »). « Supprimer » une version
  n'est permis que si aucune fiche ne l'utilise et qu'il en reste une autre.
- **« Notions »** et **« Points de programme »** : ranger l'exercice, puis cocher ses points (ils se
  cochent ensuite tout seuls dans le cahier de texte quand on cite l'exercice).
- **« Thèmes »** : sous les notions, les thèmes qu'elles proposent, le plus fréquent d'abord. Un
  exercice qui n'a encore aucun thème les reçoit tous **cochés d'avance, mais pas enregistrés** : le
  prof décoche ce qui n'est qu'un outil utilisé une fois, puis « Enregistrer les thèmes ». « Tous les
  thèmes » déplie la liste entière, groupe par groupe. Un thème coché qu'aucune notion ne propose est
  signalé (« aucune de ses notions ne renvoie à ce thème »), pas refusé. Ils servent à retrouver
  l'exercice dans la Banque (filtre « Thèmes »).
- **« Source »**, dans « Métadonnées » : l'année puis le **sujet d'examen** de cette année, et le
  numéro de l'exercice (1 par défaut) ; l'aperçu montre le texte qui sera enregistré. « Aucun (texte
  libre) » rend le champ de texte. « Nouveau sujet » crée un sujet : examen, année, mois, centre et
  jour (facultatifs : sujets zéro, sujets de 2021), précision (secours, groupe 1, groupe 2, sujet
  dévoilé, sujet zéro) ; un sujet qui existait déjà (mêmes champs, centre sans tenir compte des
  majuscules) est simplement choisi. Deux exercices d'un même sujet ne prennent pas le même numéro
  (« Ce sujet d'examen a déjà un exercice avec ce numéro »). Un sujet se corrige ou se supprime par
  l'admin seul ; la page « Nouvelle Corvée » n'a que le texte libre (choisir le sujet après).
- En haut : voir le JSON ou le Markdown, **« Télécharger en PDF »** (avec ou sans correction).
- **« Partager »** : pour un exercice public, son lien et un QR code ; pour tout exercice, des
  **liens de partage** qui l'ouvrent sans compte, pour 7, 30 ou 90 jours, ou sans fin (utiles
  surtout pour un exercice privé). La fenêtre dit combien de fois chaque lien a servi, et permet de
  le révoquer.
- **« Ajouter au cahier de texte »** : la façon de donner l'exercice **à toute une classe**. On
  choisit la classe, la séance, le jour où le rendre (« Pour le ») et, au besoin, un « Texte en
  plus » (« questions 1 et 2 seulement »). L'exercice devient un travail à faire de cette séance et
  arrive dans « Mon travail » de chaque élève avec son échéance, grâce à la case « L'ouvrir à la
  classe », cochée d'office.
- **« Donner à des élèves »** : le donner à quelques élèves choisis, avec une échéance et une note
  pour eux. La page liste aussi ce qui est déjà donné, avec, pour chaque envoi, combien d'élèves
  l'ont ouvert et fini.

<!-- capture: /dashboard/teacher/contenu/exercices/47730c10-fad8-4b5e-956c-f1ddb54f496e compte=prof zone="section[aria-label^='Versions']" -->

![La barre des versions d'un exercice : version affichée, nombre de fiches, « Nouvelle version », et les fiches qui l'utilisent](images/exercice-versions.webp)

Dans la liste : les filtres ci-dessus, « Seulement les Corvées rangées sur aucune notion »,
« Prévisualiser », **« Importer »** et, en cochant des lignes, **« Exporter »** (JSON
pour réimporter, Markdown pour lire). Un exercice importé arrive privé ; un doublon est ignoré,
copié ou remplacé, au choix. « Passer à la trappe » supprime l'exercice, après confirmation ;
c'est refusé s'il est dans une version prête d'une fiche publiée, et le refus nomme les fiches.
Une fiche au brouillon ou une version en préparation le perd sans refus : la confirmation les
nomme d'avance (action `deletePreview`, `worksheetsLosingExercise`, L198).

**L'élève.** Il trouve l'exercice dans « Mon travail » (étiquette « Corvée », bouton
« Travailler »), ou dans un chapitre de son cours. La page montre la note du prof et l'échéance,
l'exercice, et le bouton « Afficher la solution ». Quand il a fini : « Marquer comme complété ».
Dans une fiche, il ne passe pas par cette page : il ouvre l'exercice depuis la fiche
([fiches-et-pdf](fiches-et-pdf.md)).

<!-- capture: /dashboard/student/exercises/47730c10-fad8-4b5e-956c-f1ddb54f496e compte=eleve -->

![Un exercice donné à l'élève, sur son téléphone : note du prof, échéance, titre et tags de l'exercice](images/exercice-eleve.webp)

**Sans compte.** Un exercice public, ou ouvert par un lien de partage, a sa page sur le site : un
curseur passe d'un niveau de guidage à l'autre (s'il y en a plusieurs), « Régénérer » tire d'autres
nombres (exercice à valeurs tirées), et l'on peut afficher la solution ou télécharger le PDF, avec
ou sans solution.

<!-- capture: /exercice/fonctions-yxv7w7jx format=telephone -->

![La page publique d'un exercice sur téléphone : curseur des niveaux de guidage, énoncé, « Afficher la solution »](images/exercice-public.webp)

**L'admin** — menu « Sauvegarde », page « Sauvegarde des banques », carte « Exercices » : sauvegarder
tous les exercices, privés du prof compris (avec toutes leurs versions) et les restaurer.

### Les décisions et pourquoi

- **Un exercice n'est pas un modèle de question** : l'un est rédigé et lu, l'autre tiré et corrigé
  par la machine. Deux outils, deux éditeurs ([questions](questions.md)).
- **Des versions, un historique** (2026-11-25, ADR 0044) : David retouche ses exercices après les
  avoir testés en classe, et veut garder l'ancienne rédaction là où elle sert. Avant, retoucher un
  exercice le changeait dans toutes les fiches, déjà données comprises ; 64 exercices étaient dans
  deux ou trois fiches. Écarté : des versions côte à côte pour des publics différents (c'est le
  rôle des niveaux de guidage et des déclinaisons de fiche).
- **Ouvrir n'est pas donner** (2026-12-10, ADR 0053) : toute la classe reçoit un travail par le
  cahier de texte, qui fait foi pour « Mon travail ». La page « Donner » ne vise donc plus que des
  élèves choisis ; ses onglets « Classes » et « Rendre public » ont disparu.
- **Un exercice donné n'ouvre l'accès que si c'est son auteur qui l'a donné**, et à un élève encore
  dans la classe (2026-11-26, étendu le 2026-12-13) ; l'élève qui quitte une classe perd les
  exercices de cette classe.
- **Un lien de partage n'ouvre que son exercice, à sa propre adresse** : avant septembre 2026, une
  règle de la base laissait lire tout exercice qui avait un lien, même sans le lien (relevé par un
  audit de sécurité).
- **Chaque prof ne voit que ses propres exercices** (depuis juin 2026), et les exercices publics.
- **Un exercice peut rester hors programme** (2026-11-24) : 100 exercices n'étaient rangés nulle
  part ; l'écran de rangement est arrivé ensuite, sans rendre le rangement obligatoire.
- **« Afficher sur Google » exige « public »** : un exercice privé n'est jamais montré aux moteurs
  de recherche, ni une page ouverte par un lien de partage.
- **Un champ par question posée** (2026-12-21, [ADR 0058](../adr/0058-classement-des-exercices.md)) :
  le classement sert d'abord à retrouver vite un exercice en composant une fiche. Les **thèmes** disent
  de quoi il parle, les **notions** son contenu précis, la **catégorie** le genre de tâche, le **format**
  la forme de l'énoncé. Avant, un « thème » libre et une « notion principale » mêlaient tout cela.
- **Le prof choisit les thèmes, les notions les proposent seulement** : déduits des notions, ils
  donneraient un catalogue, pas l'esprit de l'exercice.
- **Le niveau se calcule** (2026-12-21) : coché à la main, il s'oubliait et se figeait aux réformes.
- **Pas de difficulté d'exercice** : elle est subjective.
- **Les annales du bac sont importées privées** (2026-12-24) : 443 exercices de 2021 à 2026, texte
  officiel repris, figures refaites, corrections rédigées par nous, jamais reprises d'un corrigé.
- **Plus de liste « Mes exercices » chez l'élève** (2026-11-26) : il arrive à un exercice par
  « Mon travail » ou par son cours.

### Ce qu'on pourrait améliorer

- **Le vocabulaire** : l'écran dit « Corvée », mais aussi « exercice » dans plusieurs textes ;
  « Donner », « Assigner », « assignation » pour le même geste ; « Galopins » et « élèves » sur la
  même page ; « Solution » et « correction » ; « Aides (hints) » ; « Theme » au lieu de notion ;
  « Complété » chez l'élève, « terminé » chez le prof. Tutoiement et vouvoiement mêlés, des mots anglais sur la page
  publique (« Rookie / Scout / Boss », « Seed »), et « Token invalide » quand un lien de partage
  ne marche plus.
- **Le mode des valeurs tirées** (mêmes nombres pour tous, par élève, ou à la demande) ne se règle
  pas à l'écran.
- **La solution est toujours visible pour l'élève** sur la page d'un exercice donné hors fiche
  (« Afficher la solution ») : rien ne permet au prof de la cacher jusqu'à une date, comme dans
  les fiches.
- Supprimer un exercice qui est dans une fiche encore au brouillon le retire de la fiche sans le
  dire.
- Deux « Marquer comme complété » au même instant peuvent bloquer les suivants.
- Deux ajouts au cahier de texte lancés en même temps sur la même séance : l'un peut disparaître.
- Révoquer un lien de partage se fait sans confirmation ; l'import LaTeX sur un niveau déjà
  rempli demande confirmation par une fenêtre du navigateur, pas par celle de l'appli.
- Le titre anglais ne suit pas un exercice exporté puis réimporté.
- Google ne reçoit pas de description enrichie des exercices publics (niveau, titre).

## À quoi ça sert

Un **exercice** (table `exercises`) est un exercice **rédigé** en ubumark par le professeur :
énoncé, correction, indices, ressources, éventuellement paramétré par des variables. C'est la
brique des **fiches** ([fiches-et-pdf.md](fiches-et-pdf.md)), mais un exercice vit aussi seul :
page du professeur, page publique `/exercice/[slug]`, lien de partage, affectation directe à un
élève ou à une classe.

Ce n'est **pas** un modèle de question (`question_templates`, [questions.md](questions.md)) : pas
de réponse saisie ni corrigée par la machine. Le moteur (générateur d'instance, types,
`getExerciseContent*`, import Zod, Typst) vit dans `src/lib/exercises/`, décrit par
[questions.md](questions.md#srclibexercises--exercices-de-fiche-autre-moteur) ; cette doc décrit
ce qui l'entoure : éditeur, pages, API, accès.

Vocabulaire ([CONTEXT.md](../../CONTEXT.md)) : les `variations[]` d'un exercice sont ses **niveaux
de guidage** (`guided`, `intermediate`, `autonomous`), pas des « variations » ; ses **thèmes**
viennent de la liste fermée `exercise_themes`, ses **notions** de l'arbre ; `category` est la
**catégorie** d'exercice (genre de tâche) ; `format` la forme de l'énoncé ; `source` sa provenance.

## Modèle de données

| Table                                      | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `exercises`                                | L'exercice : sa fiche d'identité. Son **contenu** est dans ses versions (`exercise_versions`, ligne suivante) ; `exercises` n'a plus de colonnes de contenu (ADR 0044, supprimées en PR 4, `20261126221127`). L'ancienne colonne `variables`, vide, est partie aussi (L247, `20261225070839`) : les valeurs tirées vivent dans la version. `is_public`, `search_indexed`, `distribution_mode`, `translations` (titre en anglais). `category` : `technique`, `application`, `synthese`, `recherche` (ADR 0058), seules valeurs acceptées par la base ; `automatisme`, ancien nom de `technique`, n'est plus en base (lignes renommées, migration `20261221121912`) : seuls les anciens exports, sauvegardes et adresses le portent encore, convertis à la lecture (`fromFormerCategory`, `src/lib/exercises/categories.ts`). `format` : `classic` (défaut), `mcq`, `true_false`, posé à la main, jamais déduit d'un bloc `choix`. |
| `exercise_versions`                        | Versions successives d'un exercice (ADR 0044) : `number`, `note`, et le contenu — `variations` (jsonb, **seule source** de l'énoncé et de la correction), `shared` (valeurs communes), `generic_functions`. Hors fiche : la dernière ; dans une fiche : celle de `worksheet_exercises.exercise_version_id`. Lisible si l'exercice est public, par son auteur, ou par l'élève à qui il est donné seul ; jamais par une fiche (`20261222131834`). Lecture et écriture : `src/lib/server/exercise-versions.ts`.                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `resource_tags` (+ `tags`)                 | Étiquettes : jonction polymorphe `(resource_kind, resource_id, tag_id)`, `resource_kind = 'exercise'`. Les étiquettes ne sont **pas** une colonne d'`exercises`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `exercise_share_tokens`                    | Liens de partage d'un exercice privé (jeton de 16 caractères, expiration facultative, révocation par `is_active = false`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `exercise_assignments`                     | Affectation hors fiche : `assigned_to_type` ∈ `student` / `class` / `public`, `optional_deadline`, `is_active`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `exercise_completions`                     | Vues (`view_count`, `last_viewed_at`) et « terminé » (`completed_at`) d'un élève.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `student_exercise_mastery`                 | Auto-évaluation de l'élève par exercice : `not_worked` / `mastered` / `needs_review` (`MASTERY_STATUSES`, `src/lib/types/exercise-mastery.ts`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `exercise_curriculum_points`               | Points du programme rattachés à l'exercice (page `exercices/[id]`, API `/api/teacher/curriculum/exercise-tags`). Points neufs seulement, posés sur un nœud de rangement de l'exercice (`exercise_classifications`) ou sur sa notion — règle en base ; détail dans [cours-et-chapitres.md](cours-et-chapitres.md). Lus par quiconque lit l'exercice (ADR 0058, `20261221210556`) ; écrits par le prof et l'admin.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `exercise_classifications`                 | Rangement de l'exercice sur une ou plusieurs notions (ou sous-notions) de l'arbre, dans l'ordre d'ajout (`position`). Écrit par le bloc « Notions » de la page `exercices/[id]` (`ExerciseNotionsEditor.svelte` → `/api/exercises/[id]/notions`, `src/lib/server/exercise-notions.ts`) ; droits en base : prof **et** auteur de l'exercice. Sans rangement, l'exercice reste hors programme (permis).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `exercise_themes`, `exercise_theme_groups` | Liste fermée des thèmes d'exercice (ADR 0058) : 59 thèmes en 10 groupes (`key` stable lue par le code, `name` unique sans casse, `position`, `archived_at` pour retirer un thème des listes sans perdre les liens posés). Lecture publique, écriture admin. Migration `20261221130337`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `exercise_theme_links`                     | Thèmes **choisis** d'un exercice (le filtre « Thèmes » ne lit qu'eux). Écrit par le bloc « Thèmes » de la page `exercices/[id]` (`ExerciseThemesEditor.svelte` → `PUT /api/exercises/[id]/themes`, `src/lib/server/exercise-themes.ts`) ; droits en base : prof **et** auteur de l'exercice, comme `exercise_classifications`. Un thème archivé ne se coche plus (trigger, 23514 ; le serveur refuse avant, en 400).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `exercise_theme_nodes`                     | Correspondance thème ↔ nœud de l'arbre, **dépliée** (une ligne par nœud et par thème, 593 lignes sur 513 nœuds) : la table validée (« un nœud et sa descendance », avec des « sauf ») est lue une fois par la migration ; la géométrie des complexes et des matrices propose aussi « Géométrie avec coordonnées » (`20261221162159`). Sert seulement à **proposer** des thèmes (`proposeThemes`, `src/lib/exercises/themes.ts`, avec la règle « Géométrie sans coordonnées », qui n'a pas de nœud). Un nœud ajouté plus tard à l'arbre ne propose rien tant qu'on ne l'y ajoute pas.                                                                                                                                                                                                                                                                                                                                             |
| `exam_papers`                              | Sujets d'examen (ADR 0058, `20261221170522`) : examen (`source_type_id` → `source_types`), `year`, `month`, `centre`, `day`, `variant` (liste fermée), facultatifs sauf les trois premiers ; index unique sur les six (centre sans casse, absents égaux). Nom fabriqué par la base, champ calculé `exam_paper_label` (« Bac 2025 Amérique du Nord mai J2 (secours) »). `exercises.exam_paper_id` + `exam_exercise_number` (1 à 20, unique par sujet, ensemble ou absents) : le trigger `exercises_exam_source` écrit alors `exercises.source` (« … · exercice 2 »), et `exam_papers_rewrite_sources` (SECURITY DEFINER) le réécrit quand l'admin corrige le sujet. Toutes les lectures de `source` restent telles quelles. Lu par `src/lib/server/exam-papers.ts`, créé par `POST /api/exam-papers`.                                                                                                                             |
| `exercise_favorites`, `exercise_templates` | Lues seulement par la sauvegarde admin (`src/lib/server/admin/exercise-backup.ts`) ; aucun écran.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

**Import des annales** (`scripts/annales/`, ADR 0058 point 10) — `pnpm annales <année>` lit
`data/annales-bac/<année>/` (trois fichiers par exercice : énoncé `.md`, correction `.sol.md`, classement `.json` ;
règle d'écriture dans `data/annales-bac/README.md`) et **n'écrit rien** : simulation sur la prod. `--publier` écrit
(David seul), `--locale` vise la base locale. Chaque annale devient un exercice **privé** avec sa version 1, son sujet
d'examen (créé s'il manque), ses tags, ses points, ses thèmes et les nœuds déduits des points (`noeudsDesPoints` : une
notion dont une sous-notion est posée ne s'ajoute pas). Points et thèmes inconnus sont refusés avant la première
écriture ; une annale déjà en base (même sujet, même numéro) est sautée, donc relancer reprend ; un échec retire
l'exercice commencé et arrête. Preuves : `tests/integration/annales-import.test.ts`, `scripts/__tests__/annales-lecture.test.ts`.
Importer une nouvelle année : `data/annales-bac/README.md` § « Importer une nouvelle année ».

`src/lib/types/exercise-row.ts` (`toExercise`) convertit la ligne brute en type métier `Exercise` :
une catégorie inconnue (et l'ancien `automatisme`) devient `technique`, un format inconnu `classic`,
un mode de distribution inconnu `on_demand`. Les listes et libellés des catégories et des formats
vivent dans `src/lib/exercises/categories.ts`, module sans import, que `types.ts` réexporte : le
serveur et les schémas Zod le lisent sans entraîner `ubumark`. L'éditeur normalise aussi la catégorie
qu'il reçoit : une ligne brute en `automatisme` s'y affiche et s'y enregistre en `technique`.

**Niveau calculé** ([ADR 0058](../adr/0058-classement-des-exercices.md), PR 4, migration
`20261221210556`, règle des points revue par `20261222171436`) : jamais stocké, lu dans la vue `exercise_levels` (`security_invoker` : elle ne
rend que les exercices lisibles). Un niveau G est possible si l'exercice a un point du programme de
G et aucun point d'un niveau qui vient après G (`grade_predecessors`) : les points de deux programmes
parallèles (Tle spé, Tle complémentaires) donnent les deux niveaux, un point de 1re spé et un de Tle
spé donnent la Tle spé. Convention : on ne pose les points d'un programme que s'il couvre tout
l'exercice, rien en base ne le vérifie. Sans point, repli sur ses nœuds : chacun doit avoir un point vu
au plus tard en G, un nœud comptant les points de toute sa descendance (le plus bas suffit) ; seul ce
repli peut n'aboutir à aucun niveau commun. Les points archivés ne comptent pas. `computed_grades` = les niveaux possibles les plus tôt, en liste (niveaux parallèles) ;
`basis` = `points`, `nodes` ou `null` (ni point ni nœud) ; `unlinked_node_ids` = nœuds sans aucun
point ; `extra_grades` = colonne de `exercises`, l'exception « possible aussi en… » (codes de
niveau connus, contrainte `exercises_extra_grades_valid`). Parcours : les expertes suivent la Tle
spé et la Tle complémentaires la 1re spé, comme `grades.ts`. Lecture groupée :
`fetchExerciseLevels` (`src/lib/server/exercise-levels.ts`, une requête par page ; illisible →
carte vide journalisée, aucun badge), appelée par `getExercises`,
`getTeacherExercises`, `getExercise`, `getExerciseBySlug`, `updateExercise` et la page élève ; le
type `ExerciseLevel` et `displayedGrades(level)` (niveau calculé plus l'exception, dans l'ordre des niveaux) vivent
dans `src/lib/exercises/level.ts`. Garde :
`tests/integration/exercices-niveau-calcule.test.ts`. _Vérifié le 2026-12-24._

**Anciens champs retirés** (ADR 0058, migrations `20261224121005` puis `20261224174100`) :
`exercises.topic` (thème libre), `exercises.grades` (niveaux cochés) et
`exercise_classifications.is_primary` (notion principale) n'existent plus. Thème = thèmes choisis ;
niveau = niveau calculé ; première notion = `position` la plus basse. Un ancien fichier d'import ou de
sauvegarde qui les porte est accepté, les champs sont ignorés. Copie des valeurs d'avant le retrait :
`data/annales-bac/anciens-champs-exercices.json`. Gardes :
`tests/integration/exercices-sans-anciens-champs.test.ts` et
`tests/integration/exercices-retrait-anciens-champs.test.ts`.

**Hors programme** ([ADR 0058](../adr/0058-classement-des-exercices.md), migration `20261224070502`) :
`exercises.off_programme`, pour un exercice qui n'est au programme d'aucune classe actuelle (un
exercice de l'année suivante n'en est pas un : il garde son niveau calculé). Aucun niveau calculé
(`basis` null, aucun nœud signalé) : ses niveaux sont ceux de « possible aussi en… », seuls, dans
`displayedGrades` comme dans le filtre Niveau ; il en faut au moins un (Zod, puis contrainte
`exercises_off_programme_requires_grade`). Il ne porte **aucun point du programme** : deux
déclencheurs refusent la case sur un exercice qui en a, et un point sur un exercice coché ;
`offProgrammeWriteRefusal` rend le message français (400). La **note du prof** (« programme de
2012 ») vit dans `exercise_off_programme_notes`, lue et écrite par l'auteur et l'admin seulement :
sur la ligne d'`exercises`, l'élève la lirait. Elle n'est ni dans l'API, ni dans l'export d'un
exercice ; décocher la case la retire. Module : `src/lib/server/exercise-off-programme.ts`. Garde :
`tests/integration/exercices-hors-programme.test.ts`. _Vérifié le 2026-12-24._

**Grand classique** : un tag ordinaire (« grand classique »), indépendant du hors programme et du
format « Classique ». `isGreatClassic` (`src/lib/exercises/great-classic.ts`) le reconnaît ;
`GreatClassicBadge` le montre à l'élève sur une fiche, sur la page d'un exercice et sur la page
publique. Un visiteur sans compte ne lit pas les tags : il ne voit pas la mention.
_Vérifié le 2026-12-24._

## Accès (RLS et gardes)

- **Lecture de `exercises`** (policies permissives, combinées en OU) : l'auteur (`Teachers can
view own exercises`, `created_by = auth.uid()`, depuis 20260618093000 : un prof ne lit plus les
  exercices des autres) ; tout le monde, anonyme compris, si `is_public` ; l'élève par
  `student_has_exercise_access(id)` : par une fiche qui lui est distribuée, ou (depuis
  20261126091954, écart E78) par une affectation hors fiche **active**, posée par l'**auteur** de
  l'exercice, à lui ou à une classe dont il est membre **actif**. Une affectation `public`
  n'ouvre pas la lecture, ni celle qu'un autre compte que l'auteur poserait (la policy
  d'insertion `exercise_assignments_insert` ne regarde pas à qui est l'exercice : c'est la
  fonction de lecture qui refuse). Écriture et
  suppression : l'auteur.
- **Jeton de partage** : aucune policy ne l'ouvre (les deux policies « à tout le monde » ont été
  retirées par 20260902101000, finding H8 : elles exposaient tout exercice partagé). L'accès passe
  par la RPC `SECURITY DEFINER` `get_shared_exercise(p_token)` (exercice, niveau calculé, thèmes), qui exige le jeton exact,
  actif et non expiré, met à jour `last_accessed_at` et incrémente `access_count` (depuis
  20261016100900 ; la page `[id]` affiche ce nombre d'accès).
- **Accès élève hors fiche** : `student_has_exercise_access(p_exercise_id, p_student_id)`
  (dernière version : 20261213092758) = exercice public, ou affectation active **posée par
  l'auteur de l'exercice**, à l'élève ou à une classe dont l'adhésion est **active**
  (20260912150000 : l'élève archivé perd les exercices de la classe quittée). Une affectation
  `public` n'ouvre rien (écart L163, 2026-12-13). Garde d'appelant : son propre compte, ou
  prof/admin. Cette surcharge répond à la route d'accès et garde l'écriture de
  `exercise_completions` (les deux policies d'insert, dont celle de l'élève qui recopiait
  l'ancienne règle en dur jusqu'au 2026-12-13, et celles d'update) ; c'est l'autre, `(id)`, qui garde la **lecture** de la ligne. Les deux
  suivent la même règle d'affectation (décision de David du 2026-11-26, étendue le 2026-12-13).
  L'onglet
  « Rendre public » de la page d'affectation est retiré ; l'onglet « Classes » aussi (mon-travail
  PR 8, Q36) : la page « Donner » n'assigne plus qu'à des élèves choisis. Toute la classe passe par
  le cahier de texte (« Ajouter au cahier de texte » sur la page de l'exercice) ou la publication
  dans un chapitre, qui créent l'affectation à la classe sans date (`openExerciseToClass`,
  [cours-et-chapitres.md](cours-et-chapitres.md)). Les affectations à une classe ou `public` déjà
  posées restent listées et supprimables ; l'API accepte encore `classes` (utilisée par aucun écran). L'API ne
  crée plus d'affectation `public` (retiré le 2026-11-26) : ni `make_public` dans l'envoi groupé,
  ni `assigned_to_type: 'public'` dans l'envoi d'une seule affectation (400).
  ⚠️ La fonction a deux surcharges, que le générateur de types saute : l'appel passe par
  `callExerciseAccess` (`exercise-assignments.ts`), seul contournement de typage du module.
  `studentHasAccess` répond « non » sur panne ; `readStudentExerciseAccess` lève (« Mon travail »
  distingue « pas encore ouvert » de « illisible », mon-travail PR 8).
- **Thèmes** (ADR 0058, question d'accès tranchée par David le 2026-12-21) : groupes, thèmes et
  correspondance lus par tous, anonyme compris, écrits par l'admin ; thèmes d'un exercice lus quand
  on lit l'exercice, posés ou retirés par le prof auteur (pas d'UPDATE). La route
  `PUT /api/exercises/[id]/themes` exige le rôle prof et `created_by === user.id`, valide le corps
  par Zod (UUID, 100 au plus) et relit le DELETE (zéro ligne avec le thème encore posé → 403).
  Garde : `tests/integration/themes-exercices.test.ts`. _Vérifié le 2026-12-21._
- **Sujets d'examen** (ADR 0058, question d'accès tranchée par David le 2026-12-21) : liste lue par
  tous, anonyme compris (aucune donnée personnelle, pas même l'auteur) ; **créée** par le prof ou
  l'admin (`POST /api/exam-papers`, `requireRoles(['teacher', 'admin'])`, Zod strict, double rendu
  avec `existed: true`) ; corrigée et supprimée par l'admin seul ; un sujet qui a des exercices ne se
  supprime pas (clé étrangère RESTRICT, 23503). Le sujet d'un exercice se lit et s'écrit comme
  l'exercice (`PUT /api/exercises/[id]`, numéro déjà pris → 409). Garde :
  `tests/integration/sujets-examen.test.ts`. Le trigger `exam_papers_rewrite_sources` (DEFINER)
  refuse tout compte connecté non admin (garde d'appelant, déclaré dans
  `DECLENCHEURS_DEFINER_VERIFIES`) ; le centre refuse caractères de contrôle et renversements de
  sens (texte lu sans compte). Limites assumées : renommer un examen (`source_types.name`) ne
  réécrit pas les textes déjà écrits ; la sauvegarde admin et l'export gardent le texte de la
  source, pas le lien au sujet. _Vérifié le 2026-12-21._
- **Points du programme d'un exercice et niveau calculé** (ADR 0058, question d'accès validée par
  David le 2026-12-21) : `exercise_curriculum_points` se lit dès qu'on lit l'exercice (policy « Read
  curriculum points of readable exercises », anonyme compris pour un exercice public, calquée sur
  celle des rangements) ; l'écriture reste au prof et à l'admin. La vue `exercise_levels` applique les
  droits du lecteur. _Vérifié le 2026-12-21._
- **Maîtrise** : l'élève lit et écrit ses lignes ; le prof (et l'admin) **lit** celles des élèves
  de ses classes (`is_teacher_of_student`, migration 20261012120000).
- **API** : `requireRole(locals, 'teacher')` sur l'écriture et le partage, puis contrôle
  `created_by === user.id` dans le code (`updateExercise`, `deleteExercise`, partage) en plus de
  la RLS. `deleteExercise` relit la ligne supprimée (`.select('id')`) : 0 ligne (refus RLS
  silencieux) → `EXERCISE_NOT_DELETED`, que la route `DELETE /api/exercises/[id]` et l'action de
  formulaire rendent en 403, jamais en succès. Exercice cité par une version prête d'une fiche
  publiée (refus de la base `VF014`, L144) → `ExerciseInWorksheetError` : l'action et l'API rendent
  un 409 qui nomme les fiches de l'auteur (« il ne peut plus être supprimé ») ; détail dans
  [base-de-donnees.md](base-de-donnees.md). Routes élève : `requireAuth` ; « terminé » exige
  en plus le consentement (`requireConsent(profile, 'submit_exercise')`).

## Côté professeur

**Le hub « Contenu »** (`dashboard/teacher/contenu/`, vérifié le 2026-10-13) : `+layout.svelte`
pose six onglets (`GroupedRouteLayout`) — Modèles de chapitres
([cours-et-chapitres.md](cours-et-chapitres.md#modèles-de-chapitre)), Exercices (ci-dessous),
Énigmes ([jeux-et-economie.md](jeux-et-economie.md)), Fiches ([fiches-et-pdf.md](fiches-et-pdf.md)),
Carnets Python ([python/README.md](python/README.md)), Dictionnaire ([dictionnaire.md](dictionnaire.md),
depuis l'écart D43 : le prof l'écrit, plus l'admin) ; libellés français depuis V121. `+page.server.ts`
redirige (308) vers l'onglet Modèles de chapitres. Le hub n'a pas de garde à lui : celle de `dashboard/teacher/+layout.server.ts`
(prof seul, 403 sinon) s'applique, et certains onglets en ajoutent une.

| Page (`dashboard/teacher/contenu/exercices/`) | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+page`                                       | Liste (`getTeacherExercises` au chargement, `/api/teacher/exercises` pour filtrer ; filtres de `ExerciseFiltersPanel`, voir « Filtres de la banque » ; chaque ligne non rangée porte « Non rangée »), aperçu (`ExerciseDisplay mode="template"`), export / import groupés, suppression (action de formulaire).                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `new/`                                        | `ExerciseForm` → `POST /api/exercises`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `[id]/`                                       | Édition d'**une version** (ADR 0044, détail plus bas) (`ExerciseForm` → `PUT /api/exercises/[id]` avec `version_id`), énoncé et correction rendus, JSON, PDF (Typst, `generateExerciseTypst`), liens de partage, **notions** (ajouter, retirer, dans l'ordre d'ajout ; retirer une notion dont dépend un point coché est refusé en nommant le point), points du programme (ceux de ses notions, groupés par niveau : les niveaux de ces points et des points déjà cochés, et non plus les niveaux cochés de l'exercice ; non rangé → aucun, l'écran le dit ; cocher ou décocher relit la page, pour le niveau calculé). Boutons « Ajouter au cahier de texte » (`AddExerciseToJournalDialog`, mon-travail PR 8) et « Donner à des élèves ». Réservée à l'auteur (403 sinon). |
| `[id]/assign/`                                | « Donner » à des élèves choisis (`POST/GET /api/exercises/[id]/assign`, suppression par `/api/exercises/assignments/[assignmentId]`) ; liste toutes les affectations, classes comprises.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

**Versions dans la page `[id]/`** (ADR 0044, PR 2 du chantier `versions-exercices`) :
`ExerciseVersionsBar.svelte` au-dessus du formulaire. La page ouvre `?version=<numéro>`, sinon,
venue d'une fiche (`?fiche=<id>`), la version de cette fiche, sinon la plus récente
(`src/lib/exercises/edited-version.ts`, `pickEditedVersion`). « Mettre à jour » modifie **sur
place** la version affichée, aucune autre (`save_exercise_with_version` : fiche d'identité et
contenu ensemble). Menu des versions (numéro, note, nombre de fiches) ; « Nouvelle version »
(`POST /api/exercises/[id]/versions`, note facultative ≤ 500) recopie la **plus récente**, même si
on en regarde une autre ; « Note » (`PATCH …/versions/[versionId]`) ; « Supprimer » (`DELETE`),
refusé (409) si une fiche utilise la version — le refus nomme les fiches — ou si c'est la seule.
Bandeau : les fiches qui utilisent la version affichée (« distribuée » = une affectation active),
et un rappel quand ce n'est pas la plus récente. Routes réservées à l'auteur
(`src/lib/server/exercise-versions-access.ts`, 404 / 403), note validée par
`src/lib/server/validation/exercise-versions.ts`. Vérification à l'écran :
`e2e/verifs/versions-exercices-editeur.spec.ts`.

**`ExerciseForm.svelte`** est l'éditeur : titre, slug (format `^[a-z0-9][a-z0-9-]*[a-z0-9]$`,
3 à 100 caractères ; proposé par `/api/exercises/generate-slug` à partir du titre, coupé entre deux mots à 60
caractères ; sans titre, un code seul ; un slug déjà enregistré ne change pas), source,
catégorie, format, niveau calculé et « possible aussi en… » (`ExerciseLevelField`,
`GradeBadgeSelector` pour l'exception, envoyée en `extra_grades`),
avertissement « hors programme ou pas encore relié » / « aucun niveau commun » au-dessus des
métadonnées (`ExerciseLevelWarning`), étiquettes (`TagBadgeSelector`),
visibilité (`ExerciseVisibilityFields`), un onglet par niveau de guidage (`VariationEditor`, décrit
par [questions.md](questions.md), avec `BareGreekWarning`), ressources (`ExerciseResourceEditor` ; adresse http(s) seulement, refusée sinon par Zod à
l'écriture comme à l'import),
fonctions génériques (`GenericFunctionInput`), import LaTeX (`LaTeXImportDialog`). À l'envoi, le
formulaire écrit **toujours** `variations` ; `shared` n'est envoyé que s'il porte quelque chose ;
`search_indexed` vaut `isPublic && searchIndexed`. Case **« Titre en anglais »** sous le titre :
`translations: {"en": {"title"}}`, ou `null` si elle est vide (Zod `exerciseRowTranslationsSchema`,
strict, 200 caractères ; la réponse de l'API la rend, sinon l'éditeur la perdait). Imprimé dans les
fiches en anglais ([fiches-et-pdf.md](fiches-et-pdf.md)) ; l'export / import d'un exercice ne le
porte pas encore.

Chaque niveau de guidage porte, en plus de l'énoncé et de la correction, des **réponses**
facultatives (`answers_md`, et `translations.en.answers_md`) : les résultats seuls, sans détail,
imprimés dans le PDF « Réponses » de la fiche ([fiches-et-pdf.md](fiches-et-pdf.md)). Carte
« Réponses (sans détail) » de `VariationEditor`, sous la correction ; vidée, la clé disparaît. Zod
(`exerciseVariationSchema`, `exerciseTranslationsSchema`, 50 000 caractères) ; les schémas de
réponse et de relecture d'un signalement (`validation/worksheets.ts`) déclarent `answers_md` et
`translations`, que la page de relecture renvoie avec la variation entière (avant, la traduction y
était retirée en silence puis effacée à l'enregistrement).

Autour : `ExerciseRichTextEditor` / `ExerciseMarkdownPreview` (aperçu de `LaTeXImportDialog`),
`HintEditor` et `HintTranslationEditor` (indices et leur traduction), `ImageUploader` et les
réglages d'image (`ImageAttributePanel`, `ImageSizeSelector`, `ImageAlignmentSelector`,
`ImageCaptionInput`), `ExportDialog` / `ImportDialog`.

**Images** : `POST /api/exercises/images` (prof ou admin) contrôle type, signature binaire
(`IMAGE_MAGIC_BYTES`, `validation/image-upload.ts`, partagé avec les captures des signalements),
5 Mo et 10 000 px au plus, puis envoie dans le bucket `exercise-images`
(`src/lib/exercises/services/image-upload.ts`).

## Affichage

**`ExerciseDisplay.svelte`** rend un exercice (`MarkdownRenderer`) en deux modes :

- `template` (aperçus du prof) : graine aléatoire ;
- `instance` (élève) : graine fixée par `distribution_mode` — `per_student` →
  `generateStudentSeed(exercise.id, userId)`, `per_group` → `generateGroupSeed(exercise.id,
groupId)`, `on_demand` → nouvelle instance à chaque tirage (bouton « Nouveau problème », absent quand la page impose sa graine `seed` : la page publique a « Régénérer »). Une
  prop `seed` explicite l'emporte. Les boutons de tirage (« Autres valeurs », « Nouveau
  problème ») s'affichent dès que l'exercice a des variables (`isParameterized` :
  `shared.variables` ou `variations[].variables`). « Régénérer » sur la page publique et « Paramétrable »
  dans le choix des exercices d'une fiche suivent la même règle.

Il fournit aussi aux formules le sens de `AB` (voir plus bas) et les fonctions génériques de
l'exercice. Ses utilisateurs : liste et aperçus du prof, page publique, page élève.

**Badges de niveau** (bibliothèque du prof, sélecteur et aperçu de l'éditeur de fiche, page élève,
page publique, ligne « Niveaux » du PDF d'un exercice) : `displayedGrades(exercise.level)`,
le niveau calculé plus l'exception ; le tri « Niveau » de la bibliothèque et
le filtre Niveau aussi (ce dernier en base, même règle). Le schéma de réponse de
`GET /api/exercises` déclare `level` et `extra_grades`, sinon Zod les retirerait. _Vérifié le
2026-12-21._

**Filtres de la banque** ([ADR 0058](../adr/0058-classement-des-exercices.md) point 9, chantier
`annales-bac`, PR 5) :

- `src/lib/exercises/filters.ts` — l'état des filtres (`ExerciseFilterState`), lu de l'adresse par
  `parseExerciseFilters` (paramètres `FILTER_PARAMS` ; une valeur invalide est **ignorée**, jamais
  un 400 ; l'ancien `grades=` donne le niveau, `category=automatisme` la catégorie technique) et
  réécrit par `writeExerciseFilters` ; `searchNodes` (recherche par mots dans l'arbre, avec chemin),
  `examYearsOf` / `examCentresOf`. Année et centre ne se lisent que sous un type de source.
- `src/lib/server/exercises.ts` — `searchExerciseIds` appelle la fonction SQL `search_exercise_bank`
  (tout le tri en base, sous la RLS de l'appelant, détail dans
  [base-de-donnees.md](base-de-donnees.md)) ; `getExercises` (tous les exercices lisibles, sélecteur
  de fiche) et `getTeacherExercises` (`p_only_mine`) relisent ensuite les lignes de la page et les
  remettent dans l'ordre de la recherche. Une page au-delà de la fin (dernier exercice de la
  page supprimé, adresse périmée) relit le total sur la première page : la pagination reste.
- `src/lib/server/exercise-filter-options.ts` — les listes du panneau : arbre, thèmes non archivés
  par groupe, types de source, sujets d'examen (type, année, centre), classes actives.
- `ExerciseFiltersPanel.svelte`, `NodeFilterField.svelte` — le panneau, commun à la bibliothèque et
  au sélecteur de fiche (`ExerciseSelector.svelte`, qui a son propre champ de recherche,
  `showSearch={false}`, et ne montre pas « non rangées »).
- Sélecteur : filtres dans l'adresse **de la fiche** (à côté de `?version=`), relus à chaque
  ouverture dans `window.location` (`replaceState` ne met pas `page.url` à jour) ; `tags` et
  `non_rangees` y sont ignorés, faute de champ pour les montrer. `GET /api/exercises` ne valide en Zod
  que la pagination (400) ; `solution_md` est facultatif dans sa réponse, sinon un exercice sans
  correction ferait échouer toute la liste.

Règles : ET entre filtres ; Notion avec descendance, ET entre nœuds ; Thèmes OU dans un groupe, ET
entre groupes ; Niveau = possible au niveau choisi (lui ou un niveau d'avant, `grade_ancestors`),
exact en tête, « nouveau » = exact, `none` = aucun niveau affiché ; Source = type du sujet, sinon de
l'exercice, `none` = ni type, ni sujet, ni texte ; Correction `without` = une variante sans
`solution_md` (ni la sienne ni celle de `shared`) ; recherche = titre, source et `statement_md` de
la dernière version. « Pas encore donné à » (`not_given_to`, PR 6) cache les exercices de la
**version** de fiche distribuée à la classe (`active`, même programmée, ou `completed` ; ni `draft` ni
`cancelled` ; une exclusion de déclinaison n'y change rien), ceux d'une affectation active à la classe
et ceux publiés (ou à publication programmée) dans un de ses chapitres, même caché ; une classe
inconnue ou inactive est ignorée (`withKnownClass`). Tests : `tests/integration/exercices-filtres.test.ts`,
`src/lib/exercises/__tests__/filters.test.ts`, `ExerciseSelector-filtres.svelte.test.ts`,
`e2e/verifs/selecteur-exercices-filtres.spec.ts`. _Vérifié le 2026-12-22._

**Page publique** `(public)/exercice/[slug]` : cherche par jeton (`?token=`), puis par slug, puis
par identifiant si le paramètre est un UUID. Le jeton prime : valide mais pour un autre exercice
que celui de l'adresse (slug renommé depuis le lien, ou jeton d'un autre exercice), il redirige
(307, query gardée) vers `/exercice/<slug ou id>` de son exercice — un ancien lien marche encore et
l'adresse affichée n'est jamais trompeuse. Jeton invalide : l'exercice de l'adresse s'il est public,
sinon 403 (message du jeton) ou 404. Le 403 tombe **avant** la lecture du contenu
(`isPrivateExercise`) : l'élève qui n'a l'exercice que par une fiche lit sa ligne, pas sa version. `?variation=` et `?seed=` fixent le niveau de guidage et la
graine.
`noindex` partout **sauf** exercice public coché « Afficher sur Google » ouvert **sans** jeton.

**Page élève** `dashboard/student/exercises/[id]` (écran `StudentExerciseScreen.svelte`, chargement `server/student-exercise.ts`, partagés avec l'aperçu d'un modèle de chapitre, qui n'enregistre rien : [cours-et-chapitres.md](cours-et-chapitres.md)) : il n'y a plus de liste « Mes exercices »
(retirée le 2026-11-26 avec ses entrées, puis la route `/api/exercises/assigned` et sa fonction
de lecture). L'élève arrive sur un exercice par « Mon travail » ou par un chapitre
de cours (`?depuis=cours&chapitre=<uuid>`, `studentExerciseHref`), et « Quitter » l'y ramène
(`studentExerciseReturnHref`, « Mon travail » par défaut). « Mon travail » ne liste pas une
affectation `public` (`fetchExerciseItems`, `student-inbox.ts`) : elle n'ouvre rien. La page vérifie l'accès (`/api/exercises/[id]/access`), lit
l'affectation à montrer (note, échéance : celle de l'élève, sinon celle d'une de ses classes
actives, `pickStudentAssignment`), affiche l'exercice (`ExerciseDisplay mode="instance"`), enregistre une vue (`POST …/view`) et le
« terminé » (`POST`/`DELETE …/complete`, dans `exercise_completions`). Le « terminé » est
rattaché à l'affectation que le serveur retrouve lui-même (`completeExerciseForStudent`, même
`pickStudentAssignment`). La page « Donner » compte les élèves qui ont fini
(`get_assignment_completion_stats`) par exercice et élève ciblé, et non par affectation : un
« terminé » posé avant que l'exercice soit donné compte, et un élève qui a fini compte pour
chaque affectation qui le vise (la sienne et celle de sa classe). Affectation `public` : seuls
les marquages rattachés à elle. Une seule ligne de marquage par exercice et par élève
(contrainte `unique_student_completion`) : deux vues ou coches simultanées (deux onglets) ne
créent pas de doublon, la seconde relit la ligne et la met à jour (L193). Le rattachement
(`assignment_id`) ne peut viser qu'une affectation du même exercice qui vise l'élève (lui, une de
ses classes, ou publique) : le déclencheur `check_completion_assignment_targets_student` le
refuse sinon, quand le rattachement, l'exercice ou l'élève de la ligne change (L223).

## Partage par jeton

`POST /api/exercises/[id]/share` (auteur seulement) crée un jeton (`generateShareTokenString` :
16 caractères tirés par CSPRNG, sans `0 1 O o I i l`), expiration 7 / 30 / 90 jours à l'écran (l'API accepte 1 à 365) ou aucune, et rend
l'adresse `/exercice/<slug ou id>?token=…` (`buildShareUrl`). `GET` liste les jetons,
`DELETE …/share/[tokenId]` révoque (`is_active = false`, filtré sur l'exercice de l'adresse, avec
`.select()` sans `.single()` : 0 ligne — jeton inconnu, d'un autre exercice ou refus RLS → 404).
Le jeton n'ouvre que l'exercice auquel il appartient, à sa propre adresse (voir la page publique).
La page publique résout le jeton par la RPC ; une adresse à jeton n'est jamais indexée.

## Étiquettes

`src/lib/server/resource-tags.ts` est la **seule** source des étiquettes de toutes les ressources
étiquetables (`TAGGABLE_KINDS` : exercice, question, chapitre, fiche, exercice Python, figure
géométrique stockée `geometry_figure`…).
`syncResourceTags` remplace l'ensemble (résolution des noms, suppression, puis upsert) et **lève** en
cas d'échec ; si la résolution des noms échoue, les étiquettes en place ne sont pas touchées. À la
création, un échec d'étiquetage **supprime** la ligne qui vient d'être créée, pour qu'un nouvel essai
ne fasse pas de doublon : exercice, exercice Python, copie de fiche, et par `tagNewResourceOrUndo`
fiche, construction, presque-évaluation (une figure est gardée, `tagsSaved: false`) ; à la mise à jour,
la ligne reste modifiée et l'erreur remonte. `getExercise` / `getExerciseBySlug` rajoutent
`tags: string[]` à la ligne lue. `GET /api/tags` (lisible sans compte, `?kind=` place en tête les
étiquettes déjà utilisées sur ce type) ; `POST /api/tags` : prof ou admin.

Deux sélecteurs partagés vivent à la racine de `src/lib/components/` :

- **`TagBadgeSelector.svelte`** : étiquettes en badges ; lit et crée par `apiPath` (défaut
  `/api/tags`, seul catalogue depuis la fusion de `python_tags`), `kind` ne fait qu'ordonner.
  Appelants : `ExerciseForm` (exercices et exercices Python), `MetadataCards` et `worksheets/new`
  (fiches), pages `presques-evaluations` (prof et publique).
- **`GradeBadgeSelector.svelte`** : niveaux (`GradeCode`) en badges, fenêtre groupée primaire /
  collège / lycée ; `restrictTo` limite les niveaux proposés. Mêmes appelants, plus la liste des
  exercices, les modèles de chapitre (`contenu/templates`) et la liste admin des questions.

## Import, export, sauvegarde

`src/lib/server/exercise-import-export.ts` : export JSON **v2.0** (`exerciseToExportV2` : titre,
source, catégorie, format, étiquettes, « possible aussi en… » (`extra_grades`,
relu à l'import et à la restauration d'une sauvegarde admin, gardé en place s'il manque), case hors
programme (`off_programme`, sans la note du prof), `variations`, `shared`,
`generic_functions`, `resources`, `distribution_mode`, plus `statement_md` / `solution_md`
recopiés du premier niveau de guidage ; **pas** le slug, qui doit rester unique) ou Markdown ;
import JSON (v1.0 migré vers les variations, champs relus par Zod : noms de fonction, ressources
http(s), mode connu, format connu ; un ancien export en `automatisme` s'importe en `technique`) ou
Markdown. Doublon = même empreinte SHA-256 de `titre:énoncé` parmi
**tous** les exercices de l'importateur (lecture paginée par 1 000, ordonnée par `id`, énoncé de
leur **dernière** version) ; `on_duplicate` : `skip` (défaut), `replace`
(seulement son propre exercice), `create-copy` (titre suffixé « (copie) »). L'import ne porte ni
`is_public` ni `search_indexed` : un exercice importé naît privé. Versions (ADR 0044) : l'export
lit la dernière version ; un import crée la version 1 ; `replace` réécrit la dernière version, sur
place, avec la fiche d'identité dans la même écriture (tout ou rien).

`/api/admin/exercises/backup` (admin) : sauvegarde JSON ou SQL des tables d'exercices, restauration
avec mot de confirmation ; `backup-stats` compte les lignes. Lecture et écriture par le client
service, après la garde admin (`requireBackupAdmin`) : les exercices privés du prof y sont. Chaque exercice sauvegardé emporte
**toutes** ses versions (`versions`) ; une sauvegarde antérieure devient la version 1, ou une
nouvelle version d'un exercice qui en a déjà ; le format part avec l'exercice, et une sauvegarde
antérieure à la colonne laisse le format en place. Notions, thèmes, points du programme, sujet
d'examen et type de source partent et reviennent aussi (détail dans
[comptes-classes-ecoles.md](comptes-classes-ecoles.md)). Code : `src/lib/server/admin/exercise-backup.ts`. La page admin
propose aussi une sauvegarde complète en archive `.zip`, avec les images des énoncés
(`exercise-images`) : même JSON, images en plus, détail dans la même doc.

## Maîtrise

L'élève pose son auto-évaluation **depuis la fiche** (`ExerciseListItem`, `ExerciseModal`,
[fiches-et-pdf.md](fiches-et-pdf.md)) : `PUT /api/student/exercise-mastery/[exerciseId]` (élève
seulement, vérifie que l'exercice existe, upsert sur `student_id,exercise_id`) ; `GET
/api/student/exercise-mastery` rend toutes les siennes. Le prof la lit sur la page « Progression »
d'une affectation de fiche (`contenu/worksheets/[id]/assignments/[assignmentId]/progress`).
Libellés : « Non travaillé », « Maîtrisé », « À retravailler » (`MASTERY_LABELS`).

## Sens de `AB` (longueur ou produit) — lot 6

Deux majuscules collées dans une formule d'exercice (`~AB^2~`) se lisent selon les **thèmes** de
l'exercice, sans déclaration : `exerciseCapitalPairs(themes)` (`src/lib/questions/capital-pairs.ts`) —
un thème du groupe Matrices ou Graphes (`PRODUCT_THEME_GROUPS`, clés `matrices` et `graphes`) →
**produit**, sinon ou sans thème → **longueur**. Les thèmes viennent de la jointure
`EXERCISE_THEME_LINKS` (`src/lib/server/exercise-themes.ts`, `toThemeRefs`). Le sens est fourni aux
formules par `provideCapitalPairs` dans `ExerciseDisplay` (toutes ses pages), `ExerciseForm` (suit les
thèmes **cochés**, avant enregistrement) et la page `exercices/[id]` ; le PDF le reçoit par
`generateTypst({ capitalPairs })` ([ubumark.md](ubumark.md), [fiches-et-pdf.md](fiches-et-pdf.md)).
Journal : [longueurs-segments-progress.md](../archive/wip/longueurs-segments-progress.md).

## Pièges

- **Le contenu est dans `variations`**, pas dans des colonnes : lire par `getExerciseContentSafe`
  (rend des chaînes vides sans niveau de guidage) ; `getExerciseContent` lève.
- **Jointures en chaîne** : `exercise_tags` n'existe plus ; une jointure PostgREST qui la nommait
  passait le typecheck. Étiquettes : `fetchResourceTagNames` / `fetchTagNamesForResources`.
- **`get_student_exercises` rend des lignes**, pas des UUID : `toExerciseIds` vérifie à
  l'exécution (un cast `string[]` passait le typecheck).
- **« Afficher sur Google » exige « public »** (CHECK 23514) : `createExercise` refuse avec
  `SearchIndexedRequiresPublicError`, `updateExercise` écrit `search_indexed: false` dans la même
  requête quand l'exercice devient privé.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Points non vérifiés

- **`GET /api/exercises`** a un appelant (`ExerciseSelector`, éditeur de fiche) : gardée. Les
  routes `by-slug/[slug]`, `[id]/stats`, `[id]/export` et `ExerciseParameterizationEditor.svelte`
  n'existent plus (sans appelant).
