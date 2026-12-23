---
rubrique: claude
verifie: 2026-12-22
---

# Séries d'un chapitre : les pièges, étape par étape

Pièges rencontrés en faisant les séries « Je vérifie que j'ai compris », chapitre après chapitre. La démarche et
les règles de David sont dans la skill [`series-chapitre`](../../.claude/skills/series-chapitre/SKILL.md) ; cette
doc se lit **section par section, au début de l'étape concernée**.

## En clair

Quand Claude fait les séries d'un chapitre, il tombe parfois sur un détail qui fait perdre du temps : une réponse
juste refusée, un essai qui ne montre rien, une commande qui échoue. Chaque détail compris est noté ici, pour que le
chapitre suivant ne le refasse pas.

Exemple : avant de créer les brouillons d'un chapitre, Claude lit la section 7 et sait déjà quelle commande donner à
David, et depuis quel dossier.

**David** : rien à faire. **Claude** : lit la section au début de l'étape, et y ajoute ce qu'il apprend en fin de
chapitre, en complétant d'abord le piège du même sujet.

## 1. Découpage et inventaire

_À lire : étapes 1 et 2._

- `question:specs --template <uuid>` (modèle lu en prod) sort en **code 1** « NON importable » à cause des clés `created_at`,
  `updated_at`, `created_by` : sans importance pour l'inventaire, lire les lignes `Specs`, `Tirages` et `Avertissement`
  (Convexité de Tle comp., 2026-12-14).
- Chapitre déjà fait dans un niveau voisin (Convexité de Tle spé → Tle comp.) : partir de son fichier de séries, retirer ce
  que le BO du niveau n'a pas, revoir les variations écartées (ln gardé quand il vient plus tôt dans l'année) ; souvent
  aucun modèle à écrire, et le chantier se fait sans lot ni migration (Convexité de Tle comp., 2026-12-14).
- Chapitre fait dans un niveau voisin qui en couvre **moins** (Tle comp. → Tle spé) : emprunter ses modèles neufs
  (`niveauxAcceptes`), écarter les variations fausses dans le niveau plus avancé (« (x + 1)², on développe » est
  u′u² en Tle spé), et n'écrire que ce que le BO ajoute (Équations différentielles, 2026-12-14 : 7 neufs).
- **Modèles empruntés à un niveau plus large** (1re spé → 1re G) : lire leurs **tirages**, pas seulement leurs titres,
  avant de faire valider la composition. Le BO de 1re G ne veut que des suites géométriques à termes strictement
  positifs ; six modèles de 1re spé retenus tiraient des raisons ou des premiers termes négatifs, écartés après la
  validation et remplacés par un modèle neuf, ce qui a demandé un second « oui » (Suites géométriques de 1re G,
  2026-12-17). Lire aussi leurs variables avant la phase 0 des erreurs prévues.
- Point à poser sur un **modèle publié sans point** : lire son nœud en prod (`classification_node_id`) dès l'inventaire,
  pas d'après sa série. Un nœud voisin (« écriture simplifiée » à côté de « réduction ») refuse le point de l'autre, et
  `migration-rangement.ts` refuse tout le lot. Calcul littéral de 5e (2026-12-21) : 4 modèles de 5e sans point sous
  « écriture simplifiée », seul nœud dont le point est de 3e ; David a fait fusionner ce nœud dans « réduction ».
- **Nœud archivé** : un sous-nœud de l'arbre peut être archivé (`classification_nodes.archived_at`) ; `migration-rangement.ts`
  le dit « introuvable dans l'arbre » et refuse tout le lot. Lire `archived_at` des nœuds du découpage dès la page de
  composition (Équations de 5e, 2026-12-22 : « mettre en équation », archivé depuis le 2026-10-10 ; 5 modèles et
  2 séries passés sur la notion après la création des brouillons).

## 2. Composition

_À lire : étape 3._

- **Groupe sans nom de groupe** (le groupe est le nœud) : la page montre le nom du nœud, en minuscule
  (« droite graduée ») entre des groupes nommés. Donner le nom du découpage (`group_name`), rangement inchangé, et le
  dire à David (6e décimaux, 2026-12-13).
- **Modèle partagé entre une série et la série Algorithmes** par ses variations (une variation en Python, les autres
  non) : `creer-series-chapitre` le refuse dans le bilan de la partie. L'écarter du bilan dès la composition (Loi
  binomiale de Tle comp., 2026-12-13 : `bacd052e`, bilan passé de 27 à 26 questions).
- Un modèle **sans programme** rangé dans la série Algorithmes (Euler à la main, « Exemple d'algorithme » du BO) est
  refusé lui aussi dans le bilan, même validé là en composition : `creer-series-chapitre` regarde la série, pas le
  modèle. Le mettre dans une seule des deux dès la composition (Primitives de Tle comp., 2026-12-14 : bilan 14 → 13).
- Page à cocher (`page-a-cocher.ts`) : elle ne dessine pas `vecteurs:` ni `droites:` du bloc solide, que l'appli
  dessine ; vérifier ces figures dans l'aperçu admin (Vecteurs de l'espace, 2026-12-13).
