# Relevé lot C (fonctions de Seconde, chez eux) face à nos modèles

Source : copie locale, dossier des exercices de 2de. Aucun fichier `-old` lu. Aucun des 14 exercices n'hérite d'une autre classe (2F41-4 importe seulement un type de 2F41-2).
Nos modèles : liste du 2026-11-29 + lecture MCP des variations (SELECT). Les niveaux sont ceux des modèles : 7f82d15a, 95ee57c8, 5397c20f sont publiés pour la 1re seulement, pas pour la Seconde.

## 2F30-3 · Déterminer graphiquement les extremums (en fait : lectures sur une courbe)

1. Notes : courbe tracée par interpolation sur 5 nœuds (x = -4, -2, 0, 2, 4 ; y demi-entiers dans [-4 ; 4]), un seul max et un seul min. 6 types tirés : minimum, maximum, image d'un x à une décimale, plus petit antécédent, plus grand antécédent, NOMBRE d'antécédents d'une valeur. Réponse : un nombre saisi ; pour image et antécédent, valeur "avec la précision permise par le graphique" (si la vraie valeur n'est pas au dixième, la correction accepte un nombre entre deux dixièmes consécutifs). Correction détaillée : lignes de lecture tracées sur la courbe.
2. Verdict : 🟡. Couvert : max et min avec abscisse (39154ac5, 2 variations : parabole vers le haut et vers le bas, tracée de h-2 à h+4, donc un extremum sur le bord), image (cc88ebd3, 2 var : parabole), antécédents (17809937, 3 var). Manque : (a) "nombre d'antécédents" ; (b) "plus petit / plus grand antécédent" (nous demandons l'ensemble S entier) ; (c) lecture approchée avec tolérance sur le graphique (nos courbes donnent des valeurs entières) ; (d) courbes libres (nos extremums viennent d'une parabole : pas de 2e extremum local).
3. Leur format : tolérance de lecture et correction qui dit "un nombre entre a et b" ; mélange de 6 types sur une même courbe (une courbe, plusieurs questions).

## 2F31-1 · Modéliser une situation à l'aide d'une fonction (point 2-495)

