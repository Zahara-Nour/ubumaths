---
name: series-chapitre
description: Composer les séries « Je vérifie que j'ai compris » d'un chapitre (Cours, Méthodes, Applications, Problèmes, Algorithmes, Bilan), du découpage en notions à leur publication dans les chapitres des classes, comme pour « Quantifier le hasard » en 1re spé. Utiliser quand David tape /series-chapitre, dit « fais les séries du chapitre X », « le bloc Je vérifie que j'ai compris pour le chapitre Y », « refais la démarche du chapitre de probabilités pour un autre chapitre ». Exige le niveau et le chapitre.
---

# Les séries « Je vérifie que j'ai compris » d'un chapitre

Modèle suivi : le chantier `bilan-chapitre`, qui a fait les 22 séries de « Quantifier le hasard - les
probabilités » en 1re spé ([journal](../../../docs/archive/wip/bilan-chapitre-progress.md)).
Ce que fait le code (bloc, rangement, maîtrise, tableau du prof) :
[cours-et-chapitres.md](../../../docs/systeme/cours-et-chapitres.md) § « Bloc « Je vérifie que j'ai compris » ».
Pour écrire des modèles, la démarche est celle de [`idees-rubrique`](../idees-rubrique/SKILL.md) § 2 bis à 5 et
de [couvrir-un-niveau.md](../../../docs/pratiques/couvrir-un-niveau.md). Ce skill ne les répète pas.

Je fais tout. Je ne m'arrête que pour les **quatre validations** de David (découpage, composition, phase 0
du lot, relecture) et pour les écritures en prod, qu'il lance lui-même.

## Règles fixées par David (2026-12-01), à ne pas rediscuter

- **Petites séries** : une notion × un type, **une dizaine de questions, ordre de grandeur et non limite ; pas de
  minimum** (David, 2026-12-05 : un minimum force à meubler avec des questions sans intérêt ; quelques questions de
  plus, bien choisies, valent mieux qu'un arrêt à 10). Une série de 2 ou 3 questions qui comptent vaut mieux
  qu'une série remplie. On n'écrit un modèle que s'il vérifie quelque chose que la série ne vérifie pas encore,
  après avoir lu **les variations** des modèles retenus : un modèle à 4 variations peut donner plusieurs questions
  différentes (`quantity` > 1, le tirage ne répète pas). Un **Bilan** par partie : au moins une
  question par notion, coupé en `Bilan 1`, `Bilan 2` au-delà de ~30 questions.
- **Un Bilan ne contient ni algorithme ni démonstration** (David, 2026-12-09) : aucun modèle des séries
  Algorithmes ou Démonstrations, ni aucun autre modèle qui demande de lire, compléter ou écrire un programme
  (Python, Blockly) ou de rédiger une démonstration du BO. Le script refuse un bilan qui reprend un modèle
  d'une série `algorithms` ou `proofs` du fichier ; les autres (modèle à code rangé ailleurs), c'est à moi de
  les écarter en composant le bilan. Une question de Cours ou de Méthodes qui *parle* d'une démarche
  (« démontrer qu'une suite est arithmétique : ranger les étapes », « seuil : par le calcul ou par un
  algorithme ? ») reste permise : elle ne demande ni programme ni démonstration.
- **Types**, dans cet ordre : Cours (`course`), Méthodes (`methods`), Démonstrations (`proofs`),
  Algorithmes (`algorithms`, Python ou Blockly), Applications (`applications`), Problèmes (`problems`),
  Bilan (`review`).
  - **Cours** : questions de cours (choix, vrai/faux, petite case, quelques cartes à retourner).
  - **Méthodes** : choisir la démarche **sans faire le calcul** (« On connaît P(A) et P_A(B). Que peut-on
    calculer ? »), en choix ou en étapes à ranger.
  - **Applications** : application directe. **Problèmes** : modéliser une situation en contexte.
  - **Démonstrations** : seulement celles que le BO du chapitre liste.
- **Intention** de chaque modèle neuf ([ADR 0057](../../../docs/adr/0057-intention-d-un-modele.md)) : dans ses
  `options`, `"intent"` = `"course"` (Cours), `"method"` (Méthodes), `"proof"` (Démonstrations), `"algorithm"`
  (Algorithmes) ; rien pour Applications et Problèmes. Plus jamais `"courseQuestion": true`.
- **Forme** imposée par le type (`FORME_PAR_TYPE`, le script la vérifie) : Cours → Flash-cards (`flash`) ;
  Bilan → Contrôle blanc (`interactive`) ; les autres → Saisie (`typing`).
- **Un seul chapitre** avec des **parties**, au besoin. Les séries se rattachent au **modèle de chapitre**,
  qui les diffuse dans tous les chapitres de classe qui lui sont liés.
- **Champs de chaque série** : type ; **notion** = la plus petite notion de l'arbre qui contient tout ce que
  couvre la série (une sous-notion → elle ; plusieurs sous-notions d'une notion → la notion ; rien de
  commun → aucune) ; **nom de groupe** (facultatif, quand le groupe n'est pas une notion de l'arbre) ;
  **partie** (facultative, vide → la notion de niveau notion).
  Depuis l'Exponentielle (David, 2026-12-12) : la notion d'une série = **le rangement de son groupe** dans le
  découpage validé (bilan : le nœud commun aux groupes de sa partie), même si un modèle emprunté est rangé
  ailleurs ; plus de série sans notion.
  Le nœud commun d'un bilan se **lit en base** (ancêtres de chaque nœud), jamais d'après les noms : « simplification »
  n'est pas sous « Arithmétique » mais sous « Nombres et calculs › Fractions » (2de, 2026-12-13).
- **Titre** : `<nom court du niveau> · <groupe> · <type>` ; bilan : `<nom court> · <partie> · Bilan`. Le nom
  court vient de `shortName` dans `src/lib/types/grades.ts` (« 1ère Spé », pas « 1re spé »).
  Un même groupe dans deux parties (« Terme général » des arithmétiques et des géométriques) donnerait deux
  titres identiques, que le script refuse : `<nom court> · <partie courte> · <groupe> · <type>` (Suites, 2026-12-05).
- **Approfondissements possibles** du BO (David, 2026-12-12) : une série à part par partie, de type Problèmes
  (ou Applications), nom de groupe « Pour aller plus loin », placée en fin de partie, **hors bilan** (le script ne
  le vérifie pas : c'est à moi de ne pas les mettre dans le bilan). Les « Exemples d'algorithme », rangés eux
  aussi en `approfondissement` dans l'arbre, vont dans la série Algorithmes comme avant.
  Titre : `<nom court> · <partie> · Pour aller plus loin · <type>` — le titre sans partie existe déjà dans un autre
  chapitre du niveau, et le script refuse un titre déjà en base (Dénombrement, 2026-12-13).
- On peut prendre des modèles **des années antérieures** s'ils conviennent. Un modèle peut aller dans
  plusieurs séries (sa maîtrise compte partout).

## 0. Prendre le chapitre

1. **Journal d'année** (`docs/wip/<niveau>-progress.md`, ex. `terminale-spe-progress.md`) : s'il existe, il
   fixe l'ordre des chapitres (section « Chapitres de l'année ») et la **répartition des points du programme**
   entre eux (reportée dans l'appli : les points reliés au modèle font foi, cf. § 1). Sans chapitre donné, prendre le premier non coché ; ne jamais redécider la répartition (une
   remarque sur elle se propose à David et se note dans ce journal).
   Pas de journal d'année pour le niveau : proposer d'abord `/chapitres-niveau <niveau>`.
   Sans niveau, ou sans chapitre et sans journal d'année : demander. Retrouver le **modèle de chapitre** en prod (MCP en lecture
   seule) : titre, id, chapitres de classe liés (`chapter_template_instantiations`, `is_detached = false`).
