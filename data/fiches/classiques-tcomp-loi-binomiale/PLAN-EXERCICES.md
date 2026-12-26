# Plan des exercices (mathématiques fixées)

Chaque exercice a une version guidée et une version autonome. Résultats vérifiés par le calcul ; faits historiques vérifiés dans les textes (données d'Arbuthnot, arrêt
de la Cour suprême, article de Fisher). Signaler toute erreur.

Les trois classiques reposent sur la même idée (confronter une observation à un modèle). Chacun garde son angle : C01, rejeter un modèle ne dit pas par quoi le remplacer, et un petit déséquilibre
devient visible quand n est grand ; C02, le rôle de la taille de l'échantillon et de l'hypothèse sur p ; C03, un modèle qui n'est pas rejeté n'est pas prouvé.

## Fiche « Loi binomiale · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Le hasard au tribunal des nombres » (C01, C02), S2 « Un modèle à l'épreuve » (C03).

### C01 « Arbuthnot et les naissances de garçons »

Contexte (seuls faits à donner) : en 1710, John Arbuthnot, médecin de la reine Anne d'Angleterre, étudie les registres de baptêmes de Londres de 1629 à 1710 : 82 années. Chaque année, on y compte plus de garçons
que de filles. On assimile baptêmes et naissances.

1. Le modèle « pile ou face ». On suppose que chaque naissance donne un garçon avec la probabilité 1/2, indépendamment des autres. Une année est « masculine » s'il naît strictement plus de garçons que de filles. a) Par symétrie, plus de garçons et plus de filles ont la même probabilité ; avec
   l'égalité possible, la probabilité r d'une année masculine vérifie r ≤ 1/2. b) Années indépendantes : S, nombre d'années masculines sur 82, suit B(82 ; r) ; P(S = 82) = r⁸² ≤ (1/2)⁸² ≈ 2.07 × 10⁻²⁵.
   c) Comparer : obtenir 82 fois pile de suite. À un essai de 82 lancers par seconde, le nombre moyen de réussites en 10¹⁸ secondes (plus que l'âge de l'Univers, environ 4 × 10¹⁷ s) est 10¹⁸ × 2⁻⁸² ≈ 2 × 10⁻⁷.
2. La règle de décision. On prend r = 1/2. a) E(S) = 41, σ(S) ≈ 4.53. b) Intervalle : a = 32, b = 50 (P(32 ≤ S ≤ 50) ≈ 0.965). 82 est très loin : on rejette le modèle.
   c) Une seule année suffit-elle ? 1629 : 5 218 garçons et 4 683 filles, n = 9 901. G ~ B(9 901 ; 1/2) : E = 4 950.5, σ ≈ 49.75, intervalle `[4853 ; 5048]` ; 5 218 est hors de l'intervalle, à 5.4 écarts types : déjà rejeté.
3. Par quoi le remplacer ? Arbuthnot conclut que la Providence veille à l'équilibre des sexes. Le calcul dit seulement que 1/2 ne convient pas. Au XVIIIe siècle, on lui oppose l'image d'un dé à 35 faces, 18 blanches (garçon) et 17 noires (fille) (rapportée par Abraham de Moivre ; ne
   pas nommer d'autre auteur). a) p = 18/35 ≈ 0.514. Pour 14 000 naissances par an : X ~ B(14 000 ; 18/35) : E = 7 200, σ ≈ 59.14. b) Année masculine : X ≥ 7 001 ; P(X ≤ 7 000) ≈ 0.00037 (logiciel), donc r ≈ 0.99963. c) P(S = 82) ≈ 0.99963⁸² ≈ 0.97 (avec la valeur non arrondie : 0.970).
   Ce qui était presque impossible devient presque certain : le hasard suffit, avec une pièce légèrement déséquilibrée.
4. Pourquoi ne le remarque-t-on pas dans une maternité ? p = 0.512 (proportion proche de celle observée aujourd'hui). a) n = 20 naissances en une semaine : P(X ≥ 11) ≈ 0.455 : moins d'une fois sur deux ! (égalité 0.175, plus de filles 0.370). b) Tableau, logiciel : n = 20, 200, 2 000, 14 000 : 0.455 ; 0.606 ; 0.853 ; 0.998. Le programme Python
   (fonction `majorite(n, p)`) sert pour 20, 200, et est complété par l'élève ; `comb(n, k) * p**k * (1 - p)**(n - k)` déborde (OverflowError) pour n = 2 000 et 14 000 : donner ces deux valeurs, ne pas demander de les calculer ainsi. c) Conclusion : un déséquilibre de 1.2 point ne se voit que sur de grands effectifs.
