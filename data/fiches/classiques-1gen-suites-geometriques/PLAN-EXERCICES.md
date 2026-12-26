# Plan des exercices (mathématiques fixées)

Une seule fiche, « Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`. S1 « Doubler, encore et encore » (C01, C02, C03), S2 « Quand la croissance s'emballe » (C04, C05, C06).
Chaque exercice a une version guidée et une version autonome. Signaler toute erreur.

## C01 « Plier une feuille jusqu'à la Lune »

Contexte : une feuille de papier de 0.1 mm d'épaisseur. On la plie en deux, puis encore en deux, etc. On **imagine** qu'on peut continuer autant qu'on veut. u(n) : épaisseur en mm après n pliages, u(0) = 0.1.

1. Les premiers plis. a) u(1), u(2), u(3) = 0.2 ; 0.4 ; 0.8. b) Nature de la suite, raison 2 ; sens de variation. c) u(n) = 0.1 × 2ⁿ.
2. De tête. a) 2¹⁰ = 1 024 : par combien, à peu près, dix plis multiplient-ils l'épaisseur ? (environ 1 000). b) Ordres de grandeur, sans calculatrice : après 10 plis environ 100 mm = 10 cm ; 20 plis environ 100 m ; 30 plis environ 100 km.
   c) Contrôler u(20) à la calculatrice : 104 857.6 mm ≈ 105 m.
3. Toujours plus haut (calculatrice ou tableur). Nombre minimal de plis pour dépasser : a) la tour Eiffel, 330 m = 330 000 mm : 22 (u(21) ≈ 210 m, u(22) ≈ 419 m) ; b) l'Everest, 8 849 m : 27 (≈ 6 711 m, ≈ 13 422 m) ;
   c) la distance de la Terre à la Lune, 384 400 km = 3.844 × 10¹¹ mm : 42 (u(41) ≈ 219 902 km, u(42) ≈ 439 805 km). Remarque du corrigé : au 41e pli on n'est qu'à un peu plus de la moitié du chemin ; le dernier pli fait tout le reste.
4. Et en vrai ? Feuille A4 : aire 623.7 cm² (21 × 29.7). v(n) : aire en cm² de la feuille pliée. a) v géométrique de raison 0.5, décroissante, v(n) = 623.7 × 0.5ⁿ. b) Après 7 plis : aire ≈ 4.9 cm², épaisseur 12.8 mm. Après 10 plis : aire ≈ 0.6 cm², épaisseur ≈ 10.2 cm.
   c) Pourquoi ne peut-on pas continuer ? (Un « carré » de moins de 1 cm de côté et haut de 10 cm : il n'y a plus rien à plier.) Fait à donner en fin d'énoncé ou au corrigé : en 2002, l'Américaine Britney Gallivan, alors lycéenne, a réussi 12 plis avec une très longue bande de papier.
   Avec du papier de 0.1 mm, cela ferait u(12) = 409.6 mm ≈ 41 cm (corrigé).

Autonome : modéliser, estimer 10 et 20 plis ; nombre de plis pour l'Everest et la Lune ; aire de la feuille A4 pliée et conclusion. Lettres déclarées : u, v. Pas de figure.

## C02 « Le nénuphar qui double chaque jour »

Contexte : devinette connue. Un nénuphar double de surface chaque jour. Il couvre tout le lac au bout de 30 jours, à la fin du 30e jour. (Aucun fait historique.)

1. La devinette. a) Quel jour couvre-t-il la moitié du lac ? (Le 29e, pas le 15e.) b) Le quart ? (28e.) c) Pourquoi répond-on souvent « le 15e » ? (On pense à une croissance linéaire.)
2. Remonter le temps. v(k) : part du lac couverte k jours **avant** le 30e ; v(0) = 1. a) géométrique de raison 0.5, v(k) = 0.5ᵏ. b) Part couverte le 25e jour : v(5) = 1/32 ≈ 3.1 %. c) Plus petit k avec v(k) < 1 % : v(6) ≈ 1.56 %, v(7) ≈ 0.78 % : k = 7.
   Le 23e jour, le nénuphar couvre moins de 1 % du lac : personne ne s'inquiète, et il ne reste qu'une semaine.
3. Un lac plus grand ? a) Avec **deux** nénuphars identiques au départ : lac couvert le 29e jour. b) Avec un seul nénuphar et un lac deux fois plus grand : le 31e. c) Lac 1 000 fois plus grand : 2⁹ = 512 < 1 000 ≤ 2¹⁰ = 1 024 : 10 jours de plus, il est couvert au cours du 40e jour.
4. Réagir. a) À la fin du 28e jour, on arrache les trois quarts du nénuphar. Il reste 1/4 × 1/4 = 1/16 du lac ; 1/16 → 1/8 → 1/4 → 1/2 → 1 : couvert le 32e jour ; deux jours gagnés seulement.
   b) On arrache chaque soir 40 % de la surface, après le doublement : 2 × 0.6 = 1.2 : le nénuphar gagne encore 20 % par jour. c) Et 60 % : 2 × 0.4 = 0.8 : il perd 20 % par jour. Quel pourcentage garde une surface stable ? 50 %.

Figure au corrigé du 2 seulement : nuage de points, jour en abscisse (de 22 à 30), pourcentage du lac en ordonnée : 0.39 ; 0.78 ; 1.56 ; 3.13 ; 6.25 ; 12.5 ; 25 ; 50 ; 100. Points non reliés.
Autonome : la devinette ; quel jour passe-t-on 1 % ; deux nénuphars / lac 1 000 fois plus grand ; arrachage de 40 % puis de 60 % chaque soir. Lettres déclarées : v.

## C03 « Combien d'ancêtres il y a mille ans ? »

Contexte : chacun a 2 parents biologiques, 4 grands-parents, 8 arrière-grands-parents… u(n) : nombre d'ancêtres à la n-ième génération avant soi, u(1) = 2. On compte 25 ans par génération. (Écrire « parents biologiques » : la famille d'un élève n'est jamais interrogée.)

1. L'arbre. a) u(2), u(3), u(4) = 4, 8, 16. b) Suite géométrique de raison 2, u(n) = 2ⁿ (u(1) = 2). c) u(10) = 1 024 : il y a combien d'années ? 250 ans.
2. Il y a mille ans. a) 1 000 ÷ 25 = 40 générations. b) Ordre de grandeur de 2⁴⁰ de tête : 2¹⁰ ≈ 10³, donc 2⁴⁰ ≈ 10¹² : mille milliards. (Calculatrice : ≈ 1.1 × 10¹².) c) La Terre comptait alors environ 300 millions d'habitants (estimation). Comparer : plus de 3 000 fois plus (≈ 3 700). Impossible !
3. Où cela coince-t-il ? a) Première génération où u(n) dépasse 300 millions : u(28) = 268 435 456, u(29) = 536 870 912 : n = 29. b) Il y a 29 × 25 = 725 ans. c) Et avec 30 ans par génération ? 1 000 ÷ 30 ≈ 33 générations, 2³³ ≈ 8.6 × 10⁹, encore près de 30 fois la population : changer la durée ne règle rien.
4. L'explication. Dans la formule, on suppose que tous les ancêtres sont des personnes **différentes**. Exemple : une personne dont les parents sont cousins germains (ils ont deux grands-parents en commun). a) Compter ses parents (2), ses grands-parents (4), ses arrière-grands-parents différents : 8 places,
   mais 2 personnes occupent chacune 2 places : 6 personnes. b) À la génération d'avant : 6 × 2 = 12 au lieu de 16 (si rien d'autre ne se répète). c) Conclure : u(n) compte des **places** dans l'arbre, pas des personnes ; une même personne occupe beaucoup de places, et deux personnes prises au hasard ont des ancêtres communs.

Figure (énoncé du 4) : l'arbre de cette personne, bloc `figure` : 1 point en bas, 2 parents, 4 grands-parents, 6 arrière-grands-parents, avec des traits ; le couple commun d'une autre couleur (orange) que les autres (bleu).
Parents P1 et P2 ; grands-parents A, B (parents de P1), C, D (parents de P2). B et C sont frère et sœur : leurs parents sont le couple commun. A et D ont chacun leurs deux parents. Ne pas écrire le nombre 6 sur la figure.
Autonome : modéliser, 40 générations, comparer à 300 millions ; première génération impossible et date ; l'exemple des cousins germains (avec la figure) ; conclure. Lettres déclarées : u.

## C04 « La pyramide de Ponzi »

Contexte (seuls faits à donner) : à Boston, en 1920, Charles Ponzi promet 50 % de gain en 45 jours. En réalité, il ne place presque rien : il paie les premiers clients avec l'argent des suivants. Ce genre de système est interdit.
Modèle **imaginaire** : chaque client verse 1 000 € une seule fois, et reçoit 1 500 € un mois plus tard. L'escroc paie les clients d'un mois avec l'argent des clients du mois suivant, exactement. Mois 0 : 160 clients. p(n) : nombre de nouveaux clients du mois n.

1. Le mécanisme. a) Mois 0 : l'escroc reçoit 160 000 €. Combien doit-il rendre un mois plus tard ? 240 000 €. b) Combien de nouveaux clients faut-il pour payer : 240. c) p(2) = 360, p(3) = 540.
2. Une suite. a) 1 500 × p(n) = 1 000 × p(n + 1), donc p(n + 1) = 1.5 p(n) : géométrique de raison 1.5. b) p(n) = 160 × 1.5ⁿ. c) p(12) ≈ 20 759 nouveaux clients pour le seul 12e mois.
3. Jusqu'où ? (calculatrice ou tableur) a) Premier mois où il faut au moins 100 000 nouveaux clients (la population d'une grande ville) : p(15) ≈ 70 063, p(16) ≈ 105 095 : le 16e. b) Au moins 8 milliards, à peu près la population mondiale : p(43) ≈ 5.97 × 10⁹, p(44) ≈ 8.96 × 10⁹ : le 44e,
   moins de 4 ans après le début. c) L'effondrement est-il une malchance ? Non : il est certain dès le début.
4. Qui gagne, qui perd ? Personne ne vient au mois 6. a) p(4) = 810, p(5) = 1 215. Les clients du mois 5 ne sont jamais payés : 1 215 clients perdent 1 000 € chacun : 1 215 000 €. b) Clients des mois 0 à 4 : 160 + 240 + 360 + 540 + 810 = 2 110 ; ils gagnent 500 € chacun : 1 055 000 €.
   c) Différence : 160 000 €. Où sont-ils ? Dans la poche de l'escroc : c'est l'argent du mois 0. Aucune richesse n'a été créée : tout ce que les uns gagnent, d'autres le perdent.
5. Une promesse plus sage ? Avec 10 % par mois : q(n) = 160 × 1.1ⁿ. a) Justifier 1.1. b) Premier mois à 100 000 nouveaux clients : q(67) ≈ 94 936, q(68) ≈ 104 429 : le 68e. c) Qu'est-ce qui change ? L'effondrement vient plus tard, il vient quand même : toute raison plus grande que 1 finit par dépasser n'importe quel nombre de clients.

Autonome : établir p(n + 1) = 1.5 p(n) et p(n) ; le mois des 100 000 et celui des 8 milliards ; bilan si personne ne vient au mois 6 ; promesse de 10 %. Lettres déclarées : p, q. Tableau possible au corrigé du 4. Pas de figure.

## C05 « Malthus : la population et les ressources »

Contexte (seuls faits à donner) : en 1798, l'économiste anglais Thomas Malthus écrit que, si rien ne la freine, une population double tous les 25 ans, alors que la nourriture produite n'augmente que d'une même quantité tous les 25 ans.
On compte par périodes de 25 ans. Au départ, population et nourriture valent 1 (en unités de départ) et suffisent juste. p(n) : population ; r(n) : nourriture (assez pour r(n) unités de population). Chaque période, la nourriture augmente de 1.

1. Deux suites. a) Calculer les termes de rangs 0 à 4 : p : 1, 2, 4, 8, 16 ; r : 1, 2, 3, 4, 5. b) Nature des deux suites, p(n) = 2ⁿ, r(n) = 1 + n. c) Représenter les deux dans un même repère (corrigé : deux nuages pour n de 0 à 5, bleu et orange, formes ou légende différentes ; dernière ordonnée 32).
2. La part de chacun : r(n)/p(n). a) n = 1 : 1 ; n = 2 : 0.75 ; n = 4 : 0.3125. b) Au bout de 200 ans (n = 8) : 256 contre 9 : environ 0.035, soit 3.5 % de la part de départ. c) Au bout de 300 ans (n = 12) : 4 096 contre 13.
3. Un pays imaginaire. 10 millions d'habitants, + 3 % par an ; nourriture pour 15 millions, et chaque année de quoi nourrir 0.6 million de personnes de plus. n en années : a(n) = 10 × 1.03ⁿ, b(n) = 15 + 0.6n (en millions). a) Justifier les deux formules. b) Première année où la nourriture manque (tableur ou calculatrice) :
   n = 51 : 45.15 < 45.6 ; n = 52 : 46.51 > 46.2 : la 52e année. (Donner aussi quelques valeurs avant : n = 20 : 18.06 et 27 ; n = 40 : 32.62 et 39 ; l'écart b − a grandit d'abord, puis se réduit.) c) On double la nourriture de départ (30 au lieu de 15, même augmentation) : n = 65 : 68.30 < 69 ; n = 66 : 70.35 > 69.6 : la 66e année,
   14 ans de répit seulement.
4. Et en réalité ? La Terre comptait environ 1 milliard d'habitants en 1800 et 8 milliards en 2022. a) Selon le doublement de Malthus, combien en 2025, soit 9 périodes ? 512 milliards. b) De 1 à 8 milliards, combien de doublements en 222 ans ? 3, soit un tous les 74 ans environ. c) Deux raisons pour lesquelles le modèle n'a pas décrit la suite :
   le taux de croissance n'est pas resté constant (moins d'enfants par famille ; la croissance ralentit depuis la fin des années 1960) et la production agricole a augmenté bien plus vite que prévu. Conclusion : un modèle vaut ce que valent ses hypothèses ; aucune croissance à taux constant ne dure toujours.

Énoncé 3 b) : dire à l'élève de remplir un tableau de valeurs ; ne pas donner l'année. Autonome : les deux suites de Malthus et la part de chacun au bout de 200 ans ; le pays imaginaire, puis nourriture de départ doublée ; critique du modèle avec les données de 1800 et 2022. Lettres déclarées : p, r, a, b.

## C06 « Le R0 d'une épidémie »

Contexte : au début d'une épidémie, personne n'est protégé. Le nombre R0 est le nombre moyen de personnes qu'un malade contamine. Maladie **imaginaire** : R0 = 3, 10 premiers malades ; les malades d'une génération contaminent la suivante en 5 jours. c(n) : nombre de nouveaux malades de la génération n, c(0) = 10.
Dans un titre et dans le texte, « R0 » : écrire `$R_0$` dans le texte. Ton neutre et factuel, ni maladie récente nommée, ni consigne sanitaire.
Figure (énoncé) : un malade (point rouge) en contamine 3 (orange), qui en contaminent chacun 3 (bleu) : arbre de 1, 3, 9 points reliés ; ne rien écrire dessus sauf « génération 0 », « génération 1 », « génération 2 » si la place le permet.

1. Le démarrage. a) c(1), c(2), c(3) = 30, 90, 270. b) Géométrique de raison 3, c(n) = 10 × 3ⁿ. c) Nouveaux malades au bout de 30 jours (génération 6) : 7 290.
2. Un modèle pour le début seulement. a) Première génération d'au moins un million de nouveaux malades : c(10) = 590 490, c(11) = 1 771 470 : la 11e, au bout de 55 jours. b) c(15) = 143 489 070. Comparer à la population française, environ 69 millions. c) Pourquoi le modèle cesse-t-il d'être vrai ?
   (Un malade rencontre de plus en plus de personnes déjà touchées, donc protégées ; les gens changent aussi leurs habitudes.)
3. Le seuil 1. Après des mesures, chaque malade ne contamine plus que 0.8 personne en moyenne. Il y a 1 000 malades. d(n) = 1 000 × 0.8ⁿ. a) Que veut dire « 0.8 personne » ? 10 malades en contaminent 8 en moyenne. b) Sens de variation. c) Première génération de moins de 10 malades : d(20) ≈ 11.5, d(21) ≈ 9.2 : la 21e, soit 105 jours.
   d) (facultatif, peut être fondu dans b)) Et avec R = 1 ? suite constante : 1 est la frontière.
4. Se protéger tous ensemble. Une part x de la population est protégée (vaccinée ou déjà guérie). Un malade ne contamine plus en moyenne que R0 × (1 − x) personnes. a) R0 = 3, x = 50 % : 1.5 : l'épidémie continue ; x = 70 % : 0.9 : elle recule. b) À partir de quelle part recule-t-elle ? 3(1 − x) < 1, x > 2/3 : un peu moins de 67 %.
   c) Rougeole : R0 proche de 15 : 15(1 − x) < 1, x > 14/15 ≈ 93.3 %. Plus la maladie est contagieuse, plus il faut de personnes protégées ; les protégés protègent aussi ceux qui ne peuvent pas l'être.
   (Supposer que la protection est totale ; le dire dans l'énoncé.)

Corrigé du 1 ou du 2 : nuage de points de c pour n de 0 à 4 (10, 30, 90, 270, 810).
Autonome : c(n), 30 jours, un million ; limite du modèle avec c(15) ; R = 0.8 et retour sous 10 malades ; part à protéger pour R0 = 3 puis pour la rougeole. Lettres déclarées : c, d.
