# Chantier `series-6e-triangles` — séries « Je vérifie que j'ai compris », les triangles (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, chantier clos._

- **État** : clos — 22 séries en prod, rattachées au modèle de chapitre (0 chapitre de classe lié), 23 modèles neufs
  publiés, erreurs prévues de 3 publiés · **Prochaine action** : aucune (ch. 13 : `/series-chapitre 6`) · **En attente
  de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : aucun après le merge.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Calculer un angle sans le mesurer : les triangles »**, `87350288-4554-4b59-8749-ea25ba527b62`,
  grades `6`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 7 points reliés : 6-173 (construire des triangles), 6-174 (propriétés angulaires des triangles particuliers), 6-175
  (somme des angles), 6-176 (l'utiliser : calculs, constructions, problèmes), 6-177 (médiatrices concourantes),
  6-178 (cercle circonscrit), 6-207 (construire le cercle circonscrit).
- Arbre : tous sur « Géométrie › Figures planes › triangles » (`892e4d01`), nœud sans enfant. Toutes les séries ont
  cette notion ; chaque groupe a un nom de groupe.
- BO (`cycle-3/6-espace.md`, « Triangles ») : positions variées ; « à l'aide du compas, l'élève remarque que la donnée
  de trois longueurs ne permet pas toujours de construire un triangle ». Ni démonstration (somme des angles démontrée
  en 5e), ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

7 modèles de 6e publiés, un par point, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf des « À savoir » : 4e98c2d6 v1, e4b77481 v2, v3, v7, c199bf10, ec11ca90 v1), **aucune
Méthode**.

