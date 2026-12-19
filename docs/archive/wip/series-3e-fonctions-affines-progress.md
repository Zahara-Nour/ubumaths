# Chantier `series-3e-fonctions-affines` — séries « Je vérifie que j'ai compris », Fonctions affines (3e)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : ✅ chantier clos (2026-12-15) : 13 séries (12 du bloc + 1 de Préparation) en prod, rattachées au
  modèle de chapitre (aucun chapitre de classe lié pour l'instant) ; 11 modèles neufs publiés, 3 publiés complétés,
  `b213f446` déplacé · **Prochaine action** : aucune · **En attente de David** : rien · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Lire une droite : les fonctions affines »**, `112d8ebb-68c8-4ca2-b96a-d6f2903632fd`, grades
  `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :
  - nœud « Fonctions affines » (`01303d39`, notion, Fonctions) : **3-044** (reconnaître une fonction affine,
    expression ou droite), **3-066** (calculer une image) ;
  - nœud « coefficient directeur et ordonnée à l'origine » (`e3f91bf9`) : **3-045** (lire graphiquement b),
    **3-067** (lire graphiquement a).
- Sous-nœuds de « Fonctions affines » : « expression et droite » (`7e573da7`), « coefficient directeur et ordonnée à
  l'origine », « équations », « variations et signe » (2de), « fonction linéaire » (ch. 7).
- BO : « Définir et utiliser les fonctions affines. Déterminer graphiquement les coefficients d'une fonction
  affine. » Aucun prolongement.

## Inventaire (prod, publiés, 2026-12-15)

3e sur les points : `2d29792b` (vocabulaire, choix, 4 var.), `0d43f797` (reconnaître sur l'expression, 12), `1c5bce2c`
(reconnaître sur la courbe, 12 images), `9414e0a3` (a et b sur l'expression, 8), `15ddcc75` (image, 6), `7c07749c`
(point sur la droite, 2), `c64028b0` (lire b, 3), `0d0e88f5` (a entier, 2), `b9771108` (a fractionnaire, 2),
`51a8db37` (expression lue sur la droite, 3), `b213f446` (tracer, 5 ; rangé sous 3-039, à déplacer), `8725107f`
(expression par deux images, 3e et 2de, point 2-322). Brouillon `27ac630c` (« Relier une droite à sa fonction
affine », chantier « associer ») en attente de l'essai de David.

Voisins lus : `c94c0a9d` (Méthode image ou antécédent avec f(x) = 3x − 2, ch. 5) ; 2de en notation mx + p (`3d2b0f2b`,
`84509189`, `912d267f`, `ddb2bf4e`, `1354f768`, `d49de3f3`, variations et signe) : non repris ; 4e `cb545bd7`,
`e678f1d0` (formules, tarifs) : déjà au ch. 5 ; 5e `d4f38d30`, `d4d56c1b` (coordonnées) pour la Préparation.
Aucun Cours ni Méthode de 3e sur les fonctions affines, aucun Problème propre.

`question:specs --template` : tout vert. Sans erreur prévue sur les variations retenues : `15ddcc75` (v0),
`d4f38d30` (v0, Préparation) → complétés dans le lot. `b213f446` v0 : point B(1 ; ±6) de la correction hors du repère
pour a = b = ±3 (alerte de la page à cocher) → corrigé dans le lot. 3-039 garde 9 modèles publiés après le
déplacement de `b213f446`.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-fonctions-affines-composition.py`](../../wip/questions/series-3e-fonctions-affines-composition.py)
(`--total` : 74 questions dans le bloc et la Préparation, plus 2 cartes ; 12 séries du bloc).
Page unique : https://claude.ai/artifact/1YaiTxRbJw1tmssYT3MiXL (découpage et composition en tête, puis les 15 modèles
publiés retenus).

| Partie            | Groupe                           | Notion                                        | Types                                       |
| ----------------- | -------------------------------- | --------------------------------------------- | ------------------------------------------- |
| Fonctions affines | Expression d'une fonction affine | expression et droite                          | Cours · Méthodes · Applications · Problèmes |
| Fonctions affines | Droite d'une fonction affine     | expression et droite                          | Cours · Méthodes · Applications             |
| Fonctions affines | Coefficients lus sur la droite   | coefficient directeur et ordonnée à l'origine | Cours · Méthodes · Applications · Problèmes |
| Fonctions affines | —                                | Fonctions affines                             | Bilan (15 q.)                               |

**11 modèles à écrire** (`grades: ['3']`) : 2 cartes (C1 la fonction affine ; C4 lire a et b sur la droite), 3
vrai/faux (C2, C3, C5), 3 Méthodes (M1 à M3), 3 Problèmes (P1 tarif affine, P2 deux tarifs, P3 droite en contexte).
Préparation : « Repère et coordonnées » (4 q., 5e).

