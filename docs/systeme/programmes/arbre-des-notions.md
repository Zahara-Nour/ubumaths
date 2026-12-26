---
rubrique: contenus
couvre:
  - 'supabase/migrations/*_arbre_des_notions.sql'
  - 'supabase/migrations/*_seed_classification_nodes.sql'
  - 'supabase/migrations/*_nettoyage_facettes_arbre.sql'
  - 'supabase/migrations/*_tags_modeles_points.sql'
  - 'supabase/migrations/*_scission_points_programme.sql'
  - 'supabase/migrations/*_tags_lot_2bis_*.sql'
  - 'supabase/migrations/*_lot_2bis_scissions.sql'
  - 'supabase/migrations/*_passe_lycee_*.sql'
  - 'supabase/migrations/*_passe_points_lycee.sql'
  - 'supabase/migrations/*_tags_lycee.sql'
verifie: 2026-12-20
---

## En clair

### Ce que ça fait

Tous les contenus de Chiphre (modèles de questions, exercices) sont rangés dans **un seul
classement mathématique**, le même du CP à la Terminale : **branche > notion > sous-notion**.
Par exemple « Fonctions > Second degré > Forme canonique ». 19 branches, 135 notions et 484 sous-notions (relevé en prod le 2026-12-20).

Les **programmes officiels** ne sont pas des classements à part. Le programme d'un niveau est la
liste de ses **points** : chaque phrase utile du BO (« Résoudre une équation du second degré »)
devient un point, posé sur la notion qui lui correspond.

Un contenu reçoit donc deux choses :

- **son rangement** (sa place dans l'arbre) : c'est ce que lit le filtre quand on cherche un
  modèle ou un exercice ;
- **ses points** (au plus un par programme pour un modèle de questions, plusieurs pour un
  exercice) : c'est ce que lisent la progression de l'élève, l'avancement du programme dans le
  cahier de texte et les statistiques du prof.

Un contenu rangé sans point est **hors programme** : il reste trouvable, et le prof peut le donner
à ses élèves comme les autres.

Pour chaque point, les **bornes** disent jusqu'où une question peut aller sans sortir du point (par
exemple, au CM1, l'écriture décimale d'une fraction usuelle se limite à 1/10 et 1/100 ; 1/2, 1/4 et
3/4 relèvent du CM2). Elles sont rangées par cycle et par
niveau du lycée, avec leur source : le BO, un document d'accompagnement, une lecture expliquée, ou
une décision de David.

### Comment s'en servir

**Le prof** lit les points dans la page **« Programme »** (choix du niveau ; vues liste, carte, et le
BO en PDF ou en texte), les pose en pastille dans ses séances du cahier de texte, et suit la page
**« Avancement »** (voir [Cours, chapitres et cahier de texte](../cours-et-chapitres.md)). Il range et
tague ses propres exercices.

**L'élève** ne voit pas l'arbre ; il voit sa progression par point.

**David, ou Claude pour lui** : l'arbre se change seulement par l'admin ; les tags des modèles en
masse, par une migration, après une page à cocher. Pour taguer un modèle, chaque variation doit
rester dans les bornes du point.

### Les décisions et pourquoi

- **Un arbre central, les programmes pointent dessus** (ADR 0019 du 2026-10-06, ADR 0020 du
  2026-10-07) : un seul classement évite de ranger dix fois la même notion, une fois par niveau ;
  il remplace les anciens « thèmes » et « objectifs » du programme, supprimés.
- **Une sous-notion découpe par contenu mathématique**, jamais par activité ou par outil : ce que
  l'élève fait, ce sont les points qui le disent.
- **Le BO ne s'invente pas** : aucun point n'est créé pour accueillir un modèle. Un modèle
  qu'aucun point ne décrit vraiment reste sans point pour ce programme.
- **Inclusion stricte** : un modèle n'est tagué sur un point que si toutes ses variations restent
  dans les bornes du point. Un modèle ne s'appauvrit pas pour coller au programme d'un autre
  niveau (2026-10-23).
- **Les règles sont tenues par la base** : un rangement ou un tag hors règle est refusé avec un
  message en français, quel que soit l'écran qui l'envoie.

### Ce qu'on pourrait améliorer

