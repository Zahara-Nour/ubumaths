# Chantier `series-3e-fonctions` — séries « Je vérifie que j'ai compris », Notion de fonction (3e)

## Reprendre ici

_Mis à jour le 2026-12-13, après #4037 : chantier clos._

- **État** : clos — 13 séries en prod (11 du bloc + 2 de Préparation), 11 modèles neufs publiés, 9 publiés complétés,
  `scripts/series/chapitres/3-fonctions.json` (#4037) · **Prochaine action** : aucune · **En attente de David** :
  rien · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire une dépendance : la notion de fonction »**, `c6382096-af98-4b72-8ddb-8f1befe9dd31`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 3 points reliés : **3-039** (représentations : formule, graphique, tableau de valeurs ; nœud « Généralités sur les
  fonctions », `acb6a17e`), **3-040** (image, antécédents ; « images et antécédents », `233d6b1b`, enfant de
  `acb6a17e`), **3-050** (structurer des programmes ; « blocs personnalisés », `262c14e2`, branche Algorithmique).
- Prolongement du BO : « méthode de simple fausse position » (y = ax) → fonctions linéaires, chapitre 7.

## Inventaire (prod, publiés, 2026-12-13)

7 modèles de 3e sur les 3 points : `4aaa75c0` (images puis points de la courbe), `6ad254b4` (formule, tableau,
courbe, 7 var.), `b213f446` (représenter une fonction affine), `7c7b7593` (image ou antécédent par une formule, 7 var.),
`d820232a` (image et antécédent : tableau, courbe, formule, 11 var.), `6897aa8b` (traduire f(a) = b, choix), `0a470416`
(bloc personnalisé, Scratch). Voisins lus : 4e (programmes de calcul, produire une formule, formule-tableau-graphique),
5e (lire un tableau, un graphique, tableau à partir d'une formule), 2de (cours, méthodes et lectures graphiques : niveau
suivant, non repris). Aucun Cours ni Méthode de 3e ; aucun problème de 3e en contexte.

**Rangé ailleurs** : `b213f446` (fonction affine, chapitre 10) est rangé sous 3-039 ; à déplacer sous le point des
fonctions affines au chapitre 10 (question 4).

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0) : `d820232a` (0, 1,
2, 3, 5, 6, 8), `6ad254b4` (0, 1, 2, 4 case 2), `0a470416` (0 à 3), `cb545bd7` (0, 1, 3), `e678f1d0` (0, 1), et pour la
Préparation `edcc194a` (0, 1), `bd2aa548` (0, 1), `87e396e4` (0 à 2), `6f3c6c5f` (0, 2) → complétés dans le lot.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-fonctions-composition.py`](../../wip/questions/series-3e-fonctions-composition.py).
Page unique : https://claude.ai/artifact/2cXVEGRw8QmCx1krxDoJ8u (découpage et composition en tête, puis les 12 modèles
publiés retenus).

| Partie                  | Groupe                               | Notion                        | Types                           |
| ----------------------- | ------------------------------------ | ----------------------------- | ------------------------------- |
| Notion de fonction      | Image et antécédent                  | images et antécédents         | Cours                           |
| Notion de fonction      | Avec une formule                     | Généralités sur les fonctions | Méthodes · Applications         |
| Notion de fonction      | Avec un tableau de valeurs           | Généralités sur les fonctions | Méthodes · Applications         |
| Notion de fonction      | Avec une courbe                      | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Notion de fonction      | Une grandeur en fonction d'une autre | Généralités sur les fonctions | Problèmes                       |
| Notion de fonction      | —                                    | Généralités sur les fonctions | Bilan (17 q.)                   |
| Structurer un programme | —                                    | blocs personnalisés           | Algorithmes                     |

11 séries du bloc ; **11 modèles à écrire** (`grades: ['3']`) : 2 cartes (fonction-image-antécédent ; trois façons de
donner une fonction), 2 Cours (vrai/faux), 4 Méthodes, 2 Problèmes (aire d'un rectangle ; hauteur d'une balle), 1
Algorithme (bloc qui calcule une image). Préparation : « Programmes de calcul » (3 q., 4e), « Lire un tableau ou un
graphique » (4 q., 5e).

### Questions posées à David

1. Partie à part « Structurer un programme », seule série Algorithmes, sans bilan (comme « Variables en programmation »
   au chapitre 4) ? Recommandation : oui.
2. Problèmes avec deux modèles de 4e (`cb545bd7` « Produire une formule », `e678f1d0` « Formule, tableau et
   graphique ») et Préparation de 4e et 5e : `niveauxAcceptes` et `niveauxPreparation` = `["4", "5"]` ? Recommandation :
   oui.
3. Pas de série « Pour aller plus loin » (le prolongement du BO relève des fonctions linéaires) ? Recommandation : oui.
4. `b213f446` (représenter une fonction affine) rangé sous 3-039 : le déplacer au chapitre 10, avec ses séries ?
   Recommandation : oui, à ce chapitre-là.

### Réponse de David (2026-12-13)

« Je valide », en réponse au message qui reprenait la page et les quatre recommandations : **1. oui** (partie
« Structurer un programme », seule série Algorithmes, sans bilan) ; **2. oui** (`niveauxAcceptes` et
`niveauxPreparation` = `["4", "5"]`) ; **3. oui** (pas de « Pour aller plus loin ») ; **4. oui** (`b213f446` déplacé au
chapitre 10, à ce chapitre-là ; noté dans le journal d'année).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

11 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, titres distincts des modèles de la prod.
Formes : cartes = modèles à part (`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple** ou étapes à
ranger, sans calcul (les pièges du choix tiennent lieu d'erreurs prévues) ; cases = nombre ou ensemble, **3 erreurs
prévues par case** (vraies erreurs d'élèves, avec leur message). Chaque variation a un coup de pouce. Question d'accès :
personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point : 3-039 →
« Généralités sur les fonctions » ; 3-040 → « images et antécédents » ; 3-050 → « blocs personnalisés ».

**A. Image et antécédent** (3-040)

1. C1 Carte « Fonction, image, antécédent » : f associe à chaque nombre x un seul nombre f(x) ; notation
   f : x ↦ f(x) ; f(x) est l'image de x ; si f(a) = b, a est un antécédent de b ; un nombre a une seule image, mais
   zéro, un ou plusieurs antécédents ; exemple f(x) = x² : f(3) = f(−3) = 9.
2. C2 Vrai ou faux, 4 var. : un nombre peut avoir deux images (faux) ; un nombre peut avoir plusieurs antécédents
   (vrai) ; f(3) = 7 signifie que 3 est l'image de 7 (faux) ; si g(x) = 2x + 5, l'image de 0 est 5 (vrai).

**B. Avec une formule**

3. M1 « f(x) = ax + b. On cherche l'antécédent de k : que faire ? », choix simple, 3 var. (antécédent de k ; image de
   k ; « le nombre qui a pour image k ») ; bonne réponse : résoudre ax + b = k, ou calculer f(k) ; pièges : l'autre
   démarche ; résoudre ax + b = 0 ; lire le coefficient a — 3-040.
4. M2 Calculer l'image de −3 par f(x) = 2x² − x : 4 étapes à ranger (remplacer x par (−3), entre parenthèses ;
   calculer le carré ; calculer les produits ; calculer la somme), 2 var. (f(x) = 3x² + 2x, image de −2) — 3-039.