| Point | Modèles publiés (id8)                                                    |
| ----- | ------------------------------------------------------------------------ |
| 6-173 | f06e45e8 (12 var. : 9 constructions, 3 « trois longueurs, un triangle ») |
| 6-174 | e4b77481 (7, angles des triangles particuliers)                          |
| 6-175 | 4e98c2d6 (2, la somme vaut 180°, trois mesures possibles ?)              |
| 6-176 | 7a3e2bc9 (5, calculer un angle)                                          |
| 6-177 | c199bf10 (2, troisième médiatrice, vrai ou faux)                         |
| 6-178 | ec11ca90 (2, centre, OB et OC d'après OA)                                |
| 6-207 | 0ecb0f0e (1, construire le cercle circonscrit)                           |

Préparation, de CM1-CM2 : 20907b18 v3 (isocèle, côté de même longueur), 6108cc4c v3 (codes de longueur), 5834743b v2
(codes d'angle), 5f2c283f v4 (nature d'après les longueurs), 3a888b08 (construire un triangle rectangle). Écartés : les
modèles « nommer une figure » qui mélangent triangles et quadrilatères ; les modèles de 5e.

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : 8 cases retenues sans erreur
prévue : e4b77481 v1, v2, v4 ; 7a3e2bc9 v1, v2, v3 ; ec11ca90 v2 (2 cases). Les modèles de la Préparation retenus en
ont (5c13d53e v4 et 6108cc4c v2 n'en ont pas, mais ne sont pas retenues). Les autres cases sont à choix ou à
construire.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-triangles-composition.py`](../../wip/questions/series-6e-triangles-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/9qDEp99brpzgFRjjJgbb1B (capacité `db`).

| Partie                      | Groupes · types                                                                                                      | Séries | À écrire |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Construire un triangle   | Construire un triangle C M A · Trois longueurs, un triangle ? C M A · Bilan (8)                                      | 7      | 8        |
| 2. Les angles d'un triangle | Somme des angles d'un triangle C M A · Angles des triangles particuliers C M A · Problèmes d'angles M P · Bilan (15) | 9      | 11       |
| 3. Le cercle circonscrit    | Médiatrices et cercle circonscrit C M A P · Bilan (6)                                                                | 5      | 4        |
| Préparation                 | Les triangles au CM1 et au CM2 : 20907b18 v3 · 6108cc4c v3 · 5834743b v2 · 5f2c283f v4 · 3a888b08                    | 1      | 0        |

22 séries, 89 questions (comptées par le script de la composition ; cartes pour 0). **23 modèles à écrire**
(`grades: ['6']`) : 4 cartes (construire un triangle, somme des angles, triangles particuliers, cercle circonscrit),
4 vrai/faux, 11 Méthodes (instruments, étapes des deux constructions, trois longueurs, troisième angle, trois mesures,
isocèle, rectangle, construction après calcul, étapes du cercle circonscrit, nombre de médiatrices), 4 Problèmes (toit,
deux triangles côte à côte, maison, à égale distance de trois maisons).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les triangles au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 8 cases des modèles repris : les écrire dans ce chantier, avec une phase 0 à part ?
   Recommandation : oui.
4. Méthode M4 « comparer la plus grande longueur à la somme des deux autres » : le BO de 6e en fait une remarque au
   compas (l'inégalité triangulaire est énoncée en 5e), mais f06e45e8 v8 la fait déjà dire (« KL est trop long »).
   La garder ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » : composition validée ; **2. oui** (Préparation « Les triangles au CM1 et au CM2 », `niveauxPreparation:
["CM1", "CM2"]`) ; **3. oui** (erreurs prévues des modèles repris dans ce chantier, phase 0 à part) ; **4. oui** (M4
gardée).

## Lot des modèles : phase 0 (proposée le 2026-12-15)

23 modèles neufs, en brouillon, `grades: ['6']`, rangés sous « triangles » (`892e4d01`, nœud de tous les points du
chapitre : aucun rangement refusé à prévoir). Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part,
non évaluable) et 4 vrai/faux ; **Méthodes** = choix **simple** de la démarche, sans calcul, ou étapes à ranger ;
**Problèmes** = cases à saisie, **3 erreurs prévues par case**, chacune avec son message au tutoiement, vérifiées sur
tous les tirages (aucune n'égale la bonne réponse, deux erreurs d'une case jamais égales). Chaque variation a un coup
de pouce et une correction. Cases à choix : pas d'erreur prévue (refusée par le générateur), le piège de chaque option
est dans la correction. Consignes courtes à l'impératif, de la liste commune (`enonces-redaction.md`). Titres (aucun
en prod, vérifié) préfixés « Cours : », « Vrai ou faux : », « Méthode : », « Problème : ». Question d'accès : personne
ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Construire un triangle · Cours** (6-173)

1. C1 Carte « Cours : construire un triangle » : croquis à main levée codé, avec les mesures ; trois longueurs → un
   côté à la règle, deux arcs de cercle au compas ; deux longueurs et l'angle entre elles → règle et rapporteur ; un
   côté et les deux angles à ses extrémités → rapporteur aux deux bouts ; isocèle, équilatéral, rectangle : les codes
   donnent les mesures qui manquent ; figure.
2. C2 « Vrai ou faux : construire un triangle », 3 var. : croquis en vraie grandeur (faux) ; 4, 5, 6 cm : un côté puis
   deux arcs (vrai, longueurs tirées) ; un côté et les deux angles à ses extrémités suffisent (vrai). ×2

**B. Construire un triangle · Méthodes** (6-173)

1. M1 « Méthode : quels instruments pour construire un triangle ? » choix simple, 3 var. : trois longueurs → règle et
   compas ; deux longueurs et l'angle entre elles → règle et rapporteur ; un côté et deux angles → règle et rapporteur
   (pièges : l'équerre seule ; le compas seul ; la règle seule). ×2
2. M2 « Méthode : construire un triangle de trois côtés donnés » : 4 étapes à ranger (tracer [AB] ; arc de centre A,
   rayon AC ; arc de centre B, rayon BC ; C au point commun, tracer [AC] et [BC]), longueurs tirées. ×1
3. M3 « Méthode : construire un triangle d'un côté et deux angles » : 4 étapes à ranger (tracer [AB] ; en A, une
   demi-droite à a° de [AB] ; en B, une demi-droite à b° de [BA] ; C au point commun), mesures tirées. ×1

**C. Trois longueurs, un triangle ? · Cours et Méthodes** (6-173)

1. C3 « Vrai ou faux : trois longueurs, un triangle ? », 3 var. : trois longueurs donnent toujours un triangle (faux) ;
   3, 4 et 8 cm : les arcs ne se coupent pas (vrai, longueurs tirées) ; le plus long côté plus court que les deux
   autres réunis : les arcs se coupent (vrai). ×2
2. M4 « Méthode : trois longueurs donnent-elles un triangle ? » choix simple : comparer la plus grande longueur à la
   somme des deux autres (pièges : comparer les deux plus petites ; ajouter les trois ; regarder si une longueur
   dépasse 10 cm), longueurs tirées. ×1

**D. Somme des angles d'un triangle · Cours et Méthodes** (C4, C5, M6 : 6-175 ; M5 : 6-176)

1. C4 Carte « Cours : la somme des angles d'un triangle » : Â + B̂ + Ĉ = 180° quelle que soit la taille ; exemple ;
   au plus un angle droit ou obtus ; figure (les trois angles bout à bout forment un angle plat).
2. C5 « Vrai ou faux : la somme des angles d'un triangle », 3 var. : plus grand triangle, plus grande somme (faux) ;
   deux angles obtus (faux) ; trois angles aigus (vrai). ×2
3. M5 « Méthode : trouver le troisième angle d'un triangle » choix simple : 180° − (B̂ + Ĉ) (pièges : B̂ + Ĉ ;
   180° − B̂ ; le mesurer sur la figure à main levée), mesures tirées. ×1
4. M6 « Méthode : trois mesures, un triangle ? » choix simple : ajouter les trois mesures et comparer à 180° (pièges :
   chacune plus petite que 90° ; chacune plus petite que 180° ; essayer de le construire), mesures tirées. ×1

**E. Angles des triangles particuliers · Cours et Méthodes** (6-174)

1. C6 Carte « Cours : les angles des triangles particuliers » : isocèle en A → B̂ = Ĉ, et deux angles égaux → isocèle ;
   équilatéral → 60° ; rectangle → angles aigus de somme 90° ; rectangle isocèle → 45° ; figures codées.
2. C7 « Vrai ou faux : les angles des triangles particuliers », 3 var. : isocèle en A, B̂ = Ĉ (vrai, sommet tiré) ;
   équilatéral avec un angle droit (faux) ; isocèle en A, Â = B̂ (faux). ×2
3. M7 « Méthode : les angles d'un triangle isocèle » choix simple, 2 var. : Â connu → (180° − Â) ÷ 2 (pièges :
   180° − Â ; Â ÷ 2 ; 180° − 2 × Â) ; B̂ connu → 180° − 2 × B̂ (pièges : 180° − B̂ ; (180° − B̂) ÷ 2 ; B̂). ×2
4. M8 « Méthode : les angles aigus d'un triangle rectangle » choix simple : rectangle en A, B̂ connu → Ĉ = 90° − B̂
   (pièges : 180° − B̂ ; 90° + B̂ ; B̂). ×1

**F. Problèmes d'angles · Méthodes et Problèmes** (6-176)

1. M9 « Méthode : calculer un angle avant de construire » choix simple : AB, Â et Ĉ donnés → calculer B̂ d'abord
   (pièges : tracer en A un angle de Ĉ ; tracer en B un angle de Ĉ ; c'est impossible), mesures tirées. ×1
2. P1 « Problème : le toit de la cabane » : pignon isocèle, angle au sommet s° (pair, de 100 à 130, sauf 120) ; angle
   avec le plancher, 1 case = (180 − s) ÷ 2 ; erreurs : 180 − s (pas partagé en deux) ; s ÷ 2 (l'angle au sommet
   partagé) ; s (l'angle au sommet recopié). s = 120 écarté : s ÷ 2 = 180 − s. ×1
3. P2 « Problème : deux triangles côte à côte » : A, B, C alignés, D hors de (AC) ; Â, ADB et Ĉ donnés ; 3 cases :
   ABD = 180 − a − d (erreurs : 180 − a ; 180 − d ; a + d) ; DBC = a + d (erreurs : ABD recopié ; 360 − ABD ;
   180 − a) ; BDC = 180 − (a + d) − c (erreurs : 180 − c ; 180 − (a + d) ; 180 − c − ABD) ; tirages gardés par
   `{{if}}` là où deux valeurs coïncident. ×1
4. P3 « Problème : la maison, un carré et un triangle » : un carré surmonté d'un toit, 2 var. ; 2 cases. v1, toit
   équilatéral : angle au sommet du toit (60 ; erreurs 90 ; 120 ; 180) et angle entre un mur et un pan du toit (150 ;
   erreurs 90 ; 120 ; 60). v2, toit rectangle isocèle (angle droit au sommet) : angle à la base du toit (45 ; erreurs
   90 ; 60 ; 30) et angle entre un mur et un pan du toit (135 ; erreurs 90 ; 45 ; 225). ×1

**G. Médiatrices et cercle circonscrit · Cours, Méthodes, Problèmes** (C8, P4 : 6-178 ; M10 : 6-207 ; M11 : 6-177)

1. C8 Carte « Cours : le cercle circonscrit à un triangle » : trois médiatrices concourantes en O ; O à la même distance
   des trois sommets (propriété de la médiatrice, ch. 9) ; le cercle de centre O passant par A passe par B et C ; O
   peut être hors du triangle ; figure.
2. M10 « Méthode : construire le cercle circonscrit » : 4 étapes à ranger (médiatrice de [AB] ; médiatrice de [BC] ; O
   leur point d'intersection ; cercle de centre O passant par A). ×1
3. M11 « Méthode : combien de médiatrices tracer ? » choix simple : deux (pièges : trois ; une seule ; aucune, le
   milieu d'un côté). ×1
4. P4 « Problème : à égale distance de trois maisons » choix simple, 2 var. (puits et trois maisons ; antenne et trois
   villages) : au point commun des médiatrices (pièges : milieu du plus long côté ; point commun des bissectrices ; à
   l'une des maisons) ; figure. ×2

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, C3, M1 à M4 ; partie 2 → C5, M5,
M6, C7, M7, M8, M9, P1 à P3 ; partie 3 → M10, M11, P4.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-15)

3 modèles repris, **8 cases** sans erreur prévue (variations depuis 1). Message au tutoiement et spec `incorrect`
pour chaque erreur ; là où une erreur égale la bonne réponse (ou une autre erreur) sur un tirage, un `{{if}}` la
remplace par une autre vraie erreur. Ensuite : export, `update-published-questions.ts` en simulation, lancé par David.

- **e4b77481 v1** (isocèle en A, B̂ = b, b de 30 à 70 ; Ĉ = b) : 180 − 2b (l'angle au sommet) ; (180 − b) ÷ 2 ;
  90 − b. Coïncidences à b = 60 et b = 45, gardées.
- **e4b77481 v2** (équilatéral : 60) : 180 (la somme) ; 90 ; 120.
- **e4b77481 v4** (rectangle en B, Ĉ = c, c de 25 à 60 ; Â = 90 − c) : 180 − c (angle droit oublié) ; 90 + c ; c
  recopié (gardé à c = 45).
- **7a3e2bc9 v1** (troisième angle, 180 − b − c) : 180 − b ; 180 − c ; b + c (gardés à b = c et b + c = 90).
- **7a3e2bc9 v2** (isocèle, Â = 2r connu ; B̂ = 90 − r) : 180 − 2r ; r ; 180 − r (gardés à r = 45 et r = 60).
- **7a3e2bc9 v3** (isocèle, B̂ = b connu ; Â = 180 − 2b) : 180 − b ; (180 − b) ÷ 2 ; b (gardés à b = 60).
- **ec11ca90 v2** (OB et OC d'après OA = u ÷ 2) : u, le diamètre ; u ÷ 4, le rayon partagé encore. Deux seulement par
  case : pas de troisième erreur réelle.

### Question posée à David

Les deux phases 0 (23 modèles neufs ; erreurs prévues de 8 cases) : oui ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » : les deux phases 0 validées telles quelles (23 modèles neufs ; erreurs prévues de 8 cases).

## Lot écrit (2026-12-15)

Générateurs `questions/series-6e-triangles.py` (23 neufs, préfixes `A-` à `G-` par groupe) et
`questions/series-6e-triangles-erreurs.py` (publiés). Sorties `scripts/questions/6e-series-triangles/` (23),
`…-erreurs/` (3), instantané `…-publies/` (3), lot `triangles-erreurs-6`.

- `question:specs` : code 0 sur les 26 fichiers ; aucun avertissement sur les 23 neufs, ni sur les 8 cases des publiés.
  Message cassé exprès dans ec11ca90 : spec rouge (8/9, code 1).
- Tirages énumérés : neufs 39 818 (P1, P2, C3, M6, M9) ; publiés 1 301 : aucune erreur n'égale la bonne réponse,
  deux erreurs d'une case égales seulement en doublon sans effet (même message, `{{if}}`).
- Ordre affiché des étapes (`ranger-attendus.ts`) : M2, M3, M10 `['3', '0', '1', '2']`.
- `create-questions` simulé contre la prod : 23 à créer, 0 en base. Essai local (copie dans le scratchpad) : 23 créés ;
  aperçus admin de C1, C4, C6, C8, P1, P2, P3 (v2), P4 (`pnpm voir --chrome`) : figures lisibles sur iPhone, 0 erreur
  de console. En WebKit, la carte de cours s'affiche verso en miroir (artefact de capture connu).
- Simulation `update-published-questions --lot triangles-erreurs-6` : 3 cibles, seuls `variations` et `testSpecs`
  changent.

Écarts avec la phase 0 :

- **P2** : tirages restreints par conditions (a ≠ d, a + d ≠ 90, 2a + d ≠ 180, a + 2d ≠ 180, 2(a + d) ≠ 180 + c,
  a + d + c < 170) au lieu de `{{if}}` : aucune coïncidence, aucune réponse négative.
- **P3 v2** (toit rectangle isocèle), case « angle à la base » : deux erreurs (90, 60), pas de troisième réelle.
- **M7** v1 : a ≠ 60 et a ≠ 90 (une option fausse y serait juste) ; v2 : b ≠ 60. **M8** : b ≠ 45.
- **Publiés** : chaque `{{if}}` reprend valeur et message d'une erreur précédente ; e4b77481 v1 : la première erreur
  passe de 90 − b à 180 − 2b pour b = 45. 5 tirages n'ont plus qu'une valeur d'erreur (b = 60 ou c = 45 : triangle
  équilatéral ou rectangle isocèle, où les erreurs se confondent).

- PR du lot #4138 mergée (2026-12-15) ; conflit avec `main` dans `update-published-questions.ts` (lot
  `series-2de-droites`), résolu en gardant les deux lots, simulés tous deux.

## Brouillons et rangement (2026-12-15)

- `create-questions --publier` (David) : 23 brouillons créés en prod, ids commités sur la branche de rangement.
- Migration `20261215140436_questions_6_series_triangles_rangement_tags.sql` : 23 modèles sur « Géométrie › Figures
  planes › triangles », points 6-173 (construire, trois longueurs), 6-174 (triangles particuliers), 6-175 (somme),
  6-176 (calculer un angle), 6-177, 6-178, 6-207 (cercle circonscrit) ; test `migrations-rangement-tags` vert.
- `security-auditor` : aucun finding bloquant (même gabarit que la migration de l'algèbre, 23 ids seuls touchés,
  gardes vérifiées sur la prod, aucun accès gagné).
- `update-published-questions --lot triangles-erreurs-6 --publier` (David) : 3 modèles modifiés, relus conformes,
  toujours publiés.
- Question d'accès : David d'accord (personne ne gagne d'accès). PR #4142 mergée.
- `db:migrate` (David), depuis un worktree détaché sur `origin/main` (le dépôt principal, occupé par une autre session,
  était en retard) : il a poussé aussi `20261215125439_questions_2de_series_droites_rangement_tags` (session des
  droites de 2de, mergée). Vérifié en prod : 23 brouillons sous « triangles », 23 tags.

## Fichier des séries (2026-12-15)

- Relecture (validation 4) : David « je valide » (2026-12-15), aucune correction. Publication des 23 modèles
  (`publier-lot --publier`, David) : 23/23 publiés, statut relu.
- `docs/wip/questions/series-6e-triangles-fichier.py` → `scripts/series/chapitres/6-triangles.json` : 22 séries (dont la
  Préparation), 93 items (89 questions + 4 cartes, comme la composition) ; aucun titre déjà pris dans les fichiers de 6e.
- Simulation contre la prod : 22 séries prêtes, 0 refus.
- Essai local (vrai modèle de chapitre en local ; chapitre d'essai dans « 6A West Bay », lien, `source_id` de sa
  Préparation ; 23 neufs publiés en local) : 22 enregistrées, rattachées, publiées ; relance : rien d'écrit. Page du
  chapitre côté prof (`--ordi`) : Préparation, trois parties, groupes, bilans en fin de partie, 0 erreur de console.

- `creer-series-chapitre --publier` (David) : 22 séries enregistrées, 22 rattachées au modèle, 0 publication
  (0 chapitre lié). Vérifié en prod : 22 rattachements, 21 typées toutes avec notion et partie, 1 Préparation.
- Fin : journal d'année coché (ch. 12, ligne « Préparations à revoir ») ; pas de journal d'année de 5e, et rien sur
  les triangles dans les Préparations à revoir de 2de ; deux pièges ajoutés au skill `series-chapitre`.

## Journal

- 2026-12-15 : chapitre retrouvé, 7 points, 7 modèles de 6e et 8 de CM exportés et lus ; composition et page publiées.
- 2026-12-15 : composition validée par David (4 × oui) ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-15 : phases 0 validées ; lot écrit (23 neufs, erreurs de 3 publiés), specs vertes, essai local, aperçus vus.
- 2026-12-15 : PR du lot #4138 mergée ; worktree de rangement ouvert.
- 2026-12-15 : 23 brouillons créés en prod (David) ; migration de rangement écrite, test vert.
- 2026-12-15 : erreurs des publiés écrites ; PR #4142 mergée ; `db:migrate` fait, rangement vérifié en prod.
- 2026-12-15 : relecture validée, 23 modèles publiés ; fichier des séries simulé et essayé en local.
- 2026-12-15 : 22 séries écrites en prod (David), vérifiées ; chantier clos.
