---
title: Objectifs de « Se faire un répertoire de courbes : les fonctions de référence » (2de)
date: 2026-12-30
status: étape 3, les modèles à créer
---

# Objectifs du chapitre « Se faire un répertoire de courbes : les fonctions de référence » (2de)

## Reprendre ici

- **État** : 56 modèles validés et publiés par David le 2026-12-30 (56/56 relus en base). Fichier des 23 objectifs écrit
  (`scripts/objectifs/chapitres/2-fonctions-de-reference.json`), 11 séries remplacées ôtées du fichier des séries (18 restent).
- **Prochaine action** : quand les modèles x² = a `db6c7a1b`, `66a4eee1` et `bc48e3aa` sont **publiés** (session
  `objectifs-2de-equations-inequations`), simuler `creer-objectifs-chapitre.ts` (ce sont les 3 seuls refus), David lance
  `--publier`, contrôler en base, puis étape 5 : `retirer-series-remplacees.ts`, avec son accord.
- **En attente de David** : relire et publier le lot x² = a du chapitre « équations et inéquations ».
- **Pièges** : x² = a est aussi au chapitre « équations et inéquations » (session parallèle) : ne pas retoucher un modèle partagé ; le n° 10 reprend ses modèles O7a à O7c, à attendre avant l'étape 4.
- **Scripts** : `docs/wip/questions/objectifs-2de-reference/g1.py` à `g5.py`, `essai.sh` ; ne plus les relancer une fois les `id` écrits.
- **Worktree** : retiré au merge de la PR des objectifs ; la suite se fait depuis le dépôt principal (scripts seuls).

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre sur ce sujet : `aef53772-76b8-44d2-a2a4-0bd695ced66c`, en brouillon, aucune classe liée,
  29 séries, aucun document, aucun objectif. Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 34 points du programme : 33 attendus, 1 approfondissement (2-363, courbes de la racine carrée et du carré).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Courbe, signe et variations**

1. Reconnaître la courbe d'une fonction de référence
2. Calculer l'image d'un nombre par une fonction de référence
3. Donner le signe d'une expression comme −3x² ou (x − 2)²
4. Donner le sens de variation d'une fonction de référence sur un intervalle
5. Trouver le minimum et le maximum d'une fonction de référence sur un intervalle

**Comparer et encadrer**

6. Comparer les images de deux nombres par une fonction de référence
7. Ranger x, x², x³ et √x dans l'ordre croissant
8. Encadrer x² quand on connaît un encadrement de x
9. Encadrer 1/x quand on connaît un encadrement de x

**Équations**

10. Résoudre une équation du type x² = k
11. Résoudre une équation du type |x| = k
12. Résoudre une équation du type 1/x = k
13. Résoudre une équation du type √x = k
14. Résoudre une équation du type x³ = k

**Inéquations**

15. Résoudre une inéquation du type x² < k
16. Résoudre une inéquation du type |x| < k
17. Résoudre une inéquation du type 1/x < k
18. Résoudre une inéquation du type √x < k
19. Résoudre une inéquation du type x³ < k

**Utiliser les fonctions de référence**

20. Dire combien de solutions a une équation f(x) = k, selon la valeur de k
21. Résoudre une équation comme 2x² + 3 = 11
22. Résoudre une inéquation comme 2x² + 3 < 11
23. Résoudre un problème concret avec une fonction de référence

### Points du programme

| Objectifs | Points (2-)         |
| --------- | ------------------- |
| 1, 2      | 333, 334, 335       |
| 3         | 329, 475, 476       |
| 4, 5      | 354, 355, 359, 360  |
| 6         | 356, 477            |
| 7         | 358                 |
| 10, 15    | 341, 461 ; 462, 463 |
| 11, 16    | 340, 458 ; 459, 460 |
| 12, 17    | 342, 464 ; 465, 466 |
| 13, 18    | 343, 467 ; 468, 469 |
| 14, 19    | 344, 470 ; 471, 472 |
| 20        | 340 à 344           |

- Les 33 points attendus ont un objectif, avec une réserve : les démonstrations 358, 359 et 360 ne sont travaillées que par leur
  résultat ; les refaire reste aux séries « Démonstrations ».
- 2-363 est un approfondissement : pas d'objectif, il reste dans « Pour aller plus loin ».
- Graphiquement ou par le calcul : un seul objectif, la réponse étant la même.
- 5, 8, 9 et 21 à 23 ne viennent d'aucun point propre : ils prolongent les variations et les équations.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Courbe, signe et variations : validé par David le 2026-12-30** (racine carrée et cube compris). 13 modèles à créer.