**C. Avec un tableau de valeurs**

5. M3 « Dans ce tableau de valeurs, où lire… ? », choix simple, 2 var. (image de 3 : chercher 3 dans la ligne de x,
   lire en dessous ; antécédents de 3 : chercher 3 dans la ligne de f(x), lire au-dessus, tous) ; pièges : la ligne
   inversée ; un seul antécédent quand le tableau en montre deux ; « on ne peut pas le savoir » — 3-039.

**D. Avec une courbe** (3-039)

6. C3 Carte « Trois façons de donner une fonction » : formule f(x) = … ; tableau de valeurs (ligne x, ligne f(x)) ;
   courbe représentative = les points de coordonnées (x ; f(x)) ; A(a ; b) est sur la courbe si et seulement si
   f(a) = b ; lire une image (verticale puis ordonnée), des antécédents (horizontale puis abscisses).
7. C4 Vrai ou faux, 3 var. : A(2 ; 5) est sur la courbe de f si et seulement si f(2) = 5 (vrai) ; sur la courbe,
   l'image d'un nombre se lit sur l'axe des abscisses (faux) ; une droite verticale peut couper la courbe d'une
   fonction en deux points (faux).
8. M4 « Pour lire sur la courbe l'image de 2 (ou les antécédents de 2), par où partir ? », choix simple, 2 var. ;
   bonne réponse : de 2 sur l'axe des abscisses, verticale jusqu'à la courbe, lire l'ordonnée (image) ; de 2 sur
   l'axe des ordonnées, horizontale, lire les abscisses de tous les points rencontrés (antécédents) ; pièges : l'axe
   inversé ; s'arrêter au premier point ; lire la graduation au lieu du point de la courbe.

