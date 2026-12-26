# Plan des exercices (fixé par la session principale, valeurs vérifiées par sympy le 2026-12-16)

Les mathématiques ci-dessous sont **imposées** ; la rédaction (énoncé, corrigé, anglais) est libre
dans le cadre de `CONVENTIONS.md`. Tout écart se justifie dans le rapport.

## S1 — Le bon étage

**E01 Qui renseigne sur quoi ?** f deux fois dérivable sur un intervalle I.
1. Compléter des phrases à trous (texte ou tableau, au choix ; au PDF des pointillés) :
   - Si f′ est positive sur I, alors f est … sur I. (croissante)
   - Si f′ est croissante sur I, alors f est … sur I. (convexe)
   - Si f″ est négative sur I, alors f′ est … sur I, et f est … sur I. (décroissante ; concave)
   - Si f′ s'annule en a en changeant de signe, alors f admet en a un … (extremum local)
   - Si f″ s'annule en a en changeant de signe, alors la courbe de f admet un … au point d'abscisse a. (point d'inflexion)
   - Les extremums locaux de f′ correspondent aux … de la courbe de f. (points d'inflexion)
2. Compléter le tableau « Pour connaître … de f, je regarde … » avec trois lignes : les variations
   de f (le signe de f′) ; la convexité de f (les variations de f′, ou le signe de f″) ; les
   extremums de f (les changements de signe de f′).
Le corrigé présente le tableau-résumé de `CONVENTIONS.md` (« Ce que je lis… me renseigne sur »).

**E02 Vrai ou faux** (justifier ; un faux se justifie par un contre-exemple) :
1. Si f′(2) = 0, alors f admet un extremum en 2. → Faux : f(x) = (x − 2)³.
2. Si f est décroissante sur I, alors f′ est décroissante sur I. → Faux : f(x) = e^(−x),
   f′(x) = −e^(−x) croissante.
3. Si f″(1) = 0, alors la courbe de f a un point d'inflexion d'abscisse 1. → Faux : f(x) = (x − 1)⁴,
   f″(x) = 12(x − 1)² ⩾ 0 (convexe partout).
4. Si f est convexe sur I, alors f′ est croissante sur I. → Vrai (propriété admise du cours).
5. Si f′ est positive sur I, alors f est convexe sur I. → Faux : f(x) = −e^(−x), f′(x) = e^(−x) > 0,
   f″(x) = −e^(−x) < 0 (concave).
6. Si la courbe de f admet un point d'inflexion d'abscisse a, alors f′ admet un extremum local en a.
   → Vrai (f″ change de signe en a, donc f′ change de sens de variation).

## S2 — Qui est qui ?

**E03 Trois courbes, trois rôles.** Dans un même repère, trois courbes C₁, C₂, C₃ ; l'une est
celle d'une fonction f, une autre celle de f′, la dernière celle de f″. (En réalité :
f(x) = (x − 1)eˣ, f′(x) = x eˣ, f″(x) = (x + 1)eˣ ; **ne pas donner les expressions dans
l'énoncé**, seulement dans le corrigé.) Ordre dans l'énoncé : C₁ = f′, C₂ = f″, C₃ = f.
Fenêtre x ∈ [−5 ; 1], y ∈ [−2 ; 6] environ (f″(1) ≈ 5.44), grille 1 ; 1.
1. Lire l'abscisse du point où chaque courbe coupe l'axe des abscisses (C₁ : 0 ; C₂ : −1 ; C₃ : 1).
2. Lire l'abscisse du point où chaque courbe a une tangente horizontale (C₁ : −1 ; C₃ : 0 ; C₂ :
   aucune sur la fenêtre — son minimum est en −2, valeur −e^(−2) ≈ −0.14 : si c'est visible sur
   le tracé, le dire ; sinon ne pas poser la question pour C₂).
3. En déduire, en justifiant, laquelle est la courbe de f, de f′, de f″. Méthode attendue : « là
   où une courbe a une tangente horizontale, la courbe de sa dérivée coupe l'axe des abscisses » :
   C₃ a une tangente horizontale en 0, où C₁ coupe l'axe → C₁ est la dérivée de C₃ ; C₁ a une
   tangente horizontale en −1, où C₂ coupe l'axe → C₂ est la dérivée de C₁.
4. Sur quel intervalle f est-elle convexe ? (sur [−1 ; +∞[ dans la fenêtre : [−1 ; 1]) Donner
   l'abscisse du point d'inflexion de la courbe de f (−1).
Corrigé : encadré « méthode » (zéros d'une courbe ↔ tangentes horizontales de la courbe
précédente).

**E04 Choisir la courbe de la dérivée.** f(x) = x³/4 − 3x sur [−4 ; 4] : courbe C_f donnée (passe
par (−4 ; −4), (−2 ; 4), (0 ; 0), (2 ; −4), (4 ; 4)) ; l'expression n'est **pas** donnée. Quatre
courbes candidates A, B, C, D (petits repères, ou un même repère si lisible) :
A : y = 3x²/4 − 3 (la bonne : f′) ; B : y = −(3x²/4 − 3) (signe inversé) ; C : y = 3x/2 (c'est f″) ;
D : y = 3x²/4 (bonne forme, mauvais zéros).
1. Lire sur C_f les intervalles où f est croissante, décroissante. En déduire le signe de f′.
2. Laquelle des quatre courbes est celle de f′ ? Éliminer chacune des trois autres par une raison
   précise (B : signe contraire ; C : s'annule en 0 seulement ; D : ne s'annule pas en ±2).
3. L'une des courbes restantes est celle de f″ : laquelle ? Le vérifier avec la convexité lue sur
   C_f (concave sur [−4 ; 0], convexe sur [0 ; 4], inflexion en 0).
Fenêtre y ∈ [−5 ; 9] (f′(±4) = 9).

## S3 — On ne voit que la courbe de f′

**E05 Lire f sur la courbe de f′.** Courbe de f′ donnée seule, sur [−2 ; 4] (en réalité
f′(x) = x² − 2x − 3 = (x + 1)(x − 3) ; points de grille : (−2 ; 5), (−1 ; 0), (0 ; −3), (1 ; −4),
(2 ; −3), (3 ; 0), (4 ; 5)). Fenêtre y ∈ [−5 ; 6].
1. Dresser le tableau de signes de f′ ; en déduire le tableau de variations de f (croissante sur
   [−2 ; −1], décroissante sur [−1 ; 3], croissante sur [3 ; 4]).
2. Préciser les extremums locaux de f (maximum local en −1, minimum local en 3).
3. Sur quel intervalle f′ est-elle croissante ? décroissante ? En déduire la convexité de f
   (concave sur [−2 ; 1], convexe sur [1 ; 4]) et l'abscisse du point d'inflexion (1).
4. Donner le signe de f″(x) selon x.
5. Que vaut le coefficient directeur de la tangente à la courbe de f au point d'abscisse 0 ? (−3)
6. Un élève écrit : « Sur [−2 ; 1], la courbe descend, donc f est décroissante sur [−2 ; 1]. »
   Expliquer son erreur (il lit la courbe de f′ comme si c'était celle de f : sur [−2 ; −1], f′ est
   positive, donc f est croissante).

**E06 Tangente horizontale sans extremum.** Courbe de f′ donnée seule, sur [−2.5 ; 2.5] (en
réalité f′(x) = (x − 1)²(x + 2)/2 ; points de grille : (−2 ; 0), (−1 ; 2), (0 ; 1), (1 ; 0),
(2 ; 2) ; f′(−2.5) = −3.0625, f′(2.5) = 5.0625). Fenêtre y ∈ [−4 ; 6]. f′ a un maximum local en
−1 et un minimum local en 1.
1. Tableau de signes de f′, variations de f (décroissante sur [−2.5 ; −2], croissante sur
   [−2 ; 2.5]).
2. f′(1) = 0 : la courbe de f a-t-elle une tangente horizontale au point d'abscisse 1 ? f
   admet-elle un extremum en 1 ? (oui ; non, f′ ne change pas de signe) Et en −2 ? (minimum)
3. Convexité de f : convexe sur [−2.5 ; −1], concave sur [−1 ; 1], convexe sur [1 ; 2.5] ; points
   d'inflexion d'abscisses −1 et 1.
4. Que peut-on dire de la tangente au point d'inflexion d'abscisse 1 ? (horizontale, la courbe la
   traverse : point d'inflexion à tangente horizontale, comme x³ en 0)

## S4 — On ne voit que la courbe de f″

**E07 Ce que f″ dit, et ce qu'elle ne dit pas.** Courbe de f″ donnée seule, sur [−3 ; 4] (en
réalité f″(x) = (x + 1)(x − 2) ; points (−3 ; 10), (−2 ; 4), (−1 ; 0), (0 ; −2), (1 ; −2),
(2 ; 0), (3 ; 4), (4 ; 10)). Fenêtre y ∈ [−3 ; 10], grille 1 ; 1 (ou 1 ; 2).
1. Intervalles où f est convexe ([−3 ; −1] et [2 ; 4]), concave ([−1 ; 2]).
2. Abscisses des points d'inflexion (−1 et 2).
3. Sens de variation de f′ ; en quelles valeurs f′ admet-elle un extremum local ? (max en −1,
   min en 2)
4. Peut-on savoir, avec cette seule courbe, sur quels intervalles f est croissante ? (Non.)
   Justifier par deux fonctions qui ont la même dérivée seconde mais pas les mêmes variations :
   f₁(x) = x⁴/12 − x³/6 − x² et f₂(x) = f₁(x) + 20x (ajouter un terme affine ne change pas f″).
   Corrigé : f₁′(0) = 0 et f₁′(−1) = −1/3 + 1/2·… — **calculer et asserter** une valeur où f₁′ et
   f₂′ ont des signes contraires (par ex. en x = 1 : f₁′(1) = 1/3 − 1/2 − 2 = −13/6 < 0,
   f₂′(1) = −13/6 + 20 > 0).

## S5 — Des tableaux à l'allure de la courbe

**E08 Esquisser f à partir des variations de f′.** Fonction f définie sur [−3 ; 3]. Données :
tableau de variations de f′ (croissante de −3.75 en −3 à 3 en 0, décroissante de 3 en 0 à −3.75
en 3), avec f′(−2) = 0 et f′(2) = 0 indiqués dans le tableau ; f(−2) = −3, f(0) = 1, f(2) = 5.
(En réalité f(x) = −x³/4 + 3x + 1, f′(x) = 3 − 3x²/4 ; f(−3) = −1.25, f(3) = 3.25.)
1. Tableau de signes de f′, tableau de variations de f (décroissante sur [−3 ; −2], croissante
   sur [−2 ; 2], décroissante sur [2 ; 3]).
2. Convexité de f (convexe sur [−3 ; 0], concave sur [0 ; 3]) et point d'inflexion (0 ; 1).
3. Quel est le coefficient directeur de la tangente au point d'inflexion ? (f′(0) = 3)
4. Dans le repère fourni (bloc courbe sans fonction, x ∈ [−3 ; 3], y ∈ [−4 ; 6]), placer les points
   connus, tracer la tangente en (0 ; 1) et esquisser la courbe de f.
Corrigé : courbe de f tracée, avec les trois points et la tangente y = 3x + 1.

**E09 Esquisser f à partir du signe de f″.** Fonction f définie sur [0 ; 6]. Données : tableau de
signes de f″ (positif sur [0 ; 2[, nul en 2, négatif sur ]2 ; 6]) et tableau de variations de f
(croissante de f(0) = 0 à f(4) = 4, décroissante de 4 à f(6) = 2) ; on donne aussi f(2) = 1.
Choisir une fonction réelle cohérente pour le corrigé et l'asserter (suggestion : chercher un
polynôme de degré 3 ou 4 qui vérifie f(0) = 0, f(2) = 1, f(4) = 4, f′(4) = 0, f″(2) = 0, f″ du
bon signe, f(6) = 2 ; si aucun polynôme simple ne convient, ajuster les valeurs données — par ex.
f(2), f(6) — et le signaler en écart).
1. Sur [0 ; 2], f′ est-elle croissante ou décroissante ? Et sur [2 ; 6] ?
2. Point d'inflexion : abscisse 2.
3. Sur [2 ; 4], f est croissante et concave : décrire en une phrase comment « monte » la courbe
   (elle monte de moins en moins vite) ; sur [0 ; 2] (de plus en plus vite).
4. Esquisser la courbe dans le repère fourni. Corrigé : la courbe tracée.

## S6 — Associer une fonction et sa dérivée

**E10 Quatre fonctions, quatre dérivées.** Bloc `associer` : quatre courbes de fonctions (1 à 4) et
quatre courbes de dérivées (A à D) dans le désordre, même fenêtre (x ∈ [−3 ; 3], y ∈ [−3 ; 3] par
exemple, à ajuster) :
- f₁(x) = x²/2 − 2 → f₁′(x) = x
- f₂(x) = −x²/2 + 1 → f₂′(x) = −x
- f₃(x) = x³/3 − x → f₃′(x) = x² − 1
- f₄(x) = e^(−x) → f₄′(x) = −e^(−x)
Puis : « Justifier une des associations en citant ce que l'on lit sur les deux courbes. » Corrigé :
les quatre associations, chacune avec sa raison (zéros de la dérivée ↔ sommets, signe ↔
variations ; f₄ décroissante partout ↔ dérivée toujours négative).

## S7 — Corriger un raisonnement

**E11 Quatre conclusions trop rapides.** Pour chaque raisonnement d'élève : dire ce qui est faux,
écrire ce qu'on peut réellement conclure, et donner un contre-exemple à la conclusion de l'élève.
1. « La courbe de f′ est décroissante sur [0 ; 2], donc f est décroissante sur [0 ; 2]. »
   (Conclusion juste : f est concave sur [0 ; 2]. Contre-exemple : f(x) = 4x − x²/2… — choisir et
   asserter un f avec f′ décroissante et positive sur [0 ; 2], par ex. f′(x) = 3 − x.)
2. « f″(x) < 0 sur [1 ; 3], donc f est décroissante sur [1 ; 3]. » (Conclusion juste : f concave,
   f′ décroissante. Contre-exemple : f(x) = −(x − 4)², f″ = −2 < 0 mais f croissante sur [1 ; 3].)
3. « f′(2) = 0, donc la courbe de f a un point d'inflexion d'abscisse 2. » (Confusion : f′(2) = 0
   dit tangente horizontale. Contre-exemple : f(x) = (x − 2)², minimum, pas d'inflexion.)
4. « f est convexe sur [0 ; 5], donc f est croissante sur [0 ; 5]. » (Contre-exemple :
   f(x) = (x − 3)², convexe, décroissante sur [0 ; 3].)

## S8 — En contexte

**E12 Position, vitesse, accélération.** Une voiture démarre sur une route droite. Sa position
(en m) à l'instant t (en s) est d(t), pour t ∈ [0 ; 10] ; sa vitesse est v(t) = d′(t) (en m/s),
son accélération a(t) = v′(t) = d″(t). On donne la **courbe de v** (en réalité
v(t) = −0.4t² + 4t ; points (0 ; 0), (5 ; 10), (10 ; 0) ; fenêtre t ∈ [0 ; 10], y ∈ [0 ; 11]).
Déclarer d, v, a dans `generic.txt` (v est par défaut une fonction, d et a non).
1. Sur quel intervalle la voiture accélère-t-elle ? freine-t-elle ? (v croissante sur [0 ; 5] :
   a(t) ⩾ 0 ; décroissante sur [5 ; 10].)
2. La position d(t) est-elle croissante sur [0 ; 10] ? Justifier par la courbe de v (v ⩾ 0).
3. Convexité de d : convexe sur [0 ; 5], concave sur [5 ; 10] ; point d'inflexion à t = 5.
   Interpréter : c'est l'instant où la vitesse est maximale (10 m/s), pas celui où la voiture
   s'arrête.
4. Un passager dit : « À t = 8, la voiture freine, donc elle recule. » Corriger (elle freine :
   a(8) < 0 ; mais v(8) = 6.4 > 0 : elle avance encore).
Corrigé : d(t) = −(2/15)t³ + 2t² (avec d(0) = 0) peut être donnée pour confirmer ; asserter.

**E13 Le pic d'une épidémie.** N(t) est le nombre total de personnes tombées malades depuis le
début d'une épidémie, t en jours, t ∈ [0 ; 20]. On donne la **courbe de N** (en réalité
N(t) = 1000/(1 + e^(−0.5(t − 10))) ; N(10) = 500 ; fenêtre t ∈ [0 ; 20], y ∈ [0 ; 1000],
grille 2 ; 100). N′(t) est le nombre de nouveaux malades par jour (environ). Déclarer N dans
`generic.txt`.
1. N est-elle croissante ? Pourquoi est-ce toujours le cas pour un nombre total ?
2. Lire les intervalles où N est convexe, concave, et le point d'inflexion (t = 10 ; N = 500).
3. Que représente ce point d'inflexion pour le nombre de nouveaux malades par jour ? (le jour du
   pic : N′ est maximale en t = 10, N′(10) = 125)
4. Un journal titre au jour 14 : « L'épidémie recule ! » Discuter : le nombre total N augmente
   encore ; ce qui diminue, c'est N′ (le nombre de nouveaux cas par jour), parce que N est concave.
   Proposer un titre exact (« Le nombre de nouveaux cas diminue »).
5. Esquisser l'allure de la courbe de N′ (en cloche, maximum en t = 10) dans un repère fourni ;
   corrigé : la courbe de N′ tracée (N′(t) = 500·0.5·e^(−0.5(t−10))/(1+e^(−0.5(t−10)))², à
   asserter : N′(10) = 125).
