# Plan des exercices (mathématiques fixées)

Une seule fiche, « Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`, une section : « Retrouver une loi de la physique ». Chaque exercice a une version guidée et une version
autonome. Signaler toute erreur.

## C01 « La lumière sous l'eau »

Contexte (seuls faits à donner) : Pierre Bouguer (1729), puis Johann Heinrich Lambert (1760), étudient l'affaiblissement de la lumière qui
traverse un milieu transparent ; August Beer complète leur loi en 1852 : c'est la loi de Beer-Lambert. x profondeur en mètres, x ≥ 0 ; L(x) lumière qui reste à
la profondeur x, en pourcentage de celle qui entre dans l'eau : L(0) = 100. Principe : une couche mince absorbe une quantité de lumière
proportionnelle à celle qu'elle reçoit et à son épaisseur ; le coefficient k > 0 (en m⁻¹) dépend de l'eau. Nombres simplifiés.

1. Des couches à l'équation. Eau d'un lac clair, k = 0.1. a) Couches de 1 m : chacune absorbe 10 % de ce qu'elle reçoit. Après n couches : 100 × 0.9^n ; à 10 m :
   ≈ 34.87. b) Mais dans une couche de 1 m, le bas reçoit moins que le haut : on affine. Couches de 0.5 m, chacune absorbe 5 % : à 10 m, 100 × 0.95^20 ≈ 35.85.
   Couches de 0.1 m, 1 % : 100 × 0.99^100 ≈ 36.60. c) Pour une épaisseur h : L(x + h) − L(x) ≈ −0.1 h L(x). Diviser par h, faire tendre h vers 0 : L′ = −0.1 L.
   (Le calcul par couches est la méthode d'Euler : le dire au corrigé.)
2. La loi. a) L(x) = 100 e^(−0.1x). b) L(10) = 100/e ≈ 36.79 : comparer à 1). c) Strictement décroissante, limite 0 : la lumière ne s'annule jamais, dans ce modèle.
   d) L(x) = 50 : x = 10 ln 2 ≈ 6.93 m. Pour tout x, L(x + 10 ln 2) = L(x)/2 : tous les 6.93 m, la lumière est divisée par 2 (à 13.86 m, il reste 25 %, pas 0).
3. Jusqu'où poussent les algues ? Règle : il leur faut au moins 1 % de la lumière de surface. a) Lac clair : x ≤ 10 ln 100 ≈ 46.05 m. b) Eau de coefficient k : L(x) = 100 e^(−kx),
   profondeur limite ln(100)/k. c) Le disque de Secchi (Angelo Secchi, 1865) : on descend un disque blanc au bout d'une corde ; s = profondeur où il disparaît. Règle approchée des biologistes :
   k = 1.7/s. Profondeur limite : s ln(100)/1.7 ≈ 2.7 s. Il reste alors à la profondeur s : 100 e^(−1.7) ≈ 18.3 % de la lumière, quelle que soit l'eau. d) Étang : s = 2 m : k = 0.85, limite ≈ 5.42 m.
4. Une couche trouble. Après un orage, les 3 premiers mètres du lac deviennent troubles (k = 0.5) ; dessous, l'eau reste claire (k = 0.1). a) L(3) = 100 e^(−1.5) ≈ 22.3.
   b) Pour x ≥ 3, L′ = −0.1 L et L(3) = 100e^(−1.5) (condition initiale en 3) : L(x) = 100 e^(−1.2 − 0.1x). c) 1 % : x = 10 ln 100 − 12 ≈ 34.05 m : 12 m de moins. Expliquer : 3 m d'eau trouble absorbent autant que 15 m d'eau claire.
5. Pourquoi tout devient bleu. L'eau n'absorbe pas toutes les couleurs également. Eau très pure : rouge k = 0.35, bleu k = 0.02. R(x) et B(x) en pourcentage de la même couleur en surface.
   a) À 5 m : R ≈ 17.4, B ≈ 90.5. À 20 m : R ≈ 0.09, B ≈ 67.0. b) B(x)/R(x) = e^(0.33x) ; ≥ 100 dès que x ≥ ln(100)/0.33 ≈ 13.96 m. c) Un poisson rouge paraît presque noir à 20 m : il ne renvoie
   que le rouge, et il n'en arrive presque plus. d) Un plongeur l'éclaire avec une lampe blanche à 1 m : la lumière fait 2 m dans l'eau (aller et retour) : e^(−0.7) ≈ 49.7 % du rouge revient : la couleur réapparaît.
   (Dire « au plus 49.7 % » ou « il reste 49.7 % du rouge après ce trajet ».)

Figures, au corrigé seulement : question 4 (L du lac clair, et après l'orage : deux morceaux, x de 0 à 50, y de 0 à 100) ; question 5 (R et B, x de 0 à 25). Axes nommés. Lettres déclarées : L, R, B.
Autonome : établir l'équation à partir du principe, puis la loi ; profondeur où il reste la moitié, et 1 % ; le disque de Secchi (relation donnée) ; la couche trouble ; les
deux couleurs.

## C02 « Galilée : de l'accélération à la distance »

Contexte (seuls faits à donner) : en 1638, dans ses *Discours*, Galilée décrit la chute des corps : en des durées égales, la vitesse augmente de quantités égales. Il avait d'abord cru que la vitesse
était proportionnelle à la distance parcourue, puis il y a renoncé. Nous disposons d'un outil qu'il n'avait pas : les primitives. Rappel à donner : la vitesse est la dérivée de la distance, l'accélération est la
dérivée de la vitesse. Mètres, secondes. On néglige l'air ; accélération de la chute 9.8 m/s².

1. La bonne loi. Pierre lâchée sans élan à t = 0 ; v(t) vitesse, d(t) distance parcourue. a) v′(t) = 9.8 : primitives 9.8t + C ; v(0) = 0 : v(t) = 9.8t. b) d′(t) = 9.8t, d(0) = 0 : d(t) = 4.9t².
   c) Pourquoi une seule condition initiale suffit à chaque étape : deux primitives sur un intervalle diffèrent d'une constante. d) Règle de Galilée : pour toute durée T > 0, d(T) = T × v(T)/2 : même distance qu'un corps
   qui irait tout le temps à la moitié de la vitesse finale. À T = 3 : v = 29.4, d = 44.1.
2. La fausse piste. Si la vitesse était proportionnelle à la distance : d′ = k d, k > 0. a) d(t) = C e^(kt). b) Lâchée à t = 0 avec d(0) = 0 : C = 0, d nulle : la pierre ne tomberait jamais. c) Et si on l'aide : d(0) = 0.01 (1 cm), k = 2 :
   d(t) = 0.01e^(2t) ; durée pour atteindre 1 m : ln(100)/2 ≈ 2.30 s ; pour aller de 1 m à 100 m : encore ln(100)/2, la même durée. Absurde : on lâche une pierre, elle tombe de 1 m en √(1/4.9) ≈ 0.45 s d'après la loi du 1.
3. La pierre lancée. Du haut d'une falaise de 29.4 m, on lance la pierre vers le haut à 24.5 m/s. z(t) hauteur au-dessus de la mer, z′ = w vitesse (positive en montant), w′ = −9.8. a) w(t) = 24.5 − 9.8t ; z(t) = −4.9t² + 24.5t + 29.4.
   b) Maximum à t = 2.5 : z = 60.025 m. c) z(t) = −4.9(t² − 5t − 6) = −4.9(t − 6)(t + 1) : à la mer à t = 6, w(6) = −34.3 m/s, soit ≈ 123 km/h. d) La quantité E = w² + 19.6z est constante : E′ = 2ww′ + 19.6w = 2w × (−9.8) + 19.6w = 0 ;
   E = 24.5² + 19.6 × 29.4 = 1 176.49 = 34.3². e) Lancée vers le bas à 24.5 m/s (w(0) = −24.5) : même E, donc même vitesse d'arrivée, 34.3 m/s, sans refaire les calculs ; elle met 1 s au lieu de 6 (vérifier : 34.3 = 24.5 + 9.8t).
4. Freiner. Une voiture freine avec une accélération constante de −7 m/s², à partir de la vitesse v₀. a) v(t) = v₀ − 7t, d(t) = v₀t − 3.5t². b) Arrêt à t = v₀/7, distance v₀²/14. v₀ = 14 (50.4 km/h) : 2 s, 14 m ; v₀ = 28 (100.8 km/h) : 4 s, 56 m : vitesse
   double, distance quadruple. c) v² + 14d est constante (dérivée 2vv′ + 14v = 0), égale à v₀². d) Deux voitures commencent à freiner au même endroit, l'une à 14 m/s, l'autre à 20 m/s (72 km/h). Là où la première s'arrête (d = 14), la seconde roule encore à √(400 − 196) = √204 ≈ 14.3 m/s ≈ 51 km/h.
5. Une accélération qui faiblit. Une voiture démarre : v(0) = 0, d(0) = 0, accélération v′(t) = 6e^(−0.2t). a) v(t) = 30(1 − e^(−0.2t)) = 30 − 30e^(−0.2t) ; d(t) = 30t + 150e^(−0.2t) − 150. b) v croissante, limite 30 m/s = 108 km/h, jamais atteinte.
   c) Au bout de 10 s : v ≈ 25.9 m/s, d ≈ 170 m ; avec une accélération constante de 6 m/s², ce serait 60 m/s et 300 m. d) 90 % de la vitesse limite : t = 5 ln 10 ≈ 11.5 s. e) Vérifier que v est solution de y′ = −0.2y + 6 ; retrouver la vitesse limite comme solution constante
   de cette équation : plus on va vite, plus l'accélération est faible.

Figures, au corrigé seulement : question 3 (z sur [0 ; 6] et la hauteur pour la pierre lancée vers le bas, 29.4 − 24.5t − 4.9t² sur [0 ; 1]) ; question 5 (v et la droite y = 30). Lettres déclarées : d, z, w, v si besoin, E (nommer
cette quantité Q et non E si le moteur le demande). Autonome : la loi à partir de l'accélération et la règle de Galilée ; réfuter la fausse piste ; la pierre lancée vers le haut puis vers le bas, avec la quantité constante donnée ; les deux voitures ; la voiture qui démarre.