### Questions posées à David

1. Une partie, trois groupes (deux sous « expression et droite », un sous « coefficient directeur et ordonnée à
   l'origine »), un bilan sous « Fonctions affines » ? Recommandation : oui.
2. Noms de groupe distincts de ceux du ch. 7 ? Recommandation : oui.
3. Pas de « Pour aller plus loin » ; `8725107f` réduit à sa variation 0 ? Recommandation : oui.
4. Préparation « Repère et coordonnées » (5e), `niveauxPreparation` = `["5"]`, `niveauxAcceptes` vide ?
   Recommandation : oui.
5. Déplacer `b213f446` sous 3-044 et « expression et droite » dans la migration du lot ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui », en réponse au message qui reprenait la page et les cinq recommandations : **1. oui** (une partie, trois
groupes, bilan sous « Fonctions affines ») ; **2. oui** (noms de groupe distincts du ch. 7) ; **3. oui** (pas de « Pour
aller plus loin », `8725107f` v0 seule) ; **4. oui** (`niveauxPreparation` = `["5"]`, `niveauxAcceptes` vide) ;
**5. oui** (`b213f446` déplacé dans la migration du lot).

## Lot des modèles : phase 0 (proposée le 2026-12-15, validée par David le même jour : « oui »)

11 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, titres vérifiés absents de la prod.
Cartes = modèles à part (`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple**, sans calcul (le
piège de chaque option va dans la correction : une case à choix ne porte pas d'erreur prévue) ; cases = nombre,
**3 erreurs prévues par case** (vraies erreurs d'élèves, avec leur message), aucune ne valant la bonne réponse sur un
tirage (parcours des tirages par script, bascule `{{if}}` sinon). Chaque variation a un coup de pouce. Notation
f(x) = ax + b partout. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).
Rangement : 3-044, 3-066 (point sur la notion « Fonctions affines ») → nœud « expression et droite » ; 3-045, 3-067 →
« coefficient directeur et ordonnée à l'origine » (nœud du point).

**A. Expression d'une fonction affine** (3-044, 3-066)

1. C1 « Cours : la fonction affine », carte (3-044) : f(x) = ax + b ; a coefficient directeur, b ordonnée à l'origine ;
   b = 0 : fonction linéaire ; a = 0 : fonction constante ; image : multiplier par a, puis ajouter b ; exemple
   f(x) = 3x − 2 : f(4) = 10, f(0) = −2 ; représentation : une droite, qui coupe l'axe des ordonnées en (0 ; b).
2. C2 « Cours : vrai ou faux sur les fonctions affines », 4 var. (3-044) : f(x) = 5 − 2x est affine (vrai, a = −2,
   b = 5) ; f(x) = x² + 1 est affine (faux) ; une fonction linéaire est une fonction affine (vrai) ; f(x) = 3/x est
   affine (faux).
3. M1 « Méthode : expression d'une fonction affine, que faire ? », choix simple, 3 var. (3-044) : (x + 3)² − x² affine ?
   → développer et réduire, puis regarder si on obtient ax + b (pièges : non, à cause du carré ; oui, car il y a des
   x ; regarder seulement s'il y a un nombre seul) ; A(2 ; 7) sur la droite de f(x) = 3x + 1 ? → calculer f(2) et
   comparer à 7 (pièges : calculer f(7) ; résoudre 3x + 1 = 2 ; regarder si 2 et 7 sont dans l'expression) ;
   f(x) = 5 − 2x, coefficient directeur → −2, le nombre qui multiplie x, avec son signe (pièges : 5, le premier nombre
   écrit ; 2 ; −5).
4. P1 « Problème : un tarif affine, image et antécédent », deux cases, 2 var. (3-066) : salle de sport, abonnement b €
   (20 à 40) puis a € la séance (3 à 8) : prix de n séances ; nombre de séances pour p € (entier) ; taxi, prise en
   charge b € puis a € le km (a décimal, 1,2 à 1,8) : prix de d km ; distance pour p €. Erreurs, case 1 : a × n (b
   oublié) ; (a + b) × n ; a + b × n (a et b échangés). Case 2 : p ÷ a (b oublié) ; (p + b) ÷ a ; p − b.
5. P2 « Problème : comparer deux tarifs », deux cases, 2 var. (3-066) : piscine, tarif A : a € l'entrée ; tarif B :
   abonnement b € puis c € l'entrée ; case 1 : prix de n entrées avec B ; case 2, choix : le tarif le moins cher pour
   n entrées (A, B ; tirages sans égalité) ; v2 : location de vélo, à l'heure ou forfait plus un prix par heure.
   Erreurs, case 1 : c × n (abonnement oublié) ; (b + c) × n ; b + c.

**B. Droite d'une fonction affine** (3-044)

6. C3 « Cours : vrai ou faux sur la droite d'une fonction affine », 4 var. : la représentation graphique d'une fonction
   affine est une droite (vrai) ; toute droite représente une fonction affine (faux : une droite parallèle à l'axe des
   ordonnées) ; la droite de f(x) = 4 est parallèle à l'axe des abscisses (vrai) ; la droite de f(x) = 2x + 3 passe
   par l'origine (faux).
7. M2 « Méthode : quels points pour tracer la droite d'une fonction affine ? », choix simple, 2 var. : f(x) = 2x − 1 →
   (0 ; −1) et (1 ; 1) (pièges : (0 ; 2) et (1 ; 1) ; (−1 ; 0) et (2 ; 0) ; (0 ; −1) et (1 ; 2)) ; f(x) = −x/2 + 3 →
   (0 ; 3) et (2 ; 2) (pièges : (0 ; −1/2) et (2 ; 3) ; (3 ; 0) et (0 ; 2) ; (0 ; 3) et (2 ; 4)).

**C. Coefficients lus sur la droite** (3-045, 3-067)

8. C4 « Cours : lire a et b sur la droite d'une fonction affine », carte (3-067) : b, ordonnée du point où la droite
   coupe l'axe des ordonnées (f(0) = b) ; a : quand x augmente de 1, f(x) augmente de a ; entre deux points, a =
   déplacement vertical ÷ déplacement horizontal ; a > 0 la droite monte, a < 0 elle descend, a = 0 horizontale ;
   exemple sur une droite tracée (bloc ` ```courbe `).
9. C5 « Cours : vrai ou faux, lire a et b sur une droite », 4 var. (3-067) : b se lit où la droite coupe l'axe des
   ordonnées (vrai) ; … l'axe des abscisses (faux) ; si la droite descend, a est négatif (vrai) ; pour lire a, on
   avance de 1 vers le haut et on compte vers la droite (faux).
10. M3 « Méthode : lire a et b sur la droite d'une fonction affine », choix simple, 3 var. (3-067) : lire a → partir
    d'un point, avancer de 1 vers la droite, compter de combien on monte ou descend (pièges : où la droite coupe
    l'axe des ordonnées ; avancer de 1 vers le haut ; où elle coupe l'axe des abscisses) ; lire b → ordonnée du point
    sur l'axe des ordonnées (pièges : abscisse du point sur l'axe des abscisses ; ordonnée du point d'abscisse 1 ;
    f(1) − f(0)) ; « on avance de 3, on monte de 2 » → a = 2/3 (pièges : 3/2 ; 2 ; 5).