- Total de questions annoncé à la composition : le reprendre du **générateur du fichier des séries** (il fait foi), pas
  de la page à cocher ni d'un compte à part (Loi binomiale de Tle spé, 2026-12-14 : 199 annoncé, 198 réels ; même
  écart, dans l'autre sens, au Logarithme).
- Un même modèle **deux fois dans une série** (deux items aux variations différentes) est refusé par le schéma
  (« modèle … présent deux fois »), Préparation comprise : le prévoir dès la composition, en un seul item à
  `quantity` > 1 sur l'union des variations (Équations de 3e, 2026-12-14 : `779ee55a` ×2 sur v0–v2).
- Titre de groupe déjà pris par un autre chapitre du niveau (« Modéliser une évolution · Problèmes », suites et
  équations différentielles) : la simulation refuse le titre. Greper les `title` de
  `scripts/series/chapitres/<GRADE>-*.json` dès la composition ; partie dans le titre
  (`<nom court> · <partie> · <groupe> · <type>`).
- Total de la composition qui compte les cartes de cours pour 0 : le fichier des séries les compte comme items
  (149 questions + 5 cartes = 154 items, Périmètres et aires 6e) ; le dire, ce n'est pas un écart.
- Question posée « Faut-il aussi … ? Je recommande non » et réponse « oui » d'un bloc : la lire à la lettre (on le
  fait), et l'écrire au journal ; poser plutôt la question dans le sens de la recommandation.

## 3. Phase 0 du lot

_À lire : étape 4, avant la phase 0._

- **Le point impose le niveau** : `migration-rangement.ts` refuse un point qui n'est pas d'un niveau du
  modèle (niveaux lus **en base**). Un cours de 2de rangé sous un point de 2de → modèle **de 2de seul**
  (`grades: ['2']`), et la série de 1re spé le prend quand même. Le dire en phase 0.
- **Titre d'un brouillon déjà en prod** : `create-questions --mettre-a-jour` refuse tout titre changé ; un
  renommage se fait dans la page admin du modèle, par David. Un titre neuf identique à un modèle de la prod est
  refusé aussi : le choisir distinct dès le lot.
- Titre d'un modèle neuf identique à un modèle d'un autre chapitre (« Cours : vrai ou faux… ») : la simulation de
  `create-questions` le refuse ; greper les titres en prod dès la phase 0.
- Phase 0 : le point d'un modèle doit être **sur son nœud ou sur la notion de ce nœud** (`curriculum_points.node_id`),
  sinon `migration-rangement.ts` refuse tout le lot. Un problème de loi uniforme n'a pas « calculer des probabilités »
  (point rangé sous « densité et aire ») mais la répartition de sa loi ; une simulation par random() se range sous le
  nœud de son point (« simulation »), la série gardant la notion de son groupe. Lire `node_id` des points dès la phase 0
  (Lois à densité de Tle comp., 2026-12-15 : 3 rangements sur 13 refusés après la création des brouillons ;
  Périmètres et aires 6e, même jour : 19 sur 30, nœud = la notion quand le point est sur une sous-notion).

## 4. Écrire les modèles : énoncés, réponses, figures

_À lire : étape 4, avant d'écrire le premier modèle._

- **`courseCard` vaut pour tout le modèle** et le rend non évaluable : une carte « énonce la définition »
  est un **modèle à part**, jamais une variation d'un modèle de questions.
- Méthodes : un choix multiple incomplet est jugé « forme non optimale », pas faux. Le vérifier dans
  l'aperçu, ou passer à un choix simple.
- Bloc ```python : jamais `{{eval:…}}` dedans (il rend du LaTeX dans le code), écrire `0.{{p}}`.
- `cleanCoefficients` ne nettoie pas l'intérieur d'un `\begin{cases}` (« 1x ») : écarter ±1 des tirages ou
  écrire les signes avec des `{{if}}`.
- Tableau de valeurs de plus de 4 colonnes : sur petit téléphone, le changement de signe sort de l'écran.
  Tableau **vertical** (`| x | f(x) |`, une ligne par valeur), vérifié par `pnpm voir --petit`.
- Générateur Python : `r'…\'…'` garde la barre oblique, que l'élève voit (« l\'écart ») ; retirer `\'` à
  l'écriture (32 modèles publiés l'ont, écart V282 ; Tle comp., 2026-12-13). `{{eval:…;d}}` met la virgule dans
  l'énoncé mais rend « 0.8 » dans un message d'erreur prévu : y écrire le nombre sans `eval`.
- **Générateur Python** : dans une chaîne brute `r"…"`, `\n\n` reste littéral (deux caractères) ; convertir en vrais
  sauts de ligne avant d'écrire le JSON (fonction `sauts()` de `docs/wip/questions/series-1spe-second-degre.py`).
- Expression acceptée sous toute forme (aire développée ou factorisée) : `options.constraints.form: 'off'`, sinon
  `question:specs` rend `bad_form` (Notion de fonction, 2026-12-13).
- Étapes de correction : pas de « 1. », « 2. » en tête, l'appli les numérote déjà (« 1. 1. » à l'écran).
- Courbe lue sur petit téléphone : grille au pas 1 jusqu'à 28 illisible ; pas plus large (`grille: 1 ; 4`) et valeurs
  tirées sur les lignes de la grille.
