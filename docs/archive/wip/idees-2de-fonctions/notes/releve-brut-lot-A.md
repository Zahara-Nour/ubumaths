# Relevé lot A — 2F13-5, 2F13-6, 2F15-1, 2F15-2, 2F21-1 à 2F21-8

Lecture seule. « Chez eux » = l'autre plateforme. Ids courts = nos modèles en prod (relevé MCP du 2026-11-29).
Réserve : je n'ai lu les variations que de 7c7b7593, d820232a, 345beb60, 9723b1e4, 42c19a19, cc88ebd3, 17809937, 7c0ee046, 6670b161, 0f673c27, 09f0c9ec, 1c5bce2c, 0d43f797, 9414e0a3, 51a8db37, 8725107f, b213f446, 7f82d15a. Les autres verdicts viennent des titres.

## 2F13-5 — Calculer des images ou des antécédents

1. Notes

- Une fonction f, au choix : affine, polynôme de degré 2, a/x+b, a/(x+b)+c (réglage « choix des fonctions », mélange par défaut).
- Valeurs entières ou fractionnaires (réglage), question « image » ou « antécédent » (réglage), 1 question par défaut.
- Plages : affine a dans [-5 ; 12], b dans [-10 ; 10], x dans [-12 ; 12] ; degré 2 : a dans [-3 ; 5], x dans [-5 ; 5] ; a/x+b : a, b dans [-3 ; 9].
- Antécédent d'un ax²+c : l'élève saisit la liste séparée par « ; », ou ∅ s'il n'y en a pas (consigne le dit) ; réponses en ±√n si n n'est pas carré. Antécédent d'un a/(x+b)+c : réponse fractionnaire.
- Corrigé : on remplace x par la valeur (image) ou on résout f(x)=k (antécédent) ; conclusion « L'antécédent de … est … ».

2. Verdict : 🟡

- Images affine / degré 2 / produit : couvert par 7c7b7593 (7 variations, « image ou antécédent avec une formule », niveau 2).
- Antécédent affine : d49de3f3 (f(x)=k affine), d820232a (tableau).
- Antécédents de ax²+c avec 0, 1 ou 2 solutions : 37f39db3 (antécédents par la fonction carré, 3 var.) couvre le principe, mais pas la forme ax²+c avec a quelconque (à vérifier).
- Manque : images et antécédents de a/x+b et a/(x+b)+c (419887ff et b0ef6947 résolvent a/x=b mais hors cadre image/antécédent) ; versions à valeurs fractionnaires ; cas « pas d'antécédent » (∅) mélangé au tirage.

3. Leur format : réponse « liste d'antécédents » saisie avec « ; » et ∅ ; mélange image/antécédent dans une même série ; réglage des valeurs fractionnaires.

## 2F13-6 — Calculer des images en fonction de n

1. Notes

- f affine ou du second degré (p dans [-3 ; 3] non nul, q dans [-6 ; 6], r dans [-9 ; 9]), fixée pour toute la série.
- 4 types d'argument : n+1, n+k, a·n, a·n+b ; une seule question « n+1 » par série ; arguments tous différents.
- Réponse saisie : expression développée et réduite en n (clavier avec variable), contrôle « forme réduite exigée ».
- Corrigé : substitution entre parenthèses, développement, réduction, aligné sur plusieurs lignes. Prépare les suites.

2. Verdict : ❌ (préparation aux suites : f(n+1), f(an+b)). 7c7b7593 ne substitue que des nombres ; bd27e002 (suite arithmétique et fonction affine) est le plus proche mais n'est pas du calcul littéral.
3. Leur format : réponse = expression littérale en n, vérifiée comme forme développée réduite (équivalence + forme). À voir si notre validateur sait exiger « réduite ».

## 2F15-1 — Ensemble de définition lu sur une courbe

1. Notes