- **La couverture des programmes** a beaucoup monté : au 2026-12-20, presque tous les points ont
  au moins un modèle de questions (la Seconde, les maths complémentaires et la 3e en entier). Restent
  surtout les **maths expertes** (60 points sur 176), la **Terminale technologique** (73 sur 92) et la
  **1re technologique** (115 sur 143).
- **Qui peut taguer** : n'importe quel prof peut poser des points sur les modèles de questions et
  sur les exercices, pas seulement l'admin ou l'auteur. Voulu ou à restreindre ? À trancher
  (registre des écarts).
- **46 modèles valables pour un autre programme** que le leur restaient sans tag au 2026-10-24 pour celui-là
  (surtout en 1re technologique et en enseignement scientifique).
- **Une page pour gérer les modèles sans point** était annoncée le 2026-10-24 ; aucune page dédiée au 2026-12-20.

# L'arbre des notions et les points des programmes

> Versement du chantier « arbre des notions » (2026-10-06 → 2026-10-24) et de la passe lycée. Journaux
> archivés : [arbre-notions](../../archive/wip/arbre-notions-progress.md) (et son dossier
> [arbre-notions/](../../archive/wip/arbre-notions/)), [passe-lycee](../../archive/wip/passe-lycee-progress.md).
> Décisions : [ADR 0019](../../adr/0019-classement-branche-notion-sous-notion.md) (classement, amendé),
> [ADR 0020](../../adr/0020-arbre-central-programmes-pointeurs.md) (arbre central, points, tags) — **à lire avant
> de toucher à l'arbre, aux points ou aux tags**. Le code qui les affiche est décrit dans
> [cours-et-chapitres.md](../cours-et-chapitres.md) (programme, carte, avancement) et
> [questions.md](../questions.md) (fiche d'un modèle). Vérifié contre la base de production le 2026-10-24 ; revérifiée le 2026-12-20 (arbre, points, couverture,
> règles d'accès, tests ; la section « Points non vérifiés » garde son relevé du 2026-10-24).

## À quoi ça sert

Un seul classement, purement mathématique, pour tous les contenus et tous les niveaux : **branche > notion >
sous-notion** (termes : [CONTEXT.md](../../../CONTEXT.md)). Les programmes officiels ne sont pas des arbres à part :
un programme (un niveau scolaire) est un ensemble de **points** du BO, chacun posé sur un nœud de l'arbre.

- **Ranger** un contenu = lui donner son nœud (un seul pour un modèle de questions, un ou plusieurs pour un
  exercice). C'est ce que lit le filtre.
- **Taguer** un contenu = lui donner ses points (au plus un par programme pour un modèle, plusieurs pour un
  exercice). C'est ce que lisent la progression de l'élève, la couverture du cahier de texte et l'analytique.
- Un contenu rangé sans point est **hors programme** : il reste trouvable, assignable et jouable.

## Où sont les données

| Quoi                                                     | Où                                                                                         |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Les nœuds (source de vérité)                             | `classification_nodes` — 19 branches, 135 notions, 484 sous-notions actives ; 74 archivées |
| Les points des programmes                                | `curriculum_points` (`node_id` NOT NULL, `grade`, `code`, `display_order`, archivage)      |
| Rangement d'un modèle                                    | `question_templates.classification_node_id`                                                |
| Rangement d'un exercice                                  | `exercise_classifications`                                                                 |
| Tags                                                     | `question_template_points`, `exercise_curriculum_points`                                   |
| Automatismes (référence d'un point d'un autre programme) | `curriculum_point_automatismes`, parcours `grade_predecessors`                             |
| Bornes des points (« seulement »)                        | [bornes/](bornes/) — voir plus bas                                                         |
| PDF officiels                                            | `static/programmes/` (servis par le site)                                                  |

Points actifs en prod le 2026-12-20 (avec au moins un modèle tagué / total) : CP 78/84, CE1 103/107, CE2 93/97,
CM1 168/171, CM2 154/158, 6e 110/111, 5e 138/143, 4e 81/82, 3e 66/66, 2de 300/300, 1re spé 236/238, 1re ens.
sci. 64/64, 1re techno 115/143, Tle spé 319/326, Tle comp. 179/179, Tle exp. 60/176, Tle techno 73/92 (le
2026-10-24 : CP 12/84, 2de 36/292, Tle techno 1/92…).

`arbre-notions.json` (dossier archivé) est une **copie figée** de l'arbre .16 (2026-10-10), toujours égale à la base
à cette date-ci, mais plus tenue : la base fait foi. ⚠️ Aucun test ne la lit (les seeds ont leur copie sous
`tests/integration/fixtures/`).

## Règles en base

Toutes refusent par une exception en français (triggers, migrations `20261007120000`, `20261007230000`,
`20261013120000`) :

- **Forme de l'arbre** : une notion a une branche pour parent, une sous-notion une notion (trois niveaux au plus) ;
  le genre d'un nœud ne change pas ; pas de nœud actif sous un nœud archivé ; on n'archive pas un nœud qui a des
  enfants actifs.
- **Rangement** : un contenu se range sur une notion ou une sous-notion, jamais une branche ni un nœud archivé.
- **Tag** (« règle 1 ») : le point est sur le nœud du contenu ou sur la notion de ce nœud (pour un exercice : l'un
  de ses nœuds ou leur notion). Un contenu non rangé ne prend aucun point. Les gardes valent dans les deux sens :
  on ne déplace ni un modèle, ni un point, ni une sous-notion si un tag en sortait hors règle — retirer le tag
  d'abord.
- **Un modèle a au plus un point par programme.**
- **Automatismes** : une liste d'automatismes ne référence que des points du parcours du programme (niveaux
  antérieurs de la même voie), sans cycle de parcours.
