# Plan des exercices (mathématiques fixées)

Une seule fiche, « Statistique à deux variables · Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre). Catégorie `application`.
S1 « Regarder toutes les données » (C01), S2 « Jusqu'où prolonger la droite ? » (C02, C03). Chaque exercice a une version guidée et une version autonome. Résultats calculés le 2026-12-26 ; signaler toute erreur.

## C01 « Challenger, 1986 : ne regarder qu'une partie des données »

Contexte (seuls faits à donner) : le 28 janvier 1986, la navette spatiale Challenger se désintègre 73 secondes après son lancement ; ses sept astronautes meurent. La cause : un joint en caoutchouc d'une fusée d'appoint, durci par le froid, n'est plus étanche. La veille, on
attendait environ −1 °C au niveau des joints. Des ingénieurs avaient demandé de ne pas lancer sous 12 °C ; ils n'ont pas été suivis. Données : pour 23 vols précédents, température des joints au lancement (en °C, arrondie) et nombre de joints touchés, sur les six (érosion ou passage de gaz chauds).

| Température | Nombre de vols | Joints touchés |
| --- | --- | --- |
| 12 | 1 | 3 |
| 14 | 2 | 1 à chaque vol |
| 17 | 1 | 1 |
| 19 | 4 | 0 |
| 20 | 1 | 0 |
| 21 | 5 | 1 pour deux vols, 0 pour trois |
| 22 | 1 | 0 |
| 23 | 1 | 0 |
| 24 | 4 | 2 pour un vol, 0 pour trois |
| 26 | 2 | 0 |
| 27 | 1 | 0 |

x : température, y : nombre de joints touchés.

1. Ce que l'on a regardé la veille : seulement les sept vols avec au moins un joint touché : (12 ; 3), (14 ; 1), (14 ; 1), (17 ; 1), (21 ; 1), (21 ; 1), (24 ; 2). L'énoncé guidé donne d'abord **ces sept points seuls** (tableau et nuage) ; le tableau complet n'arrive qu'à la question 2.
   a) Point moyen (17.6 ; 1.4) au dixième. b) Calculatrice : y = −0.04x + 2.1 (a au centième, b au dixième ; valeurs −0.0387 et 2.109). c) Prévision à −1 °C : 2.14, environ 2 joints : pas plus que pour le vol à 24 °C. Le froid semble ne presque rien changer.
2. Ce que l'on n'a pas regardé : les seize autres vols, sans aucun joint touché. Tableau complet et nuage des 23 vols (dire que plusieurs vols peuvent être au même point). a) À quelles températures ces seize vols ont-ils eu lieu ? toutes à 19 °C ou plus.
   b) Sous 18 °C : 4 vols, 4 avec joint touché, 100 % ; à 19 °C ou plus : 19 vols, 3 touchés, environ 16 %. c) Pourquoi oublier les vols sans incident trompe-t-il ? Ils portent l'information : par temps doux, presque tout va bien ; par temps froid, il n'y a **aucun** vol sans incident.
3. Une droite avec tous les vols (Mayer). Groupe froid (4 vols sous 18 °C), groupe doux (19 vols ; somme des températures 421, à donner dans la guidée). a) G₁(14.25 ; 1.5), G₂(22.2 ; 0.2) au dixième (421/19 ≈ 22.16 ; 4/19 ≈ 0.21).
   b) Droite (G₁G₂) : a ≈ −0.16, b ≈ 3.8 : y = −0.16x + 3.8. c) À −1 °C : 3.96, environ 4 joints sur 6. Presque le double de la première prévision.
4. Jusqu'où croire cette droite ? a) À 12 °C : 1.88 alors que 3 joints ont été touchés ; à 27 °C : −0.52, impossible. La droite décrit mal. b) −1 °C, interpolation ou extrapolation ? Le vol le plus froid était à 12 °C : 13 degrés d'écart ; personne ne sait ce qui se passe si loin. c) Que répondre à : « Les données ne prouvent pas que le froid est
   dangereux, on peut lancer » ? Ne pas savoir n'est pas une raison de lancer ; tous les vols froids avaient eu un incident, et l'extrapolation est inquiétante. Fait à donner au corrigé : la commission d'enquête a conclu que la veille du lancement, seuls les vols avec incident avaient été comparés.

Autonome : tableau complet donné d'emblée. (1) les sept vols à incident : droite, prévision à −1 °C ; (2) avec tous les vols : pourcentages sous 18 °C et au-dessus, erreur de la veille ; (3) droite de Mayer, prévision, comparer ; (4) critique et réponse argumentée.
Figures : nuage des sept (énoncé 1), nuage des 23 (énoncé 2) ; corrigé 3 : les deux droites, si le bloc `courbe` le permet proprement (points et deux droites, x de −2 à 28, y de 0 à 5), sinon sans figure.

## C02 « Les records du 100 mètres »