5. Garçons par filles : p = 0.512 : 0.512/0.488 ≈ 1.049 : environ 105 garçons pour 100 filles. Sur les 82 ans : 484 382 garçons et 453 841 filles : proportion 0.5163 ; environ 107 garçons pour 100 filles. (Question courte.)

Figure : corrigé 2, bloc `barres` de B(82 ; 1/2) de 25 à 57 si le rendu reste lisible ; sinon aucune.
Autonome : la probabilité d'Arbuthnot et le rejet (intervalle à trouver) ; ce que l'on a le droit de conclure ; le dé à 35 faces et 0.97 ; pourquoi 20 naissances ne montrent rien.

### C02 « Un jury tiré au hasard ? L'affaire Castaneda »

Contexte (seuls faits à donner) : au Texas, un grand jury de citoyens décide si une personne accusée doit être jugée. Dans le comté de Hidalgo, 79.1 % des habitants sont d'origine mexicaine. En 11 ans, 870 personnes ont été convoquées pour les grands jurys : 339 étaient d'origine mexicaine.
En 1977, dans l'affaire Castaneda contre Partida, la Cour suprême des États-Unis utilise la loi binomiale. Les convocations n'étaient pas tirées au sort : la question est de savoir si leur résultat ressemble à celui d'un tirage au sort. Dire qu'un accusé, Rodrigo Partida, conteste la composition du grand jury (rien de plus).

1. Le modèle. a) 870 personnes choisies au hasard parmi un très grand nombre d'habitants : assimilé à un tirage avec remise ; X ~ B(870 ; 0.791). b) E(X) = 688.17, σ(X) ≈ 11.99. c) Fréquence observée 339/870 ≈ 0.390. L'écart 688.17 − 339 = 349.17 vaut environ 29.1 écarts types.
2. La décision. a) Intervalle à 95 % : [664 ; 711] (P ≈ 0.955). b) 339 est hors de l'intervalle : on rejette le hasard. c) Avec un risque de 0.1 % (0.0005 de chaque côté) : [648 ; 727] ; même conclusion.
3. Une probabilité que la calculatrice affiche 0. a) P(X ≤ 339) : la calculatrice affiche 0 : est-ce un évènement impossible ? Non : P(X = 0) = 0.209⁸⁷⁰ > 0. b) Programme : P(X ≤ 339) = N/1000⁸⁷⁰ où N est la somme des `comb(870, k) * 791**k * 209**(870 - k)`, entiers exacts en Python ; le programme cherche le plus grand entier m
   tel que N × 10ᵐ ≤ 1000⁸⁷⁰ : il affiche 144 : P(X ≤ 339) ≤ 10⁻¹⁴⁴ (valeur ≈ 4.2 × 10⁻¹⁴⁵). La Cour écrit : moins d'une chance sur 10¹⁴⁰. Faire expliquer ce que calcule le programme.
4. La taille compte. Un seul grand jury de 12 personnes, Y ~ B(12 ; 0.791). a) E(Y) ≈ 9.49. b) Intervalle : [7 ; 12] (P(Y ≤ 6) ≈ 0.0239, P(Y ≤ 7) ≈ 0.0851 ; P(Y ≤ 11) ≈ 0.940, b = 12). c) 7 sur 12 (58 %) : on ne rejette pas ; 5 sur 12 (42 %) : P(Y ≤ 5) ≈ 0.0051, on rejette.
   d) Même proportion d'environ 40 % : 2 sur 5 : P ≈ 0.065 ; 4 sur 10 : 0.0080 ; 8 sur 20 : 0.00016. Un même pourcentage est de plus en plus surprenant quand n augmente.
5. Et si 79.1 % n'était pas la bonne proportion ? Pour être juré, il fallait remplir des conditions (citoyenneté, âge, savoir lire et écrire) : la proportion p parmi les personnes éligibles pouvait être plus faible. a) p = 0.65 : E = 565.5, σ ≈ 14.07, écart 16.1 écarts types : rejet. (La Cour a fait aussi ce calcul.) b) p = 0.5 : E = 435,
   σ ≈ 14.75, intervalle [406 ; 464] : rejet. c) Au logiciel : 339 est dans l'intervalle pour p = 0.42 ([337 ; 394]) mais pas pour p = 0.43 ([346 ; 403]). Pour que le hasard explique 339, il faudrait que la proportion parmi les personnes éligibles soit d'environ 42 % ou moins, au lieu de 79.1 % (dire « ou moins » : pour p trop petit, 339 serait trop grand ; ici on cherche la plus grande valeur au centième).
   d) Ce que le calcul ne dit pas : il écarte un tirage au hasard dans la population ; il ne dit ni pourquoi, ni qui, ni avec quelle intention. La Cour a jugé que c'était à l'État d'expliquer l'écart.