- Fraction attendue (`{{eval:1/2}}`) : `0,5` est refusé en « mauvaise forme » sans `acceptDecimal: true` sur la case.
- `\textcolor` hors `$` est refusé par `question:specs` : écrire `$\textcolor{…}{\text{mot}}$`.
- Réponse attendue de 5 chiffres ou plus (15 000√3) : jugée « forme non optimale » (espace des milliers) ; choisir des
  données qui la gardent sous 10 000.
- Fraction attendue dont le décimal exact a 6 chiffres après la virgule (1/64 = 0,015625 ; 0,135375) : la bonne
  réponse rendue par `frac()` est jugée « forme non optimale » ; restreindre les tirages aux décimaux courts
  (QCM à 3 ou 5 réponses, taux de 10 ou 20 %) et le sonder dans `question:specs` (Indépendance de 1re G, 2026-12-17).
- Réponse attendue écrite en calcul sans `{{eval:…}}` (`r*a`) : la bonne réponse est rouge ; `a` seul passe sans bruit
  (une coquille de nom de variable aussi). Tout entourer de `{{eval:…}}`. Le juge réécrit aussi les messages courts
  (`$|t|$` → `$\left| t \right|$`, `$x=-3$` → `$x = -3$`).
- Choix d'un problème qui compare deux situations : nommer les situations dans les options (« le jeu A », « Ana »),
  pas recopier leurs données (« 2 succès sur 4 avec p = 0,6 ») ; vu dans l'aperçu (Loi binomiale de Tle spé).
- Le bloc solide n'a pas de tétraèdre trirectangle (`pyramide triangle` est régulière) : sommets sur les axes →
  problème sans figure, ou dans un cube.
