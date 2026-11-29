# Relevé lot B (Seconde, fonctions) : chez eux face à nos modèles

Lecture seule. « Chez eux » = l'autre plateforme. Modèles lus en prod le 2026-11-29 (variations lues pour ceux qui comptent).

## 2F21-9 · Étudier une fonction affine à partir de son expression

1. Notes

- Une fonction g(x)=ax+b ; une seule « question » à quatre blocs : a) images de deux valeurs, b) antécédents de deux valeurs, c) tableau de signes (option), d) laquelle de 4 droites tracées représente g.
- a : entier (-2..2, non nul) ou rationnel (-4..4 sur 2 à 5, non entier) ; b dans {-1/2, 1/2, 1, 3/2, 2...} par demi-entiers (jamais 0 ni 1) ; a et b assez éloignés.
- Valeurs : entières (-5..5) ou rationnelles (±10 sur 2 à 5), images et antécédents calculés en fractions.
- Réponse : 4 champs MathLive (clavier avec fraction), un tableau de signes à compléter (zéro + 2 signes), puis QCM radio de 4 droites colorées.
- Les 4 droites : y=ax+b, y=-ax+b, y=bx+a, droite par (0;a) et (b;0), sur grille ; une animation de la pente accompagne le corrigé. Barème tout-ou-rien sur le tableau.

2. Verdict : 🟡 en partie.

- Images et antécédents d'une affine : 15ddcc75 (image, 4 var.), d49de3f3 (antécédent, 3 var.), 7c7b7593 (3e, image ou antécédent, 7 var.). Entiers surtout ; cas rationnel à confirmer pour les valeurs.
- Zéro et signe : bba95c2d (Seconde, reconnaître le tableau, 20 var.) ; 0f673c27 sait faire « compléter » mais seulement en 1re.
- Choisir la bonne droite : 27ac630c (3e, brouillon) ; 6670b161 lit une droite mais ne propose pas 4 droites candidates.
- Manque : « dresser » le tableau de signes d'une affine en Seconde ; choix de la droite parmi 4 distracteurs bâtis sur l'expression (a et b permutés, signe de a changé) ; coefficients rationnels non entiers pour a.

3. Leur format : exercice composite (images, antécédents, tableau, graphique) autour d'UNE même fonction. Chez nous, un modèle = une question ; la chaîne se refait en plusieurs modèles sans fil conducteur.

## 2F21-10 · Travailler sur les fonctions affines (5 situations)

1. Notes

- Papier surtout (pas de champ interactif repéré). Cinq scénarios au choix.
- Types 1 et 2 : f(x)=mx+p (m -5..5, p -4..4, |p+m|≤5), fractions de 1/2 à 4/5 : justifier que f est affine ; calculer f(fraction) avec interprétation graphique ; résoudre f(x)=0 ; point d'intersection avec l'axe des ordonnées ; tracer la droite sur repère donné. Variante : ordonnée du point d'abscisse donnée, intersection avec l'axe des abscisses.
- Types 3 et 4 : f affine définie par f(v1)=.. et f(v2)=.. (entiers, puis coefficient fractionnaire parmi 10 configurations choisies) : tracer la droite avec traces, déterminer m, puis p, puis l'expression.
- Type 5 : tableau de signes de f sur R ; signe du produit f(a)×f(b) avec a, b encadrant la racine (comparaison à la racine justifiée) ; tableau de variations sur [α;β] avec justification.
- Corrigé rédigé, avec figures.

2. Verdict : 🟡 en partie.

- Deux images : 8725107f (4 var.), mais l'une des deux est f(0)=b : on ne couvre pas f(v1), f(v2) quelconques, ni le coefficient fractionnaire.
- Tracé de droite : b213f446 (3), 8d4bd94d (2, équation réduite), dc5d7cb6 (point + pente).
- Racine / signe : bba95c2d, 0f673c27 (1re), 6670b161 ; f(0) via ae0ad163 ; image 15ddcc75.
- Manque : tracé avec traces graphiques et interprétation (rédaction) ; signe du produit f(a)×f(b) sans calcul (comparaison à la racine) ; tableau de variations sur un intervalle fermé justifié ; « justifier que f est affine ».

