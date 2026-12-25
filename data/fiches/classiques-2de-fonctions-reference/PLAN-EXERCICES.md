# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par le calcul ; signaler toute erreur.
Une seule fiche, « Grands classiques » → `classiques/` : la liste validée ne prévoit pas de « Pour aller plus loin » pour ce chapitre.
Catégorie `application`. S1 « Les fonctions de référence dans la nature » (C01 à C05), S2 « Relier deux courbes » (C06).

- **C01 « Pourquoi les géants n'existent pas »** (A) — Galilée, 1638 : un animal agrandi sans changer de forme finit par s'écrouler. Un être est multiplié par k (toutes ses longueurs), k > 0.
  (1) Un cube d'arête 1 cm agrandi : pour k = 2, 3, 10, aire d'une face k² (4, 9, 100) et volume k³ (8, 27, 1 000). Règle rappelée : longueurs × k, aires × k², volumes et masses × k³ (même matière).
  (2) Une personne de 1.70 m et 70 kg, agrandie 10 fois : 17 m, 70 000 kg = 70 tonnes. L'aire de la section des os est × 100 ; la charge portée par chaque cm² d'os est × 1 000/100 = 10. Cas général : charge par cm² multipliée par k³/k² = k. On admet qu'un os de la jambe se brise quand cette charge est 10 fois la charge normale : ce géant se brise les jambes en se levant.
  (3) f(k) = k² et g(k) = k³ sur [0 ; +∞[ : bloc ` ```courbe ` des deux courbes sur [0 ; 2]. Lire laquelle est au-dessus, puis démontrer : k³ − k² = k²(k − 1), k² ≥ 0, donc du signe de k − 1 ; k³ < k² pour 0 < k < 1, égalité en 0 et 1, k³ > k² pour k > 1. Sens : en grandissant, la masse prend le dessus sur la solidité.
  (4) La même personne agrandie jusqu'à peser une tonne : 70k³ = 1 000, k³ ≈ 14.29 ; 2.42³ ≈ 14.17 et 2.43³ ≈ 14.35, la fonction cube est croissante, donc 2.42 < k < 2.43 ; taille ≈ 4.1 m.
  (5) Le remède de Galilée : grossir les os. Pour garder la même charge par cm², la section doit être × k³, donc le diamètre d'un os rond × √(k³). k = 4 : 8 au lieu de 4 ; k = 9 : 27 au lieu de 9. Les os d'un géant seraient bien plus épais que les nôtres : il n'aurait plus notre forme.
  (6) Vers le petit : la force d'un muscle est proportionnelle à sa section (k²), la masse à k³ ; force/masse multipliée par k²/k³ = 1/k. Une personne qui soulève sa propre masse, réduite 100 fois (k = 0.01, 1.7 cm), soulèverait 100 fois sa propre masse. La fonction inverse est décroissante sur ]0 ; +∞[ : plus on est petit, plus on est fort pour sa masse. La fourmi n'a pas de super-pouvoir.
  A : trois questions ouvertes (k = 10 et cas général ; tonne ; os et fourmi).

- **C02 « À quelle distance est l'horizon ? »** (A) — Terre : boule de centre O, rayon R = 6 371 km. Œil en M à la hauteur h (en km ici) ; le regard touche la mer en H, et (MH) est perpendiculaire au rayon [OH] (donné). On néglige l'effet de l'atmosphère.
  Figure d'énoncé, hauteur très exagérée : cercle de centre O(0 ; 0), rayon 5, M(0 ; 6.5), H ≈ (3.195 ; 3.846), segments [OM], [OH], [MH], angle droit en H, « R », « h » ; dire « la figure n'est pas à l'échelle ».
  (1) Pythagore : MH² = (R + h)² − R² = 2Rh + h² = 12 742h + h². Œil à 2 m : h = 0.002 km ; MH² = 25.484 + 0.000004 ; MH ≈ 5.05 km. h² est négligeable.
  (2) On garde MH² ≈ 12 742h. Avec la hauteur x en **mètres** (h = x/1 000) : MH ≈ √(12.742x) = √12.742 × √x ≈ 3.57√x. On pose D(x) = 3.57√x (km). Tableau x = 1, 4, 9, 25, 100 : 3.57 ; 7.14 ; 10.71 ; 17.85 ; 35.7. Tracer la courbe (corrigé). D(4x) = 2D(x) : pour voir deux fois plus loin, monter quatre fois plus haut.
  (3) Voir à 50 km : √x = 50/3.57, x ≈ 196 m. Voir à au moins 20 km : √x ≥ 20/3.57, x ≥ (20/3.57)² ≈ 31.4 m (fonction carré croissante sur [0 ; +∞[).
  (4) Un phare dont la lampe est à 64 m, un marin dont l'œil est à 4 m : lampe visible jusqu'à 3.57(√64 + √4) = 35.7 km (le regard rase la mer au même point des deux côtés : schéma ou phrase). Une personne propose D(64 + 4) = 3.57√68 ≈ 29.4 : faux, car √a + √b n'est pas √(a + b) en général.
  (5) Contrôle du modèle : avion à 10 km : modèle 357 km, valeur √(127 420 + 100) ≈ 357.1 km ; station spatiale à 400 km : modèle ≈ 2 258 km, valeur √(5 096 800 + 160 000) ≈ 2 293 km, écart ≈ 1.5 %. Le modèle est bon tant que h est petit devant la Terre.
  A.

- **C03 « La chute des corps »** (A) — Galilée, début du XVIIe siècle. On néglige l'air.
  (1) L'argument contre l'idée « deux fois plus lourd, deux fois plus vite » : supposons qu'une grosse pierre tombe à la vitesse 8 et une petite à la vitesse 4. On les attache. D'un côté la petite freine la grosse : moins de 8. De l'autre l'ensemble est plus lourd que la grosse : plus de 8. Contradiction : l'hypothèse « le plus lourd tombe plus vite » est fausse (raisonnement par l'absurde).
  (2) La règle des nombres impairs : pendant des durées égales successives, la bille parcourt 1, 3, 5, 7 unités. Distances totales 1, 4, 9, 16 : les carrés. Démontrer (n + 1)² − n² = 2n + 1. Pendant la 10e durée : 19 unités ; total 100.
  (3) d(t) = 4.9t² (mètres, secondes), t ≥ 0. d(1) = 4.9 ; d(2) = 19.6 ; d(3) = 44.1. Croissante sur [0 ; +∞[ : 0 ≤ a < b donne 4.9b² − 4.9a² = 4.9(b − a)(b + a) > 0. Durée doublée : distance × 4.
  (4) Hauteur 78.4 m : t² = 16, t = 4 (−4 est écarté). Tour de 57 m : t = √(57/4.9) ≈ 3.4 s. Une chute de moins de 2.5 s : 4.9t² < 30.625, d'une hauteur de moins de 30.6 m environ. Question posée : « de quelles hauteurs la chute dure-t-elle moins de 2.5 s ? ».
  (5) Vitesse **moyenne** sur les 4 s : 78.4/4 = 19.6 m/s ≈ 71 km/h ; pendant la dernière seconde : 78.4 − 44.1 = 34.3 m, donc 34.3 m/s ≈ 123 km/h. La bille va de plus en plus vite. Ne pas parler de vitesse à un instant.
  (6) Sur la Lune, d(t) devient m(t) = 0.81t². En 1971, un astronaute y lâche un marteau et une plume d'environ 1.6 m : ils touchent le sol ensemble. Durée √(1.6/0.81) ≈ 1.4 s, contre √(1.6/4.9) ≈ 0.57 s sur Terre. Quelle que soit la hauteur, la chute dure √(4.9/0.81) ≈ 2.5 fois plus longtemps sur la Lune. Courbes de d et m au corrigé.
  A.

- **C04 « La troisième loi de Kepler »** (A) — Kepler, 1619. a = distance moyenne au Soleil en unités astronomiques (1 ua = distance Terre-Soleil), T = durée d'un tour en années.
  Données (a ; T) : Mercure (0.387 ; 0.241), Vénus (0.723 ; 0.615), Terre (1 ; 1), Mars (1.524 ; 1.881), Jupiter (5.203 ; 11.86), Saturne (9.537 ; 29.45). Couper en deux tableaux si la colonne déborde.
  (1) T n'est pas proportionnelle à a : T/a = 1 pour la Terre, ≈ 2.28 pour Jupiter.
  (2) a³ et T² (3 chiffres significatifs) : 0.0580 / 0.0581 ; 0.378 / 0.378 ; 1 / 1 ; 3.54 / 3.54 ; 141 / 141 ; 867 / 867. Loi : T² = a³.
  (3) T = √(a³) = a√a (a > 0, √(a² × a)). a = 4 : 8 ans ; a = 9 : 27 ans. Croissante : si 0 < a < b alors a³ < b³, puis √(a³) < √(b³). Distance × 4 : durée × 8.
  (4) Uranus, découverte en 1781, a ≈ 19.2 : T ≈ 84 ans. Comète de Halley, T ≈ 76 ans : a³ = 5 776 ; 17.94³ ≈ 5 773.9 et 17.95³ ≈ 5 783.5, donc 17.94 < a < 17.95.
  (5) Vitesse moyenne : on suppose l'orbite circulaire, longueur 2πa. Vitesse = 2πa/(a√a) = 2π/√a (ua par an). La Terre va à environ 29.8 km/s, donc w(a) = 29.8/√a en km/s. Mercure ≈ 47.9 ; Jupiter ≈ 13.1. Décroissante sur ]0 ; +∞[ : √ croissante, inverse décroissante. Distance × 4 : vitesse / 2.
  (6) La même loi vaut autour de la Terre, avec un autre nombre : T² = c × r³. La Lune : r = 384 400 km, T = 27.3 jours. Un satellite qui reste au-dessus du même lieu fait un tour en 1 jour environ. Si x est le nombre par lequel il faut diviser la distance de la Lune : x³ = 27.3² = 745.29 ; 9.06³ ≈ 743.7 et 9.07³ ≈ 746.1, donc 9.06 < x < 9.07 ; distance au centre ≈ 42 400 km ; altitude ≈ 36 000 km (rayon 6 371 km).
  A. Dans l'énoncé, T, a, r, x, c ont chacune un seul sens.

- **C05 « La loi de Mariotte »** (A) — Boyle (1662), Mariotte (1676) : pour un gaz enfermé, à température constante, le produit pression × volume est constant.
  (1) Une seringue bouchée reliée à un manomètre ; volume v en mL, pression en hPa : (60 ; 1 002), (50 ; 1 199), (40 ; 1 502), (30 ; 1 995), (24 ; 2 504), (20 ; 3 003). Produits : 60 120 ; 59 950 ; 60 080 ; 59 850 ; 60 096 ; 60 060 : tous à moins de 0.3 % de 60 000.
  (2) Modèle P(v) = 60 000/v sur [20 ; 60]. Isoler v : v = 60 000/pression. Décroissante (inverse décroissante sur ]0 ; +∞[, multipliée par un nombre positif). Volume divisé par 2 : pression × 2. P(v) = 2 400 → v = 25 ; P(v) ≤ 1 500 → v ≥ 40 (dans [40 ; 60]). De 60 à 50 mL : + 200 hPa ; de 30 à 20 : + 1 000 hPa : le gaz est de plus en plus dur à comprimer.
  (3) Courbe de P (` ```courbe `) et rectangles : le rectangle de sommets opposés l'origine et un point de la courbe a pour aire v × P(v) = 60 000 : toujours la même.
  (4) Plongée : la pression est 1 bar à la surface et augmente de 1 bar tous les 10 m : 1 + x/10 à x mètres. Un ballon souple de 6 L à la surface : B(x) = 6/(1 + x/10) = 60/(10 + x) sur [0 ; 40]. Valeurs 0, 10, 20, 30, 40 : 6 ; 3 ; 2 ; 1.5 ; 1.2. Décroissante : si a < b alors 10 + a < 10 + b, positifs, inverses rangés dans l'autre sens. B(x) = 4 → x = 5. Perte de 3 L sur les dix premiers mètres, de 0.3 L entre 30 et 40 m.
  (5) Ne jamais bloquer sa respiration en remontant : à 10 m, une personne remplit ses poumons de 5 L d'air de sa bouteille (2 bars) et remonte sans souffler. Produit 10. À la surface : 10 L. Si les poumons ne peuvent pas dépasser 6 L : 10/(1 + x/10) = 6 → 100 = 6(10 + x) → x = 20/3 ≈ 6.7 m : le danger commence après 3.3 m de remontée. Les plongeurs soufflent en remontant.
  A. Lettres : P, B fonctions ; v volume dans la seringue ; x profondeur.

- **C06 « Carré et racine carrée : deux courbes en miroir »** (A) — f(x) = x² sur [0 ; +∞[ et g(x) = √x sur [0 ; +∞[. Repère orthonormé.
  (1) Tableaux : f en 0 ; 0.5 ; 1 ; 1.5 ; 2 → 0 ; 0.25 ; 1 ; 2.25 ; 4. g en 0 ; 0.25 ; 1 ; 2.25 ; 4 → 0 ; 0.5 ; 1 ; 1.5 ; 2. Tracer les deux courbes et la droite des points dont l'ordonnée égale l'abscisse (fonction linéaire x ↦ x). Conjecture : miroir. Pas de courbe dans l'énoncé guidé ; elle est au corrigé (bloc ` ```courbe ` : f, g, x).
  (2) Pour a ≥ 0 et b ≥ 0 : b = a² équivaut à a = √b. Donc M(a ; b) est sur la courbe de f si et seulement si N(b ; a) est sur celle de g.
  (3) M(a ; b) et N(b ; a), a ≠ b, sont symétriques par rapport à cette droite : les points (a ; a), (b ; a), (b ; b), (a ; b) sont les sommets d'un carré de côtés parallèles aux axes ; ses diagonales sont perpendiculaires et se coupent en leur milieu ; l'une est portée par la droite, l'autre est [MN]. Exemple M(1 ; 3) d'abord, avec une ` ```figure `. Si a = b, le point est sur la droite.
  (4) Position : x² − x = x(x − 1), signe facteur par facteur : x² < x pour 0 < x < 1, x² > x pour x > 1, égalité en 0 et 1. Pour √x : appliquer ce résultat au nombre √x, car (√x)² = x : √x > x si 0 < x < 1, √x < x si x > 1. Seuls points communs aux deux courbes : (0 ; 0) et (1 ; 1). Exemple : 0.5 → 0.25 < 0.5 < 0.707.
  (5) Et si on prend x² sur ℝ ? Le point (−2 ; 4) est sur la parabole, mais √4 = 2, pas −2 ; √(x²) = |x|. Le reflet de toute la parabole passe par (4 ; 2) et (4 ; −2) : 4 aurait deux images, ce n'est pas la courbe d'une fonction.
  (6) Deux autres reflets. a) La fonction inverse : si M(a ; 1/a) est sur la courbe alors (1/a ; a) aussi, car 1/(1/a) = a : la courbe est son propre reflet. b) La fonction cube sur ℝ : elle est croissante, chaque nombre a un seul antécédent (admis) ; son reflet est la courbe d'une fonction c. c(8) = 2, c(−27) = −3 ; c est définie sur ℝ, au contraire de la racine carrée.
  A.
