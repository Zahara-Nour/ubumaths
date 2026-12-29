---
title: Objectifs du chapitre « Fonction exponentielle » (1re spé)
date: 2026-12-29
status: en cours, étapes 3 et 4 (62 modèles à publier, fichier des objectifs prêt)
---

# Objectifs du chapitre « Modéliser un phénomène explosif : la fonction exponentielle » (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-29._

- **État** : 62 modèles créés, rangés (#4819) et **relus, validés par David le 2026-12-29**. Fichier des objectifs généré
  (`scripts/objectifs/chapitres/1_SPE-fonction-exponentielle.json`, section « Les exercices ») : 25 objectifs, les 62 modèles
  neufs tous utilisés, seuls refus à la simulation = modèles encore en brouillon.
- **Prochaine action** : après la publication, resimuler `creer-objectifs-chapitre.ts` (0 refus attendu), faire trancher le
  retrait des 6 séries de `seriesRemplacees` (5 Applications, 1 Problèmes), les ôter de `scripts/series/chapitres/`, PR, merge ;
  David lance l'écriture des objectifs, puis le retrait.
- **En attente de David** : publier les 62 modèles (`publier-lot.ts --publier`, simulation verte sur les 5 dossiers).
- **Rangement** : équations, inéquations et extremums sous « Fonction exponentielle > variations », tangentes sous « dérivée »
  (le point du programme n'est pas sur les nœuds de « Dérivation » ni sur « équations et inéquations »).
- **Pièges** : cinq modèles du calcul algébrique (`e6b429b4`, `6137a555`, `bd45ed7f`, `a4272b10`, `a540eb67`) servent
  aussi à la Terminale complémentaire : ne pas les modifier sur place.
- **Générateurs** : `docs/wip/questions/objectifs-1spe-exponentielle/g1.py` à `g5.py` réécrivent les fichiers **sans** `id` :
  ne plus les relancer après la création des brouillons.
- **Worktree / branche** : `../ubumaths-wt-objectifs-1spe-fonction-exponentielle`, `feat/objectifs-1spe-fonction-exponentielle-objectifs`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en 1re spé : `e1405a47-2aeb-46a5-891f-9cdf6a6a209c`, brouillon, aucune classe
  liée, 23 séries, aucun objectif, aucun document, 18 points du programme (13 attendus, 5 approfondissements).
  `3962d3c0` est celui de la 1re générale (lot `1gen-exponentielles`).
- Six sections, dont « Les exercices ». Aucune série n'est rangée dans une section.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Calculer avec l'exponentielle**

1. Écrire une expression sous la forme d'une seule exponentielle
2. Développer une expression qui contient des exponentielles
3. Factoriser une expression qui contient des exponentielles
4. Dire si deux expressions qui contiennent des exponentielles sont égales

**Équations, inéquations et signe**

5. Comparer deux exponentielles
6. Résoudre une équation qui contient des exponentielles
7. Résoudre une inéquation qui contient des exponentielles
8. Étudier le signe d'une expression qui contient une exponentielle

**Dériver**

9. Dériver une fonction de la forme e^(ax + b)
10. Dériver une somme qui contient une exponentielle
11. Dériver un produit qui contient une exponentielle
12. Dériver un quotient qui contient une exponentielle
13. Choisir la formule adaptée pour dériver une fonction qui contient une exponentielle
14. Trouver l'équation d'une tangente à la courbe d'une fonction qui contient une exponentielle

**Étudier une fonction**

15. Dresser le tableau de variations d'une fonction qui contient une exponentielle
16. Trouver le maximum ou le minimum d'une fonction qui contient une exponentielle
17. Reconnaître la courbe d'une fonction qui contient une exponentielle
18. Établir une inégalité à l'aide des variations d'une fonction qui contient une exponentielle

**Croissance et décroissance exponentielles**

19. Trouver le premier terme et la raison d'une suite géométrique écrite avec une exponentielle
20. Choisir le bon modèle pour une évolution : linéaire ou exponentielle, suite ou fonction
21. Écrire la fonction exponentielle qui modélise une situation
22. Calculer une valeur dans une évolution exponentielle
23. Trouver de quel pourcentage évolue une grandeur modélisée par une exponentielle
24. Trouver à la calculatrice au bout de combien de temps une évolution exponentielle dépasse un seuil
25. Résoudre un problème concret avec une fonction qui contient une exponentielle

### Points du programme

| Objectifs          | Points (1SPE-) |
| ------------------ | -------------- |
| 1                  | 290, 291, 404  |
| 1 à 4              | 294            |
| 5, 7               | 405            |
| 6                  | 291, 405       |
| 8                  | 292            |
| 9 à 14             | 295            |
| 15, 16, 18         | 292, 295, 405  |
| 17                 | 296, 406, 407  |
| 19, 23             | 293            |
| 20, 21, 22, 24, 25 | 297            |

- Attendu sans objectif : 289 (définition de l'exponentielle), une question de cours ; la série « Cours » reste.
- 296 et 407 demandent de **tracer** les courbes de t ↦ e^(kt) et t ↦ e^(−kt) : couverts seulement par « reconnaître »
  (17). L'outil de tracé pose les points sur les nœuds du quadrillage, et la courbe n'y passe qu'en (0 ; 1).
- Approfondissements, donc jamais objectifs : 298 (Euler), 299 (valeur approchée de e), 300 à 302 (démonstrations).
- Ajouts au-delà des points : 18 (comme l'objectif 28 de « dérivation ») et 24 (sans ln, vu en Terminale).

## Étape 2 : les deux paquets de chaque objectif

vN = variation N, à partir de v0. « Tiré de » = modèle neuf à côté ; l'original reste, d'autres séries s'en servent.

**Calculer avec l'exponentielle : validé par David le 2026-12-29**, identité remarquable comprise. 13 modèles à créer.

1. Une seule exponentielle
   - M'entraîner : `a2b4c1dc`, `e6b429b4`, `6137a555`, `bd45ed7f`, `05b7d9fe`, `a4272b10`.
   - Me tester, à créer : produit (tiré de v1 de `e6b429b4`) ; quotient, dénominateur d'exposant ax + b (tiré de v1, v2 de
     `6137a555`) ; puissance ou inverse (tiré de v0, v1 de `bd45ed7f`).
2. Développer
   - M'entraîner : `1bad8cdb`, `a540eb67`.
   - Me tester, à créer : exponentielle devant une parenthèse (tiré de v0 de `a540eb67`) ; carré (eˣ + a)² (tiré de v2) ;
     deux parenthèses, avec eˣ et e⁻ˣ dont le produit vaut 1.
3. Factoriser (aucun modèle de 1re spé)
   - M'entraîner, à créer : facteur commun donné, parenthèse à compléter ; et les trois modèles de « Me tester ».
   - Me tester, à créer, même énoncé « Factorise A » : facteur commun eˣ, comme xeˣ − 3eˣ ; deux exposants différents, comme
     e³ˣ − 2eˣ ; identité remarquable, comme e²ˣ − 9.
   - `560effd0` et `0ea4c3dd` complètent aussi une factorisation, mais n'ont pas le niveau 1re spé : non pris.
4. Dire si deux expressions sont égales
   - M'entraîner : `60bd15bb`, et un modèle à créer, avec coup de pouce : une seule égalité, vraie ou fausse, à juger.
   - Me tester, à créer, « Coche toutes les expressions égales à A » : A = e^(kx), pièges e^(x²) et eˣ + eˣ ; A = e^(−kx),
     pièges −e^(kx) et e^(1/x).

**Équations, inéquations et signe : validé par David le 2026-12-29**, reprise de `37d08368` et `038b23bb` comprise. 13 modèles à créer.

5. Comparer deux exponentielles
   - M'entraîner : `d4c6df76`, et un modèle à créer, avec coup de pouce : comparer deux nombres.
   - Me tester, à créer : ranger quatre nombres, comme e⁻², 1, 1/e³, (e²)³ ; comparer e^(−kx) et e^(−ky) quand x < y.
6. Équation
   - M'entraîner : `6fe11613`, `7179a3b5`, `e572933c`, `9a4592bf`, `a90f018e`, `37d08368`.
   - Me tester, à créer, même consigne et réponse S partout : eᵘ = eᵛ (tiré de `7179a3b5`) ; second membre 1 ou 1/e, à écrire
     e⁰ ou e⁻¹ (tiré de `e572933c`) ; second membre nul ou négatif, aucune solution (tiré de v2 de `9a4592bf`) ; produit
     nul, dont un facteur peut ne jamais s'annuler (tiré de v0, v1 de `a90f018e`).
7. Inéquation
   - M'entraîner : `6a5e58da`, `d73d7929`, `b72f757b`, `038b23bb`.
   - Me tester, à créer, même consigne et réponse S partout : eᵘ ≤ eᵛ, le sens change ou non (tiré de `d73d7929`) ; second
     membre 1 ou 1/e (tiré de v4, v5 de `6a5e58da`) ; second membre nul ou négatif, solutions ℝ ou ∅ (tiré de v3, v4 de
     `68166a11`).
8. Signe d'une expression
   - M'entraîner : `68166a11`, `6fc3554f`, `b72f757b`.
   - Me tester, à créer : tableau de signes de (ax + b)e^(kx) ; tableau de signes de e^(ax + b) − 1 ou − e ; signe constant,
     comme −2e^(−3x) (choix).

Niveaux : `37d08368` et `038b23bb` (regrouper avant de résoudre) n'ont que le niveau Tle complémentaires.

**Dériver : validé par David le 2026-12-29.** 12 modèles à créer.

9. Forme e^(ax + b)
   - M'entraîner : `ce9ffeb7`, `227f2c9c`.
   - Me tester, un seul modèle à créer : k e^(ax + b), a positif, négatif ou −1, même erreur possible (a oublié) (tiré de v0,
     v1 de `227f2c9c`).
10. Somme
    - M'entraîner : `cffdd283`.
    - Me tester, un seul modèle à créer : polynôme et k e^(ax) (tiré de v3 de `227f2c9c` et de `cffdd283`).
11. Produit
    - M'entraîner : `496f958d`, `2f0add65`.
    - Me tester, à créer, sans donner la forme du résultat : affine × e^(kx) ; trinôme × eˣ (tirés de v1, v0 de `2f0add65`).
12. Quotient
    - M'entraîner : `4c5c5839`.
    - Me tester, à créer : eˣ au numérateur (tiré de v0, v2) ; eˣ au dénominateur (tiré de v1, v3).
13. Choisir la formule
    - M'entraîner : `602c9bb6`.
    - Me tester, 4 à créer, mêmes quatre choix partout, plusieurs formes chacun : somme (dont le piège (x² + eˣ)/3), produit,
      quotient, forme k e^(ax + b) (dont le piège e^(2x)/5).
14. Équation d'une tangente
    - M'entraîner : `9765d776`, `15d3aaa0`.
    - Me tester, à créer, « y = ? » seul : courbe de exp au point d'abscisse a (tiré de v2 de `15d3aaa0`) ; (ax + b)e^(kx) au
      point d'abscisse 0 (tiré de v3).

**Étudier une fonction : validé par David le 2026-12-29.** 9 modèles à créer.

15. Tableau de variations
    - M'entraîner : `c7b5130d`, `9a04eb9f`, `7697d86b`, `f61ddbbb`.
    - Me tester, à créer, même énoncé et tableau à compléter partout : produit (ax + b)e^(kx) (tiré de v1 de `f61ddbbb`) ;
      somme, comme 3x + 1 − 3eˣ, où f′(x) = 0 demande une équation (tiré de v2) ; c e^(kx) + d, une seule flèche, signes de c et
      de k (tiré de v0 à v3 de `c7b5130d`).
16. Maximum ou minimum
    - M'entraîner : `a86fc757`, `c404a5ac`.
    - Me tester, à créer : sur ℝ, (ax + b)e^(kx), dire si c'est un maximum ou un minimum, où, et sa valeur exacte (tiré de
      `a86fc757`) ; sur un intervalle fermé, maximum et minimum, une borne à comparer.
17. Reconnaître une courbe
    - M'entraîner : `a2852ea5`, `5a132ffc`, `f40e8a4a`.
    - Me tester, à créer : courbe de t ↦ e^(kt) ou e^(−kt) parmi quatre (tiré de v0 de `a2852ea5` et `5a132ffc`) ; deux
      courbes de même sens, laquelle a le plus grand k (tiré de leurs v1) ; −eˣ, eˣ + b ou eˣ⁻ᶜ, expression à choisir
      (tiré de v3 à v5 de `f40e8a4a`).
18. Établir une inégalité
    - M'entraîner : `4a1eb1ac`, `3fa3af6c`.
    - Me tester, un seul modèle à créer : e^(x − a) ≥ x + b, étudier la différence, donner son minimum et où il est atteint (même
      forme que `2ba6304c`, objectif 28 de « dérivation »).

**Croissance et décroissance exponentielles : validé par David le 2026-12-29.** 15 modèles à créer (62 en tout).

19. Suite géométrique écrite avec une exponentielle
    - M'entraîner : `11b3ff17`, `ca8f40c2`.
    - Me tester, à créer, premier terme et raison exacts : uₙ = C e^(kn) ; forme moins directe, comme e^(2n + 1) ou 5/e^(3n).
20. Choisir le bon modèle
    - M'entraîner : `8135e1b0`, `6c83bcee`.
    - Me tester, un seul modèle à créer : quatre situations à associer à quatre modèles (suite arithmétique, suite géométrique,
      fonction affine, fonction exponentielle), sur le modèle de l'objectif 27 de « suites ».
21. Écrire la fonction qui modélise
    - M'entraîner : `73da0dc4`, et un modèle à créer, avec coup de pouce : C puis k.
    - Me tester, à créer, sans ln donc avec un facteur donné sous la forme e^… : multiplié ou divisé par e^a à chaque unité de
      temps ; multiplié ou divisé par e^a toutes les d unités, k = ± a/d.
22. Calculer une valeur
    - M'entraîner : `245b4eb1`, `5b1133d4`.
    - Me tester, à créer : valeur arrondie au bout de t (tiré de v2 de `245b4eb1`) ; durée à convertir dans l'unité de t.
23. Trouver le pourcentage d'évolution
    - M'entraîner : `23ba48a4`, `22141fa4`.
    - Me tester, à créer : hausse ou baisse par unité de temps (tiré de v1 de `22141fa4`, v1 de `05c03d0f`) ; sur une durée de
      plusieurs unités (tiré de v2 de `5eba6a4c`).
24. Trouver une durée à la calculatrice
    - M'entraîner : `5eba6a4c`, `05c03d0f` (tableau de valeurs donné).
    - Me tester, à créer, sans tableau : première durée entière où le seuil est passé, à la hausse ou à la baisse ; durée au
      dixième près, comme une demi-vie.
25. Problème concret
    - M'entraîner, à créer, avec coup de pouce : concentration at e^(−kt), dériver, signe, maximum ; et les deux modèles neufs
      de « Me tester ».
    - Me tester, à créer : instant et valeur du maximum d'une concentration at e^(−kt) ; refroidissement A + B e^(−kt),
      température de départ, température à l'instant t, vitesse à l'instant 0.

`6c83bcee` n'a que le niveau 1re générale, mais sert déjà dans deux séries du chapitre.
