# Fiches de phase 0 (2026-11-29)

Chantier [`idees-2de-calcul-litteral`](idees-2de-calcul-litteral-progress.md). Texte des fiches de la page à cocher ; les décisions de David (journal, § Décisions) priment : F11 abandonnée, F2 réduite à la variation des résistances, F8 aux deux premières, F10 à la première.

## F1 — Factoriser en Seconde : facteur commun, a² − b² avec des expressions, « pas factorisable »

- **Recommandation** : 5 variations de d1648508
- **Chez eux** : 2L11-6, 2L12-8, 2L12-9 : onze formes à factoriser. Facteur commun qui est une expression (AB ± AC, A² − AB), ax² + bx, x² − a avec √a, (ax + b)² − c², (ax + b)² − (cx + d)², carrés avec des fractions, et une expression qu'on ne peut pas factoriser (bouton « Pas factorisable »).
- **Chez nous** : d1648508 n'a que c² ± 2ac + a² ; ff9bb2fb (3e) a a² − b² entre nombres. Le bouton « pas factorisable » existe chez nous (impossibleLabel). Réponse jugée factorisée (requiredForm). Erreurs prévues : (ax + b − cx + d) pour la différence de deux carrés (signe oublié) ; (x − a)(x + a) pour x² − a ; facteur commun mis à part, l'autre facteur non réduit.
- **Modèle** : d1648508 Factoriser une expression du second degré (2 var.)
- **Point** : 2-262 Calculer sur des expressions algébriques simples
- **Variations** :
  1. (ax + b)(cx + d) ± (ax + b)(ex + f), et (ax + b)² − (ax + b)(cx + d)
  2. ax² + bx (a, b de 2 à 12, facteur numérique commun)
  3. (ax + b)² − c², puis (ax + b)² − (cx + d)²
  4. x² − a (a non carré, réponse avec √a), et x² − p²/q² (fractions)
  5. Une expression parmi x² ± 2ax + a², x² − a² et x² + a² : la dernière se répond par « pas factorisable »
- **Réponse** : Case expression, forme factorisée exigée ; bouton « pas factorisable »

## F2 — Application numérique : formules de sciences en plus

- **Recommandation** : 3 variations de c1c9cfc3
- **Chez eux** : 2L10-7 : huit formules de sciences (énergie potentielle, résistances en parallèle, conversion en °F, rendement…) et cinq expressions à fractions.
- **Chez nous** : c1c9cfc3 a la loi d'Ohm, d = vt, P = UI, la masse volumique et l'énergie cinétique. Erreurs prévues : unité non convertie (g au lieu de kg) ; 1/R pris pour R ; rendement donné en fraction au lieu du pourcentage.
- **Modèle** : c1c9cfc3 Application numérique d'une formule (5 var.)
- **Point** : 2-496 Effectuer une application numérique d'une formule
- **Variations** :
  1. Ep = mgh (m en g à convertir, g = 9,8, arrondi demandé)
  2. Résistances en parallèle : 1/R = 1/R₁ + 1/R₂ (R₁, R₂ choisis pour un résultat entier)
  3. T(°F) = 1,8 × T(°C) + 32, dans les deux sens
- **Réponse** : Case nombre (même forme que le modèle)

## F3 — Isoler une grandeur : géométrie, taux, littéral pur

- **Recommandation** : 4 variations de ec690625
- **Chez eux** : 2L14-1, 2L14-2 : isoler une lettre dans des égalités littérales (a = b − cd, a = (b + c)/d…) et dans des formules d'aire, de périmètre, de moyenne, de taux.
- **Chez nous** : ec690625 a U = RI, d = vt, ρ = m/V, le cylindre et le disque. Réponse jugée par équivalence. Erreurs prévues : diviser au lieu de multiplier ; parenthèses oubliées (h = 2A/B + b) ; signe perdu en passant de l'autre côté.
- **Modèle** : ec690625 Isoler une grandeur dans une formule (5 var.)
- **Point** : 2-273 Exprimer une variable en fonction des autres (liste « par exemple »)
- **Variations** :
  1. Aire du trapèze A = (B + b)h/2 : exprimer h
  2. Périmètre du rectangle P = 2(L + ℓ) : exprimer ℓ
  3. Taux d'évolution t = (V₁ − V₀)/V₀ : exprimer V₁
  4. Littéral pur : a = b − cd ou a = (b + c)/d (lettres tirées) : exprimer c
