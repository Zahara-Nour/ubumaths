# Phase 0 — lot 3 du chantier `lois-post-bac` : données, simulation, indicateurs

_Rédigée le 2026-12-08, après #3774. **Validée par David le 2026-12-08** (« je suis tes recos » :
recommandations de Q-L3-1 à Q-L3-9). Journal : [lois-post-bac-progress.md](lois-post-bac-progress.md)._

Le lot 3 (D7) reprend les représentations « données et simulation » gardées par D6, et les ressources
de D8 qui ne sont pas encore faites :

- six représentations (D6) : histogramme d'une liste aux classes réglables ; boîtes à moustaches côte
  à côte ; diagramme en points ; nuage aux points qu'on déplace (droite et r en direct) ; carrés des
  écarts dessinés ; théorème central limite en simulation. La loi des grands nombres (`.fréquence`)
  reste telle quelle ;
- les indicateurs de D8 : mode, coefficient de variation, covariance, quartiles des deux moitiés à côté
  de ceux du programme, centrer-réduire une liste (score z), regrouper une liste en classes ;
- la simulation de D8 : tirer au hasard dans une liste, avec ou sans remise.

## Ce qui existe déjà (relevé du 2026-12-08, dans le code)

- **Histogramme** : le bloc ` ```histogramme ` d'un document dessine des classes **écrites par
  l'auteur** (`[a ; b[`, effectifs) ; `summarizeClasses` calcule densités, centres, médiane estimée
  (`classes.ts`). Rien ne regroupe une **liste brute** en classes, ni dans l'Atelier ni ailleurs.
- **Diagrammes de la vue Données** (`atelier/chart.ts`) : une liste de nombres a « Diagramme en
  bâtons », une liste qualitative « Diagramme en barres » et « Diagramme circulaire » ; ils passent par
  le parseur des blocs et `StatChart.svelte`.
- **Boîtes** : le bloc ` ```boite-a-moustaches ` empile déjà plusieurs boîtes horizontales sur un seul
  axe (`BoxPlotData`), avec `données:` calculée par `describeList` (quartiles du programme).
  `.comparer L M` (`atelier/compare.ts`) n'écrit qu'**un tableau d'indicateurs**, sans dessin ni
  phrase de conclusion (Q112), et seulement pour deux listes.
- **Diagramme en points** : n'existe nulle part.
- **Nuage** : action « Nuage de points » d'une carte de liste → le nuage dans le Graphe, qui suit la
  liste ; « Ajustement affine » crée une **fonction figée** (`fitDefinition`), qui ne suit pas un
  changement de la liste. `.ajustement L : M` écrit droite, point moyen G et r (mêmes textes que le
  bloc ` ```nuage `). Glisser un point existe pour la géométrie seulement (`point-drag.ts`). La
  covariance est calculée dans `bivariate.ts` mais jamais écrite.
- **Simulation** : `.échantillons L M N n` tire N échantillons d'une loi écrite en deux listes, dessine
  l'histogramme des moyennes et compte celles à moins de 2σ/√n de μ ; aucune courbe normale. La loi
  retenue d'une variable `X` se tire depuis L2h (`law-draw.ts` : tableau, binomiale, Poisson,
  géométrique, uniformes, exponentielle, normale).
- **`.stats`** : effectif, moyenne, médiane, min, max, étendue, variance, σ et s (L2b), Q1, Q3, écart
  interquartile, D1, D9. Ni mode, ni coefficient de variation, ni quartiles des deux moitiés.
- **Pièges des lots 1 et 2 qui valent ici** : l'historique ne réécrit jamais une ligne passée (Q-G-1) ;
  un dessin sous une ligne se manipule seul, « Revenir » et « Écrire » (L1g, L1h) ; les noms `.classes`,
  `.centrer`, `.tirer` sont libres.

## 1. Indicateurs dans `.stats` (D8)

`.stats 12 ; 15 ; 9 ; 15 ; 20 ; 15 ; 9` ajoute, à leur place :

- **Mode** : « Mode : 15 (3 fois) ». Plusieurs valeurs ex aequo : toutes, dans l'ordre croissant,
  jusqu'à 5 (« Modes : 9 et 15 (2 fois chacune) ») ; au-delà, « 7 valeurs reviennent 2 fois ». Toutes
  différentes : « Mode : aucune valeur ne revient ». Avec des effectifs (`.stats 1 ; 2 : 5 ; 8`) : la
  valeur de plus grand effectif.
- **Coefficient de variation** : « Coefficient de variation σ / moyenne ≈ 28,4 % », juste après s.
  Seulement si la moyenne est **strictement positive** (sinon la ligne n'est pas écrite : un
  coefficient d'une moyenne nulle ou négative n'a pas de sens, Q-L3-2).
- **Quartiles des deux moitiés** (tranché en D8) : après Q1 et Q3, **seulement quand ils diffèrent**
  de ceux du programme : « (méthode des deux moitiés, celle de certaines calculatrices : Q1 = 6,
  Q3 = 16) ». Vérifié dans la doc des constructeurs : TI (« 1-Var Stats ») et Casio réglé sur « Std »
  prennent la médiane de chaque moitié, la médiane exclue quand n est impair ; Casio « OnData » suit
  une règle de position, proche de celle du programme.
- Même texte dans `pnpm math` (la conduite est commune), golden de `.stats` recapturé.
- **Limite** : une seule valeur : pas de quartiles des deux moitiés (identiques). **Erreur** : aucune
  neuve.

## 2. Covariance dans `.ajustement` (D8)

Une ligne après r : « Covariance cov(x ; y) ≈ 4,25 (division par n) », comme σ. Pas dans le bloc
` ```nuage ` des documents (Q-L3-3).

## 3. Regrouper en classes et histogramme réglable (D6, D8)

**Dans la console** : `.classes L pas 5` (classes de largeur 5, la première commence au multiple de 5
au-dessous du minimum), `.classes L pas 5 de 0`, ou des bornes écrites `.classes L : 0 ; 5 ; 10 ; 20`
(classes inégales). Réponse : le tableau classe / effectif / fréquence / densité si les largeurs
diffèrent, puis l'histogramme (hauteur = densité dès que les largeurs diffèrent, comme le bloc).

**Dans la vue Données** : une action « Histogramme » sur la carte d'une liste de nombres, à côté de
« Diagramme en bâtons ». Classes de départ : une largeur ronde (1, 2 ou 5 × 10ᵏ) qui donne entre 5
et 12 classes. Sous le dessin, deux curseurs : **largeur** et **début de la première classe** ; le
dessin suit, rien n'est écrit (comme le curseur de F, L1f-b). Un bouton « Écrire » ajoute la ligne
`.classes L pas 2 de 10` qui correspond, dans la console (Q-L3-1).

- **Nominal** : 40 tailles de 151 à 188 cm → classes de 5 cm, de 150 à 190.
- **Limite** : une valeur sur une borne va dans la classe qui **commence** là (`[a ; b[`, comme le
  bloc) ; la dernière classe est fermée si le maximum tombe sur sa borne. Plus de 50 classes :
  refus (« prends un pas plus grand »).
- **Erreur** : liste qualitative, pas nul ou négatif, bornes non croissantes, valeurs hors des bornes
  écrites (« 3 valeurs sont hors des classes : 2, 25, 31 »).

## 4. Diagramme en points (D6)

Une action « Diagramme en points » sur la carte d'une liste de nombres : chaque individu est un point,
empilé au-dessus de sa valeur, sur un axe gradué. Moyenne et médiane marquées sous l'axe (un petit
triangle chacune, nommées).

- **Limite** : au plus 100 individus et 40 valeurs distinctes ; au-delà, la carte le dit et propose
  l'histogramme (Q-L3-4). Valeurs décimales proches (12,1 et 12,15) : empilées à leur valeur exacte,
  pas regroupées.
- **Erreur** : liste qualitative → l'action n'y est pas (le diagramme en barres y est déjà).

## 5. Boîtes côte à côte sous `.comparer` (D6)

`.comparer L M` garde son tableau et ajoute dessous les **boîtes empilées sur un même axe**, une par
liste, nommées (le dessin du bloc ` ```boite-a-moustaches `, quartiles du programme). `.comparer`
accepte **de 2 à 5 listes** (`.comparer L M N`). Toujours **aucune phrase de conclusion** (Q112).

- **Limite** : une liste d'une seule valeur : boîte réduite à un trait. **Erreur** : liste
  qualitative (déjà refusée), plus de 5 listes.

## 6. Nuage aux points qu'on déplace, carrés des écarts (D6)

Sous `.ajustement L : M`, un **dessin du nuage** (comme le dessin d'un test sous `.test`) : les points,
la droite des moindres carrés, le point moyen G. On **glisse un point** : la droite, G, r et
l'équation suivent sous le dessin ; la ligne tapée et les listes ne changent pas (Q-G-1). « Revenir »
remet les points ; « Écrire » ajoute en bas de l'historique `.ajustement` avec les valeurs du dessin
écrites en clair (Q-L3-5).

**Carrés des écarts** : un bouton « Carrés des écarts » dessine, pour chaque point, le carré dont le
côté est l'écart vertical à la droite (teinte d'accent légère), et écrit leur somme. Un second bouton
« Droite à la main » ajoute une droite à deux poignées : sa somme des carrés s'écrit à côté de celle
des moindres carrés, qui reste la plus petite (Q-L3-6).

- **Nominal** : 8 points ; glisser le point le plus haut vers le bas fait chuter r de 0,95 à 0,71.
- **Limite** : au plus 50 points dans le dessin (le Graphe garde les nuages plus grands) ; tous les x
  égaux : pas de droite, la phrase le dit et le dessin reste.
- **Erreur** : celles de `.ajustement` aujourd'hui.

## 7. Théorème central limite (D6)

`.échantillons X 1000 30` : 1000 échantillons de taille 30 de la **loi retenue de X** (celles que
tire L2h), en plus de l'écriture actuelle par deux listes. Sous l'histogramme des moyennes :

- un bouton « Courbe N(μ ; σ²/n) » qui superpose la densité normale (aire de l'histogramme = 1) ;
- un **curseur n** (de 1 à 100) : les échantillons se retirent à la même graine, l'histogramme se
  refait ; on voit une loi exponentielle (n = 1, très dissymétrique) prendre la forme d'une cloche
  (Q-L3-7).

Le texte actuel (« … ont une moyenne à moins de 2σ/√n de μ ») est gardé. La même courbe pour
`.échantillons L M N n`.

- **Limite** : bornes de `SIMULATION_LIMITS` (1000 × 1000) ; loi sans variance finie : aucune parmi
  celles que tire L2h. **Erreur** : Student, khi-deux, somme de lois : refusés comme en L2h.

## 8. Centrer-réduire et tirer dans une liste (D8)

- **`.centrer L`** crée une liste `Z` (nom libre suivant) : zᵢ = (xᵢ − moyenne) / écart type ; le texte
  dit la moyenne et l'écart type utilisés (Q-L3-8). Écart type nul : refus.
- **`.tirer L 5`** crée une liste de 5 individus tirés **sans remise** (`avec remise` pour l'autre),
  graine dans l'en-tête comme `.échantillons`. Liste qualitative acceptée. Sans remise et plus que
  l'effectif : refus (Q-L3-9).

## Où ça marche

Dans l'Atelier ; dans `pnpm math` pour les textes (`.stats`, `.ajustement`, `.classes`, `.centrer`,
`.tirer`), sans dessin. Aucun bloc neuf dans les documents au lot 3.

## Découpage proposé (une PR chacune)

1. **L3a — Indicateurs** : mode, coefficient de variation, quartiles des deux moitiés dans `.stats`,
   covariance dans `.ajustement` (§ 1, § 2).
2. **L3b — `.classes` et histogramme réglable** (§ 3).
3. **L3c — Diagramme en points** (§ 4).
4. **L3d — Boîtes côte à côte**, `.comparer` jusqu'à 5 listes (§ 5).
5. **L3e — Nuage aux points qu'on déplace** (§ 6, sans les carrés).
6. **L3f — Carrés des écarts et droite à la main** (§ 6).
7. **L3g — Théorème central limite** (§ 7).
8. **L3h — `.centrer` et `.tirer`** (§ 8).

## Ce qui n'est pas dans le lot 3

- Plus tard (D6, D8) : boîte avec valeurs aberrantes, courbe des fréquences cumulées dans l'Atelier,
  diagramme quantile-quantile, rééchantillonnage, test par permutation, estimation de π, asymétrie et
  aplatissement, corrélation de rang, jeux de données d'exemple.
- Ensuite (D3) : hypergéométrique, Fisher, gamma, bêta.

## Questions à David — tranchées le 2026-12-08 (toutes selon la reco)

En mots simples, avec ma recommandation. « Je suis tes recos » valide tout.

- **Q-L3-1 — Où vit l'histogramme d'une liste ?**
  (a) **Aux deux endroits** : l'action « Histogramme » de la carte (curseurs largeur et début) et la
  commande `.classes L pas 5` dans la console (tableau + dessin), « Écrire » passant de l'un à l'autre.
  (b) La carte seulement. (c) La console seulement. **Reco : (a)** : la carte pour chercher de bonnes
  classes, la commande pour garder le tableau des effectifs.
- **Q-L3-2 — Coefficient de variation quand la moyenne est nulle ou négative** (températures en °C).
  (a) **La ligne n'est pas écrite.** (b) Elle est écrite avec |moyenne|. **Reco : (a)**.
- **Q-L3-3 — La covariance dans le bloc ` ```nuage ` des documents.**
  (a) **Non, dans `.ajustement` seulement** (les cours de lycée déjà écrits ne changent pas).
  (b) Partout, comme r. **Reco : (a)**.
- **Q-L3-4 — Diagramme en points, beaucoup d'individus** (300 notes).
  (a) **Refus au-delà de 100 individus ou 40 valeurs distinctes**, avec « prends l'histogramme ».
  (b) Un point pour plusieurs individus (« • = 5 élèves »). **Reco : (a)** : un point = un individu,
  c'est ce qui rend ce diagramme lisible.
- **Q-L3-5 — Ce que change le glisser d'un point du nuage.**
  (a) **Le dessin seul**, avec « Revenir » et « Écrire » (comme les poignées de l'aire au lot 1).
  (b) Les listes elles-mêmes (le Graphe, la grille et toutes les lignes qui les citent bougent).
  **Reco : (a)** : les données de l'élève ne changent jamais en silence.
- **Q-L3-6 — Carrés des écarts : une droite à régler soi-même ?**
  (a) **Oui, « Droite à la main »** à deux poignées, sa somme des carrés à côté de la plus petite.
  (b) Les carrés de la droite des moindres carrés seulement. **Reco : (a)** : c'est ce qui fait
  comprendre « moindres carrés ».
- **Q-L3-7 — Théorème central limite : curseur sur n ?**
  (a) **Oui, de 1 à 100**, les tirages refaits à la même graine. (b) Pas de curseur : on retape la
  ligne avec un autre n. **Reco : (a)** : voir la cloche apparaître quand n grandit est tout l'intérêt.
- **Q-L3-8 — `.centrer L` : quel écart type ?**
  (a) **σ (division par n)**, celui du programme, le texte disant « écart type σ ». (b) s (division
  par n − 1), celui des logiciels de statistique. (c) σ par défaut, `avec s` pour l'autre.
  **Reco : (c)**, comme D1 qui propose les deux.
- **Q-L3-9 — `.tirer L 5` : avec ou sans remise par défaut ?**
  (a) **Sans remise** (un échantillon d'individus, comme un sondage), `avec remise` pour l'autre.
  (b) Avec remise par défaut. **Reco : (a)**.
