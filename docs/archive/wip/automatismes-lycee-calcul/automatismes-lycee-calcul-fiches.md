# Automatismes du lycée, calcul numérique et algébrique : les fiches (phase 0)

> Copie des fiches de la page à cocher <https://claude.ai/artifact/Rwad6b7NVmKHH3iuJeDisL>, validées
> par David le 2026-11-30 (« je valide », toutes telles qu'écrites). Journal :
> [automatismes-lycee-calcul-progress.md](automatismes-lycee-calcul-progress.md) § 4. Relevé :
> [automatismes-lycee-calcul-releve.md](automatismes-lycee-calcul-releve.md). Points posés par #3458 :
> 2-501 écritures, 2-502 ordre de grandeur, 2-503 vraisemblance, 1SPE-438 développer / factoriser / réduire.

Chaque variation : ses `testSpecs`, trois erreurs prévues par case (écriture ordinaire) et un coup de pouce.

## Points ⚙ et modèles neufs

### N1 — Passer d'une écriture à une autre, niveau Seconde → 2-501 (au lieu de 6-106)

- Modèle : brouillon **23751c95** « Écrire une proportion sous une autre forme » (4 variations : décimal ↔ %,
  fraction → % ou décimal, proportions d'au moins 1 %). Niveau 2. 4 variations de plus.
- Chez eux : décimal ↔ pourcentage jusqu'à 0,01 % ; 2,75 = 11/4 en fraction irréductible ; sommes de fractions
  décimales ; 3 − 3/4 en écriture décimale.
- Variations :
  1. Proportion de moins de 1 % en pourcentage : 0,0035 = ? % (de 0,01 % à 0,95 %)
  2. Pourcentage de moins de 1 % en décimal : 0,4 % = ? ; 0,05 % = ?
  3. Décimal plus grand que 1 en fraction irréductible : 2,75 = 11/4 ; 1,6 = 8/5
  4. En écriture décimale : 3 + 4/10 + 7/1000, ou n − p/4
- Réponse : case nombre ; fraction irréductible exigée pour la troisième.
- Erreurs prévues : 0,0035 = 3,5 % (virgule décalée d'un rang de trop) ; 0,4 % = 0,04 ; 2,75 = 275/100 laissé
  non simplifié (← forme, pas valeur : spec `bad_form`).

### N2 — Estimer un ordre de grandeur → 2-502

- Nouveau modèle « Estimer un ordre de grandeur », niveau 2, 4 variations.
- Chez nous : 7deff4e0 (6e) estime des produits d'entiers ; ca1a1201 a un seul produit en puissances de 10.
  Les tirages évitent les cas ambigus : produit des mantisses entre 1 et 3, pour que la puissance de 10 la plus
  proche ne se discute pas.
- Variations :
  1. p % de N (p de 19 à 79, N de 1 000 à 99 000) : la valeur la plus proche parmi quatre (la juste, ×10, ÷10,
     p/10 %)
  2. a × b écrits en décimal (4 800 000 × 0,0031) : la puissance de 10 la plus proche, 10^?
  3. 10ᵐ + 10ⁿ (m − n ⩾ 10) : environ égal à 10ᵐ, 10ᵐ⁺ⁿ, 2 × 10ᵐ ou 10ⁿ
  4. Deux quantités en écriture scientifique (abonnés, populations) : environ 10^? fois plus
- Réponse : case choix ; case entier pour l'exposant.
- Erreurs prévues : 39 % lu comme 3,9 % ; 10ᵐ + 10ⁿ = 10ᵐ⁺ⁿ ; exposants multipliés au lieu d'additionnés.

### N3 — S'assurer de la vraisemblance d'un résultat → 2-503

- Nouveau modèle « S'assurer de la vraisemblance d'un résultat », niveau 2, 3 variations. Pas de Oui / Non.
- Variations :
  1. La calculatrice affiche 144 pour 3,2 × 0,45 : écris le bon résultat (facteurs à une ou deux décimales)
  2. Unité vraisemblable : vitesse d'un cycliste 25 …, masse d'une pomme 150 …, aire d'un terrain de football
     7 000 … (choix)
  3. Parmi quatre résultats d'élèves, lequel est forcément faux ? (moyenne au-dessus de la plus grande note,
     probabilité 1,2, prix après remise plus grand que le prix, et un résultat juste)
- Réponse : case nombre ; case choix.
- Erreurs prévues : virgule décalée d'un rang ; unité d'un ordre de grandeur voisin (m/s pour un cycliste à 25) ;
  résultat juste désigné comme faux.

### N4 — Développer, factoriser, réduire au niveau de la 1re → 1SPE-438

- Nouveau modèle « Développer, factoriser, réduire (1re) », niveau 1_SPE, 4 variations.
- Chez nous : 45e47034 (1SPE-243) développe une forme canonique ou factorisée, avec a entier ; d1648508 (2de)
  factorise quand le facteur commun se voit.
- Variations :
  1. Développer et réduire a(x − p)² + q, avec a négatif ou fractionnaire (−2(x − 3)² + 1, ½(x + 4)² − 3)
  2. Factoriser en faisant apparaître le facteur commun par un signe : (x − a)(bx + c) − (a − x)(dx + e)
  3. Facteur commun caché par une identité : (2x + 3)(x − 1) + 4x² − 9
  4. Parmi quatre, la forme factorisée de 2x² − x − 3 (développement mental ; trois erreurs de signe ou de
     coefficient)
- Réponse : case expression, forme exigée ; case choix pour la quatrième.
- Erreurs prévues : −2(x − 3)² = (−2x + 6)² ; (a − x) pris pour (x − a) sans changer le signe ;
  4x² − 9 = (4x − 3)(4x + 3).

### N5 — Calculer mentalement avec une identité remarquable → 3-058

- Nouveau modèle, niveau 3, 2 variations.
  1. n² − m², nombres proches (21² − 20², 53² − 47²)
  2. (100 + k)(100 − k) et (50 + k)(50 − k) = 10 000 − k², 2 500 − k²
- Réponse : case nombre.
- Erreurs prévues : 21² − 20² = 1 ; 101 × 99 = 10 001 ; (a − b)² pris pour a² − b².

### N6 — Conversions dans une grandeur quotient → 4-052

- Nouveau modèle « Convertir dans une grandeur quotient », niveau 4, 3 variations. 6b44d220 (4e) calcule une
  vitesse sans conversion de durée.
  1. d km parcourus en t min : vitesse en km/h
  2. Un robinet débite d L/min : débit en m³/h
  3. V mL d'huile de masse volumique 0,92 g/mL : masse en g, puis en kg
- Réponse : case nombre (unité imposée).
- Erreurs prévues : 3 ÷ 12 = 0,25 km/h, minutes non converties ; 12 L/min = 720 m³/h ; masse obtenue par
  division (815 g).

## Modèles publiés à déplacer sur un point ⚙

### R1 — ca1a1201 → 2-503, 9f01ca57 → 2-502 (aujourd'hui sur 2-254)

Aucun contenu touché ; migration de rangement. Vérifier en base que les points sont sur le nœud des modèles ou
sur sa notion.

## Variations de modèles publiés (ajoutées à la fin)

| Fiche | Modèle                                                   | Point | Variations                                                                                                                                                                                                                                                                                                                                  |
| ----- | -------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P1    | d8b9e814 Comparer deux nombres positifs par leur rapport | 2-425 | (1) a, b > 0, a/b = k (k décimal de 0,5 à 1,9, k ≠ 1, ou k = 1) : a … b ; (2) comparer qⁿ et qⁿ⁺¹ par leur quotient (q de 0,2 à 0,9, ou de 1,1 à 1,5). Réponse : case nombre (le quotient) puis case choix <, =, >. Erreurs : a/b = 0,8 donc a > b ; quotient 0,3 lu comme « 0,3⁹ plus petit » ; égalité choisie quand a/b est proche de 1. |
| P2    | 9660771f Comparer deux nombres par leur différence       | 2-264 | (1) a − b = d (d décimal, négatif, positif ou nul) : a … b. Case choix <, =, >. Erreurs : signe lu à l'envers ; a = b choisi quand la différence est petite.                                                                                                                                                                                |
| P3    | 51f08367 Comparer une fraction à 1, ranger               | 2-264 | (1) ranger 3/7, 0,43, 42 %, 4,1 × 10⁻¹ (valeurs proches, toutes différentes) ; (2) comparer à 1, sans calcul exact : 1/3 + 1/4, 2/3 + 2/5, 7/8 × 9/8. Étiquettes à ranger ; case choix <, =, >. Erreurs : 42 % rangé comme 42 ; 4,1 × 10⁻¹ rangé comme 4,1 ; 1/3 + 1/4 > 1 en additionnant les dénominateurs.                               |
| P4    | aece0612 Somme et différence de fractions                | 2-272 | (1) quatre égalités numériques tirées, une seule juste (choix). Fausses : a/b + c/d = (a + c)/(b + d) ; n + a/b = (n + a)/b ; a/b − c/b = (a − c)/(b − b).                                                                                                                                                                                  |
| P5    | 3e4a8f6c Produit de fractions                            | 2-272 | (1) « les deux tiers du quart », « la moitié des trois cinquièmes »… en fraction irréductible. Erreurs : 1/3 + 1/4 ; 3/4 ; 1/7.                                                                                                                                                                                                             |
| P6    | 46b95c39 Problème : une fraction du reste                | 2-272 | (1) acompte de p/q du prix, puis le reste en n mensualités égales : quelle fraction du prix pour chacune ? Fraction irréductible. Erreurs : 1/n au lieu de (1 − p/q)/n ; p/q oublié ; fraction non simplifiée.                                                                                                                              |
| P7    | 777c5d31 Réduire une expression avec des puissances      | 2-270 | (1) (aⁿ)ᵏ = a^? (a de 2 à 7, k de 2 à 4) ; (2) aⁿ + aⁿ + … (a fois) = a^?, et 2ⁿ + 2ⁿ ; (3) aⁿ⁺ᵖ / aⁿ⁻ᑫ = ? (résultat entier) ; (4) 4ⁿ × 2ⁿ, 9ⁿ / 3ⁿ sous la forme d'une puissance de 2 ou de 3. Case expression (exposant en n). Erreurs : (3ⁿ)² = 3ⁿ⁺² ; 2ⁿ + 2ⁿ = 4ⁿ ; 5ⁿ⁺¹ / 5ⁿ⁻¹ = 5⁰.                                                 |
| P8    | 0369c9ac Calculer avec des puissances de 10              | 2-270 | (1) N feuilles (5 × 10² à 2 × 10⁴) de e mm (0,08 à 0,12) : hauteur de la pile en m, en écriture scientifique. Erreurs : mm non convertis en m ; exposant soustrait au lieu d'additionné.                                                                                                                                                    |
| P9    | 36a37542 Calcul littéral multiplicatif                   | 2-489 | (1) 0/a = ? et 0 × x = ? ; (2) ab/c = a × ?/c (lettres, puis nombres) ; (3) (a/b)/c en une fraction irréductible ; (4) l'inverse du double de n, le double de l'inverse de n. Case expression ou fraction. Erreurs : 0/a = a ou « impossible » ; (a/b)/c = ac/b ; l'inverse du double de 7 = 2/7.                                           |
| P10   | 34e569e7 Opposé d'une expression                         | 2-262 | (1) −(a − b) écrit sans parenthèses, lettres tirées ; (2) −(pa ± qb), p et q de 2 à 9. Case expression. Erreurs : −(a − b) = −a − b ; signe changé sur le premier terme seulement ; −(3a + 5b) = −3a + 5b.                                                                                                                                  |
| P11   | ec690625 Isoler une grandeur dans une formule            | 2-273 | (1) F = 1,8C + 32 : exprimer C ; (2) C = (1 + t)² (t > 0) : exprimer t ; (3) v = √(aR) : exprimer R. Case expression, jugée par équivalence. Erreurs : C = F/1,8 − 32 ; t = √C − 1 oublié, ou C − 1 ; R = v/a.                                                                                                                              |
| P12   | c1c9cfc3 Application numérique d'une formule             | 2-496 | (1) F = 1,8θ + 32 pour θ de −20 à 40 ; (2) R = U²/P (U = 230 ou 12, P choisi pour un résultat simple) ; (3) coût = P × t × prix du kWh (P en W, t en h). Case nombre. Erreurs : 1,8 × (θ + 32) ; U/P ou carré oublié ; W non convertis en kW.                                                                                               |
| P13   | bb3b8e76 Résoudre une équation produit nul               | 2-267 | (1) ax² + bx + c = c (racines 0 et −b/a, fraction irréductible). S = { … }. Erreurs : x = 5/3 seule (0 perdu) ; division par x ; formule du discriminant au lieu de factoriser.                                                                                                                                                             |
| P14   | 0f673c27 Tableau de signes du premier degré              | 2-328 | (1) tableau de signes donné (racine r, signes) : cocher les fonctions qui l'ont, parmi quatre, dont deux conviennent (même racine, coefficients différents). Case choix, plusieurs bonnes réponses. Erreurs : racine de signe opposé ; bonne racine mais coefficient de mauvais signe.                                                      |

## Hors programme (modèles sans point, niveau 2)

- **H1 Énigmes de puissances** (3 variations) : (1) 4ⁿ + 4ⁿ = 2ᵏ (k impair) : trouver n ; (2) n pair (ou impair) :
  (−1)ⁿ⁺ᵖ vaut 1 ou −1 ? ; (3) 3ⁿ⁺² − 3ⁿ = k × 3ⁿ : trouver k. Case entier ; case choix. Erreurs : 4ⁿ + 4ⁿ = 8ⁿ ;
  4ⁿ = 2ⁿ⁺² ; parité de n + 3 lue comme celle de n.
- **H2 Raisonner sans tout résoudre** (2 variations) : (1) ax + b = c : que vaut ka·x + kb (ou ka·x + kb + d) ? ;
  (2) le plus petit entier n tel que an − b > c (seuil non entier). Case nombre ; case entier. Erreurs : 11 + 3 ;
  x calculé puis mal reporté ; borne stricte prise comme solution.
- **H3 Isoler une lettre dans une somme d'inverses** (2 variations) : (1) 1/f = 1/a + 1/b (lentille) : exprimer a ;
  (2) 1/x + p/y = q/u : exprimer x. Case expression, jugée par équivalence. Erreurs : x = 1/(3/u) − 2/y ; inverser
  chaque terme séparément (x = u/3 + y/2).

## Idées laissées

L10 (résoudre), L11 (isoler) et la ligne de 1re « signe » n'ont besoin que de leurs renvois, plus P11 à P14. Détail
des exercices déjà couverts ou laissés : page à cocher, fiche « R ».