1. Notes : 12 situations au choix (salle de sport à deux formules, location de voitures, distance de freinage, abonnement à une revue, station-service, moto, alcool dans le sang, pression artérielle, silo à grains, hand-spinner, facture d'eau, mélange). Chaque question a 3 à 5 sous-questions en liste numérotée : ensemble de définition, expression de f(x), calcul d'image, résolution d'équation ou d'inéquation, interprétation, "proportionnelle ?", développement de la recette. Aucune saisie : exercice à rédiger, correction rédigée pas à pas (aligned, "on retranche… à chaque membre"). Valeurs aléatoires en décimaux (Decimal).
2. Verdict : ❌ aucun modèle (2-495). Pièces proches mais pas équivalentes : 7c7b7593 (3e, image/antécédent avec formule), 6897aa8b (3e, traduire f(a)=b), 03bd034d / b7b0c27b (optimisation, CM1 et 1re, pas Seconde).
3. Leur format : énoncé de situation avec ensemble de définition à justifier par le contexte (bornes données par une contrainte physique) ; une même situation enchaîne plusieurs compétences.

## 2F32-1 · Résoudre graphiquement f(x)=k

1. Notes : courbe de spline tirée parmi 3 modèles, puis symétries et translations aléatoires. Trois champs dans un seul énoncé : (a) nombre de solutions de f(x)=k₀ (entier, k₀ tel que ce nombre soit entre 1 et le max), (b) ensemble solution de f(x)=k₁ (clavier d'ensemble, 0 solution possible → ∅), (c) donner UNE valeur entière de k telle que f(x)=k ait exactement n solutions (réponse libre, validée par le nombre d'antécédents réel de k). Barème : un point par champ.
2. Verdict : 🟡. Couvert : ensemble solution de f(x)=k sur courbe (17809937, 3 var : parabole, courbe qui monte et descend, parabole) ; fonction affine seulement : 75fe996a (30 var, images) et d49de3f3. Manque : (a) "combien de solutions" ; (c) "trouver un k qui donne n solutions" ; le cas ∅ ; les courbes à plusieurs bosses sont chez nous dans une seule variation.
3. Leur format : réponse "il en existe plusieurs" acceptée par propriété (tout k qui convient), pas par valeur unique ; plusieurs champs notés séparément dans une même question.

## 2F32-2 · Résoudre graphiquement f(x)=g(x) ou f(x)<g(x)

1. Notes : deux courbes tirées parmi 9 couples (constante-affine, constante-degré 2, constante-degré 3, affine-affine, affine-degré 2, affine-degré 3, degré 2-degré 2, degré 2-degré 3, degré 3-degré 3), toutes les intersections d'abscisse entière dans la fenêtre. Au choix : équation, inéquation, ou les deux (un seul bloc de champs) ; inégalités larges, strictes ou mêlées. Réponses : ensemble de solutions (clavier d'ensemble) et union d'intervalles avec crochets exacts. Correction animée en HTML (la lecture des solutions se déroule sur le graphique).
2. Verdict : 🟡. Couvert : 406fd9a8 (équation, 1 variation : parabole et droite, 2 points d'intersection), 7efd2e76 (inéquation, 2 variations : mêmes courbes, 4 signes < ≤ > ≥ tirés). Manque : constante, droite-droite, cubiques, 3 intersections ; une seule configuration chez nous ; pas d'exercice "équation puis inéquation" regroupés.
3. Leur format : correction qui anime la lecture graphique ; noms des courbes placés du côté où elles sont les plus écartées ; consigne "séparer par un point-virgule" ; rappel du clavier pour ∪.

## 2F32-3 · Tableau de signes d'une fonction lu sur sa courbe

1. Notes : spline libre à 5 à 13 nœuds (4 jeux de nœuds, symétries et translations). Non interactif : "dresser le tableau de signes", correction = le tableau. Interactif : on montre un tableau de signes (soit le bon, soit celui de la DÉRIVÉE de f, tirage 50/50) et l'élève répond Oui ou Non. Le mode de saisie "dresser" est donc remplacé par une validation.
2. Verdict : ❌ en Seconde. 5397c20f (2 var : cubique à 3 zéros, parabole) existe mais pour 1_SPE, 1_GEN, 1_TECHNO seulement, avec saisie du tableau case par case. Courbes chez nous polynomiales (cubique, parabole), pas de courbe libre ni de zéros entre deux nœuds.
3. Leur format : exercice "vrai ou faux sur un tableau fourni" avec un distracteur construit (tableau de la dérivée) ; chez nous la saisie du tableau complet fait mieux le même travail, mais n'a pas de distracteur.

## 2F32-4 · Résoudre graphiquement une équation et une inéquation (publié le 08/11/2026, très récent)

1. Notes : même courbes que 2F32-1. Deux sous-questions : (a) ensemble solution de f(x)=k₁ ; (b) ensemble solution de f(x) ⋄ k₂ avec ⋄ parmi < ≤ > ≥ (mélange possible). Garde-fous : k₂ jamais menant à ∅, au domaine entier, ni à un point isolé. Réponse : ensemble (comparaison d'ensembles) puis réunion d'intervalles (comparaison d'intervalles). Le corrigé trace la droite y=k en pointillés et surligne les solutions sur l'axe des x.
2. Verdict : 🟡. Équation : 17809937. Inéquation sur courbe quelconque : 95ee57c8 (2 var, 4 signes tirés, courbe coupant y=k en 3 points) mais publié 1re seulement. En Seconde : 7efd2e76 (f<g) et a55ad3b4 (affine) seulement. Manque : le modèle 95ee57c8 pas ouvert à la Seconde ; pas de couple équation + inéquation sur la même courbe ; variété de courbes limitée.
3. Leur format : deux sous-questions sur la même figure, énoncés auto-descriptifs pour l'accessibilité (description de la courbe), droite pointillée tracée dans la correction.

## 2F33-1 · Utiliser les différentes formes d'un polynôme du second degré

1. Notes : f donné en forme canonique (a=1, ou a≠1, ou "factorisation non donnée"), racines entières avec x₁+x₂ pair. 6 questions : montrer la forme développée ; montrer (ou trouver) la forme factorisée ; puis 4 sous-questions "avec la forme la mieux adaptée" : f(0), points d'intersection avec l'axe des x, conjecture + preuve du min ou du max, intersection avec la droite y=c (c = terme constant, donc résolution par x(ax+b)=0). Aucune saisie.
2. Verdict : ❌ en Seconde. Pièces en 1re : 45e47034 (développer canonique ou factorisée), a9aece33 et 87140df3 (forme canonique), 9adefa88 (factoriser connaissant les racines), f900ea05 (extremum), 0113c53d (variations, extremum). Aucune ne demande de CHOISIR la forme adaptée.
3. Leur format : le travail est le choix de la forme (argumenté dans le corrigé), pas le calcul.

## 2F40-1 · Dresser un tableau de variations à partir d'une courbe

1. Notes : 4 types. (1) intervalle borné ; (2) non borné (±∞, bornes de substitution -10/10) ; (3) sur R (parabole, a/((x-b)²+1), cubique) ; (4) fonction avec valeur interdite (1/(x-a) ou (a₁x+b₁)/(x-a), double barre en a). Dans 1 et 2 : 6 formes de variation (↗↘, ↘↗, ↘↗↘, ↗↘↗, ↗↘↗↘, ↘↗↘↗) construites à partir de 3 à 5 points tracés à la main, courbe tracée par interpolation. Correction = tableau de variations construit (avec ±∞, "D" pour la double barre). Pas de saisie interactive.
2. Verdict : 🟡. 7f82d15a (2 var : une courbe en parabole-like, puis tableau à compléter) mais publié 1re seulement ; 3810a06c "relier courbe et tableau" (2 var) en Seconde. Manque en Seconde : le tableau à dresser ; intervalle non borné avec ±∞ ; valeur interdite et double barre ; forme à 4 variations.
3. Leur format : tableau de variations avec valeur interdite (double barre) et limites aux infinis ; nom de la courbe placé automatiquement du côté libre.

## 2F41-1 · Comparer des images avec les variations d'une fonction de référence

1. Notes : 4 fonctions (carré, inverse, cube, racine carrée), énoncé "comparer a² et b²" directement avec les nombres (non en notation f(u)). Carré : décimaux positifs proches (écart 0,002 à 0,018), fractions (même numérateur, même dénominateur ou différents), décimaux négatifs. Inverse : positifs ; ou "-1/a et -1/b" (à lire 1/(-a)). Cube : réels de signes quelconques. Racine : positifs. Réponse : non interactive ; la correction rappelle la règle (croissante/décroissante sur l'intervalle) et conclut.
2. Verdict : 🟡. 4f887f53 (6 var, niveau 2, choix <, =, >) : carré positifs, carré négatifs, inverse positifs, inverse négatifs, valeur absolue, carré de signes mêlés (ramené à |u| et |v|). Manque : cube, racine carrée, comparaison de fractions, écriture "a² contre b²" ; nombres très proches ; le cas "-1/a" ; le cas "=" y est chez nous mais pas chez eux.
3. Leur format : rien de plus que le nôtre en forme ; chez nous la cible "= " permet un piège.

## 2F41-2 · Utiliser les variations pour comparer ou encadrer (carré, inverse, racine, cube)

1. Notes : "Si x ⋄ a (ou a ⋄ x ⋄ b) alors x² ... " à compléter par l'information la plus précise. Carré : 5 cas (x<a ; x>a avec a de signe quelconque ; a<x<b positifs ; négatifs ; a<0<b donc 0≤x²≤max). Inverse : a<x<b positifs ou négatifs, x<a ou x>a. Racine : bornes 0 à 100. Cube : encadrement de x³. Inégalités larges ou strictes tirées ; option sans inégalités doubles. Réponse : trous dans une phrase mathématique (symbole + valeur), avec boutons < > ≤ ≥ sous le champ ; double inégalité acceptée si équivalente (ordre inversé permis). Correction : tableau de variations de la fonction sur l'intervalle.
2. Verdict : ❌ en Seconde. Aucun modèle d'encadrement de x², 1/x, √x, x³ sur un intervalle. 5bf5b452 est de la Terminale (limites par comparaison) ; 3fa3af6c (1re) établit une inégalité avec les variations.
3. Leur format : palette de boutons de symboles d'inégalité insérant dans le champ ; vérification où l'élève peut écrire la double inégalité dans les deux sens ; correction qui s'appuie sur le tableau de variations.

## 2F41-3 · Comparer des images dans un tableau de variations

1. Notes : tableau de variations donné (parabole à 3 colonnes ou cubique à 4 colonnes), deux nombres x₁, x₂. Trois cas : (1) x₁ et x₂ dans le même intervalle de monotonie → on conclut ; (2) dans deux intervalles différents mais comparable par encadrement (images dans des plages disjointes) ; (3) pas comparable. Réponse : QCM à 3 propositions (f(x₁)<f(x₂), f(x₁)>f(x₂), "On ne peut pas savoir"). Correction : rappelle la propriété ou donne les deux encadrements.
2. Verdict : ❌. 4f887f53 compare par sens de variation d'une fonction de référence (sans tableau), 275cb665 compare sur la courbe d'une fonction de référence (4 var), mais aucun modèle sur un tableau donné ni le cas "on ne peut pas savoir" / encadrement.
3. Leur format : le piège de la 3e proposition ("On ne peut pas savoir") ; cas de comparaison par encadrement via un tableau de variations.

## 2F41-4 · Encadrer le carré, l'inverse ou la racine d'une expression affine (publié le 12/10/2026)

1. Notes : "Si a ⋄ x ⋄ b alors" avec a de -6 à 6, b=a+1..3, mx+p avec m ∈ {±2, ±3, ±4, -1}, p choisi pour que l'intervalle soit tout positif ou tout négatif (racine : positif ; inverse : non nul). Réponse : trois lignes d'encadrements à compléter (m x, mx+p, f(mx+p)), 6 champs. Barème en 2 points : encadrement final juste = 1, étapes justes en plus = 2. Les lignes sont acceptées dans les deux sens. Correction en 2 étapes colorées, avec justification du sens.
2. Verdict : ❌. Aucun modèle d'encadrement à étapes (chaîne d'encadrements) pour la Seconde.
3. Leur format : saisie guidée en cascade avec note partielle (final seul = 1/2) ; clavier restreint selon la fonction (fraction ou racine) ; chaque ligne marquée correcte ou fausse.

## 2F42-1 · Déterminer graphiquement les extremums

1. Notes : 4 jeux de nœuds de spline (extremums aux nœuds seulement), symétries et translations. Un énoncé, 4 champs : maximum, abscisse du maximum, minimum, abscisse du minimum. Domaine de 4 à 8 nœuds, extremums parfois en bord de courbe.
2. Verdict : 🟡. 39154ac5 (2 var : parabole vers le haut ou vers le bas tracée de h-2 à h+4, saisie M, x, m, x) fait la même chose. Manque : courbes à plusieurs extremums locaux (le max global n'est pas le sommet de la parabole), extremum en bord de courbe tiré au hasard.
3. Leur format : mêmes quatre champs ; rien de plus.

## 2F42-2 · Extremum ou encadrement par lecture d'un tableau de variations

1. Notes : tableau à 4 valeurs de x (x₁<…<x₄) sur [-20 ; 25] ; variations ↗↘↗ puis ↘↗↘ (images entières, y₁ de -10 à 10, pas de valeurs égales). Type 1 : minimum et maximum sur tout l'ensemble de définition, avec les x où ils sont atteints. Type 2 : encadrer f(x) (m ≤ f(x) ≤ M) pour x dans [x₁ ; x₃] puis dans [x₂ ; x₄]. Non interactif ; correction qui cite la définition de maximum/minimum.
2. Verdict : 🟡. e372112e (2 var, tableau 4 colonnes : maximum sur l'intervalle, x où il est atteint, minimum) et 9e35f8ba (2 var : intervalle de décroissance et image). Manque : l'encadrement m ≤ f(x) ≤ M sur un sous-intervalle (réponse en double inégalité).
3. Leur format : correction qui rappelle la définition de maximum et de minimum avant de lire le tableau.

## Pas de modèle, rappel

2-495 (modéliser par des fonctions) → 2F31-1. 2-353 (optimisation) → aucun exercice de ce lot ne le traite. Les modèles d'optimisation existants (03bd034d en CM1, b7b0c27b en 1re) ne sont pas de Seconde.
