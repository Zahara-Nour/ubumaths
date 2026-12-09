# Phase 0 — lot 1 du chantier `lois-post-bac` : lois de Poisson, Student, khi-deux, quantiles, représentations

_Rédigée le 2026-12-06. **Validée par David le 2026-12-06** (« je suis tes recos » : Q-L1-1 telle que proposée, (a) pour Q-L1-2 à Q-L1-7). Journal : [lois-post-bac-progress.md](lois-post-bac-progress.md)._

Le lot 1 (D3, D6, D8) couvre : trois lois nouvelles, les quantiles de toutes les lois, les calculs
précis loin du centre et pour n > 1000, les approximations annoncées, la loi d'une somme, et cinq
représentations (aire aux bornes qu'on fait glisser, densité et fonction de répartition côte à côte,
paramètres au curseur, deux lois superposées, quantile lu à l'envers).

## Ce qui existe déjà (relevé du 2026-12-06, dans le code)

- Cinq lois : `.binomiale`, `.géométrique`, `.uniforme`, `.exponentielle`, `.normale`, calculées par le
  registre (`mathAST/cli/core/law-commands.ts`), qui écrit le bloc ` ```loi ` et dessine sa scène.
  `P(X ⩽ 3)`, `E(X)` tapés seuls relisent la loi retenue. Exact en fractions pour les lois discrètes
  (binomiale jusqu'à n = 1000, `BINOMIAL_MAX_N`), flottants pour les lois à densité.
- Le bloc ` ```loi ` colorie déjà une aire à bornes **fixes** (`aire: P(2 ⩽ X ⩽ 5)`) et trace F(x)
  pour la loi uniforme et l'exponentielle (`répartition: oui`, refusé pour la normale : « pas de
  formule pour F(x) »).
- `seuil: P(X > k) ⩽ 0,05` (binomiale, géométrique) cherche déjà le plus petit k ; `intervalle: 95 %`
  donne l'intervalle de fluctuation binomial. **Aucun quantile pour les lois à densité** : Φ⁻¹ existe
  (`normalQuantile`) mais ne sert qu'aux tirages.
- Φ est précis dans les queues (Φ(−8) ≈ 6,2 × 10⁻¹⁶).
- Un paramètre qui a une valeur compte (`.binomiale X m p`), mais **lu une fois**, au moment de la
  commande : bouger le curseur de `m` ne refait pas la loi.