- **Réponse** : Case expression, jugée par équivalence

## F4 — Équations du premier degré plus riches, dont une résolue ligne par ligne

- **Recommandation** : 4 variations de 834c734f
- **Chez eux** : 2L21-5, 2L21-6 : k − (ax + b) = cx + d, (ax + b)/c = d/e (solution en fraction irréductible), x² + a = (x + b)², résolues avec leur solveur pas à pas.
- **Chez nous** : 834c734f a ax + b = cx + d et a(x + u) + v = … Notre case « résolution » (une ligne par étape, chaque ligne vérifiée) remplace leur solveur. Erreurs prévues : moins devant la parenthèse qui ne porte que sur ax ; produit en croix faux (ax + b = d·c/e) ; (x + b)² = x² + b².
- **Modèle** : 834c734f Résoudre une équation ax + b = cx + d (3 var.)
- **Point** : 2-279 Équation du premier degré ax + b = cx + d
- **Variations** :
  1. k − (ax + b) = cx + d
  2. (ax + b)/c = d/e, solution fraction irréductible
  3. x² + a = (x + b)² (le x² disparaît)
  4. a(bx + c) = dx + e, résolue ligne par ligne dans la case « résolution »
- **Réponse** : S = { … } ; case « résolution » pour la quatrième

## F5 — Se ramener au produit nul

- **Recommandation** : 4 variations de bb3b8e76
- **Chez eux** : 2L22-1, 2L22-3, 2L22-5 : ax(bx + c) = 0, facteur commun à mettre d'abord, égalité de deux produits, x² = kx, (ax + b)² − c² = 0.
- **Chez nous** : bb3b8e76 n'a que deux facteurs déjà écrits. Erreurs prévues : diviser par x et perdre la solution 0 ; une seule solution donnée ; facteur commun mal sorti.
- **Modèle** : bb3b8e76 Résoudre une équation produit nul (2 var.)
- **Point** : 2-267 Équation produit nul
- **Variations** :
  1. ax(bx + c) = 0
  2. (ax + b)(cx + d) + (ax + b)(ex + f) = 0
  3. x² = kx
  4. (ax + b)² − c² = 0
- **Réponse** : S = { … }

## F6 — Équations avec un carré

- **Recommandation** : 3 variations de ac9579d6
- **Chez eux** : 2L22-2 : x² − a² = 0, ax² + b = 0 (∅ possible), a(x − c)² = b.
- **Chez nous** : ac9579d6 n'a que x² = a écrit tel quel. Erreurs prévues : une seule solution (√a oublié en négatif) ; solution donnée pour x² = −4 ; (x − c)² = k résolu en x = c + √k seulement.
- **Modèle** : ac9579d6 Résoudre une équation x² = a (4 var.)
- **Point** : 2-281 Équation x² = a
- **Variations** :
  1. ax² − b = 0 qui se ramène à x² = p²
  2. ax² + b = 0 : deux solutions, une seule (b = 0) ou aucune
  3. (x − c)² = k (k carré parfait, nul ou négatif)
- **Réponse** : S = { … }, ∅ accepté

## F7 — Équations quotient : valeur interdite qui écarte une solution

- **Recommandation** : 3 variations de 9ed8c72e
- **Chez eux** : 2L22-4 : valeurs interdites puis solutions de A/B = 0, (ax² − b)/B = 0, A/B = e, e/A = f/B.
- **Chez nous** : 9ed8c72e a a/x = b et (x + p)/(x + q) = k. Le cas où une racine du numérateur est interdite manque. Erreurs prévues : garder la solution interdite ; produit en croix mal posé ; oublier une valeur interdite.
- **Modèle** : 9ed8c72e Résoudre une équation quotient (3 var.)
- **Point** : 2-269 Équation quotient
- **Variations** :
  1. (x − p)(x − q)/(x − p) = 0 : valeur interdite, puis S = {q}
  2. e/(ax + b) = f/(cx + d)
  3. (ax + b)/(cx + d) = 0
