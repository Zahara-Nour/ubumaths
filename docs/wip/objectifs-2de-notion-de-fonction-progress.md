---
title: Objectifs de « Décrire une dépendance : la notion de fonction » (2de)
date: 2026-12-29
status: étape 3, 56 brouillons rangés en prod, relecture de David
---

# Objectifs du chapitre « Décrire une dépendance : la notion de fonction » (2de)

## Reprendre ici

- **État** : étape 3. Liste (26 objectifs, 5 groupes) et paquets validés par David le 2026-12-29. Les 56 modèles sont écrits,
  specs vertes, vus à l'écran en base locale (énoncé et corrigé de chaque variation). PR #4856 mergée ; 56 brouillons créés en prod, ids commités.
- **Prochaine action** : lire les verdicts en prod (`question_template_reviews`), corriger les « À revoir », puis simuler
  `publier-lot.ts` sur les 5 dossiers ; David publie. Ensuite étape 4 (fichier des objectifs).
- **En attente de David** : relecture des 56 brouillons, rangés en prod le 2026-12-30 (PR #4860, 51 avec un point) :
  `/dev/modeles?statut=draft&noeud=2~acb6a17e-fce8-4647-86bc-972dfdad0c8f` (48) et
  `/dev/modeles?statut=draft&noeud=2~6b00cf7d-3928-4080-a857-e5a3fff307c0` (8, Python).
- **Pièges** : les JSON sortent de `docs/wip/questions/objectifs-2de-fonctions/g1.py` à `g5.py` (`essai.sh` génère et vérifie) ;
  les régénérer **efface les ids** : après la création en prod, retoucher en gardant l'`id`.
- **Worktree** : retiré après le merge ; en ouvrir un pour l'étape 4 (branche `feat/objectifs-2de-notion-de-fonction-ecriture`).

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre sur ce sujet : `cba078c0-df82-4a8c-bc3f-8be528108081`, en brouillon, aucune classe liée,
  17 séries, aucun document, aucun objectif.
- 19 points du programme, tous attendus, aucun approfondissement.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Images et antécédents**

1. Traduire une égalité comme f(2) = 5 avec les mots « image » et « antécédent », ou par un point de la courbe
2. Lire une image sur une courbe
3. Lire les antécédents d'un nombre sur une courbe
4. Calculer une image avec la formule d'une fonction
5. Calculer les antécédents d'un nombre avec la formule d'une fonction

**Ensemble de définition et courbe**

6. Lire l'ensemble de définition d'une fonction sur sa courbe
7. Trouver l'ensemble de définition d'un quotient
8. Dire si un point est sur la courbe d'une fonction
9. Trouver la coordonnée manquante d'un point d'une courbe
10. Dire si un point est au-dessus ou en dessous d'une courbe
11. Reconnaître les couples d'un produit cartésien A × B

**Équations et inéquations**

12. Résoudre graphiquement une équation f(x) = g(x)
13. Résoudre graphiquement une inéquation comme f(x) < k
14. Résoudre graphiquement une inéquation comme f(x) < g(x)
15. Encadrer la solution d'une équation avec un tableau de valeurs
16. Résoudre une inéquation avec un tableau de valeurs
17. Choisir la méthode adaptée pour résoudre une équation ou une inéquation

**Modéliser par une fonction**

18. Exprimer une grandeur en fonction d'une autre
19. Dire quelles valeurs la variable peut prendre dans un problème
20. Traduire un programme de calcul par une fonction
21. Interpréter la courbe d'une situation concrète
22. Résoudre un problème concret avec une fonction

**Fonctions en Python**

23. Prévoir ce que renvoie l'appel d'une fonction Python
24. Écrire une fonction Python simple
25. Comprendre une fonction Python avec une boucle ou une condition
26. Compléter ou modifier une fonction Python

### Points du programme

| Objectifs    | Points (2-)        |
| ------------ | ------------------ |
| 1            | 327                |
| 2, 3         | 491, 492           |
| 3, 5, 15, 17 | 336 (f(x) = k)     |
| 6, 7         | 325, 326           |
| 8, 9, 10     | 327, 331, 447      |
| 11           | 205                |
| 12, 15       | 338, 452           |
| 13, 16, 17   | 448 (f(x) < k)     |
| 14, 16       | 453, 454           |
| 18 à 22      | 495                |
| 23 à 26      | 229, 231, 232, 416 |

Les 19 points sont couverts, avec une réserve : f(x) < k **par le calcul** (448) n'a pas d'objectif ici, les
inéquations du premier degré étant au chapitre « équations et inéquations », plus tard dans l'année.

- f(x) = k n'a pas d'objectif à part : sur une courbe c'est le n° 3, par le calcul le n° 5.
- Les n° 4 et 5 ne sont rattachés à aucun point « image » de 2de (acquis de 3e) ; la série « Images et antécédents ·
  Applications » les travaille.
- Le n° 20 ne vient d'aucun point : le BO dit que les fonctions peuvent être données par un programme de calcul. Aucun
  modèle des séries du chapitre ne le travaille.
- Le n° 4 comprend f(n + 1).

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Images et antécédents : validé par David le 2026-12-29.** 13 modèles à créer.

1. Traduire f(a) = b
   - M'entraîner : `6897aa8b`, `42c19a19`, O1a.
   - Me tester : `42c19a19` (par un point) ; à créer, O1a : « −2 est un antécédent de 5 par f », compléter f(…) = ….
2. Lire une image sur une courbe
   - M'entraîner : `cc88ebd3`, O2a, O2b.
   - Me tester, à créer : O2a, axes gradués de 1 en 1 ; O2b, axes gradués autrement (de 2 en 2, de 0,5 en 0,5).
3. Lire les antécédents d'un nombre sur une courbe
   - M'entraîner : `47574c36`, `17809937`, O3a, O3b, O3c.
   - Me tester, à créer, même énoncé pour O3a et O3b : O3a, deux ou trois antécédents ; O3b, un seul ou aucun ;
     O3c, « résous graphiquement f(x) = k ».
4. Calculer une image avec la formule
   - M'entraîner : `21340b60` (3e), `af6aa5ef`, O4a à O4d.
   - Me tester, à créer : O4a, ax² + bx + c en un nombre négatif ; O4b, −x² + c ; O4c, un quotient ; O4d, f(n + 1)
     pour f affine.
5. Calculer les antécédents d'un nombre avec la formule
   - M'entraîner : `a5148699`, O5a, O5b, O5c.
   - Me tester, à créer : O5a, ax + b, réponse entière ou fractionnaire ; O5b, x² + c, deux antécédents, un seul ou
     aucun. O5c, a(x + b) + c : à créer, « M'entraîner » seulement.

- Pas pris : `7c7b7593` (3e) mélange images et antécédents, il reste dans le Bilan ; `37f39db3` demande √12, il sert au
  chapitre des fonctions de référence.
- `af6aa5ef` seulement pour s'entraîner : sa variation 2 développe (n + 1)², or le calcul algébrique vient après.

**Ensemble de définition et courbe : validé par David le 2026-12-29.** 12 modèles à créer.

6. Lire l'ensemble de définition sur une courbe
   - M'entraîner : `345beb60`, O6a à O6c.
   - Me tester, à créer, même énoncé : O6a, un seul morceau, bouts pleins ou vides ; O6b, deux morceaux ; O6c, une
     courbe qui continue sans fin.
7. Ensemble de définition d'un quotient
   - M'entraîner : `9723b1e4`, O7a à O7c.
   - Me tester, à créer, même énoncé : O7a, dénominateur ax + b ; O7b, dénominateur produit de deux facteurs ; O7c,
     dénominateur x² − a² ou x² + c (deux valeurs interdites ou aucune).
8. Dire si un point est sur la courbe
   - M'entraîner : `effef972`, `bcfbf5f8` (fait d'abord calculer l'image), O8a, O8b.
   - Me tester, à créer, « coche les points de la courbe » : O8a, second degré, abscisses négatives, coordonnées
     échangées parmi les pièges ; O8b, quotient.
9. Trouver la coordonnée manquante
   - M'entraîner : `effef972`, `ddc60d24`, O9a à O9c.
   - Me tester, à créer : O9a, l'ordonnée ; O9b, l'abscisse ; O9c, les points où la courbe coupe les axes.
10. Au-dessus ou en dessous d'une courbe
    - M'entraîner : `effef972`, `0eb2056b`, O10a.
    - Me tester, à créer : O10a, par le calcul, courbe qui n'est pas une droite, ordonnées négatives comprises.
11. Couples d'un produit cartésien
    - M'entraîner et me tester : `db8b5dc8`. Rien à créer.

Pas pris : `7c07749c` (3e), oui / non sans calcul demandé ; `2f7df238` et `0f524b2e` (T_SPE), notation A² et accolades.

**Équations et inéquations : validé par David le 2026-12-29.** 12 modèles à créer.

12. Résoudre graphiquement f(x) = g(x)
    - M'entraîner : `406fd9a8`, O12a, O12b.
    - Me tester, à créer, même énoncé : O12a, deux ou trois solutions ; O12b, une seule ou aucune.
13. Résoudre graphiquement f(x) < k
    - M'entraîner : `2e6abac2`, `95ee57c8`, O13a à O13c.
    - Me tester, à créer, même énoncé, les quatre signes : O13a, un intervalle ; O13b, une réunion d'intervalles ;
      O13c, aucune solution ou tout l'ensemble de définition.
14. Résoudre graphiquement f(x) < g(x)
    - M'entraîner : `2e6abac2`, `7efd2e76`, O14a, O14b.
    - Me tester, à créer, même énoncé, les quatre signes : O14a, un intervalle ; O14b, une réunion.
15. Encadrer une solution avec un tableau de valeurs
    - M'entraîner : `9f46a440`, O15a.
    - Me tester : `9f46a440` (f(x) = g(x)) ; à créer, O15a : f(x) = k.
16. Résoudre une inéquation avec un tableau de valeurs
    - M'entraîner : `6f84bbd9`, O16a.
    - Me tester : `6f84bbd9` (f(x) < g(x)) ; à créer, O16a : f(x) < k.
17. Choisir la méthode adaptée
    - M'entraîner : `02977291`, O17a à O17c.
    - Me tester, à créer, mêmes choix partout : O17a, on n'a que la courbe ; O17b, on veut la valeur exacte et
      l'équation se résout ; O17c, on veut une valeur approchée et on ne sait pas résoudre.

**Modéliser par une fonction : validé par David le 2026-12-29.** 11 modèles à créer.

18. Exprimer une grandeur en fonction d'une autre
    - M'entraîner : `2c7c2bc1`, `cb545bd7` (4e), O18a à O18c.
    - Me tester, à créer : O18a, une part fixe et une part variable, qui augmente ou diminue ; O18b, l'aire d'un
      rectangle dont on connaît le périmètre ; O18c, une aire obtenue par soustraction.
19. Dire quelles valeurs la variable peut prendre
    - M'entraîner : O19a, O19b (aucun modèle existant ne pose cette seule question).
    - Me tester, à créer : O19a, une longueur dans une figure ; O19b, une durée (réservoir qui se vide).
20. Traduire un programme de calcul par une fonction
    - M'entraîner : `e75e03f3`, `15dd2a0f` (4e), O20a, O20b.
    - Me tester, à créer : O20a, ajouter puis multiplier (parenthèses) ; O20b, avec un carré.
21. Interpréter la courbe d'une situation concrète
    - M'entraîner : `4e2defd2` (3e), `1101af87`, O21a, O21b.
    - Me tester, à créer : O21a, lire une valeur et un instant ; O21b, une durée au-dessus ou en dessous d'un seuil.
22. Résoudre un problème concret avec une fonction
    - M'entraîner : `2d014bcb`, `2067e731`, O22a, O22b.
    - Me tester, à créer, une seule question, sans étapes : O22a, par le calcul (fonction affine) ; O22b, sur une
      courbe donnée (aire).

**Fonctions en Python : validé par David le 2026-12-29.** 8 modèles à créer. Pour écrire, l'élève tape du vrai code
(`python-a-ecrire`), jugé sur des essais.

23. Prévoir ce que renvoie l'appel d'une fonction
    - M'entraîner : `da04078f`, `8d46dd50`, O23a, O23b.
    - Me tester, à créer : O23a, plusieurs arguments, dont l'ordre compte ; O23b, appels combinés, comme f(f(2)).
24. Écrire une fonction simple
    - M'entraîner : `c84a1b13`, `6afa0305`, O24a.
    - Me tester : `c84a1b13` (une formule) ; à créer, O24a : avec `if` et `else`.
25. Comprendre une fonction avec une boucle ou une condition
    - M'entraîner : `e4784c78`, O25a à O25c.
    - Me tester, à créer, même question « Que renvoie l'appel… ? » : O25a, une condition ; O25b, une boucle `for` ;
      O25c, une boucle `while`.
26. Compléter ou modifier une fonction
    - M'entraîner : `333c2268`, `5a0a2ea8`, O26a, O26b.
    - Me tester, à créer : O26a, compléter une boucle ; O26b, corriger une fonction qui ne renvoie pas le bon résultat.