Contexte (seuls faits à donner) : record du monde masculin du 100 m, chronométrage électrique. x : années depuis 1960, y : record en vigueur à la fin de l'année, en secondes.

| Année | x | y | Coureur |
| --- | --- | --- | --- |
| 1968 | 8 | 9.95 | Jim Hines |
| 1983 | 23 | 9.93 | Calvin Smith |
| 1988 | 28 | 9.92 | Carl Lewis |
| 1991 | 31 | 9.86 | Carl Lewis |
| 1994 | 34 | 9.85 | Leroy Burrell |
| 1996 | 36 | 9.84 | Donovan Bailey |
| 1999 | 39 | 9.79 | Maurice Greene |
| 2005 | 45 | 9.77 | Asafa Powell |
| 2007 | 47 | 9.74 | Asafa Powell |

1. Une droite pour les records. Nuage dans l'énoncé. a) Point moyen (32.3 ; 9.85) (x au dixième, y au centième). b) Calculatrice : y = −0.0058x + 10.037 (a à 0.0001, b à 0.001). c) Sens de a : en moyenne, le record baisse de 0.0058 s par an, environ 6 centièmes en dix ans.
2. Entre les points, et juste après. a) 1980 (x = 20) : 9.921, soit 9.92 ; interpolation ; record réel de 1980 : 9.95 (celui de 1968, encore en vigueur : un record reste en place jusqu'au suivant). b) 2009 (x = 49) : 9.7528, soit 9.75. c) Le 16 août 2009, Usain Bolt court en 9.58 s. Selon la droite, en quelle année ce temps aurait-il été atteint ?
   x = 0.457/0.0058 ≈ 78.8 : vers 2039, trente ans plus tard. La droite n'a pas vu venir Bolt. Et depuis ? Fait : à la fin de 2025, 9.58 est toujours le record ; la droite prévoit 9.66 en 2025.
3. Trop loin. a) Temps prévu en 2960 (x = 1 000) : 4.237 s, soit une vitesse moyenne de 100/4.237 ≈ 23.6 m/s, environ 85 km/h. b) Résoudre −0.0058x + 10.037 = 0 : x ≈ 1 731, vers l'an 3691 : 0 seconde ! c) Conclure : une droite peut décrire quarante ans de records, pas les siècles suivants ; le corps a des limites, la droite n'en a pas.
4. Les femmes plus rapides que les hommes en 2156 ? Fait : en 2004, quatre chercheurs ajustent par des droites les temps des vainqueurs olympiques et publient leur prévision dans la revue scientifique Nature. t : années depuis 1900. Hommes : h(t) = −0.011t + 10.916 ; femmes : f(t) = −0.01682t + 12.385 (coefficients arrondis).
   a) Résoudre f(t) = h(t) : t = 1.469/0.00582 ≈ 252.4 : au cours de 2152. Les Jeux suivants ont lieu en 2156 : h(256) = 8.100, f(256) ≈ 8.079 : les femmes gagneraient. b) Vérifier sur 2024 (t = 124) : h ≈ 9.55, f ≈ 10.30 ; temps réels à Paris : 9.79 (Noah Lyles) et 10.72 (Julien Alfred). Les deux droites sont déjà trop optimistes.
   c) Selon la droite des femmes, quand courraient-elles en 0 s ? t ≈ 736, en 2636. Que penser de la prévision pour 2156 ? L'extrapolation est de 152 ans, à partir d'un siècle de données : sans valeur, même publiée dans une grande revue. (Fait à donner au corrigé : d'autres chercheurs ont aussitôt critiqué cette méthode dans la même revue.)

Autonome : ajustement et prévision pour 2009, confrontée à Bolt ; année où la droite donne 9.58 ; an 3691 et limite du modèle ; les deux droites de Nature données : trouver les premiers Jeux où les femmes seraient plus rapides, puis juger cette prévision avec les temps de Paris.
Lettres déclarées : f, h.

## C03 « Le CO₂ à Mauna Loa et le niveau des océans »

Contexte (seuls faits à donner) : depuis 1958, un observatoire installé sur le volcan Mauna Loa, à Hawaï, mesure la quantité de CO₂ dans l'air. Unité : la partie par million, ppm (400 ppm : 400 molécules de CO₂ pour un million de molécules d'air). Moyennes annuelles (source : NOAA). x : années depuis 1960, y : ppm.

1960 : 316.9 ; 1970 : 325.7 ; 1980 : 338.8 ; 1990 : 354.5. Puis 2000 : 369.7 ; 2005 : 380.0 ; 2010 : 390.1 ; 2015 : 401.0 ; 2020 : 414.2 ; 2025 : 427.4.