2. Vérifier qu'il n'est pas déjà fait : `ls scripts/series/chapitres/`, `ls docs/wip/*-progress.md`, et les
   séries typées déjà rattachées au modèle en prod.
3. Sujet = `series-<niveau>-<chapitre court>` (ex. `series-1spe-suites`, `series-tspe-suites` ; le nom est
   prévu dans le journal d'année quand il existe). Il nomme le worktree, le journal
   `docs/wip/<sujet>-progress.md` (bloc « Reprendre ici ») et la session.
4. Le découpage, l'inventaire et la composition se commitent dans le journal, directement sur `main`.
   On ouvre le worktree au premier fichier hors `docs/` (lot de modèles ou fichier des séries).

## 1. Découpage (validation 1)

- Les points du chapitre : ceux **reliés au modèle de chapitre** dans l'appli (`chapter_template_points`,
  ADR 0055 ; bloc « Points du programme » de la page du modèle), lus en prod (MCP en lecture seule) :
  `select p.code, p.name from chapter_template_points ctp join curriculum_points p on p.id = ctp.point_id
  where ctp.template_id = '<id>' order by p.display_order, p.code`. Modèle sans point relié : la
  répartition du journal d'année, sinon sa rubrique du BO, et proposer à David de les relier.
- Lire les points du chapitre dans le BO (`src/lib/server/programmes/transcriptions/`, points de l'arbre en
  prod) et le plan du modèle de chapitre.
- Proposer, sous forme de liste : **parties** → **groupes** (un groupe = ce qu'un élève révise d'un coup)
  → les **types** utiles pour chaque groupe, plus un bilan par partie. Pour chaque groupe, dire son
  **rangement** dans l'arbre (règle de la plus petite notion) et s'il lui faut un nom de groupe.
  Gabarit : le « Tableau final » du journal modèle (partie · groupe · rangement · types).
- Ne pas mettre partout tous les types. Pas de Méthodes là où il n'y a pas de démarche à choisir ;
  pas d'Algorithmes sans point du BO qui en parle.
- Attendre la validation. Une question sans réponse n'est pas tranchée.

- **Découpage et composition sur une seule page**, validés en une fois (validations 1 et 2 réunies) : essayé en
  Terminale spé, gardé (Dénombrement, 3e fractions : un seul « oui » de David pour les deux).

### Section « Préparation »

Chaque modèle de chapitre a une section « Préparation » : les prérequis des niveaux antérieurs (ex. les suites de
1re spé avant le chapitre de récurrence de Terminale). **Séries neuves, courtes, adaptées au chapitre** — jamais
les séries du niveau antérieur rattachées telles quelles (David, 2026-12-12) : on ne reprend que ce qui sert
le chapitre. Composées de modèles **publiés** du niveau antérieur ; les niveaux antérieurs ne sont pas encore
complets en modèles (David, 2026-12-12) : proposer ce qui existe, puis noter dans le journal d'année
(« Préparations à revoir ») les prérequis retenus et ceux qui manquent, pour y revenir.

Dans le fichier du chapitre (outil n° 121) : `"niveauxPreparation": ["1_SPE"]` au niveau du fichier, et pour
chaque série de Préparation `"section": "Préparation"`, **sans** type, notion, groupe ni partie (une série
typée irait au bloc « Je vérifie… ») ; `form` facultative, Saisie par défaut. `creer-series-chapitre.ts` la
range dans la section « Préparation » du modèle, à la suite, et refuse un modèle de chapitre qui n'a pas
cette section (ou en a deux). `niveauxPreparation` ne vaut que pour ces séries.

## 2. Inventaire des modèles existants

- En prod (lecture seule), **tous niveaux**, **publiés** seulement : modèles des points et des
  sous-notions du chapitre, et ceux des années antérieures qui couvrent les mêmes notions.