1. Reconnaître la courbe
   - M'entraîner : `5eec6d7d`, `1be27ddc`, O1a, O1b.
   - Me tester, à créer, même énoncé (une courbe, choisir sa fonction) : O1a, carré, valeur absolue ou inverse ; O1b,
     racine carrée ou cube.
2. Calculer une image
   - M'entraîner : `3ef15b69` (valeur absolue), O2a à O2c.
   - Me tester, à créer : O2a, carré ou cube d'un nombre négatif ; O2b, inverse d'une fraction ou d'un décimal ; O2c,
     racine carrée d'un décimal ou d'une fraction.
3. Donner le signe d'une expression
   - M'entraîner : `71c7933f`, `23908ef7`, `0cecc7f2`, O3a à O3c.
   - Me tester, à créer, même énoncé et mêmes cinq choix : O3a, jamais nulle (x² + 3, −2|x| − 1) ; O3b, nulle pour une
     valeur (−3x², (x − 2)²) ; O3c, avec un inverse (−2/x pour x < 0).
4. Donner le sens de variation sur un intervalle
   - M'entraîner : `a1cd5403`, `752c6c5e`, O4a, O4b.
   - Me tester, à créer, même énoncé, choix « croissante », « décroissante », « ni l'un ni l'autre » : O4a, carré ou
     valeur absolue, intervalle contenant 0 compris ; O4b, inverse, racine carrée ou cube.
5. Trouver le minimum et le maximum sur un intervalle
   - M'entraîner : O5a à O5c (aucun modèle existant ne part de la fonction).
   - Me tester, à créer, même énoncé : O5a, carré ou valeur absolue, 0 dans l'intervalle ; O5b, carré ou valeur absolue,
     0 hors de l'intervalle ; O5c, inverse, racine carrée ou cube.

Pas pris : `602bd8d7` et `1048e462` mélangent courbe, image, définition et variations ; ils restent dans Cours et Bilan.
`e372112e` donne le tableau de variations : chapitre « variations et extrémums ». `7407f328` est de 3e (Préparation).

**Comparer et encadrer : validé par David le 2026-12-30.** 11 modèles à créer.

6. Comparer les images de deux nombres
   - M'entraîner : `275cb665` (sur la courbe), `4f887f53`, `4a9d6e7c`, O6a à O6d.
   - Me tester, à créer, même énoncé (« Sans calculer, compare f(u) et f(v) ») : O6a, carré ou valeur absolue, deux nombres
     de même signe ; O6b, carré ou valeur absolue, signes contraires ; O6c, inverse, même signe ou signes contraires ;
     O6d, racine carrée ou cube.
7. Ranger x, x², x³ et √x
   - M'entraîner : `c7840c10`, O7a, O7b.
   - Me tester, à créer, même énoncé : O7a, nombre entre 0 et 1 ; O7b, nombre plus grand que 1.
8. Encadrer x²
   - M'entraîner : `70828a15`, O8a à O8c.
   - Me tester, à créer, même énoncé : O8a, x positif ; O8b, x négatif ; O8c, x entre un négatif et un positif.
9. Encadrer 1/x
   - M'entraîner : O9a, O9b (aucun modèle existant).
   - Me tester, à créer, même énoncé : O9a, x positif ; O9b, x négatif.

`4f887f53` sert aussi au chapitre « variations et extrémums » (une variation affine) : ne pas le modifier. `852e04db` donne
un tableau de variations : même chapitre.

**Équations : validé par David le 2026-12-30**, reprise de x² = k comprise. 8 modèles à créer, 3 repris du chapitre « équations et inéquations ».
Même énoncé partout : « Résous dans ℝ l'équation … ».