- **Écriture** (policies relues en prod le 2026-12-20) : admin seul pour l'arbre ; prof ou admin
  (`is_teacher_or_admin()`) pour les points, les tags de modèles et les tags d'exercices, sans
  condition d'auteur (question ouverte : écart D62) ; l'auteur pour le rangement de ses exercices.
  **Lecture** : l'arbre et les points sont publics (anon compris) ; les tags d'un modèle publié se
  lisent par tous, anon compris ; les tags d'exercices, par prof ou admin seulement.

## Ranger et taguer : les conventions

Le détail est dans les ADR ; ce qui sert au quotidien :

- **Frontières de classement** : une consigne sur une équation → Algèbre, sur une fonction → Fonctions (second
  degré compris) ; un énoncé sur un vecteur → Vecteurs, sur des points, droites, cercles dans un repère →
  Géométrie repérée ; Arithmétique, Nombres complexes, Matrices, Graphes, Dénombrement, Logique, Ensembles sont des
  branches à part. Nombres et calculs est rangé par type de nombre, l'opération en notion ou sous-notion.
- **Une sous-notion découpe par contenu mathématique**, jamais par activité, registre ou outil (ADR 0020 § 3) :
  ce que l'élève fait, ce sont les points qui le disent.
- **Le BO est immuable** : aucun point n'est créé pour accueillir un modèle. Un modèle qu'aucun point ne décrit
  vraiment n'est pas tagué pour ce programme. Un point peut naître d'une ligne d'automatisme (point ⚙).
- **Un modèle ne s'appauvrit pas pour un autre programme** (2026-10-23) : s'il déborde les bornes du point d'un
  autre programme, il reste sans tag pour ce programme (voir `modeles-autre-programme.csv`, plus bas).
- **Scission** d'un point : seulement si elle donne au moins un point évaluable par un modèle, fidèle au BO, et
  pour toute la famille de points des autres années ; le premier garde son code. Une puce large reste un point
  entier (cochable). Un doublon du BO lui-même s'archive (seul cas : 3-002).
- **Inclusion stricte** : un modèle se tague sur un point quand **toutes** ses variations restent dans les bornes
  du point (dossier [bornes/](bornes/)). Sinon : retirer des variations, scinder le modèle, ou ne pas taguer —
  décision par verdict, validée par David sur une page à cocher, puis migration.
- Le `level` d'une question est une gradation **à l'intérieur** d'un point.

## Les bornes des points

[bornes/](bornes/) dit, point par point, **jusqu'où vont les questions** qu'on peut rattacher au point : la
référence pour écrire un modèle neuf ou vérifier un modèle existant.

- `cycle2.md`, `cycle3.md`, `cycle4.md` (+ `.json`) : primaire et collège, lus en prod le 2026-10-18 ;
  `questions.json` : les questions tranchées par David (force `décision`).
- `lycee/` : 2de, 1re spé, 1re ens. sci., 1re techno, Tle spé, comp., exp., techno (`*.md` + `*.json`,
  `points-lycee.csv` = les points lus) ; `questions-*.json` : décisions de David. Bornes du lycée établies sur le BO
  seul.