- **Réponse** : Valeur interdite : x ≠ ? ; S = { … }

## F8 — Mettre en inéquation : deux tarifs, une figure, un programme

- **Recommandation** : 3 variations de ab668c94
- **Chez eux** : 2L30-1 : huit types de problèmes (tarifs A et B, budget, recette, figure avec x, programme de calcul).
- **Chez nous** : ab668c94 a le taxi et les billets. Même forme que le modèle (choisir l'inéquation), puis le plus petit entier qui convient. Erreurs prévues : sens de l'inégalité inversé ; « au moins » lu comme strict ; tarifs échangés.
- **Modèle** : ab668c94 Mettre un problème en inéquation (2 var.)
- **Point** : 2-278 Modéliser un problème par une inéquation
- **Variations** :
  1. Tarif A (abonnement + prix par séance) face au tarif B (prix par séance seul)
  2. Rectangle de côtés x et x + a dont le périmètre doit rester sous P
  3. Programme de calcul : pour quels nombres le résultat dépasse k ?
- **Réponse** : Choix de l'inéquation, puis case nombre

## F9 — Inéquations du premier degré avec parenthèses ou quotient

- **Recommandation** : 2 variations de bb5fa6ef
- **Chez eux** : 2L30-3, 2L30-6 : ax ⩽ b … jusqu'à a(bx + c) ⩽ dx + e.
- **Chez nous** : bb5fa6ef a ax + b ⩾ cx + d sans parenthèses. Erreurs prévues : sens gardé après division par un négatif ; crochet du mauvais côté ; distribution oubliée sur c.
- **Modèle** : bb5fa6ef Résoudre une inéquation ax + b ⩾ cx + d (3 var.)
- **Point** : 2-280 Inéquation ax + b ⩾ cx + d (les quatre sens)
- **Variations** :
  1. a(bx + c) ⩽ dx + e
  2. (ax + b)/c < d
- **Réponse** : S = intervalle

## F10 — Encadrer mx + p, avec m négatif ou une racine

- **Recommandation** : 2 variations de d15b096f
- **Chez eux** : 2L30-2 : sachant 1,41 < √2 < 1,42, encadrer m√2 + p ; sachant a < x < b, encadrer mx + p.
- **Chez nous** : d15b096f multiplie une inégalité par un réel. Erreurs prévues : sens non changé avec m < 0 ; bornes échangées dans la réponse ; p ajouté avant la multiplication.
- **Modèle** : d15b096f Multiplier une inégalité par un réel (3 var.)
- **Point** : 2-424 Produit d'une inégalité par un réel
- **Variations** :
  1. a < x < b, encadrer mx + p (m de −5 à −2)
  2. 1,41 < √2 < 1,42 (ou √3, √5), encadrer m√2 + p
- **Réponse** : Deux cases : … < mx + p < …

## F11 — Encadrer mx + py

- **Recommandation** : 1 variation de 57585d68
- **Chez eux** : 2L30-2 : x et y encadrés, encadrer mx + py.
- **Chez nous** : 57585d68 ajoute deux inégalités déjà écrites. Erreurs prévues : soustraire les bornes ; oublier de retourner l'encadrement de y quand p < 0.
- **Modèle** : 57585d68 Ajouter des inégalités (2 var.)
- **Point** : 2-263 Somme d'inégalités
- **Variations** :
  1. a < x < b et c < y < d : encadrer mx + py (m > 0, p de signe tiré)
- **Réponse** : Deux cases

## F12 — Inéquation produit sans tableau fourni

- **Recommandation** : 3 variations de 71174c9c
- **Chez eux** : 2L31-1 : deux ou trois facteurs, un facteur au carré, quatre sens ; l'élève répond directement par S.
- **Chez nous** : 71174c9c donne le tableau de signes dans l'énoncé. Ici on ne le donne plus (le coup de pouce le propose). La case S accepte la réunion et le singleton. Erreurs prévues : intervalles du mauvais signe ; crochets fermés pour une inégalité stricte ; solution isolée du carré oubliée.
- **Modèle** : 71174c9c Résoudre A(x) > 0 avec un tableau de signes (4 var.)
- **Point** : 2-450 Inéquation f(x) > 0 par tableau de signes (produit)
- **Variations** :
  1. (ax + b)(cx + d) ⩾ 0, sans tableau fourni
  2. Trois facteurs affines
  3. (ax + b)²(cx + d) ⩽ 0 (réponse avec un singleton)
- **Réponse** : S = réunion d'intervalles

## F13 — Inéquation quotient sans tableau fourni

- **Recommandation** : 2 variations de 118c4696
- **Chez eux** : 2L31-2 : (x + a)/(x + b), dénominateur produit ou au carré.
- **Chez nous** : 118c4696 donne le tableau. Erreurs prévues : valeur interdite incluse (crochet fermé) ; signe du dénominateur au carré compté ; une seule borne.
- **Modèle** : 118c4696 Résoudre B(x) > 0 avec un tableau de signes (8 var.)
- **Point** : 2-451 Inéquation f(x) > 0 par tableau de signes (quotient)
- **Variations** :
  1. (ax + b)/(cx + d) ⩽ 0, sans tableau fourni
  2. (ax + b)/(cx + d)² > 0
- **Réponse** : S = réunion d'intervalles

## F14 — Choisir la forme adaptée, puis l'utiliser (a ≠ 1)

- **Recommandation** : 3 variations de 610a25fb
- **Chez eux** : 2L14-3, 2L14-4 : f donnée sous plusieurs formes ; calculer f(0), f(x₁), résoudre f(x) = 0 et f(x) = c avec la forme adaptée (« montrer que » rédigé).
- **Chez nous** : 610a25fb fait choisir la forme (a = 1). On garde les deux formes du programme (la forme canonique est hors bornes de 2-275) et on fait aussi calculer. Erreurs prévues : f(0) lu dans la forme factorisée (produit des racines) ; facteur a oublié ; f(x) = f(0) résolu par la forme factorisée.
- **Modèle** : 610a25fb Choisir la forme adaptée d'une expression (3 var.)
- **Point** : 2-275 Choisir la forme la plus adaptée
- **Variations** :
  1. f(x) = a(x − p)(x − q) = ax² + … : calculer f(0)
  2. Même f : résoudre f(x) = 0
  3. Même f : résoudre f(x) = f(0)
- **Réponse** : Case nombre ; S = { … }

## N1 — Identités remarquables à coefficients négatifs ou fractionnaires

- **Recommandation** : Nouveau modèle, 4 variations
- **Chez eux** : 2L12-1 à 2L12-5 : (kx ± a)², (kx − a)(kx + a) avec k entier, négatif ou fraction ; (ax ± by)² à deux lettres.
- **Chez nous** : Nos identités (18e2afca en 3e, et six modèles de 2de) n'ont que des coefficients positifs de 1 à 5. Erreurs prévues : double produit oublié ; signe du double produit avec k < 0 ; carré d'une fraction mal calculé (x/2)² = x²/2.
- **Modèle** : Nouveau : « Développer avec une identité remarquable : coefficients négatifs ou fractions »
- **Point** : 2-262
- **Variations** :
  1. (kx ± a)² avec k de −5 à −2
  2. (x/q ± a)² et (p/q·x − a)²
  3. (kx − a)(kx + a) avec k ou a fraction
  4. (ax ± by)², lettres tirées
- **Réponse** : Case expression, réduite exigée

## N2 — Développer et réduire une somme de carrés et de produits

- **Recommandation** : Nouveau modèle, 5 variations
- **Chez eux** : 2L11-3, 2L11-4, 2L11-7, 2L12-6, 2L12-7, 2L13-2, 2L13-3 : c ± (ax + b)², carré ± carré, produit ± carré, e(ax + b) + (cx + d)(fx + g), coefficients fractionnaires.
- **Chez nous** : 8c291e87 (3e) n'a que des produits. Erreurs prévues : le moins devant le carré ne change que le premier terme ; termes en x² non réduits ; double produit oublié.
- **Modèle** : Nouveau : « Développer et réduire une somme de produits et de carrés »
- **Point** : 2-262
- **Variations** :
  1. c − (ax + b)²
  2. (ax + b)² ± (cx + d)²
  3. (ax + b)² − (cx − d)(cx + d)
  4. e(ax + b) + (cx + d)(fx + g)
  5. (x/2 + a)(x − b) + … (coefficients fractionnaires)
- **Réponse** : Case expression, réduite exigée

## N3 — Écrire en un seul quotient

- **Recommandation** : Nouveau modèle, 4 variations
- **Chez eux** : 2L13-4, 2L13-5 : bx ± a/x, a ± b/(cx + d), a/x ± b/(cx + d), sommes et produits de fractions littérales.
- **Chez nous** : Nos modèles de fractions (2-272) sont numériques. À l'écriture, je vérifie qu'une règle impose « un seul quotient » ; sinon, c'est un outil pour la liste. Erreurs prévues : additionner numérateurs et dénominateurs ; a non multiplié par le dénominateur ; signe moins non distribué au numérateur.
- **Modèle** : Nouveau : « Écrire une expression en un seul quotient »
- **Point** : 2-262 (« en particulier sur des expressions fractionnaires »)
- **Variations** :
  1. bx + a/x (x ≠ 0)
  2. a + b/(cx + d)
  3. a/x − b/(cx + d)
  4. a/(x + p) + b/(x + q)
- **Réponse** : Case expression, un seul quotient

## N4 — Calculer une expression pour un x négatif, fractionnaire ou irrationnel

- **Recommandation** : Nouveau modèle, 4 variations
- **Chez eux** : 2L10-5, 2L10-6 : ax² + bx + c pour x entier, négatif, fraction ou racine, résultat exact.
- **Chez nous** : Nos substitutions sont de 5e et 4e, en entiers. Erreurs prévues : −3² = −9 ; (2/3)² = 4/3 ; (√2)² laissé ou pris pour 4.
- **Modèle** : Nouveau : « Calculer une expression pour une valeur donnée »
- **Point** : 2-262
- **Variations** :
  1. ax² + bx + c pour x de −5 à −2
  2. Même chose pour x = p/q
  3. Pour x = √2 ou √3, résultat a + b√2
  4. a(x − b)² + c pour x fraction
- **Réponse** : Case nombre, exact

## N5 — Ces nombres sont-ils solutions ?

- **Recommandation** : Nouveau modèle, 2 variations — question : sans point ?
- **Chez eux** : 2L21-1, 2L30-4 : tester si deux valeurs sont solutions d'une équation (parfois du second degré) ; « x₀ est-il solution de ax² + bx + c < d ? », avec le cas d'égalité. Oui ou Non.
- **Chez nous** : On évite le Oui / Non : on coche, parmi quatre nombres, ceux qui sont solutions. Question : aucun point de Seconde ne dit « tester une solution » (le voisin, 5-036, est de 5e, interdit pour un modèle de 2de). Je recommande de ranger ce modèle sans point, plutôt qu'un tag approximatif. Erreurs prévues : ne tester qu'un membre ; compter l'égalité comme solution d'une inégalité stricte ; calcul de carré négatif faux.
- **Modèle** : Nouveau : « Ces nombres sont-ils solutions ? »
- **Point** : Sans point (recommandé) — à trancher
- **Variations** :
  1. Équation ax² + bx + c = dx + e : cocher les solutions parmi quatre nombres (deux justes)
  2. Inéquation ax² + bx + c < d : cocher les solutions, dont un nombre qui donne l'égalité
- **Réponse** : Case choix, plusieurs bonnes réponses

## N6 — Trouver l'erreur dans une résolution

- **Recommandation** : Nouveau modèle, 2 variations
- **Chez eux** : 2L21-2 (repris de leur 4e) : une résolution de ax + b = cx + d en étapes numérotées, dont une fausse ; donner le numéro.
- **Chez nous** : Rien chez nous. On choisit l'étape fausse, puis on donne la bonne solution. Erreurs tirées dans la résolution : signe gardé en changeant de membre, division par le mauvais nombre, distribution oubliée. Erreurs prévues : désigner l'étape qui suit l'erreur ; donner la solution de la résolution fausse.
- **Modèle** : Nouveau : « Trouver l'erreur dans une résolution »
- **Point** : 2-279
- **Variations** :
  1. ax + b = cx + d, cinq étapes, une fausse
  2. a(bx + c) = dx + e, cinq étapes, une fausse
- **Réponse** : Case choix (l'étape), puis S = { … }

## N7 — Position relative de deux droites, par le calcul

- **Recommandation** : Nouveau modèle, 2 variations
- **Chez eux** : 2L30-5 : étudier le signe de f − g pour deux fonctions affines (ou x² + bx + c face à une affine), conclure « C_f au-dessus sur … ».
- **Chez nous** : 7efd2e76 le fait sur un graphique, d28706b9 pour y = x et y = x². Ici, par le calcul, pour deux affines. Le cas du second degré, f − g produit, irait plutôt en F12. Erreurs prévues : intervalle de g au-dessus ; sens non changé en divisant ; borne incluse pour « strictement au-dessus ».
- **Modèle** : Nouveau : « Position relative de deux droites »
- **Point** : 2-280
- **Variations** :
  1. f(x) = ax + b, g(x) = cx + d : sur quel intervalle C_f est-elle strictement au-dessus de C_g ?
  2. Même chose : en dessous ou sur
- **Réponse** : S = intervalle

## N8 — Problèmes qui mènent à ax + b = cx + d

- **Recommandation** : Nouveau modèle, 3 variations
- **Chez eux** : 2L20-1, 2L20-3, 2L20-4 : treize problèmes mis en équation (tarifs, âges, figures, programmes de calcul).
- **Chez nous** : Nos problèmes mis en équation sont de 4e (bf8a9d2d, 5e2db3d1) ; rien en Seconde. J'y mets des figures qui se ramènent au premier degré. Erreurs prévues : (x + a)² = x² + a² ; périmètre pris pour l'aire ; tarifs échangés.
- **Modèle** : Nouveau : « Résoudre un problème par une équation »
- **Point** : 2-279
- **Variations** :
  1. Deux tarifs égaux : au bout de combien de séances ?
  2. Le côté d'un carré augmente de a cm, l'aire de A cm² : quel était le côté ? ((x + a)² − x² = A)
  3. Rectangle de périmètre P dont la longueur dépasse la largeur de a
- **Réponse** : Case nombre

## O1 — Résoudre ligne par ligne une inéquation ou un produit nul

- **Recommandation** : Ajouter à la liste, plus tard
- **Chez eux** : 2L30-6 et 2L22-5 : leur solveur pas à pas mène aussi à x ⩽ k, et à « x = a ou x = b ».
- **Chez nous** : Notre case « résolution » (outil 55) n'accepte qu'une dernière ligne x = valeur : ni inégalité, ni deux solutions.
- **Modèle** : —
- **Point** : 2-279, 2-280, 2-267
- **Réponse** : Extension de la case « résolution »

## R — Déjà couvert, ou laissé

- **Recommandation** : Rien
- **Chez eux** : 2L10-1 à 2L10-4 (programmes de calcul, substitution, expressions en mots, 29²), 2L11-1, 2L11-2, 2L11-5 (distributivité, factorisation simple), 2L20-2 (prix de n objets), 2L21-4 ; la forme canonique (2L14-3), les problèmes du second degré (Pythagore en x, 2L20-4), les « montrer que » rédigés.
- **Chez nous** : Le collège est couvert en 5e, 4e et 3e. La forme canonique est hors bornes de la Seconde (deux formes seulement, 2-275). Un second degré non factorisé n'est pas au programme.
- **Modèle** : —
- **Point** : —
- **Réponse** : —
