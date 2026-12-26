# Plan des exercices (mathématiques fixées)

Chaque exercice a une version guidée et une version autonome. Résultats à vérifier par le calcul ; signaler toute erreur. Fiche « Grands classiques » → `classiques/`.
S1 « Chercher une loi dans un nuage » (C01, C02, C03), S2 « Se méfier d'une corrélation » (C04, C05), S3 « Démontrer » (C06).

## C01 « La loi de Moore »

Contexte (seuls faits) : en 1965, Gordon Moore, futur cofondateur d'Intel, remarque que le nombre de composants d'une puce double à peu près tous les ans ; il prévoit 65 000 composants en 1975. En 1975, il corrige : un doublement
tous les deux ans. Données : processeurs d'Intel, nombre de transistors en milliers (source : Wikipédia, « Transistor count ») :

| Année | 1971 | 1974 | 1978 | 1982 | 1985 | 1989 | 1993 | 1997 | 2000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| milliers | 2.25 | 6 | 29 | 134 | 275 | 1180 | 3100 | 7500 | 42000 |

(tableau à présenter verticalement : année, x, y). x : années depuis 1970 ; y : milliers de transistors.

1. La prévision de 1965 : partir d'environ 64 composants en 1965 et doubler chaque année donne 64 × 2^10 = 65 536 en 1975.
2. Nuage (x ; y) : figure dans l'énoncé. Ajustement affine : y = 881.4x − 7587.8, r ≈ 0.652. Il donne un nombre négatif de transistors en 1971 (x = 1 : environ −6 706) ; le nuage n'a pas la forme d'une droite.
3. z = ln y : 0.81 ; 1.79 ; 3.37 ; 4.90 ; 5.62 ; 7.07 ; 8.04 ; 8.92 ; 10.65. Point moyen (15.44 ; 5.69). z = 0.325x + 0.664, r ≈ 0.997. Figure du nuage (x ; z) avec la droite : au corrigé.
4. Retour à y : y = e^0.664 × e^(0.325x) ≈ 1.94 e^(0.325x). Chaque année, multiplication par e^0.325 ≈ 1.384 (+38 %). Doublement : ln 2 / 0.325 ≈ 2.13 ans : proche des deux ans de Moore.
5. Prolonger. 2010 (x = 40) : e^13.664 ≈ 859 000 milliers, 0.86 milliard ; un processeur d'Intel de 2010 en a 1.17 milliard : bon ordre de grandeur. 2024 (x = 54) : e^18.214 ≈ 81 300 000 milliers, 81 milliards ; la puce M4 d'Apple (2024) en a
   28 milliards : trois fois moins environ ; retard ln(81.3/28)/0.325 ≈ 3.3 ans. Prudence : on compare des puces de tailles et d'usages différents.
6. Jusqu'où ? Puce de 1 cm² = 10^14 nm². Un transistor de moins de 1 nm² n'aurait plus que quelques atomes de côté : on admet cette limite. Au plus 10^14 transistors = 10^11 milliers. x = (ln(10^11) − 0.664)/0.325 ≈ 75.9 : vers 2046. La loi de Moore ne
   peut pas durer toujours : c'est une régularité observée, pas une loi de la nature.

Autonome : choisir et justifier le modèle ; temps de doublement ; prévisions de 2010 et 2024 confrontées ; limite physique.

## C02 « Hubble et l'expansion de l'Univers »

Contexte (seuls faits) : en 1929, l'astronome Edwin Hubble publie la distance et la vitesse de 24 « nébuleuses » (des galaxies). Vitesse positive : la galaxie s'éloigne ; négative : elle s'approche. 1 Mpc (mégaparsec) = 3.09 × 10^19 km, environ 3.26 millions d'années-lumière. Notations :
d (Mpc), v (km/s) ; r réservé à la corrélation.

