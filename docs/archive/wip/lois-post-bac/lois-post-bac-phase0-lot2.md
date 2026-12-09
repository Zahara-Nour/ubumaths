# Phase 0 — lot 2 du chantier `lois-post-bac` : tests, intervalles de confiance, représentations

_Rédigée le 2026-12-07. **Validée par David le 2026-12-07** (« je valide » : recommandations (a) de Q-L2-1 à Q-L2-8). Journal : [lois-post-bac-progress.md](lois-post-bac-progress.md)._

Le lot 2 (D2, D3, D6, D8) couvre :

- les tests : une proportion, deux proportions, une moyenne avec σ connu (test z), Student à un
  échantillon, à deux échantillons et apparié, khi-deux d'adéquation et d'indépendance (ce dernier
  branché sur `.croiser`) ;
- les intervalles de confiance d'une proportion et d'une moyenne ;
- une réponse de test toujours bâtie de la même façon (D8) : hypothèses en clair, test unilatéral ou
  bilatéral, conditions d'application rappelées, erreur-type, valeur critique et région de rejet ;
- quatre représentations (D6) : le dessin d'un test, le tableau observé / attendu / contributions,
  le diagramme en mosaïque, cent intervalles de confiance.

## Ce qui existe déjà (relevé du 2026-12-07, dans le code)

- Les lois de Student, du khi-deux et la loi normale, avec leurs queues précises et leurs quantiles
  (lot 1, `student.ts`, `chi-squared.ts`, `tails.ts`) : tout le calcul des p-valeurs et des valeurs
  critiques existe. Le ν non entier est accepté (Q-L1-2), pour le test de Welch.
- Le dessin d'une loi avec une aire coloriée (bloc ` ```loi `, scène de `stat-chart-scene.ts`) : le
  dessin d'un test le réutilise.
- `floatProbabilityText` écrit une probabilité loin du centre (« ≈ 6,2 × 10⁻¹⁶ ») : il écrira les
  p-valeurs.
- `.croiser L M` dresse le tableau croisé de deux listes qualitatives (`atelier/cross.ts`), en écartant
  les lignes incomplètes avec une note (`commonRows`, `droppedNote`).
- `.comparer L M` donne les indicateurs de deux séries côte à côte, **sans phrase de conclusion**.
- `.stats L` donne l'écart type **σ** (division par n, celle du programme). **L'écart type
  d'échantillon s (division par n − 1) n'existe nulle part** : D1 a décidé de proposer les deux, et
  Student en a besoin.