10. x² = k
    - M'entraîner : `9c4f6b4f` (sur la courbe), `37f39db3`, et les trois de « Me tester ».
    - Me tester : les modèles O7a à O7c que crée la session `objectifs-2de-equations-inequations` (k carré parfait ou
      quotient de carrés ; k qui n'est pas un carré ; k négatif ou nul). Son groupe n'est pas encore validé.
11. |x| = k
    - M'entraîner : `b807cc6c` (sur la courbe), `e0249b03`, O11a, O11b.
    - Me tester, à créer : O11a, k positif ; O11b, k négatif ou nul.
12. 1/x = k
    - M'entraîner : `60207cfd` (sur la courbe), `a491a380`, O12a, O12b.
    - Me tester, à créer : O12a, k non nul, entier, décimal ou fraction, négatifs compris ; O12b, k = 0.
13. √x = k
    - M'entraîner : `1ac09759` (sur la courbe), `05e8453d`, O13a, O13b.
    - Me tester, à créer : O13a, k positif ; O13b, k négatif ou nul.
14. x³ = k
    - M'entraîner : `98892db9` (sur la courbe), `e7b37987`, O14a, O14b.
    - Me tester, à créer : O14a, k positif ; O14b, k négatif.

- `37669651` et `2c7f6c4d` (méthodes) mêlent équations et inéquations : ils restent dans les séries « Méthodes ».
- Pas pris : `ac9579d6`, qui mêle x² = a et (x − c)² = k ; `62b99aa7`, dont les deux cases supposent deux solutions ;
  `419887ff` et `b0ef6947`, du type a/x = b.

**Inéquations : validé par David le 2026-12-30.** 13 modèles à créer. Même énoncé partout : « Résous dans ℝ
l'inéquation … » ; les quatre signes tirés au hasard quand le cas le permet.

15. x² < k
    - M'entraîner : `08c059b8` (sur la courbe), `8bc8159f`, O15a à O15c.
    - Me tester, à créer : O15a, k positif avec < ou ⩽, un intervalle ; O15b, k positif avec > ou ⩾, deux morceaux ; O15c,
      k négatif ou nul.
16. |x| < k
    - M'entraîner : `cbf00ce7` (sur la courbe), `80a87e34`, O16a à O16c.
    - Me tester, à créer : les trois mêmes cas.
17. 1/x < k
    - M'entraîner : `2d4c0b35` (sur la courbe), `214f91c0`, O17a, O17b.
    - Me tester, à créer : O17a, un seul intervalle, k = 0 compris (1/x > 2, 1/x < −2) ; O17b, deux morceaux (1/x < 2,
      1/x > −2).
18. √x < k
    - M'entraîner : `a371b402` (sur la courbe), `cd8f96ba`, O18a à O18c.
    - Me tester, à créer : O18a, k positif avec < ou ⩽, le 0 à ne pas oublier ; O18b, k positif avec > ou ⩾ ; O18c, k
      négatif, aucune solution ou [0 ; +∞[.
19. x³ < k
    - M'entraîner : `52e58bd6` (sur la courbe), `811f6004`, O19a, O19b.
    - Me tester, à créer : O19a, k positif ; O19b, k négatif.

`0242d128`, `940ca40d` et `cba265e8` (|x − a| ⩽ r) servent au chapitre « nombres réels » : pas pris.

**Utiliser les fonctions de référence : validé par David le 2026-12-30.** 11 modèles à créer.

20. Dire combien de solutions a f(x) = k
    - M'entraîner : O20a, O20b (aucun modèle de 2de).
    - Me tester, à créer, même énoncé et mêmes choix (aucune, une, deux) : O20a, carré ou valeur absolue, k positif, nul ou
      négatif ; O20b, inverse, racine carrée ou cube.
21. Résoudre une équation comme 2x² + 3 = 11
    - M'entraîner : `2a249385`, `419887ff` et `b0ef6947` (a/x = b), O21a à O21c.
    - Me tester, à créer, même énoncé : O21a, avec x² ou |x|, deux solutions ou aucune ; O21b, avec 1/x ; O21c, avec √x ou
      x³.
22. Résoudre une inéquation comme 2x² + 3 < 11
    - M'entraîner : `d86c9577`, O22a à O22c.
    - Me tester, à créer, même énoncé : O22a, avec x² ou |x|, coefficient positif ; O22b, avec √x ou x³, coefficient
      positif ; O22c, coefficient négatif, le sens change (−2x² + 5 > −3).
23. Résoudre un problème concret
    - M'entraîner : `ee4937fa`, O23a à O23c.
    - Me tester, à créer, une seule question, sans étapes : O23a, une équation (aire, volume ou chute) ; O23b, une
      inéquation avec un carré, longueur positive ; O23c, une inéquation avec un inverse (durée et vitesse, prix par
      personne).

- Pas d'inéquation du type a/x + c < k : trop longue pour la 2de, le tableau de signes d'un quotient est à un autre chapitre.
- `f60a19d4` (nombre de solutions de x² = a) est de 3e : pas pris.