- Bloc ```scratch : le chapeau s'écrit `quand @greenFlag est cliqué` (« quand le drapeau vert est cliqué » est
  refusé) ; une condition vide s'écrit `si <> alors`, jamais `<…>` (le programme n'est pas dessiné ; écart C70). Une
  réponse `{{eval:m/100}}` attendue en décimal (0,27) demande `acceptDecimal: true` (Probabilités de 3e, 2026-12-16).
- Formule centrée (`$$…$$`) au milieu d'une phrase (« Pour calculer $$a - b \times c$$, range les étapes… ») : l'aperçu
  coupe la phrase, « , range les étapes » part seul sur sa ligne. `$$…$$` seulement en fin de phrase ou seule ; sinon
  `$…$` (Priorités de 5e, 2026-12-18 : 10 énoncés repris après l'aperçu).
- Étapes à ranger : deux étapes sans dépendance (« repérer la hauteur », « calculer l'aire de la base ») se permutent et l'élève qui a raison est refusé ; vérifier que chaque étape a besoin de la précédente.
- Diagramme en barres dans une option de choix : coupé à droite, sur ordinateur comme sur téléphone, sans qu'aucune spec
  le voie. Mettre les diagrammes dans l'énoncé (« Diagramme A », « B », « C », place tirée) et leurs noms en options
  (Probabilités de 4e, 2026-12-23).
- Variable `i` refusée comme `e` (« Complex numbers not supported ») : la renommer.

## 5. Erreurs prévues et specs

_À lire : étape 4, avant d'écrire les erreurs prévues._

- Variable `e` interdite (Euler). Messages d'erreur prévus sans `P(A)` ni `E(Y)` bruts : ils sont
  réécrits à la résolution (`f(x)` → `f\left( x \right)`, `2x` → `2 x`, `q=5` → `q = 5`) : recopier dans la spec
  le message « obtenu » que donne `question:specs` (Dérivation, 2026-12-11).
- Spec d'une forme refusée : `status: 'bad_form'` **et** `constraintViolations: ['form']`, sinon « attendu
  bad_form, obtenu bad_form » reste rouge ; et la consigne dit la forme attendue (« sous la forme d'un quotient »).
- **Erreurs prévues de beaucoup de modèles publiés** (44 en Tle comp.) : un générateur par partie, confié à un agent
  par partie (`pedagogy-expert`, même dossier de sortie, ids disjoints) ; puis un contrôle par script que seuls
  `expectedErrors` et les specs ajoutées changent, avant la simulation d'`update-published-questions`. Les titres
  recopiés en commentaire dans `LOTS` peuvent porter une espace insécable : le lint du pre-push la refuse.
- Message d'erreur prévu qui contient une exponentielle seule (`$e^{x}$`, `$x = e^{X}$`) : `question:specs` le réécrit avec `\exponentialE` et la spec reste rouge ; l'écrire en mots (« l'exponentielle de $x$ ») (Logarithme de Tle spé, 2026-12-13).
- **Case choix ou vrai/faux écrite par l'auteur : pas d'erreur prévue** (le générateur la refuse : « une erreur prévue
  ne va que dans une case à écriture mathématique ordinaire… » ; `expectedErrorOfChoice` ne sert qu'au QCM tiré des
  erreurs prévues ; outil n° 124). Ne pas promettre en phase 0 « un message par mauvaise option » : le piège de chaque
  option va dans la correction (Produit scalaire de Tle spé, 2026-12-14).
- Erreurs prévues de modèles publiés à coordonnées tirées : beaucoup de candidates égalent la bonne réponse sur un tirage
  (produit scalaire nul, longueur 1, coordonnée nulle, triangle isocèle). Les faire parcourir sur les tirages par
  script (l'agent du Produit scalaire : 120 000 à 400 000 tirages par erreur) ; il reste parfois une erreur, ou aucune
  (avertissement gardé, raison au journal), jamais une erreur qui coïncide.
- `pnpm question:specs` n'a pas de `--dir` (code 1) : le lancer fichier par fichier (`--file`), en lisant chaque code
  de sortie (Équations de l'espace, 2026-12-14).
- Une erreur prévue ne dépasse pas **500 caractères** : une réponse longue à `{{if}}` (coefficients ±1 d'une
  exponentielle) est refusée ; l'écrire sans les `{{if}}` de coefficient quand les tirages excluent ±1 (Équations
  différentielles de Tle spé, 2026-12-14, `e02fb162`). Une garde `{{if:…|erreur}}` sans branche « sinon » est jugée
  « empty » : hors garde, reprendre la valeur d'une erreur précédente (doublon inerte, comme `3dbc5a7b`).
- Erreur prévue qui égale la bonne réponse sur certains tirages : la garder par un `{{if}}` qui la remplace par une autre vraie erreur (le message accepte aussi `{{if}}`) ; la condition refuse `||` : écrire un produit (`a*(a+b)==0`) (Intégration de Tle comp., 2026-12-14).
- Erreurs prévues d'un modèle neuf : vérifier aussi, sur tous les tirages, que **deux erreurs d'une même case** ne
  tombent pas sur le même nombre (« total ÷ (n − 1) » = « total ÷ 2 » pour n = 3) ; `question:specs` ne le voit pas.
  La phase 0 donne souvent les erreurs d'une seule case : les écrire pour chaque case (Schémas en barre 6e, 2026-12-15).
- Message d'erreur prévu : `$i$` (un indice, un compteur) est lu comme le nombre imaginaire et la spec reste rouge ;
  nommer la variable autrement (`$k$`). `\sqrt{ 20 }` est réécrit `\sqrt{20}` : recopier le message « obtenu »
  (Racine carrée de 3e, 2026-12-15).
- Erreurs prévues d'un modèle publié tiré par `2..9!cd(a),cd(b)` : `!cd(x)` exclut les nombres qui ont un diviseur
  commun avec x (tirage premier avec x, `random-parser.ts`). Énumérer les tirages ainsi : un sur-ensemble (tout 2..9)
  donne des centaines de fausses collisions et des gardes inutiles (Inverse de 4e, 2026-12-19).
- Modèle publié dont la case n'attend que l'**exposant** (`answerFormats: {"expression1": "{{a}}^?"}`) : une erreur
  prévue « bases multipliées » ne s'y écrit pas (l'exposant resterait juste) ; prévoir en phase 0 des erreurs
  d'exposant (multipliés, soustraits, le plus grand). Méthode à choix sur le signe d'une puissance ((−a)ⁿ, −aⁿ) :
  tirer un exposant **pair**, sinon un piège (« aⁿ puis un signe moins ») donne le bon résultat (Puissances de 4e,
  2026-12-19).
- Spec d'une erreur prévue dont le message porte des variables (`$\frac{{{a}}}{{{c}}}$`) : la spec attend le message
  **résolu** avec les nombres du tirage (`$\frac{9}{7}$`), sinon elle reste rouge ; le générateur d'erreurs le résout
  comme la réponse. Relire la phase 0 validée avant le commit du lot : une erreur changée en route (le produit au lieu de
  « la mauvaise fraction multipliée ») est un écart à la validation (Fractions de 5e, 2026-12-19).
- Grand nombre dans un message d'erreur prévu ou une correction (`{{eval:100000*a}}`) : `{{eval}}` omet l'espace des milliers, la spec attend « 100000 » et le juge « 100\,000 » ; l'écrire en texte (`{{a}}00\,000`, `100\,000`). Une réponse 1/(100 000 a) passe pourtant `question:specs` : sonder avant de replier sur une unité plus petite.
- Erreurs prévues gardées qui se replient **l'une sur l'autre** (case c² d'un tableau : « 2c » gardée par `c!=2`
  replie sur « 4c », gardée par `c!=4`, qui replie sur « 2c ») : un générateur qui construit le repli récursivement
  boucle. Replier sur la réponse **brute** de l'autre erreur, et vérifier sur tous les tirages que le repli ne tombe
  pas sur la bonne réponse (Programmes de calcul de 4e, 2026-12-19).
- Erreur prévue gardée dont le repli doit lui-même être gardé (`{{if:a==2|…|{{if:b==2|…|…}}}}`) : `{{if}}` s'imbrique ;
  un générateur qui écrit les gardes doit le faire récursivement (`G(cond, sinon, sioui)` imbriqués,
  `docs/wip/questions/series-5e-puissances.py`), et le contrôle des tirages résoudre les `{{if}}` imbriqués
  (Carrés et cubes de 5e, 2026-12-20).
- Étapes à ranger : relever l'ordre affiché par `scripts/questions/ranger-attendus.ts` avant d'écrire leurs specs.
- Erreurs prévues d'un modèle publié à réponse avec unité (`{{eval:(b/2)[cm]}}`) : la réponse tapée de la spec porte l'unité (`3\unit{cm}`) (Triangles de 5e, 2026-12-19).

## 6. Essai local, aperçus et captures

_À lire : étapes 4 et 5, avant l'essai en base locale._

- Essai local du fichier des séries : les modèles neufs y sont des **brouillons** (ids locaux) → les publier en
  local (SQL, base locale seulement) avant l'essai ; modèle de chapitre d'essai = `chapter_templates` +
  `class_chapters` + `chapter_template_instantiations` ; rattachements dans `chapter_series`. La section
  « Préparation » du chapitre de classe d'essai doit porter `source_id` = celle du modèle, sinon le script dit les
  séries « absentes du chapitre (diffusion ratée) » (3e fractions, 2026-12-13). Une série que la copie locale vide
  (modèles absents en local) s'ôte de la copie.
- Aperçu d'un brouillon local avec `pnpm voir` : la page prof (`/dashboard/teacher/contenu/templates/<id>/apercu`)
  rend 404 sur un brouillon ; prendre `/dashboard/admin/questions/<id>/preview --compte admin` (Puissances, 2026-12-13).
- Essai local avec `--modeles-par-titre` : un titre partagé avec un modèle d'un autre niveau (« Puissances : bases
  cachées », 2de et 3e) désigne en local celui qui existe, refusé pour son niveau ; l'ôter de la copie, la prod
  vérifie les vrais ids.
- Copie d'essai local : le schéma exige `modeleDeChapitre.id` et chaque `templateId` ; **garder les ids de prod**
  (un id absent de la base locale est cherché par son titre avec `--modeles-par-titre`), n'ôter que `base` et les
  ids de série. Base locale en retard sur la prod : modèles publiés en prod mais brouillons en local → les publier
  en local (SQL) ; modèles absents → les ôter de la copie (Continuité de Tle comp., 2026-12-13).
- Essai local d'un niveau sans classe locale (Tle comp.) : modèle de chapitre « (essai) » aux bons `grades`, lié
  à un chapitre créé dans une classe d'un autre niveau, plus sa section « Préparation » (`chapter_sections`,
  `template_id`) ; la capture montre alors deux « Préparation » (celle semée par trigger), sans importance.
- **Essai local avec Préparation** : un lien modèle → chapitre posé à la main en SQL
  (`chapter_template_instantiations`) ne recopie pas les sections du modèle (l'appli le fait) ; poser dans le
  chapitre d'essai une section « Préparation » de `source_id` = la section du modèle, sinon les séries de
  Préparation tombent en « Non classé ». Section du modèle : `chapter_sections` avec `template_id`.
  Un `class_chapters` inséré à la main reçoit déjà ses six sections par défaut : poser `source_id` sur sa
  « Préparation » au lieu d'insérer des sections (sinon la page les montre en double ; Limites, 2026-12-13).
  Modèle « (essai) » neuf, créé en SQL : il n'a pas de section « Préparation ». L'insérer (`template_id`) **après** le
  lien : un trigger la recopie dans le chapitre lié, avec `source_id` ; ôter alors la « Préparation » par défaut du
  chapitre d'essai (poser `source_id` sur elle heurte `chapter_sections_un_lien_par_chapitre`) (6e décimaux, 2026-12-13).
- Essai local : un modèle emprunté peut avoir en local des **niveaux en retard** sur la prod (« niveau T_TECHNO, pas
  T_COMP… ») ; ajouter le niveau en local par SQL (`array_append(grades, …)`), base locale seulement.
- Essai local : le lien modèle → chapitre (`chapter_template_instantiations`) doit être posé **avant** le `source_id`
  de la section « Préparation » du chapitre, sinon le trigger `modele_lien_garde` refuse (Produit scalaire, 2026-12-13).
- `pnpm voir` de la page du chapitre côté prof sur iPhone : image coupée à 6000 px, le bas du bloc (bilans) n'y est
  pas ; ajouter `--ordi` pour voir la fin du bloc et le tableau du prof (Vecteurs 2de, 2026-12-14).
- Page du chapitre côté prof pour `pnpm voir` : `/dashboard/teacher/cours/<classId>/<chapterId> --compte prof --ordi`
  (chapitre d'essai local) ; le bloc « Je vérifie… » et le tableau du prof sont en bas (Sinus et cosinus, 2026-12-14).
- Carte de cours vue par `pnpm voir` (WebKit) : le verso s'affiche en miroir par-dessus le recto ; `--chrome` montre le
  recto, juste. Capture, pas défaut (le composant a `-webkit-backface-visibility`).
- Essai local quand le modèle de chapitre **existe en local sous le même id** (base locale à jour) : pas de modèle
  « (essai) » ; insérer un `class_chapters` dans la classe locale du niveau puis son `chapter_template_instantiations`,
  poser `source_id` sur sa « Préparation » (section du modèle), et `--modele-de-chapitre <id du fichier>`. Script SQL
  en heredoc : `docker exec -i` (sans `-i`, psql ne lit rien et ne dit rien) (Loi binomiale de Tle spé, 2026-12-14 ; Droites 2de, 2026-12-15).
- Capture `pnpm voir` d'un essai local : elle vit dans `.captures/voir/` du worktree, effacé par `pr:merger` ; la
  regarder avant le merge, sinon la refaire depuis le worktree suivant (Sphère et sections de 3e, 2026-12-16).
- Essai local, modèle « (essai) » créé en SQL : `created_by` = le **prof** local (`11111111-…`), pas l'admin, sinon
  `creer-series-chapitre` refuse (« le modèle de chapitre n'appartient pas au professeur »). La copie d'essai ne doit
  pas être sous un chemin `scripts/series/chapitres/` (même dans le scratchpad) : `--publier` la prend pour le fichier
  du dépôt et refuse.
- `pnpm voir --compte prof` juste après le lancement de `pnpm dev` : « Connexion refusée pour le compte prof… (pnpm
  db:neuf) ? » alors que les comptes existent ; le serveur compilait encore. Relancer `pnpm voir` une fois avant de
  toucher à la base (Fonctions exponentielles de 1re G, 2026-12-18).
- `pnpm voir` d'une page en local : une erreur de console « 403 » sur `va.vercel-scripts.com` (statistiques de Vercel, bloquées hors prod) est sans rapport avec les séries ; lire `consoleErrors` et `failedRequests` dans le `.json` de la capture avant de conclure.
- Capture Playwright pleine page de beaucoup d'aperçus : plafonnée à 16384 px, l'image recommence au début sans erreur ; capturer par tranches.

## 7. Brouillons, rangement et publication

_À lire : étape 4, avant de créer les brouillons._

- `publier-lot --publier` (écriture de contenu en prod) : toujours lancé par David, lui donner la commande `!`.
  `db:migrate` : Claude le lance, selon les 4 conditions de `CLAUDE.md`.
- **Relecture des brouillons** : `creer-serie.ts` refuse un modèle non publié, donc pas de série de relecture
  avant la publication. Adresse : `/dev/modeles?noeud=<niveau>&statut=draft` (tous les brouillons du niveau ;
  nommer à David ceux d'autres chantiers) (Second degré, 2026-12-12).
- `db:migrate` de la migration de rangement refusé (« inserted before ») quand une migration d'une autre session,
  plus ancienne, est en attente : stop, puis David lance `pnpm exec supabase db push --include-all --dry-run`
  (vérifier qu'il ne pousse que des migrations mergées), puis sans `--dry-run` ; prévenir l'autre session (2de
  calcul, 2026-12-13).
- `update-published-questions.ts` : la liste des lots et son commentaire d'usage changent dans chaque chantier ; un
  conflit avec `main` s'y résout en gardant **tous** les lots, puis simulation du lot pour vérifier le fichier. Ne pas
  le retoucher par `sed 'N;…;P;D'` (BSD) : il perd la dernière ligne du fichier.
- Migration de rangement ajoutée à la PR du lot : le pre-push la refuse (`docs:check-a-jour` réclame
  `docs/systeme/base-de-donnees.md`) ; un commit porte `Doc-inchangée: migration de données générée, aucun schéma ni