- Chaque borne a une **force** : `BO` (écrit dans le programme), `acc.` (document d'accompagnement compatible),
  `déduite` (lecture expliquée), `décision` (choix de David). Le BO prime ; un document plus ancien qui le contredit
  ne borne rien.
- `lycee/generateurs/` et `lycee/page/` : les scripts qui ont produit les fichiers. **Figés** : leurs chemins
  pointent l'ancien worktree `ubumaths-wt-passe-lycee`. Une borne se corrige dans le `.json` et le `.md`, ensemble.

Les codes de points cités par les bornes sont ceux de la base au jour du relevé ; une scission postérieure ajoute
des codes, elle n'en renomme pas.

## Comment étendre

- **Changer l'arbre** (créer, renommer, déplacer, archiver un nœud) : migration, avec question d'accès et tests
  d'intégration (CLAUDE.md § Base de données). Un nœud utilisé ne se supprime pas, il s'archive.
- **Taguer des modèles en masse** : la méthode qui a servi (relevé des modèles → verdicts par point en inclusion
  stricte → page à cocher → migration générée avec gardes tout ou rien et rollback) est décrite dans
  [METHODE.md](../../archive/wip/passe-lycee/METHODE.md) et la consigne
  [CONSIGNE.md](../../archive/wip/passe-lycee/analyse/CONSIGNE.md) de la passe lycée.
- **Pièges** : `supabase start` joue les migrations hors transaction (un `LOCK` seulement dans un bloc `do`) ; les
  points de test `TEST-SK-*` n'ont pas de grade, c'est voulu ; dans un worktree neuf, `svelte-kit sync` avant un
  script `tsx` ; `question:specs --file` convertit par `toQuestionTemplate`.

## Tests

Tests d'intégration sous `tests/integration/` : `seed-classification-nodes`, `seed-curriculum-points-*` (un par
programme), `schema-cible-points`, `scission-points-programme`, `tags-lot-2bis`, `lot-2bis-*`,
`rangements-modeles-exercices`. Leurs données sont des copies figées sous `tests/integration/fixtures/`.

## Écarts connus et suites

Les écarts de cette zone sont au [registre des écarts](../../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Points non vérifiés

État au 2026-10-24 (non refait le 2026-12-20, sauf la couverture), rien ne touche un élève :

- **Couverture faible** des programmes au 2026-10-24 ; au 2026-12-20, elle reste basse en Tle exp.
  (60/176), 1re techno (115/143) et Tle techno (73/92) (tableau plus haut). Points qui ont
  perdu leur seul exercice : 2-232, TSPE-432, TSPE-466, TSPE-596 notamment.
- **46 modèles valables pour un autre programme** que le leur, laissés sans tag (39 MODIFIER, 7 TAG_PAR_VARIATION ;
  25 en 1re techno, 18 en 1re ens. sci.) : [modeles-autre-programme.csv](../../archive/wip/arbre-notions/modeles-autre-programme.csv),
  plus `eae2ff6a` (1TECHNO-059). Aucun modèle n'est aujourd'hui de niveau 1re ens. sci. ni techno.
- **Modèles à vérifier** : 11 sans corrigé ; `c9d6c5db` attend une règle de correction ; termes nuls affichés dans
  des corrigés (`646b4cd3`, `93539700`, `f2cc01fc`) et défauts de rendu relevés à l'audit de #1646 (à relancer) ;
  specs rouges `27d77564`, `103cf8d9`, `e02fb162` ; `9a6087c5` (12 tirages sur 600 en échec, jamais examiné).
- **Laissés sans tag par décision** : QCM de cours et vrai/faux à 4 points ou plus ; `f8ccc8b6`, `a80a780f`,
  `318ea542`.

Chantiers à venir, annoncés le 2026-10-24 (non lancés), ni au registre ni dans l'index du tri :

1. ~~Page programme : y inclure les programmes officiels (PDF + transcription ubumark).~~ Fait :
   [transcriptions-du-bo.md](transcriptions-du-bo.md).
2. Page de gestion des questions non taguées.
3. Écriture des modèles qui complètent les programmes et les approfondissements.
4. Vérification des modèles actuels (corrections, rendu…) — reprend la liste « Modèles à vérifier ».