- `intervalle: 95 %` du bloc ` ```loi ` donne l'intervalle de **fluctuation** binomial (on connaît p,
  on encadre la fréquence). L'intervalle de **confiance** (on connaît la fréquence, on encadre p)
  n'existe pas.
- `.échantillons` tire N échantillons et compte les moyennes à moins de 2σ/√n de μ : c'est le
  voisin le plus proche des « cent intervalles ».
- Les noms `.test` et `.confiance` sont libres.

## 1. Écrire un test : `.test`

**Principe** (Q-L2-1) : l'élève écrit l'**hypothèse alternative H₁**, avec son signe ; H₀ s'en
déduit (toujours avec « = »). Le signe dit si le test est bilatéral (`≠`) ou unilatéral (`>`, `<`).
Les données viennent après un `;`. Le seuil est facultatif, n'importe où : `au seuil 5 %`.

| Test                               | Ce que l'élève tape                                              |
| ---------------------------------- | ---------------------------------------------------------------- |
| une proportion                     | `.test p > 0,5 ; 58 sur 100`                                     |
| deux proportions                   | `.test p1 ≠ p2 ; 58 sur 100 ; 45 sur 110`                        |
| une moyenne, σ connu (test z)      | `.test μ ≠ 12 ; L ; σ = 1,2`                                     |
| une moyenne, σ inconnu (Student)   | `.test μ ≠ 12 ; L`                                               |
| une moyenne, données résumées      | `.test μ < 12 ; moyenne 11,6 ; s 1,1 ; n 30`                     |
| deux moyennes (Student, deux éch.) | `.test μ1 ≠ μ2 ; L ; M`                                          |
| deux moyennes, données appariées   | `.test μ1 ≠ μ2 ; L ; M ; apparié`                                |
| khi-deux d'adéquation à une loi    | `.test adéquation ; L ; X` (X une loi définie)                   |
| khi-deux d'adéquation à des probas | `.test adéquation ; O ; 1/4 ; 1/2 ; 1/4`                         |
| khi-deux d'indépendance            | `.test indépendance ; L ; M` (et un bouton sous `.croiser`, § 4) |

`mu`, `p_1`, `!=`, `<>` sont lus aussi (clavier sans symboles) ; sans accents, `adequation`,
`independance`, `apparie` passent (règle « Sans accents » de `atelier-syntaxe.md`).

### La réponse, toujours bâtie pareil (D8)

Exemple, `.test μ ≠ 12 ; L au seuil 5 %` avec L de 30 valeurs :

```
Test de Student à un échantillon, bilatéral
H₀ : μ = 12    H₁ : μ ≠ 12
Conditions : 30 valeurs ; le test suppose une population de loi normale, ou un échantillon assez grand (n ⩾ 30).
x̄ ≈ 12,43   s ≈ 1,07   erreur-type s/√n ≈ 0,195
Statistique : t = (x̄ − 12) / (s/√n) ≈ 2,20 ; sous H₀, T suit T(29).
p-valeur : P(|T| ⩾ 2,20) ≈ 0,036
Région de rejet au seuil 5 % : |t| > 2,045.
p ≈ 0,036 < 0,05 : au seuil de 5 %, on rejette H₀.
```

Sans seuil, les deux dernières lignes deviennent (D2) :

```
Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 3,6 % des cas environ.
```

Toujours (D2) : jamais « on accepte H₀ » (« on ne rejette pas H₀ ») ; jamais de phrase sur le monde
réel (« le traitement est efficace »). Le dessin du test (§ 3) vient sous la réponse.

- **Nominal**, pour chaque test :
  - **une proportion** : z = (f − p₀) / √(p₀(1 − p₀)/n), loi N(0 ; 1) ; conditions rappelées
    n ⩾ 30, np₀ ⩾ 5, n(1 − p₀) ⩾ 5 (Q-L2-3 pour le cas où elles manquent) ;
  - **deux proportions** : proportion commune f = (k₁ + k₂)/(n₁ + n₂), z = (f₁ − f₂) / √(f(1 − f)(1/n₁ + 1/n₂)) ;
  - **une moyenne, σ connu** : z = (x̄ − μ₀) / (σ/√n) ;
  - **Student, un échantillon** : t = (x̄ − μ₀) / (s/√n), T(n − 1) ;
  - **Student, deux échantillons** : Welch par défaut (Q-L2-2), ν non entier écrit
    « ν ≈ 52,3 » ; `variances égales` donne le test à variance commune, T(n₁ + n₂ − 2) ;
  - **apparié** : Student à un échantillon sur les différences L − M, μ₀ = 0, la liste des
    différences écrite (« d = L − M : 1,2 ; −0,4 ; … ») ;
  - **adéquation** : χ² = Σ (O − E)²/E, χ²(k − 1) ; la loi X peut être une loi finie (`.loi`), uniforme,
    binomiale, géométrique, Poisson (les valeurs au-delà de la dernière observée sont réunies dans la
    dernière classe, « 5 et plus ») ;
  - **indépendance** : χ² du tableau croisé, χ²((r − 1)(c − 1)), tableau observé / attendu /
    contributions (§ 4).
- **Limite** :
  - p-valeur minuscule : « p-valeur < 10⁻³⁰⁰ » ou « ≈ 6,2 × 10⁻¹⁶ » (règle du lot 1), jamais « = 0 » ;
  - un effectif attendu < 5 (khi-deux) : le test se fait, la condition non remplie est **dite en
    tête** : « Attention : 2 effectifs attendus sont inférieurs à 5 (2,4 et 3,1) ; le khi-deux est
    alors peu fiable. Regroupe des classes. » (Q-L2-4) ;
  - Student à n < 30 : la condition rappelée (normalité de la population) ;
  - les lignes incomplètes d'un test apparié ou d'indépendance sont écartées avec la note de
    `.croiser` (`droppedNote`) ;
  - seuil `au seuil 1 %`, `au seuil 0,05` (lu comme 5 %) et `au risque 5 %` sont acceptés.
- **Erreur** (message qui dit quoi taper) :
  - hypothèse sans signe ou sans valeur : « Écris l'hypothèse H₁, par exemple p > 0,5, μ ≠ 12 ou
    μ1 ≠ μ2. » ;
  - `58 sur 40` : « 58 réussites sur 40 : il ne peut pas y en avoir plus que de tirages. » ; p₀ hors
    de ]0 ; 1[ ;
  - Student sur une liste de moins de 2 valeurs, ou de valeurs toutes égales : « Les valeurs de L sont
    toutes égales (s = 0) : la statistique t n'existe pas. » ;
  - liste qualitative dans un test de moyenne, liste numérique dans un test d'indépendance : le refus
    dit la bonne commande ;
  - adéquation : probabilités dont la somme ne fait pas 1 (« la somme des probabilités fait 0,9 ») ;
    autant de probabilités que de classes observées ;
  - apparié avec des listes de longueurs différentes sans lignes communes ;
  - σ ⩽ 0, seuil hors de ]0 % ; 100 %[.

## 2. Intervalles de confiance : `.confiance`

| Intervalle                      | Ce que l'élève tape                          |
| ------------------------------- | -------------------------------------------- |
| d'une proportion                | `.confiance p ; 58 sur 100 ; 95 %`           |
| d'une moyenne, σ inconnu        | `.confiance μ ; L ; 95 %`                    |
| d'une moyenne, σ connu          | `.confiance μ ; L ; σ = 1,2 ; 95 %`          |
| d'une moyenne, données résumées | `.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30` |

Niveau 95 % par défaut s'il n'est pas écrit.

- **Nominal** : `.confiance p ; 58 sur 100 ; 95 %` →

  ```
  Intervalle de confiance de p au niveau 95 %
  f = 0,58   erreur-type √(f(1 − f)/n) ≈ 0,0494   marge d'erreur 1,96 × 0,0494 ≈ 0,097
  [0,483 ; 0,677]
  Conditions : n ⩾ 30, nf ⩾ 5, n(1 − f) ⩾ 5 — remplies.
  Lecture : 95 % des intervalles construits ainsi contiennent p.
  ```

  La formule de la proportion : Q-L2-5. Moyenne, σ inconnu : x̄ ± t × s/√n, t quantile de T(n − 1),
  la valeur de t écrite (« t ≈ 2,045, quantile de T(29) »).

- **Limite** : bornes ramenées dans [0 ; 1] pour une proportion, avec la mention ; « Lecture » jamais
  « p a 95 % de chances d'être dans [0,483 ; 0,677] » (faux : p n'est pas aléatoire).
- **Erreur** : niveau hors de ]0 % ; 100 %[ ; mêmes refus que les tests pour les données.

## 3. Le dessin d'un test (D6)

Sous chaque test de § 1 : la loi de la statistique **sous H₀** (N(0 ; 1), T(ν) ou χ²(ν)), dessinée
comme une loi du lot 1, avec :

- la **valeur observée** : un trait vertical plein, étiqueté « t ≈ 2,20 » ;
- la **p-valeur** : l'aire au-delà de la valeur observée (des deux côtés si bilatéral), coloriée dans
  la couleur d'accent, étiquetée « p ≈ 0,036 » ;
- avec un seuil seulement, la **région de rejet** : ses bornes en pointillé (« 2,045 »), la zone
  hachurée légèrement (pas une seconde couleur, règle de sobriété).

Bouton « Ouvrir la loi » : définit `T` suit T(29) dans l'Atelier, pour poursuivre (curseur, poignées du
lot 1). **Pas de curseur sur le dessin du test lui-même** (Q-L2-6).

- **Limite** : valeur observée hors du cadre (t = 40) : le cadre ne s'étire pas jusque-là, une flèche
  au bord « t ≈ 40 → », p-valeur écrite seulement.
- **Erreur** : aucune propre (le dessin suit le test).

## 4. Khi-deux : tableau observé / attendu / contributions, et `.croiser` (D6)

- Sous un test du khi-deux, un tableau : pour chaque case, l'effectif **observé**, l'effectif
  **attendu** sous H₀ (deux chiffres après la virgule) et la **contribution** (O − E)²/E ; la plus grande
  contribution en gras. Les cases attendues < 5 sont signalées (un astérisque et la note du § 1).
- Sous le tableau de `.croiser L M`, un bouton **« Tester l'indépendance »** écrit
  `.test indépendance ; L ; M` dans l'historique et le joue (rien de caché : la ligne reste rejouable,
  comme le bouton « Répartition » du lot 1).

## 5. Le diagramme en mosaïque (D6)

Sous `.croiser L M` (bouton « Mosaïque », Q-L2-7) et sous un test d'indépendance : un carré découpé en
colonnes de largeur proportionnelle à l'effectif de chaque modalité de M, chaque colonne découpée en
hauteur selon les fréquences conditionnelles de L. Si les variables étaient indépendantes, les
découpes seraient à la même hauteur dans toutes les colonnes.

- **Limite** : 20 modalités au plus (la borne de `.croiser`) ; modalité d'effectif nul : colonne
  absente, nommée sous le dessin.
- **Erreur** : celles de `.croiser`.

## 6. Cent intervalles de confiance (D6)

`.confiance p = 0,3 ; n 50 ; 95 % ; 100 fois` (ou `μ` avec une loi X définie :
`.confiance X ; n 50 ; 100 fois`) : on tire 100 échantillons de taille n, on dessine les 100 intervalles
l'un sous l'autre, avec la vraie valeur en trait vertical ; **ceux qui ne la contiennent pas sont en
rouge**. Sous le dessin : « 94 intervalles sur 100 contiennent p = 0,3 (on en attend 95 % en
moyenne). » Tirage à graine, comme `.échantillons` (un atelier partagé montre les mêmes). Bouton
« Retirer » pour un nouveau tirage.

- **Limite** : de 10 à 1000 intervalles (au-delà de 200, traits fins sans espace).
- **Erreur** : p ou n absents ; n trop petit pour la formule (conditions du § 2, dites).

## 7. L'écart type d'échantillon s (D1)

Student en a besoin et D1 l'a décidé : `.stats L` écrit les deux, à la suite :
« σ ≈ 1,05 (division par n) · s ≈ 1,07 (division par n − 1, écart type d'échantillon) ». La règle
du programme (σ) reste la première ; la vue Données et les blocs ne changent pas (Q-L2-8).

## Où ça marche

Dans l'Atelier, et dans `pnpm math` (la conduite est commune) pour le texte des réponses ; les dessins
seulement dans l'Atelier. **Pas de bloc ` ```test ` dans les documents au lot 2** (un prof écrit un
cours avec ` ```loi ` et l'aire coloriée ; un bloc de test viendra si le besoin se montre).

## Découpage proposé (une PR chacune)

1. **L2a — Calcul** (`src/lib/statistics/`, tests seuls) : s, statistiques des huit tests, p-valeurs,
   valeurs critiques, intervalles ; valeurs de référence calculées par SciPy dans `tests/fixtures/`.
2. **L2b — `.test`, proportions et moyenne z** : lecture de H₁, du seuil, des données ; réponse bâtie
   pareil ; s dans `.stats` (§ 7).
3. **L2c — Student** : un échantillon, deux (Welch, variances égales), apparié ; données résumées.
4. **L2d — Dessin d'un test** (§ 3).
5. **L2e — Khi-deux** : adéquation, indépendance, tableau observé / attendu / contributions, bouton
   sous `.croiser` (§ 4).
6. **L2f — Mosaïque** (§ 5).
7. **L2g — `.confiance`** (§ 2).
8. **L2h — Cent intervalles** (§ 6).

## Ce qui n'est pas dans le lot 2

- Lot 3 (D7) : histogramme à classes réglables, boîtes côte à côte, diagramme en points, nuage aux
  points qu'on déplace, carrés des écarts, théorème central limite ; indicateurs de D8 (score z,
  coefficient de variation, mode, covariance, quartiles des deux moitiés).
- Plus tard (D6, D8) : les deux risques et la puissance, taille d'effet, test exact de Fisher,
  McNemar, tests sans hypothèse de normalité, test par permutation, rééchantillonnage, test F, ANOVA.
- Non (D8) : corrections pour tests multiples.

## Questions à David — tranchées le 2026-12-07 (toutes en (a))

En mots simples, avec ma recommandation. « Je suis tes recos » valide tout.

- **Q-L2-1 — Comment l'élève écrit le test.**
  (a) **Il écrit H₁ seule** : `.test p > 0,5 ; 58 sur 100`, l'Atelier écrit H₀ : p = 0,5 et H₁ : p > 0,5.
  (b) Il écrit les deux : `.test H0 p = 0,5 H1 p > 0,5 ; 58 sur 100` (plus long, plus proche du cahier).
  (c) Il écrit H₀ et un mot : `.test p = 0,5 unilatéral droite ; 58 sur 100`.
  **Reco : (a)**, la réponse affichant toujours H₀ et H₁ en entier.
- **Q-L2-2 — Deux moyennes : quel test par défaut ?**
  (a) **Welch** (variances non supposées égales, ν non entier, celui de R et de SciPy récents), le test
  à variance commune avec `variances égales`. (b) L'inverse : variance commune par défaut (celui de
  beaucoup de cours de BTS). **Reco : (a)**, la réponse nomme le test (« test de Welch »).
- **Q-L2-3 — Une proportion, conditions non remplies** (`.test p > 0,1 ; 3 sur 20`, np₀ = 2 < 5).
  (a) **Le test z se fait, la condition manquante est dite en tête**, et la p-valeur exacte (loi
  binomiale) est donnée à côté. (b) Refus. (c) Seulement le test exact. **Reco : (a)**.
- **Q-L2-4 — Khi-deux, effectifs attendus < 5.**
  (a) **Le test se fait, avec l'avertissement qui nomme les cases** ; l'élève regroupe lui-même.
  (b) L'Atelier regroupe seul les classes voisines. **Reco : (a)** : regrouper est un choix de
  l'élève, et (b) changerait ses données en silence.
- **Q-L2-5 — Intervalle de confiance d'une proportion : quelle formule ?**
  (a) **f ± 1,96 √(f(1 − f)/n)** (celle des BTS et de la plupart des cours post-bac).
  (b) f ± 1/√n (l'ancienne formule simplifiée du lycée). (c) La formule de Wilson (meilleure pour
  les petits n, peu enseignée). **Reco : (a)**, avec les conditions rappelées ; (c) plus tard si besoin.
- **Q-L2-6 — Le dessin d'un test : curseur ou pas ?**
  (a) **Pas de curseur sur le dessin**, un bouton « Ouvrir la loi » pour aller jouer avec la loi.
  (b) Un curseur sur le seuil (la région de rejet bouge, la conclusion se réécrit). **Reco : (a)** :
  le test reste le résultat d'une ligne qu'on peut rejouer ; (b) mélange le calcul et la conclusion.
- **Q-L2-7 — La mosaïque sous `.croiser`.**
  (a) **Un bouton « Mosaïque »** sous chaque tableau croisé, et le dessin d'office sous un test
  d'indépendance. (b) Seulement sous le test d'indépendance. **Reco : (a)** : la mosaïque sert aussi à
  lire un tableau croisé en 2de, sans test.
- **Q-L2-8 — Où écrire s.**
  (a) **Dans `.stats` seulement, après σ**, la vue Données et les blocs inchangés. (b) Partout où σ est
  écrit. **Reco : (a)** : s ne sert qu'au post-bac ; le reste du site garde la règle du programme.