11. P3 « Problème : lire a et b sur une droite en contexte », deux cases, 2 var. (3-067) : location de voiture, coût
    C(d) = b + a·d tracé (b ∈ {20, 40, 60} €, a ∈ {0,2 ; 0,4 ; 0,6} €/km, graduations 50 km et 20 €, droite passant
    par des nœuds de la grille) : le forfait ; le prix d'un km. Erreurs, forfait : l'ordonnée du point d'abscisse
    100 ; 100 (une abscisse) ; l'augmentation pour 100 km. Prix d'un km : 100a (pas divisé par 100) ; b + 100a (prix
    total lu) ; 1/a. v2 : réservoir V(t) = V₀ − r·t (V₀ ∈ {40, 60, 80} L, r ∈ {2, 4, 5} L/min) : volume au départ ; de
    combien il diminue chaque minute (r, dit en mots). Erreurs, V₀ : V₀ ÷ r (instant où il est vide, lu sur l'axe
    des abscisses) ; V₀ − r (volume lu à t = 1) ; V₀ − 5r (volume lu à t = 5). r : −r (le signe, alors
    que « diminue de » est dit) ; V₀ ÷ r ; 5r (lu sur 5 minutes).

**D. Modèles publiés à compléter** (`export-question-templates.ts` puis `update-published-questions.ts` lancé par David) :

- `15ddcc75` v0 (image de c par ax + b) : a + c + b ; a × c (b oublié) ; a × (c + b).
- `d4f38d30` v0 (Préparation, lire les coordonnées) : coordonnées inversées (y ; x) ; signe oublié sur une
  coordonnée ; la même coordonnée deux fois.
- `b213f446` v0 : correction seule, B pris en x = −1 quand |a + b| > 5 (a = b = ±3), étape de calcul ajustée.