Données (d ; v), à présenter en tableau de 8 lignes et 3 couples de colonnes : (0.032 ; 170), (0.034 ; 290), (0.214 ; −130), (0.263 ; −70), (0.275 ; −185), (0.275 ; −220), (0.45 ; 200), (0.5 ; 290), (0.5 ; 270), (0.63 ; 200), (0.8 ; 300), (0.9 ; −30), (0.9 ; 650), (0.9 ; 150), (0.9 ; 500), (1 ; 920),
(1.1 ; 450), (1.1 ; 500), (1.4 ; 500), (1.7 ; 960), (2 ; 500), (2 ; 850), (2 ; 800), (2 ; 1090). Nuage dans l'énoncé.

1. Lire le nuage : tendance croissante, dispersion ; cinq galaxies s'approchent, toutes à moins de 1 Mpc. Point moyen (0.911 ; 373).
2. Droite des moindres carrés : v = 454.2d − 40.8, r ≈ 0.790. Une galaxie à 1.5 Mpc : environ 640 km/s (interpolation). Pour d = 0, −41 km/s : gênant, une galaxie à distance nulle devrait avoir une vitesse nulle.
3. Une droite qui passe par l'origine, v = Hd. Somme des carrés des écarts : S(H) = (v₁ − Hd₁)² + … + (v₂₄ − Hd₂₄)² = 29.518H² − 2 × 12 513.7H + 6 511 425 (sommes données : d₁² + … = 29.518 ; d₁v₁ + … = 12 513.7 ; v₁² + … = 6 511 425). Trinôme, minimum en H = 12 513.7/29.518 ≈ 424.
   (Hubble, en corrigeant le mouvement du Soleil, retient environ 500.)
4. L'âge de l'Univers. Si une galaxie s'éloigne depuis le début à vitesse constante, elle a mis t = d/v = 1/H à parcourir sa distance : le même temps pour toutes les galaxies ! t en années : 3.09 × 10^19/(H × 3.16 × 10^7) ≈ 9.78 × 10^11/H. Pour H = 424 : 2.3 milliards d'années ; pour H = 500 : 1.96 milliard. Or la Terre
   a 4.5 milliards d'années : contradiction.
5. D'où vient l'erreur ? Si toutes les distances sont multipliées par k > 0, les vitesses ne changeant pas, H est divisé par k (numérateur × k, dénominateur × k²), et r ne change pas (admis, ou expliquer : le nuage est seulement étiré horizontalement). La valeur actuelle est proche de 70 km/s par Mpc : 500/70 ≈ 7. Les distances de Hubble étaient environ sept fois trop petites, et
   un bon alignement ne pouvait pas le montrer. Âge avec H = 70 : 14.0 milliards d'années, proche des 13.8 milliards retenus aujourd'hui.

Autonome : ajustement affine et critique, meilleur H par le trinôme, âge et contradiction, effet d'une erreur d'échelle. Une phrase de prudence : l'extrapolation jusqu'au « début » suppose la vitesse constante. Déclarer S.

## C03 « La loi de Zipf : la fréquence des mots »

Contexte (seuls faits) : dans les années 1930 et 1940, le linguiste américain George Zipf classe les mots d'un texte du plus fréquent au moins fréquent ; le nombre d'apparitions semble à peu près inversement proportionnel au rang. Test : « Vingt mille lieues sous les mers », de Jules Verne (texte du
projet Gutenberg, n° 5097) : un programme a compté 148 917 mots, dont 14 639 différents ; il coupe aussi aux apostrophes et aux traits d'union (« l'eau » compte pour « l » et « eau »).

| rang x | mot | apparitions y |
| --- | --- | --- |
| 10 | un | 1822 |
| 20 | nous | 1104 |
| 50 | sa | 445 |
| 100 | très | 178 |
| 200 | déjà | 78 |
| 500 | mots | 29 |
| 1000 | compagnie | 14 |
| 2000 | existent | 7 |