- Un tableau dans le journal : série → modèles existants (titre + 8 premiers caractères de l'id) → ce
  qui manque. Gabarit : « Inventaire des modèles existants » du journal modèle.
- Noter dans le tableau les modèles retenus **sans erreur prévue** (`pnpm question:specs --template <uuid>`
  l'avertit) : ils seront complétés dans le lot (§ 4).
- Il manque en général les **Cours** et **toutes les Méthodes**. Les Applications sont souvent couvertes.
- **Modèles du chapitre rangés sous un chapitre antérieur** (Exponentielle, 2026-12-12 : 10 modèles
  d'exponentielle laissés sous la Dérivation, absents de ses séries) : les relever dans l'inventaire et proposer
  à David de les **déplacer** sous le point du chapitre (l'élève les voit là où il les apprend). Le déplacement
  se fait par une migration **écrite à la main** (`migration-rangement.ts` refuse un modèle déjà rangé), sur le
  modèle de `questions_tcomp_0b` : ordre imposé par les triggers (tag retiré → nœud → tag posé), pas de « tout
  ou rien » (la base locale n'a pas tous les modèles de la prod), chaque point retiré garde ≥ 2 modèles. Question
  d'accès, test rouge sans la migration, `security-auditor`, puis `db:migrate` selon les 4 conditions de `CLAUDE.md`.

## 3. Composition (validation 2)

- Page à cocher **par série** : `scripts/questions/page-a-cocher.ts` sur les modèles retenus, puis
  réarrangée par série (script jetable, dans le scratchpad). Publiée en artefact.
- Mes recommandations, écrites dans la page et dans le journal :
  - chaque bilan relu modèle par modèle : aucun programme, aucune démonstration (règle ci-dessus) ;
  - deux modèles qui se ressemblent ne sont pas forcément des doublons : « faire tourner un programme »
    puis « l'écrire » forment une progression, et on garde les deux ;
  - un « À savoir » à choix ou à phrase ↔ notation va en **Cours**, pas en Applications ;
  - une série nettement plus longue qu'une dizaine de questions : dire pourquoi chaque question en plus vaut sa
    place, ou proposer de la couper, sans le faire d'office ;
  - la liste des modèles **à écrire**, série par série.
- Attendre la validation.

## 4. Lot des modèles manquants (validation 3, puis relecture)

Phase 0 du lot : une ligne par modèle (ce qu'il demande, forme, **un point**), par série, comme la
section « Lot des modèles : phase 0 » du journal modèle. Ensuite, la démarche d'`idees-rubrique` § 2 bis
à 5 : gros lot, simulation, essai en base locale, brouillons créés en prod par David (**chemin absolu du
worktree** dans `--dir`), migration de rangement, relecture dans `/dev/modeles`, publication par David.

**Énoncés et consignes** (David, 2026-12-15) : règles de
[enonces-redaction.md](../../../docs/pratiques/enonces-redaction.md), à annoncer dans la phase 0 du lot :
phrase à trou au lieu d'une question ; consigne courte à l'impératif avec un point, prise dans la **liste fermée
des consignes communes** et mise en `exerciseInstruction` (l'énoncé ne garde que la formule) ; équations :
`Résous.` (ℝ implicite), case `x = ?` au collège, `S = ?` (une case, `answerKind: 'intervalles'`) dès la Seconde.
Un modèle publié repris dans une série qui ne les suit pas est corrigé par le lot de reprise du chantier
`corrections-modeles`, pas dans le lot du chapitre.

**Erreurs prévues, sur chaque modèle de la série** (David, 2026-12-13) :

- **Modèle neuf** : trois erreurs prévues par case (jusqu'à cinq), de vraies erreurs d'élèves, avec leur message
  ([couvrir-un-niveau.md](../../../docs/pratiques/couvrir-un-niveau.md) § 5). Les annoncer dans la phase 0 du lot.
- **Modèle publié repris dans une série** et qui n'en a pas : le compléter dans le même lot
  (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par David), en le disant dans la
  phase 0. Les relever dès l'inventaire (§ 2).
- `pnpm question:specs` le dit : « Avertissement : aucune erreur prévue : variation 1 (case 1)… ». Le lot part
  sans cet avertissement, ou le journal dit pour chaque modèle pourquoi il reste (case où aucune erreur d'élève
  ne se prévoit).

Pièges propres à ces modèles :

- **Le point impose le niveau** : `migration-rangement.ts` refuse un point qui n'est pas d'un niveau du
  modèle (niveaux lus **en base**). Un cours de 2de rangé sous un point de 2de → modèle **de 2de seul**
  (`grades: ['2']`), et la série de 1re spé le prend quand même. Le dire en phase 0.
- **Titre d'un brouillon déjà en prod** : `create-questions --mettre-a-jour` refuse tout titre changé ; un
  renommage se fait dans la page admin du modèle, par David. Un titre neuf identique à un modèle de la prod est
  refusé aussi : le choisir distinct dès le lot.
- **`courseCard` vaut pour tout le modèle** et le rend non évaluable : une carte « énonce la définition »
  est un **modèle à part**, jamais une variation d'un modèle de questions.
- Méthodes : un choix multiple incomplet est jugé « forme non optimale », pas faux. Le vérifier dans
  l'aperçu, ou passer à un choix simple.
- Variable `e` interdite (Euler). Messages d'erreur prévus sans `P(A)` ni `E(Y)` bruts : ils sont
  réécrits à la résolution (`f(x)` → `f\left( x \right)`, `2x` → `2 x`, `q=5` → `q = 5`) : recopier dans la spec
  le message « obtenu » que donne `question:specs` (Dérivation, 2026-12-11).
- Spec d'une forme refusée : `status: 'bad_form'` **et** `constraintViolations: ['form']`, sinon « attendu
  bad_form, obtenu bad_form » reste rouge ; et la consigne dit la forme attendue (« sous la forme d'un quotient »).
- Essai local du fichier des séries : les modèles neufs y sont des **brouillons** (ids locaux) → les publier en
  local (SQL, base locale seulement) avant l'essai ; modèle de chapitre d'essai = `chapter_templates` +
  `class_chapters` + `chapter_template_instantiations` ; rattachements dans `chapter_series`. La section
  « Préparation » du chapitre de classe d'essai doit porter `source_id` = celle du modèle, sinon le script dit les
  séries « absentes du chapitre (diffusion ratée) » (3e fractions, 2026-12-13). Une série que la copie locale vide
  (modèles absents en local) s'ôte de la copie.
- Bloc ```python : jamais `{{eval:…}}` dedans (il rend du LaTeX dans le code), écrire `0.{{p}}`.
- `pnpm -s tsx` est refusé ici : écrire `pnpm tsx …` (de même `pnpm question:specs`, sans `-s` : dans une boucle
  qui grepe la sortie, le refus passe pour un « OK » ; lire le code de sortie).
- Aperçu d'un brouillon local avec `pnpm voir` : la page prof (`/dashboard/teacher/contenu/templates/<id>/apercu`)
  rend 404 sur un brouillon ; prendre `/dashboard/admin/questions/<id>/preview --compte admin` (Puissances, 2026-12-13).
- Essai local avec `--modeles-par-titre` : un titre partagé avec un modèle d'un autre niveau (« Puissances : bases
  cachées », 2de et 3e) désigne en local celui qui existe, refusé pour son niveau ; l'ôter de la copie, la prod
  vérifie les vrais ids.
- Copie d'essai local : le schéma exige `modeleDeChapitre.id` et chaque `templateId` ; **garder les ids de prod**
  (un id absent de la base locale est cherché par son titre avec `--modeles-par-titre`), n'ôter que `base` et les
  ids de série. Base locale en retard sur la prod : modèles publiés en prod mais brouillons en local → les publier
  en local (SQL) ; modèles absents → les ôter de la copie (Continuité de Tle comp., 2026-12-13).
- `cleanCoefficients` ne nettoie pas l'intérieur d'un `\begin{cases}` (« 1x ») : écarter ±1 des tirages ou
  écrire les signes avec des `{{if}}`.
- Tableau de valeurs de plus de 4 colonnes : sur petit téléphone, le changement de signe sort de l'écran.
  Tableau **vertical** (`| x | f(x) |`, une ligne par valeur), vérifié par `pnpm voir --petit`.
- Générateur Python : `r'…\'…'` garde la barre oblique, que l'élève voit (« l\'écart ») ; retirer `\'` à
  l'écriture (32 modèles publiés l'ont, écart V282 ; Tle comp., 2026-12-13). `{{eval:…;d}}` met la virgule dans
  l'énoncé mais rend « 0.8 » dans un message d'erreur prévu : y écrire le nombre sans `eval`.
- Essai local d'un niveau sans classe locale (Tle comp.) : modèle de chapitre « (essai) » aux bons `grades`, lié
  à un chapitre créé dans une classe d'un autre niveau, plus sa section « Préparation » (`chapter_sections`,
  `template_id`) ; la capture montre alors deux « Préparation » (celle semée par trigger), sans importance.
- `publier-lot --publier` (écriture de contenu en prod) : toujours lancé par David, lui donner la commande `!`.
  `db:migrate` : Claude le lance, selon les 4 conditions de `CLAUDE.md`.
- **Relecture des brouillons** : `creer-serie.ts` refuse un modèle non publié, donc pas de série de relecture
  avant la publication. Adresse : `/dev/modeles?noeud=<niveau>&statut=draft` (tous les brouillons du niveau ;
  nommer à David ceux d'autres chantiers) (Second degré, 2026-12-12).
- **Générateur Python** : dans une chaîne brute `r"…"`, `\n\n` reste littéral (deux caractères) ; convertir en vrais
  sauts de ligne avant d'écrire le JSON (fonction `sauts()` de `docs/wip/questions/series-1spe-second-degre.py`).
- **Essai local avec Préparation** : un lien modèle → chapitre posé à la main en SQL
  (`chapter_template_instantiations`) ne recopie pas les sections du modèle (l'appli le fait) ; poser dans le
  chapitre d'essai une section « Préparation » de `source_id` = la section du modèle, sinon les séries de
  Préparation tombent en « Non classé ». Section du modèle : `chapter_sections` avec `template_id`.
  Un `class_chapters` inséré à la main reçoit déjà ses six sections par défaut : poser `source_id` sur sa
  « Préparation » au lieu d'insérer des sections (sinon la page les montre en double ; Limites, 2026-12-13).
  Modèle « (essai) » neuf, créé en SQL : il n'a pas de section « Préparation ». L'insérer (`template_id`) **après** le
  lien : un trigger la recopie dans le chapitre lié, avec `source_id` ; ôter alors la « Préparation » par défaut du
  chapitre d'essai (poser `source_id` sur elle heurte `chapter_sections_un_lien_par_chapitre`) (6e décimaux, 2026-12-13).
- **Groupe sans nom de groupe** (le groupe est le nœud) : la page montre le nom du nœud, en minuscule
  (« droite graduée ») entre des groupes nommés. Donner le nom du découpage (`group_name`), rangement inchangé, et le
  dire à David (6e décimaux, 2026-12-13).
- Expression acceptée sous toute forme (aire développée ou factorisée) : `options.constraints.form: 'off'`, sinon
  `question:specs` rend `bad_form` (Notion de fonction, 2026-12-13).
- Étapes de correction : pas de « 1. », « 2. » en tête, l'appli les numérote déjà (« 1. 1. » à l'écran).
- Courbe lue sur petit téléphone : grille au pas 1 jusqu'à 28 illisible ; pas plus large (`grille: 1 ; 4`) et valeurs
  tirées sur les lignes de la grille.
- PR de la migration de rangement : la garde `docs:check-a-jour` demande `Doc-inchangée: <raison>` dans le commit
  (`docs/systeme/base-de-donnees.md` couvre les migrations). `pnpm prevenir` refuse plus de 80 caractères.
- Pas de `psql` sur le Mac mini : SQL local par `docker exec -i supabase_db_ubumaths psql -U postgres -Atc "…"`.
  Dans une boucle `while read`, **sans** `-i` : `docker exec -i` avale l'entrée et la boucle s'arrête après la
  première ligne, en silence (Information chiffrée 2de, 2026-12-13).
- `git merge origin/main` dans le worktree : commitlint refuse le message par défaut (« Merge … ») et la fusion
  reste en suspens (le commit suivant l'emporte) ; écrire `git merge -m "chore: fusion de origin/main"`.
- **Modèle partagé entre une série et la série Algorithmes** par ses variations (une variation en Python, les autres
  non) : `creer-series-chapitre` le refuse dans le bilan de la partie. L'écarter du bilan dès la composition (Loi
  binomiale de Tle comp., 2026-12-13 : `bacd052e`, bilan passé de 27 à 26 questions).
- Essai local : un modèle emprunté peut avoir en local des **niveaux en retard** sur la prod (« niveau T_TECHNO, pas
  T_COMP… ») ; ajouter le niveau en local par SQL (`array_append(grades, …)`), base locale seulement.
- **Erreurs prévues de beaucoup de modèles publiés** (44 en Tle comp.) : un générateur par partie, confié à un agent
  par partie (`pedagogy-expert`, même dossier de sortie, ids disjoints) ; puis un contrôle par script que seuls
  `expectedErrors` et les specs ajoutées changent, avant la simulation d'`update-published-questions`. Les titres
  recopiés en commentaire dans `LOTS` peuvent porter une espace insécable : le lint du pre-push la refuse.
- Page à cocher (`page-a-cocher.ts`) : elle ne dessine pas `vecteurs:` ni `droites:` du bloc solide, que l'appli
  dessine ; vérifier ces figures dans l'aperçu admin (Vecteurs de l'espace, 2026-12-13).
- Fraction attendue (`{{eval:1/2}}`) : `0,5` est refusé en « mauvaise forme » sans `acceptDecimal: true` sur la case.
- `\textcolor` hors `$` est refusé par `question:specs` : écrire `$\textcolor{…}{\text{mot}}$`.
- Après un commit, `git status` montre `MM` sur un de mes fichiers : index laissé par lint-staged → `git add` du
  fichier (ou `git restore --staged`), jamais le laisser.
- Type de commit `data` refusé par commitlint : le fichier des séries se commite en `feat(series): …`.
- `db:migrate` de la migration de rangement refusé (« inserted before ») quand une migration d'une autre session,
  plus ancienne, est en attente : stop, puis David lance `pnpm exec supabase db push --include-all --dry-run`
  (vérifier qu'il ne pousse que des migrations mergées), puis sans `--dry-run` ; prévenir l'autre session (2de
  calcul, 2026-12-13).
- `update-published-questions.ts` : la liste des lots et son commentaire d'usage changent dans chaque chantier ; un
  conflit avec `main` s'y résout en gardant **tous** les lots, puis simulation du lot pour vérifier le fichier. Ne pas
  le retoucher par `sed 'N;…;P;D'` (BSD) : il perd la dernière ligne du fichier.
- commitlint limite aussi les **lignes du corps** à 100 caractères, pas seulement l'en-tête.
- Essai local : le lien modèle → chapitre (`chapter_template_instantiations`) doit être posé **avant** le `source_id`
  de la section « Préparation » du chapitre, sinon le trigger `modele_lien_garde` refuse (Produit scalaire, 2026-12-13).
- Message d'erreur prévu qui contient une exponentielle seule (`$e^{x}$`, `$x = e^{X}$`) : `question:specs` le réécrit
  avec `\exponentialE` et la spec reste rouge ; l'écrire en mots (« l'exponentielle de $x$ ») (Logarithme de Tle spé,
  2026-12-13). Total de questions d'une composition : le calculer par script, jamais à la main (198 annoncé, 199 réels).
- `question:specs --template <uuid>` (modèle lu en prod) sort en **code 1** « NON importable » à cause des clés `created_at`,
  `updated_at`, `created_by` : sans importance pour l'inventaire, lire les lignes `Specs`, `Tirages` et `Avertissement`
  (Convexité de Tle comp., 2026-12-14).
- Chapitre déjà fait dans un niveau voisin (Convexité de Tle spé → Tle comp.) : partir de son fichier de séries, retirer ce
  que le BO du niveau n'a pas, revoir les variations écartées (ln gardé quand il vient plus tôt dans l'année) ; souvent
  aucun modèle à écrire, et le chantier se fait sans lot ni migration (Convexité de Tle comp., 2026-12-14).
- Réponse attendue de 5 chiffres ou plus (15 000√3) : jugée « forme non optimale » (espace des milliers) ; choisir des
  données qui la gardent sous 10 000.
- Fraction attendue dont le décimal exact a 6 chiffres après la virgule (1/64 = 0,015625 ; 0,135375) : la bonne
  réponse rendue par `frac()` est jugée « forme non optimale » ; restreindre les tirages aux décimaux courts
  (QCM à 3 ou 5 réponses, taux de 10 ou 20 %) et le sonder dans `question:specs` (Indépendance de 1re G, 2026-12-17).

- Journal du chantier dans le dépôt principal : `git pull --rebase` **avant** de l'éditer. Édité sur un `main` en
  retard, il se bloque lui-même : le pre-commit refuse le commit (`main` en retard) et le pull refuse le fichier
  modifié ; le fichier bloque aussi le pull des autres sessions (Opérations 6e, 2026-12-13).
- `pr:merger` lancé juste après le push d'une fusion de `main` peut lire l'ancien commit et dire « en conflit avec
  main » : vérifier `gh pr view <n> --json headRefOid,mergeable`, puis relancer (Division 6e, 2026-12-13).
- Migration de rangement ajoutée à la PR du lot : le pre-push la refuse (`docs:check-a-jour` réclame
  `docs/systeme/base-de-donnees.md`) ; un commit porte `Doc-inchangée: migration de données générée, aucun schéma ni
  code changé.` (ligne ≤ 100 caractères, commitlint) (Calcul intégral de Tle spé, 2026-12-15).
- Migration de rangement mergée : la lire dans `migration list --linked` **avant** de demander `db:migrate` ; le
  `db:migrate` d'une autre session a pu l'appliquer déjà (Division 6e, 2026-12-13). Vérifier alors le rangement en prod.
- Commande `update-published-questions --publier` donnée avec le chemin du **worktree de rangement** : `pr:merger` retire
  ce worktree au merge, et la commande ne marche plus si David ne l'a pas encore lancée. Le lot est sur `main` depuis
  la PR du lot : la donner depuis le dépôt principal (`pnpm tsx scripts/update-published-questions.ts --lot …`)
  (Vecteurs 2de, 2026-12-14).
  Lot **pas encore sur `main`** : le chemin absolu du script ne suffit pas, il lit le dossier du lot en relatif
  (`ENOENT … 6e-series-…-erreurs/…json`, rien d'écrit) ; donner `cd <worktree> && pnpm tsx scripts/update-published-questions.ts
  --lot … --publier` (Proportionnalité 6e, 2026-12-14).
- `pnpm voir` de la page du chapitre côté prof sur iPhone : image coupée à 6000 px, le bas du bloc (bilans) n'y est
  pas ; ajouter `--ordi` pour voir la fin du bloc et le tableau du prof (Vecteurs 2de, 2026-12-14).
- CI rouge sur des tests d'outillage hors sujet (`pr-merger`, `bilan-machine`, `series-chapitre`) en « Test timed out
  in 5000ms » : runner chargé ; relancer le job (`gh run rerun <id> --failed`), puis `pr:merger` (Opérations 6e).
- **Case choix ou vrai/faux écrite par l'auteur : pas d'erreur prévue** (le générateur la refuse : « une erreur prévue
  ne va que dans une case à écriture mathématique ordinaire… » ; `expectedErrorOfChoice` ne sert qu'au QCM tiré des
  erreurs prévues ; outil n° 124). Ne pas promettre en phase 0 « un message par mauvaise option » : le piège de chaque
  option va dans la correction (Produit scalaire de Tle spé, 2026-12-14).
- Erreurs prévues de modèles publiés à coordonnées tirées : beaucoup de candidates égalent la bonne réponse sur un tirage
  (produit scalaire nul, longueur 1, coordonnée nulle, triangle isocèle). Les faire parcourir sur les tirages par
  script (l'agent du Produit scalaire : 120 000 à 400 000 tirages par erreur) ; il reste parfois une erreur, ou aucune
  (avertissement gardé, raison au journal), jamais une erreur qui coïncide.
- Réponse attendue écrite en calcul sans `{{eval:…}}` (`r*a`) : la bonne réponse est rouge ; `a` seul passe sans bruit
  (une coquille de nom de variable aussi). Tout entourer de `{{eval:…}}`. Le juge réécrit aussi les messages courts
  (`$|t|$` → `$\left| t \right|$`, `$x=-3$` → `$x = -3$`).
- Total de questions annoncé à la composition : le reprendre du **générateur du fichier des séries** (il fait foi), pas
  de la page à cocher ni d'un compte à part (Loi binomiale de Tle spé, 2026-12-14 : 199 annoncé, 198 réels ; même
  écart, dans l'autre sens, au Logarithme).
- Essai local : la base locale peut déjà avoir le **vrai** modèle de chapitre (même id que la prod, avec sa section
  « Préparation ») ; alors pas de modèle « (essai) » : un `class_chapters` dans la classe locale du niveau, le lien
  (`chapter_template_instantiations`), puis `source_id` de sa « Préparation » = celle du modèle, et
  `--modele-de-chapitre <id de prod>` (Loi binomiale de Tle spé, 2026-12-14).
- Choix d'un problème qui compare deux situations : nommer les situations dans les options (« le jeu A », « Ana »),
  pas recopier leurs données (« 2 succès sur 4 avec p = 0,6 ») ; vu dans l'aperçu (Loi binomiale de Tle spé).
- `pr:merger` de la PR du lot retire le worktree : le fichier des séries se fait dans un worktree neuf
  (`<sujet>-fichier`) ; préparer son générateur et l'essayer en local (ids locaux) avant, dans le worktree du lot.
- `pnpm question:specs` n'a pas de `--dir` (code 1) : le lancer fichier par fichier (`--file`), en lisant chaque code
  de sortie (Équations de l'espace, 2026-12-14).
- Titre d'un modèle neuf identique à un modèle d'un autre chapitre (« Cours : vrai ou faux… ») : la simulation de
  `create-questions` le refuse ; greper les titres en prod dès la phase 0.
- Le bloc solide n'a pas de tétraèdre trirectangle (`pyramide triangle` est régulière) : sommets sur les axes →
  problème sans figure, ou dans un cube.
- Page du chapitre côté prof pour `pnpm voir` : `/dashboard/teacher/cours/<classId>/<chapterId> --compte prof --ordi`
  (chapitre d'essai local) ; le bloc « Je vérifie… » et le tableau du prof sont en bas (Sinus et cosinus, 2026-12-14).
- Un même modèle **deux fois dans une série** (deux items aux variations différentes) est refusé par le schéma
  (« modèle … présent deux fois »), Préparation comprise : le prévoir dès la composition, en un seul item à
  `quantity` > 1 sur l'union des variations (Équations de 3e, 2026-12-14 : `779ee55a` ×2 sur v0–v2).
- Jamais de `| head` derrière une commande d'écriture (`--publier`, même en local) : SIGPIPE peut l'arrêter au milieu ;
  rediriger dans un fichier du scratchpad.
- Un modèle **sans programme** rangé dans la série Algorithmes (Euler à la main, « Exemple d'algorithme » du BO) est
  refusé lui aussi dans le bilan, même validé là en composition : `creer-series-chapitre` regarde la série, pas le
  modèle. Le mettre dans une seule des deux dès la composition (Primitives de Tle comp., 2026-12-14 : bilan 14 → 13).
- Titre de groupe déjà pris par un autre chapitre du niveau (« Modéliser une évolution · Problèmes », suites et
  équations différentielles) : la simulation refuse le titre. Greper les `title` de
  `scripts/series/chapitres/<GRADE>-*.json` dès la composition ; partie dans le titre
  (`<nom court> · <partie> · <groupe> · <type>`).
- Une erreur prévue ne dépasse pas **500 caractères** : une réponse longue à `{{if}}` (coefficients ±1 d'une
  exponentielle) est refusée ; l'écrire sans les `{{if}}` de coefficient quand les tirages excluent ±1 (Équations
  différentielles de Tle spé, 2026-12-14, `e02fb162`). Une garde `{{if:…|erreur}}` sans branche « sinon » est jugée
  « empty » : hors garde, reprendre la valeur d'une erreur précédente (doublon inerte, comme `3dbc5a7b`).
- Chapitre fait dans un niveau voisin qui en couvre **moins** (Tle comp. → Tle spé) : emprunter ses modèles neufs
  (`niveauxAcceptes`), écarter les variations fausses dans le niveau plus avancé (« (x + 1)², on développe » est
  u′u² en Tle spé), et n'écrire que ce que le BO ajoute (Équations différentielles, 2026-12-14 : 7 neufs).

- Erreur prévue qui égale la bonne réponse sur certains tirages : la garder par un `{{if}}` qui la remplace par une autre
  vraie erreur (le message accepte aussi `{{if}}`) ; la condition refuse `||` : écrire un produit (`a*(a+b)==0`)
  (Intégration de Tle comp., 2026-12-14). Lot d'erreurs généré dans le worktree : après chaque commit, l'index laissé
  par lint-staged montre `MM` sur les JSON → `git restore --staged <dossier>`.

- `pnpm prevenir geste "…"` refuse une phrase qui contient un chemin ou une adresse (`/dev/modeles`, « la
  notification passe par un service extérieur ») : écrire le geste en mots (« relire les 17 brouillons… ») et donner
  l'adresse dans le message (Statistiques 2de, 2026-12-15).
- Phase 0 : le point d'un modèle doit être **sur son nœud ou sur la notion de ce nœud** (`curriculum_points.node_id`),
  sinon `migration-rangement.ts` refuse tout le lot. Un problème de loi uniforme n'a pas « calculer des probabilités »
  (point rangé sous « densité et aire ») mais la répartition de sa loi ; une simulation par random() se range sous le
  nœud de son point (« simulation »), la série gardant la notion de son groupe. Lire `node_id` des points dès la phase 0
  (Lois à densité de Tle comp., 2026-12-15 : 3 rangements sur 13 refusés après la création des brouillons ;
  Périmètres et aires 6e, même jour : 19 sur 30, nœud = la notion quand le point est sur une sous-notion).
- Générateur relancé sur un dossier où l'essai local a écrit des ids : il **garde l'id** du fichier existant (un id
  local) ; retirer la ligne `"id"` des fichiers avant la PR du lot, sinon `create-questions` cherche ces ids en prod.
- Erreurs prévues d'un modèle neuf : vérifier aussi, sur tous les tirages, que **deux erreurs d'une même case** ne
  tombent pas sur le même nombre (« total ÷ (n − 1) » = « total ÷ 2 » pour n = 3) ; `question:specs` ne le voit pas.
  La phase 0 donne souvent les erreurs d'une seule case : les écrire pour chaque case (Schémas en barre 6e, 2026-12-15).
- Total de la composition qui compte les cartes de cours pour 0 : le fichier des séries les compte comme items
  (149 questions + 5 cartes = 154 items, Périmètres et aires 6e) ; le dire, ce n'est pas un écart.
- Commande d'écriture donnée à David : une ligne **collée** qui commence par `!` arrive comme un message, rien ne
  s'exécute. Lui dire de taper `!` à la main, puis de coller la commande sans `!` ; vérifier ensuite l'effet (ids dans
  les fichiers, lignes en prod) avant d'enchaîner (Fonctions affines 3e, 2026-12-15).
- `migration-rangement.ts --nom` préfixe déjà `questions_` : `--nom 3_series_<chapitre>`, sinon le fichier s'appelle
  `…_questions_questions_…`.
- Test d'une migration de déplacement écrite à la main : le décor « modèle déjà rangé ailleurs » est refusé par le
  trigger des points (l'ancien tag n'est pas sur le nouveau nœud) ; déplacer sous `set local session_replication_role
  = replica`, comme le décor « tag posé depuis le relevé ».
- `db push --include-all` (migration plus ancienne que la dernière en prod) : la simulation `--dry-run` ne vaut qu'à
  l'instant ; une migration d'une autre session mergée entre-temps part avec la nôtre (Loi des grands nombres,
  2026-12-15 : un contenu publié d'un autre chantier). Relancer la simulation juste avant de donner la commande, et après
  le push lire la liste appliquée : une migration en plus → vérifier dans son journal que son code est en production,
  et prévenir sa session.
- Contrôle de CI rouge « Garde SECURITY DEFINER » par `address already in use` (port 54322 du runner) : panne du runner.
  `gh run rerun --failed` est refusé tant que le run tourne ; attendre sa fin (boucle sur `gh run view --json status`),
  relancer, puis `pr:merger`.
- Carte de cours vue par `pnpm voir` (WebKit) : le verso s'affiche en miroir par-dessus le recto ; `--chrome` montre le
  recto, juste. Capture, pas défaut (le composant a `-webkit-backface-visibility`).

- `db:migrate` quand le dépôt principal est occupé par une autre session (en retard sur `origin/main`, index non vide :
  il ne voit pas la migration mergée) : worktree détaché sur `origin/main` (`git worktree add --detach …`), y copier
  `.env` **et les fichiers de `supabase/.temp/`** (sinon `ProjectRefNotLinkedError`), `supabase db push --dry-run`
  pour lister ce qui part, puis `db:migrate` par David depuis ce worktree ; le journal se pousse de là (`git push
  origin HEAD:main`, docs seuls) (Triangles 6e, 2026-12-15).
- `migration-rangement.ts` n'a pas de mode simulation : chaque appel écrit une migration neuve (horodatage neuf). Un
  second appel « pour voir » laisse deux migrations identiques ; n'en garder qu'une avant le commit (Durées 6e,
  2026-12-15). Variable `i` refusée comme `e` (« Complex numbers not supported ») : la renommer.
- Port 5177 pris par le serveur d'une autre session : `pnpm voir` le refuse (« serveur d'un autre dossier ») ; prendre
  le premier port libre (`lsof -ti tcp:N`), sans toucher au serveur des autres.
- Essai local quand le modèle de chapitre **existe en local sous le même id** (base locale à jour) : pas de modèle
  « (essai) » ; insérer un `class_chapters` dans la classe locale du niveau puis son `chapter_template_instantiations`,
  poser `source_id` sur sa « Préparation » (section du modèle), et `--modele-de-chapitre <id du fichier>`. Script SQL
  en heredoc : `docker exec -i` (sans `-i`, psql ne lit rien et ne dit rien) (Droites 2de, 2026-12-15).
- « Je valide » après la relecture ne publie rien : lire le statut des brouillons en prod, puis donner à David
  `publier-lot.ts --dir scripts/questions/<dossier> --publier` (depuis le dépôt principal une fois le lot mergé),
  après avoir lancé moi-même la simulation sans `--publier` ; refusée par le mode auto → ne pas insister, donner les
  deux commandes à David (Variation linéaire de 1re G, 2026-12-15).
- Brouillons à créer **après** le merge de la PR du lot : ouvrir d'abord le worktree de rangement
  (`<sujet>-rangement`, depuis `origin/main`) et donner `create-questions --dir <ce worktree>/… --publier` : les ids
  s'écrivent sur sa branche, pas dans le dépôt principal (Ajustement affine de 1re G, 2026-12-15).
- Capture `pnpm voir` d'un essai local : elle vit dans `.captures/voir/` du worktree, effacé par `pr:merger` ; la
  regarder avant le merge, sinon la refaire depuis le worktree suivant (Sphère et sections de 3e, 2026-12-16).
- Arrêter son `pnpm dev` du worktree **avant** `pr:merger` : sinon ses caches (`.svelte-kit`, `.vite`) laissent le
  dossier du worktree sur le disque (« Directory not empty »), et son effacement demande David.
- Bloc ```scratch : le chapeau s'écrit `quand @greenFlag est cliqué` (« quand le drapeau vert est cliqué » est
  refusé) ; une condition vide s'écrit `si <> alors`, jamais `<…>` (le programme n'est pas dessiné ; écart C70). Une
  réponse `{{eval:m/100}}` attendue en décimal (0,27) demande `acceptDecimal: true` (Probabilités de 3e, 2026-12-16).
- `db:migrate` qui répond « up to date » : le `db:migrate` d'une autre session a pu pousser la migration ; la lire dans
  `schema_migrations` et vérifier le rangement en prod (Probabilités de 3e, 2026-12-16).
- Message d'erreur prévu : `$i$` (un indice, un compteur) est lu comme le nombre imaginaire et la spec reste rouge ;
  nommer la variable autrement (`$k$`). `\sqrt{ 20 }` est réécrit `\sqrt{20}` : recopier le message « obtenu »
  (Racine carrée de 3e, 2026-12-15).
- **Modèles empruntés à un niveau plus large** (1re spé → 1re G) : lire leurs **tirages**, pas seulement leurs titres,
  avant de faire valider la composition. Le BO de 1re G ne veut que des suites géométriques à termes strictement
  positifs ; six modèles de 1re spé retenus tiraient des raisons ou des premiers termes négatifs, écartés après la
  validation et remplacés par un modèle neuf, ce qui a demandé un second « oui » (Suites géométriques de 1re G,
  2026-12-17). Lire aussi leurs variables avant la phase 0 des erreurs prévues.
- CI d'une PR rouge au Lint (`prettier --check .`) sur un fichier d'une autre session (journal) : lire si `main` l'a
  déjà corrigé, puis `git merge -m "chore: fusion de origin/main" origin/main`, push, `pr:merger` (Suites géométriques
  de 1re G, 2026-12-17).

- Formule centrée (`$$…$$`) au milieu d'une phrase (« Pour calculer $$a - b \times c$$, range les étapes… ») : l'aperçu
  coupe la phrase, « , range les étapes » part seul sur sa ligne. `$$…$$` seulement en fin de phrase ou seule ; sinon
  `$…$` (Priorités de 5e, 2026-12-18 : 10 énoncés repris après l'aperçu).
- Essai local, modèle « (essai) » créé en SQL : `created_by` = le **prof** local (`11111111-…`), pas l'admin, sinon
  `creer-series-chapitre` refuse (« le modèle de chapitre n'appartient pas au professeur »). La copie d'essai ne doit
  pas être sous un chemin `scripts/series/chapitres/` (même dans le scratchpad) : `--publier` la prend pour le fichier
  du dépôt et refuse.
- `main` local en avance d'un commit d'une autre session que le pre-push refuse : mon commit de journal reste bloqué
  derrière, et `pr:merger` ne met pas `main` à jour (`--ff-only` refusé). Ne rien toucher, prévenir la session
  (`ListAgents`, `SendMessage`) ; elle retire son commit, puis `git pull --rebase` et `git push` (Priorités de 5e).

- `pnpm voir --compte prof` juste après le lancement de `pnpm dev` : « Connexion refusée pour le compte prof… (pnpm
  db:neuf) ? » alors que les comptes existent ; le serveur compilait encore. Relancer `pnpm voir` une fois avant de
  toucher à la base (Fonctions exponentielles de 1re G, 2026-12-18).

- Worktree détaché du `db:migrate` (dépôt principal occupé) : y donner aussi `publier-lot --publier` (le lot est sur
  `main`), puis le retirer à la fin. `git worktree remove` est dans la liste `ask` : demander à David, ne pas le
  laisser traîner. Préparation avec une carte de cours de quantité 0 dans la composition : le générateur du fichier
  écrit `q or 1` (Symétrie centrale de 5e, 2026-12-19).

- Erreurs prévues d'un modèle publié tiré par `2..9!cd(a),cd(b)` : `!cd(x)` exclut les nombres qui ont un diviseur
  commun avec x (tirage premier avec x, `random-parser.ts`). Énumérer les tirages ainsi : un sur-ensemble (tout 2..9)
  donne des centaines de fausses collisions et des gardes inutiles (Inverse de 4e, 2026-12-19).

- Modèle publié dont la case n'attend que l'**exposant** (`answerFormats: {"expression1": "{{a}}^?"}`) : une erreur
  prévue « bases multipliées » ne s'y écrit pas (l'exposant resterait juste) ; prévoir en phase 0 des erreurs
  d'exposant (multipliés, soustraits, le plus grand). Méthode à choix sur le signe d'une puissance ((−a)ⁿ, −aⁿ) :
  tirer un exposant **pair**, sinon un piège (« aⁿ puis un signe moins ») donne le bon résultat (Puissances de 4e,
  2026-12-19).
- Journal sur `main` qui lie un fichier encore sur la branche du lot (`[…](questions/<sujet>.py)`) : le pre-push
  (`check-doc-links`) refuse le push ; écrire le nom en texte (`` `questions/<sujet>.py` ``) jusqu'au merge. Étapes à
  ranger : relever l'ordre affiché par `scripts/questions/ranger-attendus.ts` avant d'écrire leurs specs. Erreurs
  prévues d'un modèle publié à réponse avec unité (`{{eval:(b/2)[cm]}}`) : la réponse tapée de la spec porte l'unité
  (`3\unit{cm}`) (Triangles de 5e, 2026-12-19).

- Spec d'une erreur prévue dont le message porte des variables (`$\frac{{{a}}}{{{c}}}$`) : la spec attend le message
  **résolu** avec les nombres du tirage (`$\frac{9}{7}$`), sinon elle reste rouge ; le générateur d'erreurs le résout
  comme la réponse. Relire la phase 0 validée avant le commit du lot : une erreur changée en route (le produit au lieu de
  « la mauvaise fraction multipliée ») est un écart à la validation (Fractions de 5e, 2026-12-19).
- `quantity` plus grande que le nombre de variations retenues (`eae76a51` ×2 sur sa seule variation 1) : l'appli et
  `creer-series-chapitre` l'acceptent (deux tirages de la même variation) ; ne pas la refuser dans le générateur du
  fichier si la composition validée la demande (Fractions de 5e, 2026-12-19).
- `git pull` du dépôt principal qui répond « unable to update local ref » puis « Cannot rebase onto multiple branches » :
  fetch d'une autre session au même moment ; attendre quelques secondes et relancer, sans rien toucher d'autre.
- Grand nombre dans un message d'erreur prévu ou une correction (`{{eval:100000*a}}`) : `{{eval}}` omet l'espace des
  milliers, la spec attend « 100000 » et le juge « 100\,000 » ; l'écrire en texte (`{{a}}00\,000`, `100\,000`). Une
  réponse 1/(100 000 a) passe pourtant `question:specs` : sonder avant de replier sur une unité plus petite.
  Dépôt principal occupé (index d'une autre session) pendant le lot : tenir le journal sur la branche du lot, qui l'amène
  sur `main` au merge (Proportionnalité de 5e, 2026-12-19).
- Erreurs prévues gardées qui se replient **l'une sur l'autre** (case c² d'un tableau : « 2c » gardée par `c!=2`
  replie sur « 4c », gardée par `c!=4`, qui replie sur « 2c ») : un générateur qui construit le repli récursivement
  boucle. Replier sur la réponse **brute** de l'autre erreur, et vérifier sur tous les tirages que le repli ne tombe
  pas sur la bonne réponse (Programmes de calcul de 4e, 2026-12-19).
- Question posée « Faut-il aussi … ? Je recommande non » et réponse « oui » d'un bloc : la lire à la lettre (on le
  fait), et l'écrire au journal ; poser plutôt la question dans le sens de la recommandation.
- Journal modifié dans le dépôt principal puis commit refusé (« main a n commit(s) de retard ») : une autre session
  peut remettre `main` à jour à ce moment et la modification disparaît en silence. Commiter juste après l'édition,
  et vérifier (`grep` d'une ligne neuve dans `origin/main`) avant de dire « poussé ».

- Vérification en prod des séries d'un modèle de chapitre : `chapter_series.template_id` (pas `chapter_template_id`),
  jointe à `series` par `series_id`. CI rouge sur un test dont le correctif a été mergé après le push de la branche
  (T51, 2026-12-20) : fusionner `origin/main` et pousser plutôt que relancer le job (Parallélogrammes de 5e).

- Erreur prévue gardée dont le repli doit lui-même être gardé (`{{if:a==2|…|{{if:b==2|…|…}}}}`) : `{{if}}` s'imbrique ;
  un générateur qui écrit les gardes doit le faire récursivement (`G(cond, sinon, sioui)` imbriqués,
  `docs/wip/questions/series-5e-puissances.py`), et le contrôle des tirages résoudre les `{{if}}` imbriqués
  (Carrés et cubes de 5e, 2026-12-20).
- Une Préparation de 4e peut attendre deux chapitres de 5e (Cours des puissances pour « Puissances », carrés pour
  « Pythagore ») : relire toutes les lignes du niveau suivant, pas seulement celle du chapitre de même nom.

- Point à poser sur un **modèle publié sans point** : lire son nœud en prod (`classification_node_id`) dès l'inventaire,
  pas d'après sa série. Un nœud voisin (« écriture simplifiée » à côté de « réduction ») refuse le point de l'autre, et
  `migration-rangement.ts` refuse tout le lot. Calcul littéral de 5e (2026-12-21) : 4 modèles de 5e sans point sous
  « écriture simplifiée », seul nœud dont le point est de 3e ; David a fait fusionner ce nœud dans « réduction ».
- Migration qui **change l'arbre** (nœud archivé, point déplacé) : elle casse les tests qui rejouent d'anciennes migrations
  sur l'arbre actuel (`migrations-rangement-tags` en tête) ; l'inscrire dans `TREE_CHANGES`
  (`tests/helpers/database/later-migrations.ts`), qui rejoue chacune dans l'arbre de son époque, et noter le changement
  dans les tests de seed (`ARCHIVES_DEPUIS`, `RERATTACHES_DEPUIS`). Son nom contient `rangement` pour rester dans les
  exclusions de la CI des PR (`scripts/ci-integration-exclusions.sh`).

- **Nœud archivé** : un sous-nœud de l'arbre peut être archivé (`classification_nodes.archived_at`) ; `migration-rangement.ts`
  le dit « introuvable dans l'arbre » et refuse tout le lot. Lire `archived_at` des nœuds du découpage dès la page de
  composition (Équations de 5e, 2026-12-22 : « mettre en équation », archivé depuis le 2026-10-10 ; 5 modèles et
  2 séries passés sur la notion après la création des brouillons).
- Brouillons créés en prod, puis fichiers du lot corrigés sur `main` par une autre session (garde neuve de
  `checkTemplate`, V340) : `publier-lot` refuse les brouillons restés à l'ancien contenu. Simuler
  `create-questions --dir … --mettre-a-jour` (seuls ceux-là « à mettre à jour »), puis David lance
  `--mettre-a-jour --publier && publier-lot … --publier` (Équations de 5e, 2026-12-22).

- `pnpm voir` d'une page en local : une erreur de console « 403 » sur `va.vercel-scripts.com` (statistiques de Vercel,
  bloquées hors prod) est sans rapport avec les séries ; lire `consoleErrors` et `failedRequests` dans le `.json` de la
  capture avant de conclure. Migration de rangement : le `db:migrate` d'une autre session peut la pousser avec la sienne ;
  répondre à sa question (`SendMessage`), puis vérifier `schema_migrations` et le rangement (Notion de fonction de 5e,
  2026-12-22).

- Capture Playwright pleine page de beaucoup d'aperçus : plafonnée à 16384 px, l'image recommence au début sans erreur ;
  capturer par tranches. Test d'intégration filtré par `-t` : tout « skipped » passe pour un vert ; rejouer le fichier
  entier et lire le nombre de tests passés (Volumes de 5e, 2026-12-22).
- Étapes à ranger : deux étapes sans dépendance (« repérer la hauteur », « calculer l'aire de la base ») se permutent et
  l'élève qui a raison est refusé ; vérifier que chaque étape a besoin de la précédente. Lot, erreurs prévues, ids et
  migration de rangement tiennent en une seule PR quand les brouillons sont créés avant son ouverture (Volumes de 5e).
- Dernier chapitre d'un niveau : relire **toutes** les lignes « quand elle existera » des niveaux suivants, pas seulement
  celle du chapitre ; les cartes publiées par les chapitres précédents y restaient en attente (5e, 2026-12-22 : cinq
  Préparations de 3e et de 4e).

## 5. Le fichier des séries

`scripts/series/chapitres/<GRADE>-<chapitre-court>.json`. La forme est donnée par `chapitreFichierSchema`
dans `scripts/lib/series-chapitre.ts`, et l'exemple est
[`1_SPE-quantifier-le-hasard.json`](../../../scripts/series/chapitres/1_SPE-quantifier-le-hasard.json) :

- `modeleDeChapitre` (`titre`, `id` en prod) ; `grade` ; `niveauxAcceptes` = les niveaux des modèles
  empruntés à d'autres années (chaque niveau validé par David) ; pas de `base` ni d'`id` de série : c'est
  le script qui les écrit ;
- une entrée par série, **dans l'ordre du bloc** : `title`, `series_type`, `notion` (nom lisible),
  `notion_node_id`, `group_name`, `part_name`, `form`, `items` (`modele` = titre, `templateId` lu en
  prod, `quantity: 1`, `delay: 0`, et au besoin `variations` : les numéros, depuis 0, des variations
  retenues, comme le choix du prof dans l'appli). `variations` écarte d'un modèle emprunté les variations
  hors programme à ce moment de l'année (ln avant son chapitre, cosinus en Tle comp.) ; `quantity` n'en
  dépasse pas le nombre (Continuité de Tle comp., 2026-12-13).

Générer le fichier à partir de la composition validée et des ids lus en prod, jamais à la main. Puis :

1. **Simulation contre la prod** : `pnpm tsx scripts/series/creer-series-chapitre.ts --fichier <f>` →
   toutes les séries prêtes, 0 refus, les chapitres liés listés. Un modèle refusé (non publié, autre niveau)
   → corriger la composition ou demander à David d'ajouter le niveau.
2. **Essai en base locale**, sur une **copie** du fichier (ids de modèles gardés, sans `base` ni ids de série), dans le scratchpad
   (`set -a; . ./.env.local; set +a`, `--modele-de-chapitre <modèle local>`, `--modeles-par-titre`) :
   enregistrées, rattachées, publiées ; une relance n'écrit rien ; puis `pnpm voir` de la page du chapitre
   avec un élève local : parties, groupes, bilans en fin de partie, 0 erreur de console. Pas de modèle de
   chapitre du niveau en local : en créer un « (essai) » lié à un chapitre de la classe locale du niveau
   (service role, base locale seulement) ; classe sans élève → page du chapitre côté prof (`--compte prof`). ⛔ Jamais
   `--publier` en local sur le fichier du dépôt (le script refuse).
3. **David lance l'écriture en prod** (`!`) sur le fichier **de ma branche**, avec des **chemins
   absolus** vers le worktree. Le script écrit les ids et `base` dans ce fichier, donc sur ma branche :
   `pnpm tsx /…/ubumaths-wt-<sujet>/scripts/series/creer-series-chapitre.ts --fichier /…/ubumaths-wt-<sujet>/<f> --publier`.
   Ensuite, je vérifie `git status -sb` du dépôt principal : aucun de mes fichiers ne doit y apparaître.
4. Vérifier en prod (lecture seule) : N séries, N rattachements au modèle, N × (chapitres liés)
   publications, aucune série sans notion ni partie si le découpage en prévoyait.
5. Commiter le fichier avec ses ids (et le journal), PR sans revue de code (ce sont des données), merge.

Reprise après une panne : relancer, rien n'est fait deux fois. Si la panne est tombée entre le
rattachement et la publication : `--publier --republier`. Une série déjà enregistrée n'est jamais modifiée
par le script : une différence entre le fichier et la base est signalée, et se corrige dans l'appli.

## 6. Finir

- Journal archivé (`git mv` vers `docs/archive/wip/`) : ses liens relatifs `questions/…` cassent et le pre-push refuse
  (`check-doc-links`) ; les réécrire en `../../wip/questions/…` avant le commit (Proportionnalité 6e, 2026-12-14).
- Journal : « Reprendre ici » à jour, puis versement (rien de neuf dans `docs/systeme/` d'ordinaire : le
  bloc est décrit une fois pour toutes ; un piège neuf suit la règle ci-dessous).
- Ce que la démarche a appris qui vaudra pour le chapitre suivant : le fondre dans la règle ou le
  piège du même sujet (chercher d'abord) ; une ligne neuve seulement si aucun ne le couvre, sans récit.
- Journal d'année : cocher le chapitre (nombre de séries, fichier), remplir sa ligne « Préparations à revoir ».
- **Préparations des autres années** (David, 2026-12-13) : relire le tableau « Préparations à revoir » des
  journaux d'année des niveaux **suivants** (2de → 1re spé, Tle ; 1re spé → Tle spé, Tle comp. ; collège → 2de).
  Si les modèles publiés par ce chapitre (Cours surtout) comblent une ligne « À revoir quand… », le dire à David
  avec la ligne et les modèles. Une Préparation déjà en base se complète par le fichier du chapitre, jamais dans
  l'appli (outil n° 123) : ajouter les modèles dans ses `items` (Cours en tête), puis simulation, où la ligne
  dit « à compléter : + n modèle(s) — … », et `--publier` par David. Seuls des ajouts sont écrits : un retrait,
  un ordre ou un réglage changé reste signalé ; une série verrouillée par une évaluation commencée aussi.
  Un niveau dont tous les chapitres ont leurs séries : relire de même toutes les lignes qui l'attendaient.
- Puis écrire à David : « Bon moment pour `/clear`. Chapitre suivant : **`/series-chapitre <niveau>`** ».