- 4 types de courbe : tracée sur [a ; b] (extrémités fermées), semi-ouverte (parenthèse dessinée à une extrémité), à asymptote verticale (deux branches), demi-droite racine carrée (vers la droite ou la gauche).
- a dans [-5 ; -2], b dans [2 ; 5] ; asymptote en x = a dans [-3 ; 3].
- Réglage : QCM (4 propositions) ou question ouverte ; QCM par défaut. Distracteurs « malins » : intervalle des ordonnées, bornes ouvertes/fermées inversées, ℝ, ∩ au lieu de ∪.
- Corrigé : une phrase lisant la courbe, puis D_f en gras.

2. Verdict : 🟡 — 345beb60 (lire l'ensemble de définition sur une courbe, 3 var., extrémités avec crochets variables via `g`).

- Couvert : intervalle borné, ouvert/fermé aux bornes.
- Manque : courbe avec asymptote verticale (ℝ privé d'une valeur, réunion), demi-droite racine carrée (borne infinie), distracteurs construits sur les erreurs typiques. (Je n'ai pas vu si 345beb60 propose une borne infinie ; sa première variation est un intervalle borné.)

3. Leur format : bloc tracé avec parenthèse ouverte dessinée à la main, asymptote en pointillés, et QCM dont les distracteurs sont générés à partir des paramètres de la courbe. Chez nous, le bloc courbe sait-il dessiner une extrémité ouverte et une asymptote ? À vérifier.

## 2F15-2 — Ensemble de définition à partir de l'expression

1. Notes

- 5 types : polynôme degré 2 ou 3 (ℝ), quotient à dénominateur affine, quotient à dénominateur produit de deux facteurs affines, quotient à dénominateur x²−a² (identité remarquable), quotient à dénominateur x²+a² (ℝ).
- Racines dans [-6 ; 6], coefficients [-4 ; 4], numérateur choisi pour ne pas s'annuler en la valeur interdite.
- Réponse saisie avec clavier « ensembles », vérifiée comme intervalle (réunions de ]a ; b[ avec ∪).
- Corrigé : résolution « dénominateur = 0 », puis ensemble écrit en réunion d'intervalles.

2. Verdict : 🟡 — 9723b1e4 (ensemble de définition d'un quotient, 3 var. : numérateur ax+b / dénominateur x−c, puis x+b / ax+d).

- Couvert : dénominateur affine.
- Manque : dénominateur produit de deux facteurs (deux valeurs exclues, réunion de trois intervalles), x²−a² (identité remarquable), x²+a² (pas de valeur interdite), polynôme (ℝ). Éventuellement : racine carrée pas ici (chez eux non plus).

3. Leur format : réponse en réunion d'intervalles, avec contrôle d'intervalle. À confirmer que notre saisie de 9723b1e4 accepte ∪ et plusieurs intervalles.

## 2F21-1 — Reconnaître une fonction affine

1. Notes

- 9 formes tirées au hasard : ax+b, b+ax, ax²+bx+c (non), √c·x+√d (oui), ax²+c (non), 1/(ax+b) (non), x/a + 1/e et (1/a)x+1/e (oui), c(ax+b) (oui, à développer).
- a dans [2 ; 9] ou négatif, b [1 ; 9]. Réponse : QCM Oui / Non / Je ne sais pas (rendu AMC aussi).
- Corrigé : écrire sous la forme ax+b, donner a et b, conclure « est donc bien / n'est donc pas ».

2. Verdict : ✅ — 0d43f797 (reconnaître une fonction affine à partir d'une expression, 9 var., choix Oui/Non) et 1c5bce2c (sur courbe, 12 var.).

- Écarts mineurs : pas de « Je ne sais pas » chez nous (voulu ?), je n'ai pas vérifié que 0d43f797 contient les cas racines et fractions de x ; si absents, 🟡.

3. Leur format : troisième choix « Je ne sais pas » ; justification attendue (« en expliquant »).

## 2F21-2 — Coefficient directeur et ordonnée à l'origine (hérite de 3F20-4, sup=13 : mélange des 12 formes)

1. Notes

- Mélange des 12 formes : ax+b, b+ax, ax, b, (a/c)x+b/d, racine carrée dans a ou b, (ax+b)/c, c(ax+b), ax+b+cx, ax+b+c, ax+b+cx+d, x/c+b/d. 5 questions.
- Nom de fonction et variable toujours f et x ici (cases décochées).
- Plages : a, c, d dans [-9 ; 9] sauf -1, 0, 1 ; b dans [-9 ; 9] non nul. Fractions simplifiées.
- Réponse : DEUX champs (coefficient directeur, ordonnée à l'origine), réponses fractionnaires ou en racine acceptées.
- Corrigé : écrit sous la forme mx+p, avec « +(b) » quand b est négatif.

2. Verdict : 🟡 — 9414e0a3 (lire les coefficients sur l'expression, 6 var. : b+ax, ax, b, x/c+b, …) et 09f0c9ec / ae0ad163 (sur courbe, 30 var.).

- Manque : formes à développer ou réduire avant de lire (c(ax+b), ax+b+cx, ax+b+c, ax+b+cx+d), (ax+b)/c, coefficients fractionnaires généraux a/c, coefficient en √.

3. Leur format : deux champs dans la même question (a puis b). Nous aussi (« a=? et b=? »). Le tirage est une série de 5 formes différentes.

## 2F21-3 — Représenter graphiquement une fonction affine

1. Notes

- Consigne : « Représenter graphiquement les fonctions affines suivantes ». f_i(x)=ax+b ; a dans [-4 ; 4] (0 possible), b ∈ {0, ±1..3} ; ou a=p/d fractionnaire (d dans [2 ; 5]).
- Réponse : figure interactive avec points et droite, une seule droite acceptée ; vérifie qu'elle passe par (0 ; b) et (1 ; a+b).
- Réglage de la correction : coefficient directeur + ordonnée à l'origine, ou deux points calculés.
- Corrigé : repère dessiné avec A, B et la droite.

2. Verdict : 🟡 — b213f446 (représenter graphiquement une fonction affine, 3 var. : ax+b, ax, a/2·x+b, « place deux points »), 216555e7 (1re).

- Manque : cas a=0 (fonction constante) et b=0 + a fractionnaire à dénominateur 3, 4, 5 (chez nous seulement /2) ; correction « deux points » avec calcul de f(x_B).

3. Leur format : outil de tracé de droite (points + droite, accepte une seule droite). Notre bloc courbe « tracer » avec deux points est équivalent.

## 2F21-4 — Déterminer graphiquement l'expression d'une fonction affine

1. Notes

- Une droite sur repère [-8 ; 8] × [-6 ; 6], grille ; a entier dans [-4 ; 4], b dans [-4 ; 3] ; ou a fractionnaire (liste de fractions), b dans [-3 ; 3].
- Réglage : énoncé « sans le terme fonction affine » (droite donnée seule).
- Réponse : champ MathLive « f(x)= », QCM aussi en AMC.
- Corrigé : escalier (déplacement horizontal en bleu, vertical en vert) pour lire a ; cas fractionnaire : on cherche un déplacement horizontal donnant un vertical entier.

2. Verdict : ✅ — 51a8db37 (lire l'expression d'une fonction affine sur sa droite, 3 var. : ax+b, ax, (n/2)x+b).

- Écarts : notre fraction est limitée à n/2 (n ∈ {±1, ±3}) ; chez eux dénominateurs jusqu'à 5. À étendre éventuellement.

3. Leur format : correction par escalier coloré sur la figure ; n'existe pas chez nous si le corrigé est texte seul (à voir).

## 2F21-5 — Déterminer une fonction affine (deux images ou deux points)

1. Notes

- Cas 1 : f(a)=b et f(c)=d, a et c dans ±[1 ; 10] et ±[1 ; 5], pente entière k dans [-6 ; 6], ordonnée p dans [-9 ; 9].
- Cas 2 : mêmes données avec pente rationnelle (le quotient (b−d)/(a−c) n'est jamais entier).
- Cas 3 : deux points A(a ; b), B(c ; d) donnés. Cas f constante (b=d) possible.
- Réponse : une expression saisie dans un champ, mise sous forme ax+b ; corrigé : formule a = (f(u)−f(v))/(u−v), puis b.

2. Verdict : 🟡 — 8725107f (déterminer une fonction affine par deux images, 4 var. : f(0) et f(x0) ; f(x1), f(x2=x1+1) ; écart d ; f constante f(x1)=f(x2)=k).

- Manque : pente fractionnaire (cas 2, partiellement avec d de la variation 2 : à confirmer), énoncé « points A et B de la courbe ».

3. Leur format : rien de particulier.

## 2F21-6 — Sens de variation d'une fonction affine

1. Notes

- Cas 1 : sens de variation d'une f affine, a dans [-10 ; 10] non nul, b dans [-10 ; 10] ; réponse en QCM (croissante / décroissante / constante…).
- Cas 2 : mêmes avec fractions.
- Cas 3 : dresser le tableau de variations sur [c ; d] borné (c dans [-10 ; 5], d > c) avec les images aux bornes.
- Corrigé : tableau de variations, images calculées à c et d. Deux écritures (ax+b ou b+ax).

2. Verdict : 🟡 — 7c0ee046 (sens de variation d'une fonction affine, 8 var., choix croissante/décroissante), 6670b161 (variations, signe, droite).

- Manque : tableau de variations à dresser (ou à compléter) sur un intervalle borné [c ; d] avec valeurs aux bornes. 7f82d15a (dresser le tableau lu sur courbe) a la mécanique « variation » mais pas ce cas.

3. Leur format : QCM de propositions rédigées (« f est croissante sur ℝ ») ; nous avons choix simple. Un bloc `variation` à compléter existe chez nous (0f673c27 pour les signes).

## 2F21-7 — Signe d'une fonction affine

1. Notes

- Réglages : coefficient entier ou fractionnaire ; correction par sens de variation ou par calcul (inéquation ax+b>0) ; consigne « compléter » ou « dresser » le tableau ; interactif : seulement compléter.
- Tableau de signes sur ℝ avec trois cases à remplir : la racine (fraction possible), les deux signes ; zéro en gras.
- Corrigé : deux corrections au choix, puis courbe avec le point d'annulation.

2. Verdict : ✅ — 0f673c27 (tableau de signes d'une expression du premier degré : forme ax+b et b+ax, bloc `variation` à compléter), bba95c2d (20 var. : reconnaître le bon tableau), 6670b161.

- Écarts : coefficient fractionnaire (racine en fraction) à vérifier dans 0f673c27 ; mode « dresser » (tableau entier à produire) n'existe pas côté interactif chez eux non plus.

3. Leur format : tableau interactif avec champs (racine, +/−). Même idée que notre bloc `variation`.

## 2F21-8 — Tableau de signes d'une fonction affine et sens de variation

1. Notes

- Type 1 : (a) donner le tableau de signes d'une f(x)=ax+b (a dans {±1, ±2, ±5, ±10}, b dans ±[1 ; 15]) ; ou f(racine)=0 et f(x)=y donnés, avec justification (sens de variation déduit de l'ordre des images).
- Type 2 : un tableau de signes d'une fonction affine est donné ; (a) sens de variation ; (b) comparer f(x1) et f(x2) avec x1, x2 du même côté de la racine.
- Réponse : tableau et justification rédigée, pas de saisie automatique ; réponse courte désactivée.

2. Verdict : 🟡 — 6670b161 (fonction affine : variations, signe et droite) lit un tableau de signes et conclut sur le sens ; 0f673c27 dresse le tableau.

- Manque : déduire le sens de variation à partir de f(r)=0 et f(x)=y ; comparer deux images à partir du tableau de signes ; justification.

3. Leur format : question à deux sous-questions (a)(b) avec justification texte libre. Chez nous, 4f887f53 (comparer des images par le sens de variation) est voisin.