Figure : aucune, ou au corrigé 4 `barres` de B(12 ; 0.791).
Autonome : modèle, écart en écarts types, décision ; un seul jury de 12 (à partir de combien rejeter ?) ; p = 0.5 puis p = 0.42 et 0.43 ; ce que le calcul ne dit pas.

### C03 « Mendel et ses petits pois »

Contexte (seuls faits à donner) : Gregor Mendel, moine à Brünn (aujourd'hui Brno), publie en 1866 des années de croisements de pois. Il croise des lignées à graines rondes et des lignées à graines ridées ; toutes les graines obtenues sont rondes ; à la génération suivante, les ridées réapparaissent : 5 474 rondes, 1 850 ridées.

1. Le modèle. Chaque plante porte deux « facteurs » (on dit aujourd'hui allèles) R et r ; une graine reçoit un facteur de chacun de ses deux parents, chacun avec probabilité 1/2, indépendamment ; elle est ridée seulement si elle a reçu r et r. Parents hybrides Rr (autofécondation : la plante est ses deux parents). a) Arbre : P(ridée) = 1/4, P(ronde) = 3/4. b) Sachant qu'elle est ronde, la probabilité qu'elle soit RR (« pure ») est (1/4)/(3/4) = 1/3.
2. La récolte. n = 7 324, X = nombre de ridées ~ B(7 324 ; 1/4). a) E = 1 831, σ ≈ 37.06. b) Intervalle [1759 ; 1904] (≈ 0.951). c) 1 850 est dedans : compatible.
3. Compatible ne veut pas dire prouvé. a) Mêmes calculs avec p = 0.26 : intervalle [1831 ; 1978] : 1 850 est dedans aussi. b) p = 0.27 : [1903 ; 2052], p = 0.24 : [1686 ; 1830] : rejetés. c) Les données seules ne choisissent pas entre 0.25 et 0.26. Ce qui parle pour 1/4 : le modèle l'explique, et il prévoit autre chose, que l'on peut tester (question 4). Second caractère, 6 022 graines jaunes et 2 001 vertes : n = 8 023, E = 2 005.75, σ ≈ 38.79, intervalle [1930 ; 2082] : 2 001 compatible.
4. Pure ou hybride ? Pour d'autres caractères (par exemple la hauteur de la tige : grande ou naine, grande dominante), on ne peut pas voir si une grande plante est pure ; Mendel sème 10 de ses graines : si toutes donnent de grandes plantes, il la classe pure. a) Une hybride donne 10 grandes avec la probabilité (3/4)¹⁰ ≈ 0.0563 : classée pure par erreur. b) Avec m graines, erreur inférieure à 1 % : 0.75ᵐ ≤ 0.01 ⇔ m ≥ ln 0.01/ln 0.75 ≈ 16.008 (ln 0.75 < 0) : m = 17
   (0.75¹⁶ ≈ 0.01002, juste au-dessus). c) Probabilité qu'une grande plante soit classée pure : 1/3 + (2/3)(3/4)¹⁰ ≈ 0.3709 (probabilités totales).
5. La remarque de Fisher. En 1936, le statisticien Ronald Fisher relit ces résultats : sur 600 plantes testées avec 10 graines, Mendel en classe 201 comme pures. Il attendait 1/3, soit 200. a) Avec le bon modèle, Y ~ B(600 ; 0.3709) : E ≈ 222.5, σ ≈ 11.83. b) Intervalle [199 ; 246] : 201 est dedans, de peu : P(Y ≤ 201) ≈ 0.037. c) P(199 ≤ Y ≤ 201) ≈ 0.0165 avec le bon modèle
   (P(Y ≤ 201) − P(Y ≤ 198) ≈ 0.0370 − 0.0205 = 0.0165), et ≈ 0.103 avec p = 1/3 : les résultats sont plus proches de ce que Mendel attendait que de ce qu'il aurait dû observer. d) Conclusion prudente : cette seule expérience ne prouve rien ; Fisher s'appuyait sur l'ensemble des expériences, dont les résultats lui semblaient trop proches de la théorie. Les historiens en ont longuement discuté ; les lois de Mendel, elles, ont été confirmées depuis.
   (Calculer avec la valeur non arrondie de 0.3709 et avec 0.3709 : si un résultat affiché change, le dire.)