1. Produit x × y : 18 220 ; 22 080 ; 22 250 ; 17 800 ; 15 600 ; 14 500 ; 14 000 ; 14 000 : du même ordre alors que x est multiplié par 200. Les lois y = C/x : « à peu près ».
2. Si y = C/x, alors ln y = ln C − ln x : points (ln x ; ln y) sur une droite de pente −1. Plus généralement y = C/x^s donne la pente −s. (Écrire x^s = e^(s ln x).)
3. t = ln x, z = ln y : (2.30 ; 7.51), (3.00 ; 7.01), (3.91 ; 6.10), (4.61 ; 5.18), (5.30 ; 4.36), (6.21 ; 3.37), (6.91 ; 2.64), (7.60 ; 1.95). z = −1.086t + 10.17, r ≈ −0.999. Pente proche de −1. Nuage (t ; z) avec sa droite : au corrigé (y écrire les valeurs arrondies de t et z, ajustement affine ; dans l'énoncé, nuage (x ; y) écrasé contre les axes, à la guidée).
4. y ≈ e^10.17/x^1.086 ≈ 26 100/x^1.086. Rang deux fois plus grand : multiplication par 2^(−1.086) ≈ 0.47 (un peu moins de la moitié).
5. Vérifier. Rang 300 : environ 53 (réel : « appareil », 49) : interpolation correcte. Rang 1 : 26 100 (réel : « de », 6 316) : quatre fois trop ; rang 5 : 4 550 (réel : « à », 2 940). Rang 5 000 : 2.5 (réel : 3). La loi décrit mal les tout premiers rangs.
   À quel rang le modèle prévoit-il une seule apparition ? ln x = 10.17/1.086, x ≈ 11 700 : le bon ordre de grandeur du nombre de mots différents (14 639, dont 7 212 n'apparaissent qu'une fois).
6. À quoi cela sert. Les 100 mots les plus fréquents couvrent 53 % du texte, les 10 premiers 21 % : par eux commence l'apprentissage d'une langue ; mais les mots rares portent le sens. Une phrase. Un autre roman, « Le Tour du monde en quatre-vingts jours », donne la pente −1.10 : ce n'est pas propre à un livre.

Autonome : mettre la loi à l'épreuve sur les données, coefficients, prévisions confrontées au réel (rangs 1, 300, 5 000), taille du vocabulaire.

## C04 « Galton : les enfants des grands sont-ils grands ? »

Contexte (seuls faits) : en 1886, le savant anglais Francis Galton publie les tailles de 928 enfants devenus adultes et de leurs parents. Pour comparer hommes et femmes, il multiplie les tailles des femmes par 1.08. x : taille moyenne des deux parents, y : taille de l'enfant, en cm (converties depuis les pouces). Tableau par classe : x, puis taille moyenne des
enfants de ces parents : (163.8 ; 166.1), (166.4 ; 169.4), (168.9 ; 170.3), (171.5 ; 171.7), (174.0 ; 172.8), (176.5 ; 174.5), (179.1 ; 176.8), (181.6 ; 178.0), (184.2 ; 182.6).

1. Lire : les parents grands ont des enfants grands en moyenne, mais moins grands qu'eux ; les parents petits, des enfants plus grands qu'eux. Comparer x et y ligne à ligne : bascule entre 171.5 et 174.0. Nuage dans l'énoncé.
2. Ajustement sur le tableau : point moyen et droite (y ≈ 0.705x + 50.9, r ≈ 0.98 ; recalculer avec 171.5). Avec les 928 enfants un par un : y = 0.646x + 60.8, r ≈ 0.459. Pourquoi r est-il si différent ? Le tableau ne garde que des moyennes : il efface les différences entre enfants de parents de même taille (écart type 5.5 cm pour les parents de 171.5 cm).
   (La pente change aussi : le tableau donne le même poids à chaque ligne.) Un r calculé sur des moyennes ne dit rien des individus. La suite utilise y = 0.646x + 60.8.
3. Le « retour à la moyenne ». Taille où l'enfant prévu égale les parents : x = 60.8/0.354 ≈ 171.8. Écart : y − 171.8 ≈ 0.646(x − 171.8) (à démontrer) : l'écart à cette taille est réduit d'un tiers environ. Galton appelle cela « régression » : d'où « droite de régression ». Parents de 185 cm : enfant prévu 180.3.
4. Tous pareils dans quelques siècles ? Le raisonnement tentant : écart multiplié par 0.646 à chaque génération, suite géométrique, 0.646^5 ≈ 0.11 : en cinq générations, un écart de 10 cm deviendrait 1.1 cm. Or l'écart type des tailles des 928 enfants est 6.4 cm ; il ne diminue pas de génération en génération. L'erreur : la droite donne une **moyenne** ;
   autour d'elle les enfants se dispersent, et des parents moyens ont aussi des enfants très grands.
5. Le même calcul à l'envers. Droite pour prévoir la taille des parents à partir de celle de l'enfant : x = 0.326y + 117.2. Enfant de 185 cm : parents prévus 177.5 cm. Les enfants très grands ont donc des parents moins grands qu'eux ! Aucune « force » ne ramène vers la moyenne : l'effet apparait dès que la corrélation n'est pas parfaite, dans les deux sens. Contrôle :
   produit des pentes 0.646 × 0.326 ≈ 0.211 ≈ 0.459² ; avec la formule des pentes (à donner : s_xy/s_xx et s_xy/s_yy, ou écrire les sommes), démontrer que le produit vaut toujours r².
6. Un piège courant. Un lycée donne un soutien aux 20 élèves les plus faibles à un premier test ; au second, leur moyenne remonte. Peut-on conclure que le soutien marche ? Non : même sans soutien, on attend une remontée. Il faudrait comparer avec un groupe semblable, tiré au sort, sans soutien.

Autonome : ajustement donné sur 928 ; sens de la pente ; taille fixe et écart ; critique du raisonnement « tous pareils » ; droite inverse ; le soutien.

## C05 « Les cigognes et les bébés »

Contexte (seuls faits) : en 2000, le statisticien Robert Matthews publie un article au titre moqueur, « Les cigognes apportent les bébés » (« Storks Deliver Babies », revue Teaching Statistics). Données de 17 pays d'Europe : surface (milliers de km²), couples de cigognes, naissances par an (milliers).

Albanie 29, 100, 83 ; Autriche 84, 300, 87 ; Belgique 31, 1, 118 ; Bulgarie 111, 5000, 117 ; Danemark 43, 9, 59 ; France 544, 140, 774 ; Allemagne 357, 3300, 901 ; Grèce 132, 2500, 106 ; Pays-Bas 42, 4, 188 ; Hongrie 93, 5000, 124 ; Italie 301, 5, 551 ; Pologne 313, 30000, 610 ; Portugal 92, 1500, 120 ; Roumanie 238, 5000, 367 ;
Espagne 505, 8000, 439 ; Suisse 41, 150, 82 ; Turquie 779, 25000, 1576.

1. Nuage (cigognes x ; naissances y) dans l'énoncé. Droite : y = 0.0288x + 225.0, r ≈ 0.62. Matthews calcule que, sans aucun lien, le hasard donnerait une corrélation aussi forte moins d'une fois sur cent : donner ce fait tel quel.
2. Lire la droite au premier degré : 1 000 couples de plus « donnent » 28 800 naissances de plus par an ; un pays sans cigogne en aurait 225 000. Contrôle : Pays-Bas (4 couples) : prévu 225, réel 188 ; Italie (5) : 225, réel 551. Mauvais modèle.
3. Deux points pèsent lourd. Sans la Pologne et la Turquie : r ≈ 0.16 (15 pays), pente 0.0172. Retirer des points parce qu'ils gênent est-il honnête ? Non sans raison ; mais savoir qu'un résultat tient à deux pays est une information.
4. Le facteur caché : la surface. r(surface ; naissances) ≈ 0.92, y = 1.72 × surface − 7.9 ; r(surface ; cigognes) ≈ 0.58. Un grand pays a plus de place pour les cigognes et plus d'habitants.
5. Corriger : diviser par la surface. Couples et naissances (en milliers) pour 1 000 km² : tableau à compléter pour quelques pays (Pologne 95.8 et 1.95 ; Pays-Bas 0.1 et 4.48 ; à recalculer avec les surfaces arrondies de l'énoncé). r ≈ −0.25 : l'association change même de signe ; faible, elle ne dit rien non plus. (Ne pas conclure que les cigognes empêchent les naissances !)
6. À toi. Pour chaque corrélation, proposer une explication sans lien de cause à effet : ventes de glaces et noyades (la chaleur) ; pointure et vitesse de lecture à l'école primaire (l'âge) ; nombre de pompiers envoyés et dégâts de l'incendie (la taille du feu). Que faudrait-il pour établir une cause ? Une expérience, à autres conditions égales, un mécanisme ; pas un coefficient.

Autonome : droite et r, jugement sur la phrase « les cigognes apportent les bébés », rôle de la surface, par 1 000 km², puis les trois exemples. Vérifier tous les r avec les surfaces arrondies.

## C06 « Pourquoi la droite des moindres carrés est la meilleure »

Contexte (seuls faits) : Legendre publie la méthode en 1805 ; Gauss, qui l'applique à la position d'un astéroïde, en publie sa version en 1809. Quatre points : A₁(1 ; 2), A₂(2 ; 5), A₃(3 ; 6), A₄(4 ; 11). Écart d'un point à la droite y = ax + b : y_i − (a x_i + b), mesuré verticalement. S(a ; b) : somme des carrés des écarts.

1. Comparer des droites. D₁ : y = 3x − 1 passe par A₁, A₂ et A₄ : écarts 0, 0, −2, 0 ; S = 4. D₂ : y = 2.8x − 1 : écarts 0.2 ; 0.4 ; −1.4 ; 0.8 ; S = 0.04 + 0.16 + 1.96 + 0.64 = 2.8. D₂ ne passe par aucun point, et pourtant elle fait mieux.
2. Pourquoi des carrés ? Somme des écarts : D₂ : 0 ; mais aussi 0 pour toute droite passant par le point moyen G(2.5 ; 6), même y = 6 (écarts −4, −1, 0, 5) : ce critère ne choisit rien. Somme des distances (valeurs absolues) : D₁ : 2 ; D₂ : 2.8 : ce critère préfère D₁ ! Le « meilleur » dépend du critère. Les carrés pénalisent beaucoup les grands écarts, donnent une seule
   droite et un calcul simple.
3. La hauteur. a fixé, u_i = y_i − a x_i, m = moyenne des u_i = 6 − 2.5a. La somme (u₁ − b)² + … + (u₄ − b)² est un trinôme en b, 4b² − 8mb + …, minimal pour b = m. Donc la meilleure droite de pente a passe par G.
4. La pente. Repère d'origine G : X = −1.5 ; −0.5 ; 0.5 ; 1.5, Y = −4 ; −1 ; 0 ; 5. S = (Y₁ − aX₁)² + … = 5a² − 28a + 42. Minimum en a = 28/10 = 2.8, b = 6 − 7 = −1, S = 42 − 39.2 = 2.8.
5. Le cas général : n points, abscisses non toutes égales. S_XX = X₁² + … + X_n² > 0, S_YY, S_XY = X₁Y₁ + … + X_nY_n. T(a) = S_XX a² − 2S_XY a + S_YY, minimum unique en a = S_XY/S_XX : une seule droite. Minimum : S_YY − S_XY²/S_XX = S_YY(1 − r²) avec r = S_XY/√(S_XX S_YY) (S_YY > 0). Comme ce minimum est une somme de carrés : r² ≤ 1, et r = ±1 exactement quand les points
   sont alignés. Ici r = 14/√210 ≈ 0.966 et 42(1 − 196/210) = 2.8.
6. Programme : compléter `moindres_carres(x, y)` (listes) qui renvoie a et b. Sur les quatre points : 2.8 et −1. (Flottants : b peut s'afficher −1.0 ou presque ; vérifier la sortie réelle.) Un point aberrant : si A₄ devient (4 ; 31), G(2.5 ; 11), S_XY = 44, a = 8.8, b = −11 : un seul point entraine toute la droite, revers des carrés.

Notations : choisir P, Q, R au lieu de S_XX, S_XY, S_YY si l'indice alourdit ; une lettre n'a qu'un sens. Figures : énoncé 1 (nuage des quatre points, sans droite) ; corrigé 4 (nuage et droite D₂). Autonome : comparer D₁ et D₂, critique des autres critères, démonstration générale (hauteur puis pente), r² ≤ 1 et cas d'égalité, point aberrant. Pas de Σ.