3. Leur format : réponses rédigées longues (justifier, interpréter graphiquement), qu'on ne sait pas corriger automatiquement. Chez nous, seuls les résultats sont vérifiables.

## 2F21-11 · Bilan fonctions affines et/ou linéaires

1. Notes : simple relais vers un exercice de 3e (3F20-2) avec `lycee = true`. Aucun contenu propre ; je n'ai pas lu la classe parente (hors lot).
2. Verdict : ❌ non évaluable seul (renvoie à 3F20-2). Nos modèles 3e : 15ddcc75, 7c7b7593, 81dda1bd, 51a8db37, 9414e0a3, 1c5bce2c, 0d43f797, 0612be84, b213f446, 45247528 couvrent le thème par petits modèles.
3. Leur format : bilan mixte sur une même fonction ; équivalent chez nous sans fil conducteur.

## 2F22-1 · Image par une fonction de référence

1. Notes

- « Calculer f(n) » (ou « l'image de n par f ») ; fonctions carré, inverse, valeur absolue (cube et racine en option « année de transition »).
- Carré : n dans -10..10 sans 0 ni 1 ; cube : -5..5 ; valeur absolue : -10..10 ; racine : carrés parfaits (1..10)^2 ; inverse : 2^a·5^b (décimal fini), un quart du temps l'inverse d'un tel nombre, signe aléatoire.
- Réponse : champ MathLive clavier avec fraction ; une lettre par fonction (f, g, h…), consigne unique en tête ; mode « course aux nombres ».
- Corrigé : calcul avec parenthèses si négatif, mise en évidence du résultat.

2. Verdict : ✅ pour carré, inverse, valeur absolue.

- 602bd8d7 (carré : -a entier 2..12, et décimal ±n/10 ou n/100), b44e582b (abs : -a, a 1..15), 1048e462 (inverse : ±p/q, p 1..9, q 2..9 ; donc l'image est q/p). Aucun modèle d'image pour cube ni racine carrée en Seconde (hors programme 2026 chez eux aussi : option).
- Légère différence : chez eux l'inverse porte sur des décimaux finis (1/0,25 = 4) ; chez nous sur des fractions. À vérifier si on veut les deux.

3. Leur format : une seule consigne « Soit f la fonction carré, g la fonction inverse… » pour plusieurs questions mélangées. Nous : un modèle par fonction.

## 2F22-3 · Reconnaître la courbe d'une fonction de référence

1. Notes

- QCM mono : « Soit f(x)=expression. Quelle courbe représente f ? » avec 4 repères tracés.
- Fonctions : valeur absolue, carré, inverse, cube, racine carrée (réglage 1/2/3 : nouveau programme, transition, tout).
- Distracteurs choisis dans une liste par fonction (opposé, identité, autres fonctions) : trois sur 4 ; 4 courbes toutes différentes exigé.
- Repère [-4,5 ; 4,5], grille d'unité, un seul tracé par vignette, mise en page à 2 colonnes à l'impression.
- Corrigé : phrase de reconnaissance (« parabole de sommet O… ») + la bonne courbe.

2. Verdict : ✅ 1048e462, 602bd8d7, b44e582b (variation 1 de chacun : « Quelle figure représente… ? », bloc `choix` de courbes).

- Manque : cube et racine carrée (modèles de Seconde absents) ; distracteurs « opposé » (−x², −|x|, −1/x) non confirmés.

3. Leur format : QCM de 4 figures par question, pioché au hasard dans une liste de distracteurs. Nous : blocs `choix` à courbes, déjà existants.

## 2F22-4 · Reconnaître une fonction à partir de sa courbe

1. Notes

- Sens inverse du précédent : une courbe tracée, QCM de 4 expressions f(x)=… (|x|, x², 1/x, x³, √x, -x², x, -x…).
- Mêmes réglages et distracteurs qu'en 2F22-3.
- Corrigé : phrase de reconnaissance, f(x) mis en évidence.

2. Verdict : 🟡 5eec6d7d (brouillon, « Relier une courbe à sa fonction de référence », 2 var., associer) est le seul qui fasse ce sens. Il reste en brouillon et ne propose que carré et valeur absolue en variations lues.

- Manque : publication ; variations pour inverse, cube, racine ; version QCM d'expressions (pas seulement associer).

3. Leur format : une courbe, quatre expressions. Nous : association courbe → fonction (brouillon).

## 2F22-5 · Tableau de variations d'une fonction de référence

1. Notes

- QCM mono : « f(x)=expr, quel est son tableau de variations ? » avec 4 tableaux candidats.
- Les 4 tableaux : minimum en 0 (carré, |x|), croissante sur R (cube), inverse (décroissante des deux côtés, barre double en 0), racine (sur [0;+∞[).
- Distracteurs = les trois autres tableaux ; ordre mélangé ; réponse annoncée par sa lettre.
- Corrigé : phrase de variations + le bon tableau.

2. Verdict : 🟡

- Nous : a1cd5403 (carré, 4 var., dont « Quel est son tableau de variations ? » choix de tableaux sur [-a;a]), 752c6c5e (valeur absolue, idem). Pas d'équivalent pour inverse, cube, racine.
- Manque : QCM de tableaux sur les ensembles de définition complets (R, ]-∞;0[∪]0;+∞[, [0;+∞[) ; tableaux pour inverse, cube, racine ; limites aux bornes (+∞, -∞ affichés).

3. Leur format : choix parmi 4 tableaux de variations avec limites infinies. Nous : bloc `variation` dans `choix` existe (a1cd5403 le fait).

## 2F22-6 · Comparer deux images avec une fonction de référence

1. Notes

- « Sans calculer, comparer f(x1) et f(x2) » ; 8 types : affine (a ±0,11..0,99, b décimal), carré positif ou négatif, inverse positif ou négatif, racine, cube, valeur absolue.
- Valeurs décimales très proches (écart 0,002..0,018 pour le carré, 0,1..0,9 ailleurs) ; version « avec fonction nommée » ou « sans » (comparer 3,142² et 3,14²).
- Réponse en mode interactif : trois listes déroulantes (« croissante / décroissante », intervalle R / R+ / R-, signe < ou >) à compléter dans une phrase ; hors interactif, rédaction.
- Corrigé : règle du cours (ordre conservé ou inversé), application, conclusion.

2. Verdict : ✅ pour les cas carré, inverse, valeur absolue (4f887f53 : 6 var., carré positif, carré négatif, carré mixte, inverse positif, inverse négatif, abs ; choix < = >, u et v décimaux au dixième 0,1..1,9). Aussi 6ea9ece7 (1re).

- Manque : affine (a décimal), cube, racine ; justification en trois listes (sens, intervalle, comparaison) ; version sans fonction nommée (« comparer 3,142² et 3,14² ») ; valeurs très proches (millièmes).

3. Leur format : phrase à trous avec listes déroulantes qui force à nommer l'intervalle et le sens de variation avant de conclure. Nous : un seul choix final.

## 2F23-1 · Résoudre algébriquement f(x)=k (fonction de référence)

1. Notes

- Équations « directes » (x²=k, √x=k, 1/x=k, x³=k, |x|=k) ou « indirectes » (x²+b=c, -x²+b=c, ax²+b=c, et mêmes formes pour √, 1/x, x³, |x|).
- Valeurs : k carré parfait ou entier 2..26 de signe aléatoire (k<0 et k=0 couverts) ; a ±10 sans 0 ni ±1 ; b, c ±10 ; 1/x : produit en croix, ensemble de définition R*.
- Réponse : champ ensemble (clavier ensemble, `\{ ; \}`, ∅), consigne « respecter les notations ».
- Corrigé : rappel de cours (option détaillée), cas k>0 / k=0 / k<0, simplification des racines carrées.

2. Verdict : ✅ en grande partie.

- 2a249385 (f(x)=k avec ax²+c, a/x+c, a√x+c, ax³+c) ; 37f39db3 (carré, 3 var., fractions p²/q² et décimaux n²/100) ; 05e8453d (√x=k, 4 var.) ; e7b37987 (x³=k, 3 var.) ; 62b99aa7 (|x|=a, 1 var.) ; 419887ff et b0ef6947 (a/x=b).
- Manque : valeur absolue « indirecte » (a|x|+b=c, -|x|+b=c) ; cas sans solution (k<0) pour x² et |x|, à confirmer (2a249385 fabrique k à partir de r²) ; x²=k avec k non carré parfait (√k), non vu ; √x=k avec k<0 (∅).

3. Leur format : ensemble saisi en ligne avec notation imposée. Chez nous, `S=?` : même idée.

## 2F23-2 · Résoudre graphiquement une inéquation (fonction de référence)

1. Notes

- « Résoudre graphiquement x² < a » (ou ≤, >, ≥), idem pour 1/x, |x|, √x, x³ ; l'énoncé ne montre pas la courbe à l'écran (seulement sur papier, « on pourra utiliser le repère ») : la courbe et la droite horizontale n'apparaissent qu'au corrigé.
- Valeurs : x² : a de 1 à 30 (carré parfait ou non, borne ±√a) ; 1/x : a entier -9..9 (≠0, ±1), bornes ±1/a ; √x : 1..12 ; |x| : 1..4 ; x³ : borne entière.
- Réponse : saisie d'un intervalle ou d'une réunion (clavier ensemble), strict ou large tiré au sort.
- Corrigé : figure avec pointillés aux bornes, texte « points situés en dessous / au-dessus ».

2. Verdict : ✅ pour les courbes données, 🟡 pour le reste.

- Courbe fournie : 08c059b8 (x²<k, 2 var.), cbf00ce7 (|x|<k), 2d4c0b35 (1/x), a371b402 (√x), 52e58bd6 (x³) ; aussi 95ee57c8, a55ad3b4 (affine).
- Calcul sans courbe : 8bc8159f (x²), 80a87e34 (|x|), 214f91c0 (1/x), cd8f96ba (√x), 811f6004 (x³) ; ils reprennent < ≤ > ≥ ensemble.
- Manque : ≥ et > sur les modèles graphiques (08c059b8 ne propose que < d'après son titre ; la variable s=0..3 suggère les quatre signes, à confirmer) ; k>1 non carré parfait pour x² ; 1/x avec k négatif sur courbe.

3. Leur format : l'élève cherche seul, la figure vient après dans le corrigé. Nous : courbe donnée dans l'énoncé, ce qui guide plus.

## 2F30-1 · Montrer qu'un point appartient (ou non) à une courbe

1. Notes

- f(x) donnée, point A(abs ; ord), « A appartient-il à Cf ? Justifier » ; 3 familles : affine, polynôme de degré 2, a/x+b.
- Abscisse entière (-9..9) ou fractionnaire irréductible ; l'ordonnée est la bonne, ou décalée de 1 (50 % chacune).
- Polynôme : ax²+bx+c entier, ou a (±2), b, c avec abscisse ± fraction (1/3, 2/5, 4/3, 3/4…) ; a/x+b sur R*.
- Réponse : texte libre à justifier (non interactif dans ce que j'ai lu).
- Corrigé : rappel option détaillée (x dans l'ensemble de définition ET y=f(x)), calcul, conclusion « est sur / n'est pas sur ».

2. Verdict : ✅ bcfbf5f8 (3 var. : ax²+bx+c ; (x+p)(x+q) ; a/(x−c)) ; 7c07749c (affine, oui/non, 3e). Étape « calculer f(xa) » puis « A appartient-il ? » comme chez eux.

- Manque : abscisse fractionnaire (aucune variation annoncée : xa entier) ; affine en Seconde (3e seulement) ; a/x+b avec abscisse fractionnaire ; décalage « ordonnée fausse de 1 » (à confirmer dans ya, variable w).

3. Leur format : justification rédigée. Nous : calcul en champ puis oui/non, plus facile à corriger.

## 2F30-2 · Calculer les coordonnées d'un point d'une courbe

1. Notes

- Deux sens : « M est le point de C d'abscisse x : son ordonnée ? » ou « existe-t-il des points d'ordonnée y ? calculer leurs abscisses ».
- Fonctions : affine ax+b (a -5..12, b ±12), ax²+bx+c (abscisse entière ou fraction), ax²+c pour les abscisses (0, 1 ou 2 points, racines non entières en √), a/x+b (R*).
- Réponse : champ ensemble ou suite (« valeurs séparées par un point-virgule ou ∅ ») ; fractions simplifiées.
- Noms de fonction (f, g, h, u, v, w) et de point (M, N, P, R, S, T) tirés au hasard.
- Corrigé : « l'ordonnée est l'image, l'abscisse est l'antécédent » puis calcul.

2. Verdict : ✅ en grande partie.

- ddc60d24 (3 var. : ordonnée de ax²+bx+c ; abscisse de mx+p ; abscisses de x²+c avec ∅ possible) ; 42c19a19 (vocabulaire image/antécédent) ; 15ddcc75, d49de3f3, 7c7b7593 par ailleurs.
- Manque : a/x+b dans les deux sens ; abscisse fractionnaire (1 var. de leurs) ; ordonnée d'une affine à abscisse fractionnaire ; antécédents de ax²+c avec a quelconque et racine non entière (√) ; noms de point variés.

3. Leur format : consigne « écrire les valeurs séparées par un point-virgule ou ∅ » ; réponse = suite de nombres. Nous : ensemble `S=?` ou suite (ddc60d24).

## Récapitulatif

| id      | verdict | nos modèles                                                                                        | manque                                                                          |
| ------- | ------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| 2F21-9  | 🟡      | 15ddcc75, d49de3f3, 7c7b7593, bba95c2d, 0f673c27 (1re), 27ac630c (brouillon)                       | dresser le tableau de signes en Seconde ; choix de droite parmi 4 ; a rationnel |
| 2F21-10 | 🟡      | 8725107f, b213f446, 8d4bd94d, dc5d7cb6, 6670b161                                                   | f(v1), f(v2) quelconques ; signe de f(a)×f(b) ; variations justifiées sur [α;β] |
| 2F21-11 | ❌      | renvoie à 3F20-2 (3e), non lu                                                                      | non évaluable seul                                                              |
| 2F22-1  | ✅      | 602bd8d7, b44e582b, 1048e462                                                                       | cube, racine (option) ; inverse décimal                                         |
| 2F22-3  | ✅      | 1048e462, 602bd8d7, b44e582b                                                                       | cube, racine ; distracteurs opposés                                             |
| 2F22-4  | 🟡      | 5eec6d7d (brouillon)                                                                               | publier ; inverse, cube, racine ; QCM d'expressions                             |
| 2F22-5  | 🟡      | a1cd5403, 752c6c5e                                                                                 | tableaux inverse, cube, racine ; ensembles de définition ; limites              |
| 2F22-6  | ✅      | 4f887f53 (carré, inverse, abs), 6ea9ece7 (1re)                                                     | affine, cube, racine ; phrase à trous sens + intervalle                         |
| 2F23-1  | ✅      | 2a249385, 37f39db3, 05e8453d, e7b37987, 62b99aa7, 419887ff, b0ef6947                               | a                                                                               | x   | +b=c ; cas sans solution ; k non carré parfait |
| 2F23-2  | 🟡      | 08c059b8, cbf00ce7, 2d4c0b35, a371b402, 52e58bd6, 8bc8159f, 80a87e34, 214f91c0, cd8f96ba, 811f6004 | les 4 signes sur les modèles à courbe ; k non carré parfait ; 1/x, k<0          |
| 2F30-1  | ✅      | bcfbf5f8, 7c07749c                                                                                 | abscisses fractionnaires ; affine en Seconde ; décalage de 1 à confirmer        |
| 2F30-2  | ✅      | ddc60d24, 42c19a19, 15ddcc75, d49de3f3                                                             | a/x+b ; abscisse fractionnaire ; racines √ pour ax²+c                           |

À vérifier avant de conclure (non lu en détail) : les variables `s` et `w` de 08c059b8, bcfbf5f8 et des modèles d'inéquations (quels signes et décalages sont tirés), et les 3 autres variations de 2F23-1 côté nos modèles.