- **Les points d'un nuage ne se déplacent pas** (vérifié pour D6) : seuls les points de géométrie se
  glissent (`atelier/point-drag.ts`) ; ni ` ```nuage `, ni le graphique de `.ajustement`. C'est donc un
  outil neuf, au lot 3.
- Chantier voisin : la calculatrice (K12b, worktree `ubumaths-wt-calculatrice-k12b`) ajoute `.loi`
  (loi finie) et l'application Probabilités. Le lot 1 ne touche pas à cette application ; ses quantiles
  marcheront aussi sur une loi `.loi`.

## 1. Les trois lois nouvelles

**Écriture proposée** (Q-L1-1) :

| Loi      | Commande        | Dans un bloc                     | Paramètre                 |
| -------- | --------------- | -------------------------------- | ------------------------- |
| Poisson  | `.poisson X 3`  | `X ~ P(3)` ou `X ~ Poisson(3)`   | λ > 0                     |
| Student  | `.student T 10` | `T ~ T(10)` ou `T ~ Student(10)` | ν > 0 (degrés de liberté) |
| Khi-deux | `.khideux K 4`  | `K ~ χ²(4)` ou `K ~ khi2(4)`     | ν > 0                     |

- **Nominal** : `.poisson X 3` → « X suit P(3) », le diagramme en bâtons de k = 0 à 10 puis « … »
  (comme la géométrique, `jusqu'à:` pour aller plus loin), E(X) = 3, V(X) = 3, σ(X) ≈ 1,732.
  `P(X = 2)` → « P(X = 2) ≈ 0,224 ». `.student T 10` → la courbe en cloche, E(T) = 0,
  V(T) = 10/8 = 1,25. `.khideux K 4` → la courbe sur [0 ; +∞[, E(K) = 4, V(K) = 8.
- **Limite** :
  - Student à ν ⩽ 1 : « E(T) n'existe pas pour ν ⩽ 1 » ; à 1 < ν ⩽ 2 : E(T) = 0 et « V(T) n'existe pas
    pour ν ⩽ 2 » (pas de valeur infinie écrite).
  - ν non entier (`.student T 12,4`) **accepté** : le test de Student à deux échantillons (lot 2) en
    donne (Q-L1-2).
  - P(X = 2,5) pour Poisson → 0, avec la note « X ne prend que des valeurs entières » (comme les
    autres lois discrètes).
  - Le khi-deux à ν = 1 ou 2 : la courbe part de l'infini ou d'un point fini en 0, dessin coupé en haut
    avec la mention « la courbe monte au-delà du cadre ».
- **Erreur** : `.poisson X -2` → « P(λ) : λ est un nombre strictement positif » ; `.student T 0` →
  « T(ν) : ν est un nombre strictement positif » ; λ ou ν au-delà de 1 000 000 → refus qui dit la
  borne. Lettre déjà prise (liste, fonction) : même refus que les autres lois.

## 2. Quantiles de toutes les lois

**Écriture proposée** (Q-L1-3) : la probabilité connue, la borne cherchée en `?`, comme le `?` des
blocs (`P = 1/2 ; ?`).

| L'élève tape (X ~ N(0 ; 1)) | Réponse                                            |
| --------------------------- | -------------------------------------------------- |
| `P(X ⩽ ?) = 0,95`           | `P(X ⩽ a) = 0,95 pour a ≈ 1,645`                   |
| `P(X > ?) = 0,05`           | `P(X > a) = 0,05 pour a ≈ 1,645`                   |
| `P(? ⩽ X ⩽ ?) = 0,95`       | `P(a ⩽ X ⩽ b) = 0,95 pour a ≈ −1,960 et b ≈ 1,960` |

- **Deux `?`** : autant de probabilité laissée de chaque côté (2,5 % à gauche, 2,5 % à droite), écrit
  sous la réponse. Pour une loi symétrique, l'intervalle est centré ; pour le khi-deux, il ne l'est pas
  (c'est celui des intervalles de confiance d'une variance).
- **Lois discrètes** : en général aucun k ne tombe pile. Réponse : le plus petit k tel que
  P(X ⩽ k) ⩾ 0,95, avec les deux probabilités qui le justifient, comme l'algorithme de seuil de
  Terminale ; pour X ~ P(4) : « k = 8 : P(X ⩽ 7) ≈ 0,949 < 0,95 et P(X ⩽ 8) ≈ 0,979 ⩾ 0,95 ». `P(X > ?) = 0,05` → le
  plus petit k tel que P(X > k) ⩽ 0,05 (même règle que `seuil:`). Deux `?` → l'intervalle de
  `intervalle: 95 %`. Si une valeur tombe pile, la réponse dit « = ».
- **Arrondi** : au millième (1,645 ; 1,960 ; 2,228), comme les tables ; `arrondi:` le change dans un
  bloc.
- **Où** : dans l'Atelier (une ligne après la loi, comme `P(X ⩽ 3)`), dans `pnpm math`, et dans le
  bloc ` ```loi ` (`probabilités: P(X ⩽ ?) = 0,95`), donc dans les fiches et les modèles de questions.
- **Limite** : `P(X ⩽ ?) = 0,5` pour N(μ ; σ²) → μ, écrit exact (« = »). Loi exponentielle,
  `P(X ⩽ ?) = 0,5` → `a = ln(2)/λ ≈ …` (valeur exacte écrite quand elle a une forme simple :
  uniforme, exponentielle ; sinon approchée).
- **Erreur** : probabilité 0, 1 ou hors de [0 ; 1] → « la probabilité est strictement entre 0 et 1 » ;
  `P(X = ?) = 0,2` → « un quantile se cherche avec ⩽, <, ⩾ ou > » ; `P(? ⩽ X ⩽ 3) = 0,4` (un seul
  `?` dans un encadrement) → refusé en v1, la phrase dit d'écrire `P(X ⩽ ?) = …` ; aucune loi
  retenue sur X → même refus qu'aujourd'hui pour `P(X ⩽ 3)`.

## 3. Calculs précis loin du centre, et n > 1000

- **Nominal** : `.normale Y 0 1` puis `P(Y > 8)` → « P(Y > 8) ≈ 6,2 × 10⁻¹⁶ » (deux chiffres
  significatifs, écriture scientifique), jamais « 0 » ni « ≈ 0,000 ». Même chose pour Student,
  khi-deux, Poisson, binomiale.
- **Probabilité proche de 1** (Q-L1-4) : `P(Y ⩽ 8)` → « P(Y ⩽ 8) ≈ 1 (l'événement contraire a une
  probabilité ≈ 6,2 × 10⁻¹⁶) », plutôt que « ≈ 1,000 ».
- **Binomiale au-delà de n = 1000** : jusqu'à n = 1 000 000. E et V restent exacts ; les
  probabilités deviennent approchées (« ≈ » au lieu de la fraction), calculées sans perte de
  précision relative. Le tableau des valeurs n'est plus écrit en entier : seulement autour de
  l'espérance, là où le diagramme a des bâtons visibles, avec la mention « valeurs hors du dessin :
  probabilité < 0,0001 ». Jusqu'à n = 1000, rien ne change (fractions exactes).
- **Limite** : probabilité plus petite que le plus petit nombre que la machine sait écrire (vers
  10⁻³⁰⁰, `P(Y > 40)`) → « P(Y > 40) < 10⁻³⁰⁰ », jamais « = 0 ».
- **Erreur** : n > 1 000 000 → « B(n ; p) : n au plus 1 000 000 ».
- **Tests** : valeurs de référence calculées par SciPy (installé à part sur le Mac, hors du projet),
  rangées dans `tests/fixtures/`, avec le script qui les produit ; écart relatif toléré 10⁻¹⁰, queues
  comprises.

## 4. Approximations annoncées

**Écriture proposée** : `.approcher X par N` ou `par P` (paramètres choisis par l'Atelier, qui le
dit), ou `.approcher X par Y` (une autre loi définie par l'élève, paramètres à lui).

- **Nominal** : `.binomiale X 100 0,3` puis `.approcher X par N` → « X ~ B(100 ; 0,3) approchée par
  N(30 ; 21) : même espérance, même variance », les bâtons et la courbe superposés. Ensuite
  `P(X ⩽ 25)` répond sur deux lignes :
  « P(X ⩽ 25) ≈ 0,163 (exacte) ; avec N(30 ; 21) : ≈ 0,138, écart ≈ 0,025 ».
- `.approcher X par P` (binomiale → Poisson de même espérance, λ = np) ; `.approcher T par Z` avec
  `Z ~ N(0 ; 1)` (Student et loi normale centrée réduite, la comparaison classique).
- **Correction de continuité** (discrète → densité) : Q-L1-5.
- **Pas de règle « l'approximation est valable si n ⩾ 30, np ⩾ 5… »** : elles varient selon les
  manuels ; l'écart affiché est le juge. (Les conditions d'application des tests sont au lot 2, D8.)
- **Limite** : `.approcher X par N` sur une loi déjà normale → « X suit déjà une loi normale » ;
  approcher par P une loi d'espérance négative ou nulle → refus qui le dit. Retaper une loi sur X
  retire l'approximation.
- **Erreur** : `.approcher X par Q` (famille inconnue) → la liste des choix ; X sans loi → « X n'a pas
  de loi : écris d'abord .binomiale X … ».

## 5. Loi d'une somme de deux variables

**Écriture proposée** : `S = X + Y`, X et Y deux variables aléatoires déjà définies, **supposées
indépendantes** — la phrase le dit toujours.

- **Nominal** : deux dés, `.uniforme X 1 6`, `.uniforme Y 1 6`, `S = X + Y` → « S = X + Y, X et Y
  supposées indépendantes », le tableau de S de 2 à 12 en fractions exactes (P(S = 7) = 1/6), le
  diagramme, E(S) = E(X) + E(Y) = 7, V(S) = V(X) + V(Y) = 35/6.
- Familles qui se reconnaissent : B(n ; p) + B(m ; p) = B(n + m ; p) ; P(λ) + P(μ) = P(λ + μ) ;
  N + N = N(μ₁ + μ₂ ; σ₁² + σ₂²) ; χ²(a) + χ²(b) = χ²(a + b). La phrase nomme la loi obtenue.
- Deux lois finies quelconques (dont `.loi` de K12b) : le tableau par toutes les paires.
- **Limite** : `S = X + X` → refus : « X + X = 2X, ce n'est pas la somme de deux tirages : définis
  une deuxième variable Y de même loi ». Somme dont le tableau dépasserait 1000 valeurs → refus qui
  le dit.
- **Erreur** : somme qu'on ne sait pas calculer en lot 1 (uniforme à densité + exponentielle,
  géométrique + binomiale…) → « Je ne sais pas encore donner la loi de cette somme ; E(S) = … et
  V(S) = … » (les moments, eux, se calculent toujours). `S = X − Y`, `S = 2X + 1`, `S = X × Y` :
  hors lot 1, refus qui le dit.

## 6. Représentations du lot 1 (D6)

### a. L'aire coloriée aux bornes qu'on fait glisser

- **Nominal** : après `P(1 ⩽ Y ⩽ 2)`, l'aire est coloriée avec une poignée sur chaque borne. Glisser
  une poignée **réécrit la ligne** (comme on glisse un point de géométrie : la ligne tapée change,
  tout suit), la probabilité se met à jour en direct.
- Aimantation : aux entiers pour une loi discrète (pas d'entre-deux) ; pour une loi à densité, aux
  entiers quand on passe près, sinon au centième.
- `P(Y ⩽ 2)` : une seule poignée ; la borne infinie ne se glisse pas.
- **Limite** : une poignée ne passe pas l'autre (elle s'arrête dessus) ; elle s'arrête au bord du
  dessin. Une loi discrète montre les bâtons comptés en couleur, pas une aire.
- **Où** (Q-L1-6) : dans l'Atelier seulement. Dans une fiche, un exercice ou le PDF, l'aire reste à
  bornes fixes, comme aujourd'hui.

### b. Densité et fonction de répartition côte à côte, reliées par un curseur

- **Nominal** : `répartition: oui` (bloc) ou le menu de la carte de la loi dans l'Atelier → deux
  dessins côte à côte (l'un sous l'autre sur téléphone). Un curseur en x : l'aire jusqu'à x à gauche,
  la hauteur F(x) à droite, la même valeur écrite (« F(1,2) ≈ 0,885 »).
- **Loi normale, Student, khi-deux** : F se dessine (calculée) ; seule sa **formule** reste non
  écrite. Le refus actuel « la loi normale n'a pas de formule pour F(x) » devient : le dessin, sans
  formule. Loi discrète : bâtons à gauche, escalier à droite.
- **Limite** : le curseur s'arrête aux bords du dessin. Dans le PDF : les deux dessins, sans curseur.

### c. Paramètres de la loi au curseur

- **Nominal** : `m = 10`, `s = 4` (des valeurs à curseur), puis `.normale Y m s` : bouger le curseur
  de `m` **refait la loi en direct** : la courbe glisse, les lignes `P(Y ⩽ 12)` et les quantiles en
  dessous se recalculent. Nouveau : aujourd'hui la valeur est lue une fois.
- **Limite** : un curseur qui passe par une valeur interdite (`s = 0`, `p = 1,2`) → la carte montre le
  refus à la place du dessin, et revient dès que la valeur redevient permise. Le cadre du dessin
  suit la loi, sans sauter à chaque cran (il s'élargit, ne rétrécit qu'au relâchement).

### d. Deux lois superposées

- Ce sont les approximations (§ 4) : la loi approchée en bâtons, l'autre en courbe ou en bâtons
  creux, une légende. Pas d'autre commande.

### e. Quantile lu à l'envers

- **Nominal** : la réponse à `P(X ⩽ ?) = 0,95` dessine l'aire de 0,95 et une flèche de l'aire vers
  la valeur a sur l'axe ; avec la fonction de répartition affichée (b), le trait part de 0,95 sur
  l'axe vertical, rejoint la courbe, puis descend sur a.
- Loi discrète : la flèche sur le bâton de k, l'escalier montrant le saut qui franchit 0,95.

### f. L1f-b : le curseur et le bouton (phase 0 du 2026-12-06, après #3732)

Relevé dans le code : les deux dessins de L1f-a sont des images figées (`StatChart.svelte`, rien
ne bouge) ; dans l'Atelier, une loi n'a pas de carte ni de menu : elle s'affiche **sous sa ligne de
calcul** (`CalculView.svelte`), avec les boutons de la ligne (Garder, Copier, Comment…). Le « menu
de la carte » du § b devient donc un **bouton de la ligne**. `.uniforme` et `.exponentielle`
montrent déjà F ; les autres lois, jamais dans l'Atelier.

**Le curseur**

- **Nominal, loi à densité** : `.normale Y 0 1`, F affichée. Sous les deux dessins, une réglette
  (curseur) ; on peut aussi glisser le doigt ou la souris directement sur l'un des deux dessins.
  À la position x = 1,2 :
  - à gauche, l'aire de −∞ à 1,2 est coloriée, un trait vertical en 1,2 ;
  - à droite, le point (1,2 ; F(1,2)) sur la courbe, avec des pointillés vers les deux axes ;
  - écrit sous les dessins : « F(1,2) = P(Y ⩽ 1,2) ≈ 0,885 », écrit comme si on avait tapé
    `P(Y ⩽ 1,2)` (même arrondi, même « ≈ 1 » loin du centre).
- **Départ** : le curseur part de la médiane (F = 0,5 : N(0 ; 1) → 0 ; E(0,5) → ln(2)/0,5 ≈ 1,386).
- **Pas** : un nombre rond, environ 1/100 de la largeur du dessin (0,01 ; 0,1 ; 1…), aimanté aux
  entiers quand on passe près (comme les poignées du § a).
- **Loi discrète** : B(10 ; 0,5). Le curseur saute d'entier en entier ; les bâtons jusqu'à k en
  couleur, les autres en gris ; à droite, le palier de l'escalier en k marqué ; « F(4) = P(X ⩽ 4)
  ≈ 0,377 ».
- **Ce qui était déjà dessiné** (aire d’un événement, lecture d’un quantile) quand le curseur
  bouge : **question Q-F-3**.
- **Clavier et lecteur d'écran** : la réglette se prend au Tab, flèches gauche / droite d'un pas,
  Début / Fin aux bords ; elle annonce « x = 1,2, F(1,2) ≈ 0,885 ».
- **Limite** : le curseur s'arrête aux bords du dessin ; une géométrique (bâtons coupés à 10)
  s'arrête au dernier bâton dessiné.
- **Limite** : χ²(1) (courbe coupée en haut du cadre) : rien de spécial, l'aire suit la courbe coupée.
- **Limite** : le PDF garde les deux dessins sans curseur (déjà le cas depuis L1f-a).
- **Erreur** : aucune ; le curseur n'existe que si F est dessinée.

**Le bouton de l'Atelier**

- **Nominal** : sous une ligne qui pose une loi qui se dessine (`.normale Y 0 1`, `.binomiale X 10
0,5`, `.poisson`, `.student`, `.khideux`, `.géométrique`), un bouton **« Répartition »**
  (enfoncé / relâché, comme « Résumé / Détaillé ») : enfoncé, F apparaît à côté de la loi, avec le
  curseur ; relâché, la loi seule.
- `.uniforme` et `.exponentielle` : le bouton existe aussi, **enfoncé au départ** (rien ne change
  pour elles).
- **Limite** : pas de bouton quand F ne se dessine pas : B(100 ; 0,3) (ni bâtons ni escalier), loi
  donnée par un tableau, somme `S = X + Y` posée par tableau.
- **Limite** : le choix reste quand on retape la ligne ou qu'on revient sur la page ? → **Q-F-4**.

**Questions à David (L1f-b) — tranchées le 2026-12-06 : « je suis tes recos », (a) à chacune des quatre questions ; départ à la médiane, pas d’un centième, bouton « Répartition »**

- **Q-F-1** : où le curseur apparaît : (a) partout à l'écran (Atelier, fiche, cours), **sauf dans
  une question d'exercice** où il donnerait la réponse (« calcule P(X ⩽ 4) ») (recommandé) ;
  (b) partout à l'écran ; (c) dans l'Atelier seulement.
- **Q-F-2** : deux lois superposées (une approximation, § d) avec F : (a) pas de curseur pour
  l'instant, les dessins restent (recommandé : deux F superposées est un autre dessin) ; (b) le
  curseur lit les deux lois et écrit les deux valeurs.
- **Q-F-3** : ce qui était déjà dessiné (aire d'un événement, lecture d'un quantile) quand on
  bouge le curseur : (a) caché tant que le curseur a bougé, un bouton « Revenir » le remet
  (recommandé) ; (b) les deux à la fois, l'aire du curseur par-dessus.
- **Q-F-4** : le bouton « Répartition » de l'Atelier : (a) retenu pour la ligne, même après avoir
  quitté la page (recommandé) ; (b) oublié en quittant la page.

### g. L1g : les poignées de l'aire (phase 0 du 2026-12-06, après #3735)

Relevé dans le code :

- Dans l'Atelier, l'aire n'est dessinée que sous la **ligne de la loi** suivie d'une probabilité :
  `.normale Y 0 1 P(1 ⩽ Y ⩽ 2)` (aire de la **première** probabilité de la ligne). `P(1 ⩽ Y ⩽ 2)`
  tapé seul répond en texte, **sans dessin** (`lawEvent`). Les poignées vivent donc sur le dessin
  de la ligne de la loi.
- **L'historique ne réécrit jamais une ligne passée** : il s'écrit dans l'ordre, on annule ou on
  rétablit (`desk.svelte.ts`). Le glisser d'un point de géométrie réécrit une **carte** (la
  définition du point), pas une ligne de l'historique. « Glisser une poignée réécrit la ligne »
  (§ a) demanderait donc un mécanisme neuf : **question Q-G-1**.
- Le curseur de L1f-b vit dans le dessin seul (rien n'est réécrit, rien n'est gardé au
  rechargement) ; glisser le doigt sur le dessin de la loi le déplace déjà.

**Les poignées** (selon Q-G-1 (a), recommandé)

- **Nominal, loi à densité** : `.normale Y 0 1 P(1 ⩽ Y ⩽ 2)`. Sous l'axe, une poignée en 1 et une en
  2 (un trait vertical et une pastille). Glisser celle de 1 jusqu'à 1,25 : l'aire suit, et sous le
  dessin s'écrit « P(1,25 ⩽ Y ⩽ 2) ≈ 0,083 », comme si on avait tapé `P(1,25 ⩽ Y ⩽ 2)` (même arrondi,
  même « ≈ 1 » loin du centre). La ligne tapée et sa réponse ne changent pas.
- **« Revenir »** remet les poignées en 1 et 2 ; **« Écrire »** ajoute en bas de l'historique la
  ligne `P(1,25 ⩽ Y ⩽ 2)` et sa réponse, comme tapée (valeur rangée comme une probabilité tapée) :
  **question Q-G-2**.
- **Pas** : un nombre rond, environ un millième de la largeur du dessin (N(0 ; 1) : 0,01, donc 1,96
  s'atteint ; N(100 ; 15²) : 0,1), aimanté aux entiers quand on passe près. C'est le « centième » du
  § a, ajusté à l'échelle de la loi (le centième ne va pas à N(500 ; 100²)). Le curseur de F garde
  son pas (un centième de la largeur).
- **Loi discrète** : B(10 ; 0,5), `P(2 ⩽ X ⩽ 5)`. Les poignées sautent d'un bâton à l'autre ; les
  bâtons comptés en couleur, les autres en gris ; « P(2 ⩽ X ⩽ 6) ≈ 0,817 », écrite comme
  `P(2 ⩽ X ⩽ 6)` tapé.
- **Aimantation** : 0,4 % de la largeur du dessin (N(0 ; 1) : 0,032), plus faible que celle du
  curseur (1,5 %), pour que 1,96 reste à portée du doigt.
- **Signes gardés** : `P(2 < X ⩽ 5)` reste `P(a < X ⩽ b)` ; seuls les nombres changent. La poignée
  est sur le nombre écrit (le bâton de 2, gris, pour `2 < X`).
- **Une seule poignée** : `P(Y ⩽ 2)`, `P(Y > 2)`, `P(X = 3)` (loi discrète, sur le bâton) ; la
  borne infinie ne se glisse pas.
- **`P(|Y − 0| ⩽ 1,96)`** : deux poignées en miroir autour de la moyenne ; on en glisse une, l'autre
  suit ; « P(|Y − 0| ⩽ 1,5) ≈ 0,866 ».
- **Pas de poignée** : probabilité conditionnelle `P(Y > 1 | Y > 0)` (deux événements, une seule
  aire ne dit pas lequel bouge) ; `P(Y = 1)` pour une loi à densité (aire nulle) ; un quantile
  `P(Y ⩽ ?) = 0,95` (l'aire est la réponse) ; deux lois superposées (approximation, comme Q-F-2) ;
  une loi sans dessin (B(100 ; 0,3), tableau).
- **Limite** : une poignée ne passe pas l'autre, elle s'arrête dessus (`P(2 ⩽ Y ⩽ 2) = 0` pour une
  loi à densité, `P(2 ⩽ X ⩽ 2) = P(X = 2)` pour une loi discrète) ; elle s'arrête au bord du dessin.
  Une borne écrite hors du dessin (`P(Y ⩽ 8)`, dessin de −4 à 4) n'a pas de poignée.
- **Avec F à côté** (bouton « Répartition ») : sur le dessin de la loi, prendre près d'une poignée
  la déplace, ailleurs déplace le curseur, comme aujourd'hui. Les pointillés de F aux bornes suivent
  les poignées. Le curseur déplacé cache l'aire et ses poignées (Q-F-3) ; « Revenir » les remet là
  où on les avait laissées.
- **Clavier et lecteur d'écran** : chaque poignée se prend au Tab ; flèches d'un pas, Page haut /
  bas de dix pas, Début / Fin jusqu'au bord ou à l'autre poignée ; elle annonce « borne gauche
  1,25, P(1,25 ⩽ Y ⩽ 2) ≈ 0,083 ».
- **Téléphone** : la poignée se prend dans un carré d'au moins 44 pixels, même si son dessin est
  plus petit.
- **Où** (Q-L1-6, tranchée) : dans l'Atelier seulement. Fiche, cours, exercice, PDF : l'aire reste à
  bornes fixes, sans poignées.
- **Rechargement** : une ligne rechargée n'a plus de dessin (vrai pour tous les dessins), donc plus
  de poignées.
- **Erreur** : aucune ; pas de poignée, pas de geste.

**Questions à David (L1g) — tranchées le 2026-12-06 : « je te suis », (a) à Q-G-1 et à Q-G-2 ; le reste du § 6g tel qu'écrit**

- **Q-G-1** : ce que change le glisser d'une poignée :
  (a) le dessin seul : l'aire suit et la probabilité s'écrit sous le dessin ; la ligne tapée ne
  change pas (recommandé : comme le curseur de F ; l'historique reste un journal écrit dans l'ordre,
  « Annuler » et l'export ne bougent pas) ;
  (b) la ligne elle-même : `.normale Y 0 1 P(1 ⩽ Y ⩽ 2)` devient `.normale Y 0 1 P(1,25 ⩽ Y ⩽ 2)`,
  sa réponse aussi, comme le § a l'écrivait ; il faut un mécanisme neuf (une ligne d'historique
  modifiée après coup, un glisser = une étape d'« Annuler »).
- **Q-G-2** (si Q-G-1 (a)) : garder la valeur trouvée :
  (a) un bouton « Écrire », qui ajoute `P(1,25 ⩽ Y ⩽ 2)` et sa réponse en bas de l'historique
  (recommandé : la valeur reste et peut servir dans un calcul) ;
  (b) pas de bouton : on retape la probabilité.

### h. L1h : les paramètres de la loi au curseur (phase 0 du 2026-12-07, après #3741)

Relevé dans le code :

- Une ligne de loi lit ses paramètres **une fois** : `.normale Y m s` remplace `m` et `s` par leurs
  valeurs du moment (`executeLawLine`, `parameter`) et l'Atelier retient la loi **avec ces nombres**
  (`rememberLaw` : `Y ~ N(10 ; 16)`). Bouger le curseur de `m` change la carte de `m` et les fonctions
  qui la citent, mais ni la ligne, ni son dessin, ni la loi retenue.
- **Aucune ligne de l'historique ne suit un curseur aujourd'hui** : `f(2)` tapé après `f(x) = m x`
  garde sa réponse quand `m` bouge. L'historique est un journal écrit dans l'ordre (même principe
  que Q-G-1). Faire « suivre » une ligne est neuf, quelle que soit la réponse à Q-H-1.
- Une loi n'a pas de carte : son dessin vit sous sa ligne (`CalculView.svelte`), avec le bouton
  « Répartition », le curseur de F et les poignées. « La carte montre le refus » (§ c) veut donc dire :
  **sous la ligne, à la place du dessin**.
- Un glissé de curseur est une étape d'« Annuler » sans ligne ; l'export et le rejeu ne le refont pas.

**Le dessin suit le curseur** (selon Q-H-1 (a), recommandé)

- **Nominal** : `m = 10`, `s = 4`, puis `.normale Y m s P(Y ⩽ 12)`. La ligne répond comme
  aujourd'hui (« Y suit N(10 ; 16) », P(Y ⩽ 12) ≈ 0,691). On glisse `m` jusqu'à 11 : la courbe glisse
  en direct, l'aire de `P(Y ⩽ 12)` aussi, et sous le dessin s'écrit
  « Avec m = 11 : Y suit N(11 ; 16), P(Y ⩽ 12) ≈ 0,599 », comme si on avait tapé la ligne avec 11.
  La réponse de la ligne tapée ne change pas.
- **Ce qui suit** : tout ce que le dessin montre (aire de la probabilité de la ligne, quantile lu,
  F et son curseur, poignées). Les poignées gardent leurs bornes écrites (1 et 2), seule la
  probabilité change ; le curseur de F garde son x.
- **Paramètre calculé** : `s = 2a` suit `a` ; la loi suit toutes les valeurs qu'elle cite, avec ou
  sans curseur à elles, et aussi une valeur retapée (`m = 12` sur une autre ligne).
- **« Revenir »** (celui de Q-F-3) ne touche pas aux curseurs des valeurs : c'est la carte de `m`
  qui les règle. Pour retrouver la loi tapée, on remet `m` à 10, ou « Annuler ».
- **« Écrire »** (celui des poignées, Q-G-2) écrit la probabilité **et** la loi du moment :
  `P(Y ⩽ 12)` en bas de l'historique se calcule avec la loi que montre le dessin (selon Q-H-2).
- **Cadre** (tranché au § c) : il s'élargit pendant le glissé, ne rétrécit qu'au relâchement.
- **Loi discrète** : `n = 10`, `.binomiale X n 0,5` : `n` glissé à 12 redessine 13 bâtons. Une
  binomiale qui ne se dessine plus (B(100 ; 0,3)) : le dessin disparaît, la phrase sous la ligne
  reste ; il revient quand `n` redescend.
- **Limite, valeur interdite** (tranché au § c) : `s` glissé à 0, `p` à 1,2, `n` à 10,3 → sous la
  ligne, à la place du dessin, le refus qu'aurait la ligne tapée (« σ est un nombre strictement
  positif ») ; le dessin revient dès que la valeur redevient permise, avec ses poignées là où on
  les avait laissées.
- **Limite, calcul lourd** : B(1000 ; p) se calcule en fractions exactes. Si un cran dépasse un
  vingtième de seconde (mesuré à l'écriture des tests), le dessin suit au **relâchement** pour cette
  loi, pas à chaque cran.
- **Limite, valeur supprimée** : `m` supprimée → le dessin reste figé sur sa dernière loi ; rien
  ne se refuse.
- **Pas de suivi** : une loi aux nombres écrits (`.normale Y 10 4`) ; une loi donnée par un tableau
  dont les cases sont des nombres ; deux lois superposées (approximation, `.approcher`) :
  **question Q-H-3** ; la somme `S = X + Y` (elle lit les lois retenues, pas des valeurs).
- **Où** : dans l'Atelier seulement (les curseurs n'existent que là).
- **Rechargement** : une ligne rechargée n'a plus de dessin (vrai pour tous les dessins).
- **Lecteur d'écran** : la phrase « Avec m = 11 : … » s'annonce au relâchement, pas à chaque cran.
- **Erreur** : aucune de plus que les refus de la ligne tapée.

**Questions à David (L1h) — tranchées le 2026-12-07 : « je suis tes recos », (a) à Q-H-1, Q-H-2 et Q-H-3 ; le reste du § 6h tel qu'écrit**

- **Q-H-1** : quand on bouge le curseur de `m`, qu'est-ce qui change ?
  (a) **le dessin sous la ligne de la loi seul** : la courbe glisse, l'aire et sa probabilité
  suivent, écrites sous le dessin (« Avec m = 11 : … ») ; les lignes tapées gardent leurs réponses
  (recommandé : comme les poignées et le curseur de F, l'historique reste un journal) ;
  (b) en plus, **les lignes tapées après** qui lisent Y (`P(Y ⩽ 12)` seule, `P(Y ⩽ ?) = 0,95`)
  changent leur réponse en direct : c'est ce que le § c promettait (« les lignes en dessous se
  recalculent »), mais une ligne de l'historique changerait après coup, et un export garderait
  l'ancienne valeur.
- **Q-H-2** : après avoir glissé `m` à 11, on tape `P(Y ⩽ 12)` sur une nouvelle ligne. Elle se
  calcule avec :
  (a) **la loi du moment**, N(11 ; 16) (recommandé : c'est celle que le dessin montre ; Y est
  « la loi de paramètres m et s ») ;
  (b) la loi telle que tapée, N(10 ; 16) (pour changer la loi, on retape `.normale Y m s`).
- **Q-H-3** : `.approcher X par N` après `.binomiale X n 0,4`, puis `n` glissé :
  (a) **pas de suivi pour l'instant** : les deux lois superposées restent figées (recommandé :
  comme Q-F-2, deux lois qui bougent ensemble sont un autre dessin) ;
  (b) les deux lois suivent `n` (on voit l'approximation s'améliorer quand n grandit).

## Ce qui n'est pas dans le lot 1

Tests, intervalles de confiance (lot 2) ; graphiques de données, nuage aux points qu'on déplace
(lot 3) ; tirages simulés des trois lois nouvelles dans ` ```simulation ` ; X − Y, aX + b ;
hypergéométrique, Fisher, gamma, bêta (après le lot 2, D3).

## Questions à David — tranchées le 2026-12-06

Réponse de David : « je suis tes recos ». Q-L1-1 : les noms proposés ; Q-L1-2 à Q-L1-7 : (a).

- **Q-L1-1** : les noms du § 1 vous vont-ils (`.poisson X 3`, `.student T 10`, `.khideux K 4` ;
  `X ~ P(3)`, `T ~ T(10)`, `K ~ χ²(4)`) ?
- **Q-L1-2** : Student avec un nombre de degrés de liberté non entier (12,4), utile au lot 2 :
  (a) accepté (recommandé) ; (b) entiers seulement.
- **Q-L1-3** : écrire un quantile : (a) `P(X ⩽ ?) = 0,95` (recommandé : c'est la question telle
  qu'on la lit) ; (b) une commande `.quantile X 0,95`.
- **Q-L1-4** : `P(Y ⩽ 8)` pour N(0 ; 1) : (a) « ≈ 1 (l'événement contraire a une probabilité
  ≈ 6,2 × 10⁻¹⁶) » (recommandé) ; (b) « ≈ 1,000 ».
- **Q-L1-5** : correction de continuité (binomiale approchée par une loi normale,
  P(X ⩽ 25) ≈ P(Y ⩽ 25,5)) : (a) les deux valeurs approchées, avec et sans (recommandé : on voit ce
  que la correction gagne) ; (b) sans ; (c) avec seulement.
- **Q-L1-6** : poignées sur l'aire : (a) dans l'Atelier seulement (recommandé) ; (b) aussi dans les
  fiches à l'écran.
- **Q-L1-7** : les ressources de D8 qui n'ont pas de lot (centrer-réduire, regrouper en classes,
  coefficient de variation, mode, covariance, quartiles des deux moitiés, tirer dans une liste) :
  (a) au lot 3 avec les graphiques de données (recommandé ; la vérification TI et Casio des quartiles
  s'y fera) ; (b) un lot à part avant le lot 2.