Figure : énoncé ou corrigé 1, arbre `probtree` (corrigé seulement s'il donne la réponse).
Attention : R et r sont des noms d'allèles, en `$\text{…}$` si le rendu en fait des variables ; ne pas appeler r une probabilité ici.
Autonome : modèle et 1/4 ; récolte compatible, mais 0.26 aussi ; erreur de classement et nombre de graines ; les 201 plantes de Fisher.

## Fiche « Loi binomiale · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01).

### P01 « L'intervalle de confiance d'un sondage »

Question de départ : un sondage de 1 000 personnes donne 52 % à A. A est-il devant ? Données fictives (le dire). Population très grande, personnes choisies au hasard : X, nombre de personnes favorables à A, suit B(n ; p), p **inconnue** ; F = X/n, la fréquence.

Encadré de l'énoncé (tout y est, dans les deux versions) : (i) jusqu'ici on connaissait p et on prévoyait F ; un sondage fait l'inverse : on observe F et on cherche p. (ii) Résultat **admis** : pour n ≥ 1 000 et quel que soit p, P(p − 1/√n ≤ F ≤ p + 1/√n) ≥ 0.95. (iii) Définition : l'intervalle de confiance au niveau 95 % est [f − 1/√n ; f + 1/√n], f
étant la fréquence observée ; 1/√n est la marge d'erreur. Exemple numérique : n = 1 600, f = 0.3 : marge 0.025, intervalle [0.275 ; 0.325].

1. Vérifier le résultat admis sur un cas. n = 1 000, p = 0.5. a) 1/√1000 ≈ 0.0316 ; F entre 0.4684 et 0.5316 ⇔ 469 ≤ X ≤ 531. b) P ≈ 0.954 (logiciel). c) D'où vient 1/√n ? σ(X)/n = √(p(1 − p)/n) ; x(1 − x) ≤ 1/4 sur [0 ; 1] (second degré), donc deux fois cet écart type est au plus 1/√n : la marge dépasse deux écarts types ou les égale. (On ne parle pas de V(aX) : dire « la fréquence s'écarte de p de |X − np|/n ».)
2. Retourner l'inégalité. a) Montrer p − 1/√n ≤ F ≤ p + 1/√n ⇔ F − 1/√n ≤ p ≤ F + 1/√n. b) En déduire que l'intervalle [F − 1/√n ; F + 1/√n] contient p avec une probabilité d'au moins 0.95. c) Qu'est-ce qui est aléatoire : p ou l'intervalle ? (l'intervalle ; p est fixe, inconnue.)
   Après le sondage, on ne dit pas « p a 95 % de chances d'être dans [0.488 ; 0.552] » : p y est ou n'y est pas ; c'est la méthode qui réussit au moins 95 fois sur 100.
3. Le sondage. a) f = 0.52, n = 1 000 : [0.488 ; 0.552] : contient des valeurs sous 0.5 : on ne peut pas affirmer que A est devant. b) Combien de personnes pour que l'intervalle soit au-dessus de 0.5, avec f = 0.52 ? 1/√n < 0.02 ⇔ n > 2 500 : au moins 2 501. c) Diviser la marge par 2 : 4 fois plus de personnes. Marge de 1 point : 10 000 personnes.
4. Voir les 95 %. a) Programme Python : la vraie proportion est p = 0.52 (on la connaît, car on simule) ; `sondage(n, p)` renvoie la fréquence ; compter sur 1 000 sondages la part des intervalles qui contiennent p. Attendu : proche de 0.95 (valeur exacte 0.954, 489 ≤ X ≤ 551). b) 20 sondages indépendants, chacun raté avec la probabilité 0.05 (modèle simplifié) : nombre moyen de ratés 1 ; au moins un raté : 1 − 0.95²⁰ ≈ 0.64. Quand on publie 20 sondages, il est normal qu'un se trompe.
5. Une marge plus juste. On utilise aussi la marge 1.96√(f(1 − f)/n) (admis : niveau d'environ 95 % quand n est grand). a) f = 0.52 : 0.0310, presque 1/√n. b) Un candidat B obtient f = 0.03 : 1/√n donne [−0.002 ; 0.062], borne négative absurde ; l'autre marge 0.0106 : [0.019 ; 0.041]. c) Expliquer : f(1 − f) est maximal en 0.5 et petit près de 0.
6. Ce que la marge ne couvre pas : répondants volontaires, réponses non sincères, population mal choisie : l'intervalle ne mesure que le hasard du tirage. Un sondage en ligne de 1 000 000 de volontaires a une marge de 0.001 et peut être très loin de la vérité.

Figure : corrigé 4 facultative : 20 segments horizontaux (bloc `figure`) autour de la verticale p, un seul la manque ; valeurs issues d'une simulation à graine fixée dans `verif/`. La faire si le rendu est lisible.
Autonome : encadré complet, puis : retourner l'inégalité et dire ce qui est aléatoire ; le sondage à 52 % et le 2 501 ; 20 sondages ; le candidat à 3 % ; le million de volontaires.