code changé.` (ligne ≤ 100 caractères, commitlint) (Calcul intégral de Tle spé, 2026-12-15).
- Migration de rangement mergée : la lire dans `migration list --linked` **avant** de lancer `db:migrate`. Celui d'une
  autre session a pu l'appliquer déjà (la commande répond alors « up to date ») ou va la pousser avec la sienne :
  répondre à sa question (`SendMessage`). Dans les deux cas, vérifier `schema_migrations` et le rangement en prod
  (Division 6e, 2026-12-13 ; Probabilités de 3e, 2026-12-16 ; Notion de fonction de 5e, 2026-12-22).
- Commande `update-published-questions --publier` donnée avec le chemin du **worktree de rangement** : `pr:merger` retire
  ce worktree au merge, et la commande ne marche plus si David ne l'a pas encore lancée. Le lot est sur `main` depuis
  la PR du lot : la donner depuis le dépôt principal (`pnpm tsx scripts/update-published-questions.ts --lot …`)
  (Vecteurs 2de, 2026-12-14).
  Lot **pas encore sur `main`** : le chemin absolu du script ne suffit pas, il lit le dossier du lot en relatif
  (`ENOENT … 6e-series-…-erreurs/…json`, rien d'écrit) ; donner `cd <worktree> && pnpm tsx scripts/update-published-questions.ts
