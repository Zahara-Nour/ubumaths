# Plan des exercices (mathématiques fixées)

Une seule fiche, « Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`. S1 « Compter sans tout compter » (C01, C02), S2 « Des droites pour comprendre l'impôt et les prix » (C03, C04).
Chaque exercice a une version guidée et une version autonome. Signaler toute erreur.

## C01 « Gauss à l'école : 1 + 2 + … + 100 »

Contexte (seuls faits à donner) : on raconte que l'Allemand Carl Friedrich Gauss (1777-1855), encore écolier, a étonné son maître en trouvant presque aussitôt la somme
1 + 2 + … + 100. L'histoire a sans doute été embellie, mais l'idée est belle. (Ne rien dire de plus.)

1. L'idée. a) 1 + 100, 2 + 99, 3 + 98 : toujours 101. b) 50 paires. c) 50 × 101 = 5 050.
2. La même idée pour tout n. S(n) = 1 + 2 + … + n. Figure (énoncé) : deux escaliers identiques de 1, 2, 3, 4 carreaux, de deux couleurs, emboîtés en un rectangle de 4 sur 5.
   a) Expliquer sur la figure pourquoi 2 × S(4) = 4 × 5. b) Pour n quelconque, rectangle n sur n + 1 : S(n) = n(n + 1)/2 (l'élève complète 2 × S(n) = n × …). c) Retrouver S(100) ; S(1 000) = 500 500.
3. Un défi d'épargne : 1 € la première semaine, 2 € la deuxième, 3 € la troisième, etc. a) Au bout des 52 semaines d'une année : S(52) = 1 378 €. b) Calculer S(44) = 990 et S(45) = 1 035 : au bout de combien
   de semaines a-t-on 1 000 € ? 45 (S augmente à chaque semaine). c) S est-elle une suite arithmétique ? S(1) = 1, S(2) = 3, S(3) = 6 : différences 2 puis 3 : non. Ce qui est arithmétique, c'est le versement (n € la semaine n, raison 1).
4. Un amphithéâtre : 30 rangées, 20 places au premier rang, puis 2 de plus à chaque rang. u(n) : nombre de places du rang n. a) u(n + 1) = u(n) + 2, arithmétique de raison 2, u(n) = 20 + 2(n − 1) = 18 + 2n ; u(30) = 78.
   b) Premier rang d'au moins 50 places : 18 + 2n ≥ 50, n ≥ 16 ; u(16) = 50. c) Paires : premier et dernier, 20 + 78 = 98 ; deuxième et avant-dernier, 22 + 76 = 98. Pourquoi toujours 98 ? (d'un côté + 2, de l'autre − 2.)
   d) 15 paires : 15 × 98 = 1 470 places.
   (4 sous-questions admises ici.)

Autonome : les paires et 5 050 ; S(n) = n(n + 1)/2 en disposant deux escaliers (sans figure ou avec) ; le défi d'épargne (total d'une année, 1 000 €) ; l'amphithéâtre, total des places.
Figure du 2 : bloc `figure`, carreaux dessinés par boucles, deux couleurs (bleu, orange) ; l'escalier orange est retourné. Lettres déclarées : u, S.

## C02 « Le carré bordé »

Contexte : un bassin carré de n mètres de côté est entouré d'une bordure de dalles carrées de 1 m de côté (une seule épaisseur, coins compris). Combien de dalles ? Aucun fait historique.
Figure (énoncé) : les bassins n = 1, 2, 3 côte à côte, bassin bleu, dalles orange, quadrillage visible.

1. Observer. a) Dalles pour n = 1, 2, 3 : 8, 12, 16. b) n = 4 : dessiner, 20.
2. Quatre façons de compter. Quatre élèves proposent pour le bassin de côté n : Ali 4(n + 1), Bruna 2(n + 2) + 2n, Chloé (n + 2)² − n², Driss 4(n + 2). a) Associer un découpage à chacune des trois premières (Ali : quatre bandes de
   n + 1 dalles, en tournant ; Bruna : deux côtés complets de n + 2 et deux côtés sans les coins ; Chloé : grand carré moins bassin). b) Montrer que ces trois expressions sont égales à 4n + 4. c) Driss se trompe : il compte deux fois chaque coin ; 4(n + 2) − 4 = 4n + 4.
3. Une suite. u(n) : nombre de dalles. a) u(n + 1) − u(n) = 4 : arithmétique de raison 4 ; pourquoi 4 dalles de plus sur la figure ? b) u(25) = 104. c) Représenter les points (n ; u(n)) pour n de 1 à 6 (8, 12, 16, 20, 24, 28) : alignés. (Nuage au corrigé.)
4. Avec 150 dalles. a) 4n + 4 ≤ 150, n ≤ 36.5 : côté 36 m. b) 148 dalles utilisées, 2 restent. c) Peut-on utiliser exactement 202 dalles ? 4n + 4 = 202 donne n = 49.5 : non.
5. L'eau et les dalles. Aire du bassin n² : 1, 4, 9, 16, 25. a) Différences 3, 5, 7, 9 : pas arithmétique. b) Comparer n² et 4n + 4 pour n = 4 (16 < 20) et n = 5 (25 > 24) : à partir de n = 5, l'aire dépasse le nombre de dalles
   (pour n ≥ 5 : quand n augmente de 1, l'aire augmente de 2n + 1 ≥ 11 et les dalles de 4 : l'écart grandit).
Prolongement, dans la version autonome seulement, dernière question : autour d'un carré gris de 1 m, on pose des bordures successives. Bordure numéro k : elle entoure un carré de côté 2k − 1, donc 8k dalles : arithmétique de raison 8.
   Après k bordures, le carré a pour côté 2k + 1. Après 10 bordures : 21² = 441 dalles en tout, carré gris compris.

Autonome : trouver et justifier une formule (n = 1, 2, 3 donnés par la figure), l'expliquer de deux façons ; suite arithmétique, 25 m ; 150 dalles ; prolongement. Lettres déclarées : u, v (v(k) pour la bordure k).

## C03 « Gagner plus et perdre de l'argent ? »

Contexte : on entend souvent « je refuse cette augmentation : je changerais de tranche d'impôt et je gagnerais moins ». Est-ce possible ? Barème **simplifié** (le dire : valeurs arrondies, proches du barème français pour une personne seule,
dernière tranche omise ; revenu imposable annuel).

| Part du revenu | Taux |
| de 0 à 12 000 € | 0 % |
| de 12 000 à 30 000 € | 11 % |
| de 30 000 à 80 000 € | 30 % |
| au-delà de 80 000 € | 41 % |

Règle, écrite en toutes lettres : chaque taux ne s'applique qu'à la **part** du revenu qui est dans la tranche. Le taux de la dernière tranche atteinte s'appelle le taux marginal. Exemple dans l'énoncé : pour 20 000 €, 0 % sur les 12 000 premiers euros, 11 % sur les 8 000 suivants :
impôt 880 €.

1. Une augmentation. Léa a un revenu de 29 900 € ; on lui propose 200 € de plus. a) Impôt avant : 0.11 × 17 900 = 1 969 €. b) Après, 30 100 € : 0.11 × 18 000 + 0.30 × 100 = 1 980 + 30 = 2 010 €. c) Il lui reste 200 − 41 = 159 € de plus : elle ne perd pas.
2. L'erreur. Son ami Max applique le taux de la tranche à **tout** le revenu. a) Selon Max : 29 900 → 3 289 € d'impôt, reste 26 611 € ; 30 100 → 9 030 €, reste 21 070 €. b) C'est la crainte de la phrase citée : reste diminué de 5 541 €. Dire ce que Max a mal compris.
3. Des fonctions affines. x : revenu, f(x) : impôt. a) Pour x entre 12 000 et 30 000 : f(x) = 0.11(x − 12 000) = 0.11x − 1 320. b) Entre 30 000 et 80 000 : f(x) = 1 980 + 0.30(x − 30 000) = 0.30x − 7 020. c) Les deux expressions donnent 1 980 en x = 30 000 : pas de saut.
   Que représente le coefficient directeur 0.30 ? 30 centimes d'impôt par euro **de plus** : le taux marginal.
4. Ce qui reste. g(x) = x − f(x). a) Entre 12 000 et 30 000 : g(x) = 0.89x + 1 320 ; entre 30 000 et 80 000 : 0.70x + 7 020 ; au-delà : f(x) = 16 980 + 0.41(x − 80 000) = 0.41x − 15 820 et g(x) = 0.59x + 15 820. (Donner f au-delà de 80 000 dans l'énoncé.)
   b) Tous les coefficients directeurs sont positifs, et il n'y a pas de saut : g est croissante : avec cet impôt, gagner plus laisse toujours plus. c) Représenter f sur [0 ; 100 000] (points (0 ; 0), (12 000 ; 0), (30 000 ; 1 980), (80 000 ; 16 980), (100 000 ; 25 180)).
5. Taux marginal, taux moyen. a) Pour 40 000 € : impôt 4 980 €, soit 12.45 % du revenu : le taux moyen ; taux marginal 30 %. b) Revenu dont l'impôt est 10 % : 0.30x − 7 020 = 0.10x, x = 35 100 (dans la bonne tranche), impôt 3 510 €. (L'énoncé dit que ce revenu est entre 30 000 et 80 000.)
6. Et pourtant. Une aide **fictive** de 600 € par an est versée si le revenu ne dépasse pas 30 000 €. a) Reste, aide comprise, pour 30 000 € : 28 020 + 600 = 28 620 € ; pour 30 100 € : 28 090 €. b) À partir de quel revenu retrouve-t-on 28 620 € ? 0.70x + 7 020 ≥ 28 620,
   x ≥ 21 600/0.70 ≈ 30 857.14 : 30 858 € (à l'euro près, par excès). Conclusion : ce n'est pas la tranche d'impôt qui fait perdre, c'est une aide qui s'arrête d'un coup.

Alléger la guidée si besoin (6 questions courtes admises). Figure : courbe de f au corrigé seulement, bloc `courbe`, unités en **milliers d'euros** sur les deux axes (titres d'axes), un morceau par tranche, de quatre couleurs ou d'une seule.
Autonome : Léa et l'erreur de Max ; expressions de f sur les trois premières tranches et g croissante ; taux moyen 10 % ; l'aide fictive. Lettres déclarées : f, g.

## C04 « L'offre et la demande »

Contexte (seul fait à donner) : en 1890, l'économiste anglais Alfred Marshall compare l'offre et la demande aux deux lames d'une paire de ciseaux : aucune des deux ne coupe seule. Marché de fraises **imaginaire**, prix x en euros par kg, x entre 2 et 12.
Demande f(x) : quantité (kg) que les clients veulent acheter chaque jour au prix x. Offre g(x) : quantité que les producteurs veulent vendre. On suppose f et g affines (modèle simple).

1. La demande. À 4 € le kg, on demande 800 kg ; à 7 €, 500 kg. a) Coefficient directeur (500 − 800)/(7 − 4) = −100. b) f(x) = 1 200 − 100x. c) Interpréter −100 et f(12) = 0.
2. L'offre. g(x) = 200x − 300. a) Sens de variation, et pourquoi c'est raisonnable. b) Tracer les deux droites pour x de 2 à 12 et lire leur intersection. c) La retrouver par le calcul : 1 200 − 100x = 200x − 300, x = 5, quantité 700 kg : prix d'équilibre.
3. Hors de l'équilibre. a) À 3 € : demande 900, offre 300 : il manque 600 kg ; les prix montent. b) À 7 € : demande 500, offre 1 100 : 600 kg invendus ; les prix baissent. c) Si une loi bloque le prix à 4 € : demande 800, offre 500 : pénurie de 300 kg.
4. Une mauvaise récolte. À chaque prix, les producteurs offrent 300 kg de moins : h(x) = 200x − 600 (pour x ≥ 3). a) Nouvel équilibre x = 6, 600 kg. b) L'offre a baissé de 300 kg à chaque prix, mais la quantité vendue ne baisse que de 100 kg : le prix a monté, ce qui a fait revenir une partie de l'offre.
5. Qui paie la taxe ? Récolte normale. L'État prend 3 € par kg au vendeur. Au prix x payé par le client, le vendeur touche x − 3 : offre k(x) = g(x − 3) = 200(x − 3) − 300 = 200x − 900 (pour x ≥ 4.5). a) Équilibre : 300x = 2 100, x = 7, 500 kg. b) Le client paie 2 € de plus ; le vendeur touche 4 €, 1 € de moins.
   La taxe est prise au vendeur, mais le client en supporte les deux tiers. c) Recette : 3 × 500 = 1 500 € par jour.

Figure : corrigé 2 (droites f et g, point d'équilibre) ; corrigé 5 si la page y gagne. Ordonnées de 0 à 1 300. Dire en une phrase au corrigé que les économistes mettent souvent le prix en ordonnée.
Autonome : équilibre (f par deux points, g donnée) ; prix bloqué à 4 € ; taxe de 3 €, qui la paie ? ; et si les clients étaient plus sensibles au prix, demande p(x) = 1 700 − 200x (pour x ≤ 8.5) : même équilibre sans taxe (5 ; 700), avec la taxe
400x = 2 600, x = 6.5, 400 kg : client + 1.50 €, vendeur 3.50 €, soit − 1.50 € : partage égal. Celui qui peut le moins changer ses habitudes paie le plus. Lettres déclarées : f, g, h, k, p.