1. Une prévision faite en 1990. On ne connait que les quatre premières mesures. a) Mayer, groupes 1960-1970 et 1980-1990 : G₁(5 ; 321.3), G₂(25 ; 346.65). b) a = 25.35/20 ≈ 1.27, b ≈ 315 : y = 1.27x + 315. Le CO₂ augmente d'environ 1.27 ppm par an. c) Prévision pour 2025 (x = 65) : 397.55 ppm.
2. Ce qui s'est passé. a) Mesure de 2025 : 427.4 : environ 30 ppm de plus. b) Augmentations par période de dix ans : 1960-1970 : 8.8 ; 1980-1990 : 15.7 ; 2010-2020 : 24.1. Pourquoi la droite s'est trompée : la hausse accélère ; le nuage se courbe vers le haut. (Nuage des dix points : au corrigé, ou dans l'énoncé de la question 2, sans droite.)
3. Une droite pour aujourd'hui. Mesures de 2000 à 2025 (six points). a) Calculatrice : y = 2.30x + 276.5 (a au centième, b au dixième). b) Interpolation : 2012 (x = 52) : 396.1 ; mesure réelle 394.1 : écart de 2 ppm. c) Extrapolation : en quelle année 450 ppm ? x = 173.5/2.3 ≈ 75.4 : au cours de 2035. À quelle condition ? Si la hausse continue au même rythme ; elle dépend des
   émissions humaines : plus tôt si elle accélère encore, plus tard si elles baissent.
4. Et l'océan ? Niveau moyen des océans mesuré par satellite, en mm au-dessus du niveau de 1993 (source : NOAA) ; c : CO₂ (ppm), s : niveau (mm).

| Année | c | s |
| --- | --- | --- |
| 1994 | 359.0 | 5 |
| 1999 | 368.5 | 16 |
| 2004 | 377.7 | 32 |
| 2009 | 387.6 | 45 |
| 2014 | 398.8 | 60 |
| 2019 | 411.7 | 82 |
| 2024 | 424.6 | 101 |

   a) Calculatrice : s = 1.47c − 526 (a au centième, b à l'unité). Les points (c ; s) sont presque alignés (nuage dans l'énoncé). b) Pour 450 ppm : 135.5 mm, environ 14 cm au-dessus de 1993. c) Cet alignement prouve-t-il que le CO₂ fait monter la mer ? Non, pas à lui seul : deux grandeurs qui augmentent avec le temps donnent souvent des points presque alignés.
   Ici la cause est établie autrement, par la physique : le CO₂ retient la chaleur, l'eau chauffée se dilate, les glaces des terres fondent.
5. Jusqu'en 2100 ? Avec x : années depuis 1990, l'ajustement du même tableau donne s = 3.2x − 12.1 (donné). a) Prévision pour 2100 (x = 110) : 339.9 mm, environ 34 cm. b) Fait (Organisation météorologique mondiale) : la mer montait de 2.1 mm par an de 1993 à 2002 et de 4.1 mm par an de 2016 à 2025. La prévision est-elle trop haute ou trop basse, si cela continue ? Trop basse :
   même erreur que la droite de 1990. (Fait à donner au corrigé : selon les émissions, les climatologues du GIEC attendent une hausse d'environ 30 cm à 1 m en 2100.) Éviter le double sens de x : nommer t les années depuis 1990 dans cette question.

Autonome : droite de 1990 (méthode libre, coefficients redonnés) et prévision pour 2025, erreur expliquée ; droite 2000-2025 et 450 ppm ; océan : ajustement, 450 ppm, « l'alignement prouve-t-il la cause ? » ; prévision pour 2100, trop haute ou trop basse.

## Sources à écrire (demande de David, 2026-12-26)

Une ligne « Source : … » (« Sources : … » s'il y en a plusieurs) sous les données qu'elle justifie, dans **chaque** énoncé (guidé, autonome, deux langues : « Source: … ») ; au corrigé, seulement pour un fait qui n'est que là. Paragraphe à part, court, sans adresse web.
Titres d'articles et d'organismes laissés dans leur langue.

- C01, données : S. Dalal, E. Fowlkes et B. Hoadley, « Risk Analysis of the Space Shuttle », Journal of the American Statistical Association, 1989 ; températures converties en °C et arrondies.
- C01, faits (contexte, conclusion de l'enquête) : rapport de la commission présidentielle sur l'accident de Challenger (commission Rogers), 1986.
- C02, records : World Athletics, records du monde homologués (relevés sur Wikipédia, « Men's 100 metres world record progression »).
- C02, question sur 2156 : A. Tatem, C. Guerra, P. Atkinson et S. Hay, « Momentous sprint at the 2156 Olympics? », Nature, 30 septembre 2004 ; droites recalculées à partir des temps des vainqueurs olympiques.
- C03, CO₂ : NOAA, Global Monitoring Laboratory, moyennes annuelles à Mauna Loa.
- C03, océans : NOAA, Laboratory for Satellite Altimetry ; moyennes annuelles calculées par rapport à 1993.
- C03, rythmes de la hausse : Organisation météorologique mondiale, 2025. Corrigé, hausse attendue en 2100 : GIEC, sixième rapport d'évaluation, 2021.