**E. Une grandeur en fonction d'une autre** (3-039)

9. P1 Rectangle de périmètre 20 cm, de largeur x : son aire est A(x) = x(10 − x) ; 2 var. (périmètre 20 : A(3), puis
   antécédents de 21 dans un tableau de valeurs donné, {3 ; 7} ; périmètre 24 : A(x) = x(12 − x), A(4) = 32,
   antécédents de 27, {3 ; 9}). Case 1, erreurs : 3 × 10 − 3 = 27 (priorités : x × 10 − x) ; 10 − 3 = 7 (le facteur x
   oublié) ; 2 × (3 + 7) = 20 (le périmètre au lieu de l'aire). Case 2, erreurs : {3} ou {7} seul (un antécédent
   oublié, deux erreurs) ; 21 cherché dans la ligne de x (message sur la ligne à lire).
10. P2 Hauteur d'une balle lancée, en mètres, en fonction du temps, en secondes, lue sur sa courbe (parabole, grille au
    pas 1, valeurs entières) ; 2 var. Case 1 h(1), erreurs : lecture inversée (l'antécédent de 1 à la place de
    l'image) ; graduation voisine (±1) ; la valeur de t au sommet. Case 2 « à quels instants la balle est-elle à
    4 m ? », ensemble de deux nombres, erreurs : un seul instant (deux erreurs : le premier, le second) ; h(4) au lieu
    des antécédents.

**F. Structurer un programme** (3-050)

11. G1 Un bloc qui calcule une image (Scratch), 2 var. : « définir f (x) : mettre [résultat] à ((x × x) − 3) », puis
    « f (4) ; dire (résultat) » → 13 ; « définir prix (n) : mettre [p] à ((2,5 × n) + 4) », « prix (6) ; dire (p) »
    → 19. Case, erreurs : priorités mal appliquées (x × (x − 3) = 4 ; 2,5 × (6 + 4) = 25) ; x × x lu 2 × x (5) ou
    - 4 oublié (15) ; bloc appliqué deux fois (f(f(4)) = 166) ou pas du tout (6).

**G. Modèles publiés à compléter** (erreurs prévues seulement, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David) : `d820232a` (variations 0, 1, 2, 3, 5, 6, 8 : ligne inversée,
lecture sur le mauvais axe, antécédent oublié), `6ad254b4` (0, 1, 2, 4 case 2 : priorités, carré d'un négatif,
lecture décalée), `0a470416` (0 à 3 : boucle comptée une fois de trop ou de moins, périmètre d'un seul carré, angle
du losange), `cb545bd7` (0, 1, 3 : prise en charge multipliée, aire en somme, signe du débit), `e678f1d0` (0, 1 :
lecture décalée, ordonnée de départ) ; Préparation `edcc194a` (0, 1 : programme appliqué dans le désordre, carré
oublié), `bd2aa548` (0, 1 : opérations remontées sans être inversées), `87e396e4` (0 à 2 : ligne inversée, colonne
voisine), `6f3c6c5f` (0, 2 : axe inversé, graduation voisine). Un agent `pedagogy-expert` pour ces 9 ; contrôle par
script que seuls `expectedErrors` et les specs ajoutées changent.

## Lot écrit (2026-12-13)

- Générateurs : [`questions/series-3e-fonctions.py`](../../wip/questions/series-3e-fonctions.py) → 11 modèles dans
  `scripts/questions/3-series-fonctions/` ; [`questions/series-3e-fonctions-publies.py`](../../wip/questions/series-3e-fonctions-publies.py)
  → les 9 publiés exportés de la prod dans `scripts/questions/3-series-fonctions-publies/` (87 erreurs prévues et 87
  specs ajoutées ; contrôle contre l'export : seuls `expectedErrors` et `testSpecs` changent).
- `question:specs` : 20 importables ; plus d'avertissement « aucune erreur prévue » sur les variations retenues.
  Simulation contre la prod : 11 à créer, 0 homonyme ; `update-published-questions --lot fonctions-erreurs-3` : 9
  cibles prêtes (preuves rouges sur le contenu actuel, attendues).
- Base locale : 11 brouillons (copie) ; aperçu admin (`pnpm voir`, iPhone) de P1, P2, G1 : tableau vertical, courbe
  de la balle, blocs Scratch « définir f (x) » rendus, 0 erreur de console.
- **Écarts à la phase 0** :
  - G1 v1 : prix (n) = 3n + 4 (et non 2,5n + 4 : pas de décimal dans les blocs) → 22 ; erreurs 30, 18, 6.
  - P1 : le tableau omet la valeur calculée en case 1 (A(3), A(4)), qui donne le second antécédent ; erreur « ligne
    de x » = ∅.
  - P2 : « h(4) au lieu des antécédents » remplacé par « instant du sommet » (h(4) tombait sur la hauteur demandée) ;
    case 1 : graduation au-dessous, au-dessus, temps recopié.
  - Publiés : `6f3c6c5f` complété sur les variations 0 et 1 (la 2, retenue en Préparation, avait déjà ses erreurs ;
    numéros mal convertis dans la phase 0) ; deux erreurs seulement (pas de troisième sûre) pour `d820232a` v6,
    `6ad254b4` v1 et v2, `0a470416` v1, `87e396e4` v1 ; erreurs écartées quand elles pouvaient valoir la bonne réponse.
- **Commandes pour David, après le merge** (chemins absolus du worktree, ids écrits sur la branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-3e-fonctions-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-3e-fonctions-rangement/scripts/questions/3-series-fonctions --publier`
  puis, depuis le dépôt principal à jour : `pnpm tsx scripts/update-published-questions.ts --lot fonctions-erreurs-3 --publier`.

## Journal

- 2026-12-13 : chapitre retrouvé, 3 points relevés, 12 modèles publiés retenus exportés et lus ; erreurs prévues
  manquantes relevées ; page unique publiée.
- 2026-12-13 : découpage et composition validés (« je valide », quatre recommandations) ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 du lot validée (« oui »). Lot écrit (11 neufs ; 9 publiés complétés par un agent
  `pedagogy-expert`, contrôle rejoué), essai local, PR ouverte.
- 2026-12-13 : #4022 mergée. Worktree de rangement ouvert sur `origin/main` (`data/series-3e-fonctions-rangement`).
  Création des brouillons et mise à jour des publiés demandées à David.
- 2026-12-13 : 11 brouillons créés en prod par David (C1 `5864581f` … P2 `4e2defd2`, ids dans les fichiers) ; 9 publiés
  mis à jour (`fonctions-erreurs-3`, 9/9 relus conformes). Migration de rangement générée
  (`20261213203245_questions_3_series_fonctions_rangement_tags.sql`) ; `migrations-rangement-tags.test.ts` vert avec
  (600 passés), rouge sans (5 échecs). `security-auditor` : aucun finding bloquant (prod lue : 11 brouillons sans nœud
  ni tag). #4030 mergée ; `migration list --linked` : seule `20261213203245` en attente ; `db:migrate` demandé à David.
- 2026-12-13 : `db:migrate` passé par David. Vérifié en prod : 11 brouillons rangés et tagués (7 « Généralités sur les
  fonctions » 3-039, 3 « images et antécédents » 3-040, 1 « blocs personnalisés » 3-050). Relecture demandée.
- 2026-12-13 : relecture validée par David (« je valide »). `publier-lot` en simulation : 11 brouillons passent le
  contrôle ; `garde-niveaux-tags` : aucun niveau manquant. Publication demandée à David.
- 2026-12-13 : 11 modèles publiés par David (`publier-lot --publier`, 11/11 relus). Fichier des séries généré
  (`questions/series-3e-fonctions-fichier.py`) : 11 séries du bloc + 2 de Préparation, 72 questions. Simulation en
  prod : 13 prêtes, 0 chapitre lié. Essai local (copie, modèle « Notion de fonction 3e (essai) » lié à un chapitre de
  « 3e (essai) », 13 brouillons locaux publiés) : 13 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu
  côté prof : Préparation en tête, 2 parties, groupes, bilan en fin de partie 1, 0 erreur de console. Groupe de la
  série Algorithmes nommé « Blocs personnalisés » (sinon le nœud s'affiche en minuscule) ; titre inchangé.
- 2026-12-13 : séries écrites en prod par David (13 enregistrées, 13 rattachées, 0 chapitre lié) ; vérifié en prod
  (notion, partie, groupe de chaque série ; Préparation dans sa section). #4037 mergée. Préparations des niveaux
  suivants relues : la ligne « 2 · Notion de fonction » de 2de attendait un Cours de collège sur image et antécédent
  (C1 `5864581f`, C2 `2d56e75d`) ; signalée à David. Chantier clos, journal archivé.