**E. Migration de rangement** : les 11 neufs (nœud + point ci-dessus) et `b213f446` (3-039 → 3-044, « Généralités sur
les fonctions » → « expression et droite » ; 3-039 garde 9 modèles publiés), écrite à la main pour `b213f446`
(`migration-rangement.ts` refuse un modèle déjà rangé). Question d'accès : personne ne gagne ni ne perd de lecture
(rangement de modèles, lus de même). Test rouge sans la migration, `security-auditor`, `db:migrate` par David.

## Lot écrit (2026-12-15)

- Générateurs (sur la branche du lot) : `questions/series-3e-fonctions-affines.py` → 11 modèles dans
  `scripts/questions/3-series-fonctions-affines/` ; `questions/series-3e-fonctions-affines-publies.py` → 3 publiés dans
  `scripts/questions/3-series-fonctions-affines-publies/`, lot `fonctions-affines-erreurs-3` de
  `update-published-questions.ts`.
- `question:specs` : 14 fichiers verts, aucun avertissement d'erreur prévue manquante sur les variations retenues
  (d4f38d30 garde le sien sur v2, v3, hors séries). Chaque erreur est vérifiée sur **tous** les tirages par les
  générateurs (aucune ne vaut la bonne réponse). Simulation `create-questions` contre la prod : 11 à créer, 0 en base ;
  `update-published-questions --lot fonctions-affines-erreurs-3` : 3 cibles, seuls `variations` et `testSpecs` changent.
- Base locale : 11 brouillons (copie), 3 publiés mis à jour ; aperçu admin (`pnpm voir`, iPhone) de P2 et P3 : énoncés,
  graphique, choix, cases, 0 erreur de console ; correction de `b213f446` v2 rendue avec B(−2 ; 0).
- **Écarts à la phase 0** :
  - `b213f446` : le point hors du repère est en **v2** (f(x) = n/2·x + b, B(2 ; −6) pour n = b = −3), pas en v0 (sa
    condition a ≠ b exclut a = b = ±3). Correction de v2 : B pris en x = −2 quand n·b = 9.
  - `15ddcc75` : « a + c + b » vaut la réponse pour a = c = 2 ; sur ce tirage, l'erreur bascule sur « a × c − b »
    (signe de b).
  - `d4f38d30` : deux erreurs par case (inversion, signe) ; « la même coordonnée deux fois » est l'inversion de la
    case 2.
  - P3 location : conditions b ≠ 100a et b + 100a ≠ 100 (erreurs distinctes de la réponse et entre elles), b ∈ {20, 40,
    60, 80} : 6 tirages. Réservoir : (80 ; 4) écarté (5r = V₀ ÷ r) et (40 ; 5) écarté (point de lecture à 10 min sous
    l'axe) : 7 tirages.
  - P1 : séances 4 à 12, prix pour 5 à 15 séances ; taxi a ∈ {1,2 ; … ; 1,8}, prise en charge 3 à 6 €.
- 2026-12-15 : #4121 (lot) mergée après fusion de `main` (conflit sur la liste des lots, les deux gardés). Worktree de
  rangement ouvert. Demandé à David :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-3e-fonctions-affines-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-3e-fonctions-affines-rangement/scripts/questions/3-series-fonctions-affines --publier`
  puis, depuis le dépôt principal : `pnpm tsx scripts/update-published-questions.ts --lot fonctions-affines-erreurs-3 --publier`.
- 2026-12-15 : David crée les 11 brouillons (6dbcc10a, 7a596506, c6a30a08, d4886570, 5f352295, d2f5d635, 3b107d4d,
  bd86ee42, 1250978f, d65fe544, 8df7498a) et met à jour 15ddcc75, b213f446, d4f38d30 (relus conformes, vérifiés en prod).
  Migrations `20261215101126` (rangement des 11) et `20261215101133` (b213f446 : 3-039 → 3-044) ; tests verts avec,
  10 rouges sans ; décor du test « déplacé ailleurs » sans triggers (le trigger refusait 3-039 sur « Fonctions
  affines ») ; `security-auditor` : aucun bloquant (non bloquant : pas d'assertion `tgenabled` après échec). PR #4122.
- 2026-12-15 : #4122 mergée ; `db:migrate` de David (a aussi poussé 2 migrations 2de déjà mergées) ; rangement vérifié en
  prod (12 modèles, nœud et point attendus). Page à cocher publiée pour la relecture.
- 2026-12-15 : David relit et valide les 11 brouillons, les publie (`publier-lot`). Fichier des séries simulé (13
  prêtes), essai local (13 enregistrées, relance vide, page du chapitre vue, 0 erreur de console), écrit en prod par
  David, vérifié (13 rattachées, 0 série typée sans notion), #4130 mergée. Chantier clos, journal archivé.