--lot … --publier` (Proportionnalité 6e, 2026-12-14).
- Générateur relancé sur un dossier où l'essai local a écrit des ids : il **garde l'id** du fichier existant (un id
  local) ; retirer la ligne `"id"` des fichiers avant la PR du lot, sinon `create-questions` cherche ces ids en prod.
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
- `db:migrate` quand le dépôt principal est occupé par une autre session (en retard sur `origin/main`, index non vide : il ne voit pas la migration mergée) : worktree détaché sur `origin/main` (`git worktree add --detach …`), y copier `.env` **et les fichiers du dossier `.temp/` de `supabase/`, ignoré par git** (sinon `ProjectRefNotLinkedError`), `supabase db push --dry-run` pour lister ce qui part, puis `db:migrate` depuis ce worktree (4 conditions de `CLAUDE.md`) ; le journal se pousse de là (`git push origin HEAD:main`, docs seuls) (Triangles 6e, 2026-12-15).
- `migration-rangement.ts` n'a pas de mode simulation : chaque appel écrit une migration neuve (horodatage neuf). Un second appel « pour voir » laisse deux migrations identiques ; n'en garder qu'une avant le commit (Durées 6e, 2026-12-15).
- « Je valide » après la relecture ne publie rien : lire le statut des brouillons en prod, puis donner à David
  `publier-lot.ts --dir scripts/questions/<dossier> --publier` (depuis le dépôt principal une fois le lot mergé),
  après avoir lancé moi-même la simulation sans `--publier` ; refusée par le mode auto → ne pas insister, donner les
  deux commandes à David (Variation linéaire de 1re G, 2026-12-15).
- Brouillons à créer **après** le merge de la PR du lot : ouvrir d'abord le worktree de rangement
  (`<sujet>-rangement`, depuis `origin/main`) et donner `create-questions --dir <ce worktree>/… --publier` : les ids
  s'écrivent sur sa branche, pas dans le dépôt principal (Ajustement affine de 1re G, 2026-12-15).
- Worktree détaché du `db:migrate` (dépôt principal occupé) : y donner aussi `publier-lot --publier` (le lot est sur `main`), puis le retirer à la fin. `git worktree remove` est dans la liste `ask` : demander à David, ne pas le laisser traîner.
- Migration qui **change l'arbre** (nœud archivé, point déplacé) : elle casse les tests qui rejouent d'anciennes migrations
  sur l'arbre actuel (`migrations-rangement-tags` en tête) ; l'inscrire dans `TREE_CHANGES`
  (`tests/helpers/database/later-migrations.ts`), qui rejoue chacune dans l'arbre de son époque, et noter le changement
  dans les tests de seed (`ARCHIVES_DEPUIS`, `RERATTACHES_DEPUIS`). Son nom contient `rangement` pour rester dans les
  exclusions de la CI des PR (`scripts/ci-integration-exclusions.sh`).
- Brouillons créés en prod, puis fichiers du lot corrigés sur `main` par une autre session (garde neuve de
  `checkTemplate`, V340) : `publier-lot` refuse les brouillons restés à l'ancien contenu. Simuler
  `create-questions --dir … --mettre-a-jour` (seuls ceux-là « à mettre à jour »), puis David lance
  `--mettre-a-jour --publier && publier-lot … --publier` (Équations de 5e, 2026-12-22).
- Test d'intégration filtré par `-t` : tout « skipped » passe pour un vert ; rejouer le fichier entier et lire le nombre de tests passés (Volumes de 5e, 2026-12-22).
- Lot, erreurs prévues, ids et migration de rangement tiennent en une seule PR quand les brouillons sont créés avant son ouverture (Volumes de 5e).

## 8. Fichier des séries

_À lire : étape 5, avant de générer le fichier._

- `pr:merger` de la PR du lot retire le worktree : le fichier des séries se fait dans un worktree neuf
  (`<sujet>-fichier`) ; préparer son générateur et l'essayer en local (ids locaux) avant, dans le worktree du lot.
- `quantity` plus grande que le nombre de variations retenues (`eae76a51` ×2 sur sa seule variation 1) : l'appli et
  `creer-series-chapitre` l'acceptent (deux tirages de la même variation) ; ne pas la refuser dans le générateur du
  fichier si la composition validée la demande (Fractions de 5e, 2026-12-19).
- Vérification en prod des séries d'un modèle de chapitre : `chapter_series.template_id` (pas `chapter_template_id`), jointe à `series` par `series_id`.
- Préparation avec une carte de cours de quantité 0 dans la composition : le générateur du fichier écrit `q or 1` (Symétrie centrale de 5e, 2026-12-19).

## 9. Git, CI et machine

_À lire : à l'ouverture du worktree, puis quand un commit, un push ou la CI refuse._

- `pnpm -s tsx` est refusé ici : écrire `pnpm tsx …` (de même `pnpm question:specs`, sans `-s` : dans une boucle
  qui grepe la sortie, le refus passe pour un « OK » ; lire le code de sortie).
- `pnpm prevenir` refuse plus de 80 caractères.
- Pas de `psql` sur le Mac mini : SQL local par `docker exec -i supabase_db_ubumaths psql -U postgres -Atc "…"`.
  Dans une boucle `while read`, **sans** `-i` : `docker exec -i` avale l'entrée et la boucle s'arrête après la
  première ligne, en silence (Information chiffrée 2de, 2026-12-13).
- `git merge origin/main` dans le worktree : commitlint refuse le message par défaut (« Merge … ») et la fusion
  reste en suspens (le commit suivant l'emporte) ; écrire `git merge -m "chore: fusion de origin/main"`.
- Après un commit, `git status` montre `MM` sur un de mes fichiers : index laissé par lint-staged → `git add` du
  fichier (ou `git restore --staged`), jamais le laisser.
- Type de commit `data` refusé par commitlint : le fichier des séries se commite en `feat(series): …`.
- commitlint limite aussi les **lignes du corps** à 100 caractères, pas seulement l'en-tête.
- Journal du chantier dans le dépôt principal : `git pull --rebase` **avant** de l'éditer. Édité sur un `main` en
  retard, il se bloque lui-même : le pre-commit refuse le commit (`main` en retard) et le pull refuse le fichier
  modifié ; le fichier bloque aussi le pull des autres sessions (Opérations 6e, 2026-12-13).
- `pr:merger` lancé juste après le push d'une fusion de `main` peut lire l'ancien commit et dire « en conflit avec
  main » : vérifier `gh pr view <n> --json headRefOid,mergeable`, puis relancer (Division 6e, 2026-12-13).
- CI rouge sur des tests d'outillage hors sujet (`pr-merger`, `bilan-machine`, `series-chapitre`) en « Test timed out
  in 5000ms » : runner chargé ; relancer le job (`gh run rerun <id> --failed`), puis `pr:merger` (Opérations 6e).
- Jamais de `| head` derrière une commande d'écriture (`--publier`, même en local) : SIGPIPE peut l'arrêter au milieu ;
  rediriger dans un fichier du scratchpad.
- `pnpm prevenir geste "…"` refuse une phrase qui contient un chemin ou une adresse (`/dev/modeles`, « la
  notification passe par un service extérieur ») : écrire le geste en mots (« relire les 17 brouillons… ») et donner
  l'adresse dans le message (Statistiques 2de, 2026-12-15).
- Contrôle de CI rouge « Garde SECURITY DEFINER » par `address already in use` (port 54322 du runner) : panne du runner.
  `gh run rerun --failed` est refusé tant que le run tourne ; attendre sa fin (boucle sur `gh run view --json status`),
  relancer, puis `pr:merger`.
- Port 5177 pris par le serveur d'une autre session : `pnpm voir` le refuse (« serveur d'un autre dossier ») ; prendre
  le premier port libre (`lsof -ti tcp:N`), sans toucher au serveur des autres.
- Arrêter son `pnpm dev` du worktree **avant** `pr:merger` : sinon ses caches (`.svelte-kit`, `.vite`) laissent le
  dossier du worktree sur le disque (« Directory not empty »), et son effacement demande David.
- CI d'une PR rouge au Lint (`prettier --check .`) sur un fichier d'une autre session (journal) : lire si `main` l'a
  déjà corrigé, puis `git merge -m "chore: fusion de origin/main" origin/main`, push, `pr:merger` (Suites géométriques
  de 1re G, 2026-12-17).
- `main` local en avance d'un commit d'une autre session que le pre-push refuse : mon commit de journal reste bloqué
  derrière, et `pr:merger` ne met pas `main` à jour (`--ff-only` refusé). Ne rien toucher, prévenir la session
  (`ListAgents`, `SendMessage`) ; elle retire son commit, puis `git pull --rebase` et `git push` (Priorités de 5e).
- Journal sur `main` qui lie un fichier encore sur la branche du lot (`[…](questions/<sujet>.py)`) : le pre-push (`check-doc-links`) refuse le push ; écrire le nom en texte (`` `questions/<sujet>.py` ``) jusqu'au merge.
- `git pull` du dépôt principal qui répond « unable to update local ref » puis « Cannot rebase onto multiple branches » :
  fetch d'une autre session au même moment ; attendre quelques secondes et relancer, sans rien toucher d'autre.
- Journal modifié dans le dépôt principal puis commit refusé (« main a n commit(s) de retard ») : une autre session
  peut remettre `main` à jour à ce moment et la modification disparaît en silence. Commiter juste après l'édition,
  et vérifier (`grep` d'une ligne neuve dans `origin/main`) avant de dire « poussé ».
- Dépôt principal occupé (index d'une autre session) pendant le lot : tenir le journal sur la branche du lot, qui l'amène sur `main` au merge (Proportionnalité de 5e, 2026-12-19).
- CI rouge sur un test dont le correctif a été mergé après le push de la branche (T51, 2026-12-20) : fusionner `origin/main` et pousser plutôt que relancer le job (Parallélogrammes de 5e).

## 10. Finir

_À lire : étape 6._

- Une Préparation de 4e peut attendre deux chapitres de 5e (Cours des puissances pour « Puissances », carrés pour
  « Pythagore ») : relire toutes les lignes du niveau suivant, pas seulement celle du chapitre de même nom.
- Dernier chapitre d'un niveau : relire **toutes** les lignes « quand elle existera » des niveaux suivants, pas seulement
  celle du chapitre ; les cartes publiées par les chapitres précédents y restaient en attente (5e, 2026-12-22 : cinq
  Préparations de 3e et de 4e).
- Fin d'un niveau : ne pas s'en tenir aux lignes « À revoir » des journaux. Lister dans les fichiers
  `scripts/series/chapitres/*.json` les séries de section « Préparation » sans carte de Cours, et les croiser avec les
  Cours et Cartes publiés du niveau fini (titres « Cours : » **et** « Carte : ») : des lignes dites « rien ne manque »
  datent d'avant ces cartes.
