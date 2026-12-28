---
title: Objectifs de « Décrire le comportement aux bords » (Tle spé)
date: 2026-12-28
status: étapes 1 et 2 validées ; étape 3, les 54 modèles écrits, modèles en relecture
---

# Objectifs du chapitre « Décrire le comportement aux bords : les limites de fonctions » (Tle spé)

## Reprendre ici

- **État** : étapes 1 et 2 validées. Étape 3 : les 54 modèles sont en brouillon en prod, rangés et tagués (#4765, #4769,
  migration appliquée le 2026-12-28).
- **Prochaine action** : modèles publiés → `creer-objectifs-chapitre.ts` simulé (0 refus attendu), PR du fichier d'objectifs
  (écrit, sur la branche), merge, puis David lance `--publier` ; ensuite retrait des 9 séries en double.
- **En attente de David** : lancer la publication des 54 modèles (« je valide » le 2026-12-28, sans verdict saisi en base) ;
  puis son accord sur la section « Les exercices » et sur les 9 séries à retirer (8 Applications et « Comportement à long
  terme · Problèmes »).
- **Pièges** : `6d611634`, `806c10f4`, `04ec9518` et `a4d8dc52` ont aussi le niveau Tle complémentaires : ne pas les
  découper sur place. `tspe-suites` est mené en parallèle : ses objectifs 8, 10, 16 et 17 portent sur les limites de suites.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-limites-de-fonctions`, branche `feat/objectifs-tspe-limites-de-fonctions-fichier`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `d3215410-a01f-49f6-9202-212a62113067`, en brouillon, aucune classe
  liée, 23 séries, aucun objectif, 24 points du programme (22 attendus, 2 approfondissements).
- Aucun modèle publié trouvé en Tle spé pour : lire sur une courbe une limite en un point ; associer une courbe à des
  limites. `ba9f0b21` (tableau de variations complet, limites comprises) n'a que le niveau Tle complémentaires.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Lire des limites et des asymptotes**

1. Lire les limites d'une fonction sur sa courbe
2. Lire les limites d'une fonction dans son tableau de variations
3. Trouver l'équation d'une asymptote à partir d'une limite
4. Reconnaître la courbe d'une fonction dont je connais les limites

**Calculer une limite**

5. Trouver la limite d'une fonction de référence
6. Trouver la limite d'une somme, d'un produit ou d'un quotient de fonctions
7. Trouver la limite d'une fonction composée
8. Trouver la limite d'une fonction en un nombre où le dénominateur s'annule

**Lever une forme indéterminée**

9. Reconnaître une forme indéterminée
10. Trouver la limite d'un polynôme en +∞ ou en −∞
11. Trouver la limite d'un quotient de deux polynômes en +∞ ou en −∞
12. Trouver la limite d'une fonction qui mélange exponentielle et puissances de x
13. Trouver la limite d'un quotient qui contient des exponentielles
14. Trouver la limite d'une suite qui mélange exponentielle et puissances de n

**Comparer et encadrer**

15. Trouver une limite infinie en comparant deux fonctions
16. Trouver la limite d'une fonction encadrée par deux autres
17. Trouver la limite d'une fonction qui contient un cosinus ou un sinus
18. Choisir la méthode adaptée pour calculer une limite

**Étudier une fonction**

19. Trouver toutes les asymptotes parallèles aux axes d'une courbe
20. Compléter un tableau de variations avec les limites
21. Dresser le tableau de variations complet d'une fonction, limites comprises
22. Interpréter une limite dans une situation concrète

### Points du programme

| Objectifs  | Points (TSPE-)          |
| ---------- | ----------------------- |
| 1, 2, 4    | 397, 572, 573           |
| 3, 19      | 398, 404                |
| 5          | 399, 574, 575, 403      |
| 6, 7, 8, 9 | 401, 581, 573           |
| 10, 11, 13 | 583                     |
| 12         | 580                     |
| 14         | 576                     |
| 15 à 17    | 400, 582                |
| 18         | 403, 580 à 583          |
| 20 à 22    | 397, 398, 404, 572, 573 |

Attendus sans objectif ici :

- 391 et 405, deux démonstrations du cours : un résultat ne les montre pas, la série « Démonstrations » reste ;
- 402, 577, 578, 579, limites de suites (usuelles, opérations, comparaison, terme prépondérant) : objectifs 8, 10, 16 et 17
  du chapitre « suites ».

Approfondissements, donc jamais objectifs : 406 (asymptotes obliques), 584 (branches infinies). La série « Pour aller plus
loin » reste.

Quantité conjuguée (`ec040806`) : absente du BO. Pas d'objectif, le modèle reste publié et sert à
l'entraînement de l'objectif 18.

## Étape 2 : les deux paquets

(vN = variation N)

**Lire des limites et des asymptotes : validé par David le 2026-12-28.** 9 modèles à créer. `1b97da49`, `5ab2aee2` et `a4d8dc52`
servent aussi à des séries de Tle complémentaires : repris tels quels.

1. Lire les limites sur une courbe
   - M'entraîner : `1b97da49`, `5ab2aee2`, et le modèle neuf « de part et d'autre d'un nombre ».
   - Me tester, à créer : limites en −∞ **et** en +∞ sur la même courbe, l'une finie, l'autre infinie ; limites à gauche et à
     droite d'un nombre.
2. Lire les limites dans un tableau de variations
   - M'entraîner et me tester, à créer : tableau sur ℝ, avec un extremum à ne pas prendre pour une limite ; tableau avec une
     valeur interdite (à gauche, à droite, en ±∞).
3. Équation d'une asymptote à partir d'une limite
   - M'entraîner : `a4d8dc52`, `072cd561`.
   - Me tester, à créer, sans dire « horizontale » ni « verticale » : limite finie en l'infini (tiré de v1) ; limite infinie
     en un nombre (tiré de v2) ; la limite donne-t-elle une asymptote, et laquelle (tiré de v7).
4. Reconnaître la courbe
   - M'entraîner et me tester, à créer, quatre courbes proposées : limites en −∞ et en +∞ données ; limites à gauche et à
     droite d'un nombre, et en l'infini.

**Calculer une limite : validé par David le 2026-12-28.** 12 modèles à créer. `6d611634`, `806c10f4`, `04ec9518` et `07bce646` servent
aussi en Tle complémentaires : repris tels quels. Les cinq modèles « Cours : limites de la fonction… » n'ont que le niveau
Tle complémentaires, mais sont déjà dans une série de ce chapitre.

5. Fonction de référence
   - M'entraîner : `6d611634`, `ca158850`, `24b93988`, `07dc200e`, `039c778c`, `76e1ecb5`.
   - Me tester, à créer : k xⁿ, en −∞ et en +∞ (tiré de v1 de `6d611634`) ; k / xⁿ, en 0 d'un côté et en l'infini (tiré de
     v2, v3) ; k eˣ, en −∞ et en +∞ (tiré de v5). La racine carrée reste à l'entraînement : une seule limite possible.
6. Somme, produit, quotient, sans forme indéterminée
   - M'entraîner : `806c10f4`, `07bce646`.
   - Me tester, à créer : somme (tiré de v1, v2, v3, v5) ; produit, règle des signes (tiré de v6) ; quotient, dont un nombre
     sur l'infini (tiré de v7).
7. Fonction composée
   - M'entraîner : `a1e540c9`.
   - Me tester, à créer : exponentielle d'un polynôme (tiré de v1, v2) ; racine carrée ou puissance (tiré de v3, v4) ;
     l'intérieur a une limite finie, comme e^(1/x) (tiré de v5).
8. Nombre où le dénominateur s'annule
   - M'entraîner : `04ec9518`.
   - Me tester, à créer : dénominateur affine, à gauche et à droite, dont a − x (tiré de v1, v2, v5) ; dénominateur au carré,
     même signe des deux côtés (tiré de v3) ; numérateur qui dépend de x, dont x² − a² en bas (tiré de v4, v6).

**Lever une forme indéterminée : validé par David le 2026-12-28.** 13 modèles à créer. `7844be9a` et `94444aff` mélangent polynômes,
quotients et exponentielles : repris tels quels à l'entraînement de plusieurs objectifs.

9. Reconnaître une forme indéterminée
   - M'entraîner : `f6415cb9`, `07bce646`.
   - Me tester, à créer, « coche les fonctions dont la limite est une forme indéterminée », comme pour les suites : parmi des
     sommes et des produits ; parmi des quotients.
10. Polynôme
    - M'entraîner : `7844be9a`, `94444aff`.
    - Me tester, à créer : limites en −∞ et en +∞, terme de plus haut degré pas toujours écrit en premier (tiré de v1 de
      `7844be9a`).
11. Quotient de deux polynômes
    - M'entraîner : `7844be9a`, `94444aff`.
    - Me tester, à créer : mêmes degrés (tiré de v2) ; degré du bas plus grand (tiré de v3) ; degré du haut plus grand, avec
      le signe en −∞ (tiré de v4).
12. Exponentielle et puissances de x
    - M'entraîner : `b97dabe1`, `e7e9472d`.
    - Me tester, à créer : produit, en −∞ **et** en +∞, dont un côté sans forme indéterminée (tiré de v2, v3, v5) ; quotient,
      dans un sens ou dans l'autre (tiré de v4) ; somme ou différence (tiré de v1).
13. Quotient avec des exponentielles
    - M'entraîner : `7844be9a` (v5), et le modèle neuf « même exponentielle ».
    - Me tester, à créer : même exponentielle en haut et en bas, en −∞ et en +∞ (tiré de v5) ; exponentielles différentes,
      comme e²ˣ et eˣ.
14. Suite avec exponentielle et puissances de n
    - M'entraîner : `0fb97bb9`.
    - Me tester, à créer : quotient ou produit, dans un sens ou dans l'autre (tiré de v1, v2, v3) ; différence (tiré de v4).

**Comparer et encadrer : validé par David le 2026-12-28.** 10 modèles à créer. Les modèles repris n'ont que le niveau Tle spé.

15. Limite infinie par comparaison
    - M'entraîner : `ae70373c`, `5bf5b452`.
    - Me tester, à créer : inégalité donnée, trouver la limite (tiré de v2, v3 de `ae70373c`) ; quelle limite l'inégalité
      permet-elle d'affirmer, parfois aucune (tiré de v3, v4 de `5bf5b452`).
16. Fonction encadrée
    - M'entraîner : `ae70373c`, `5bf5b452`.
    - Me tester, à créer : les deux bornes ont la même limite, encadrement écrit aussi |f(x) − 3| ⩽ 1/x (tiré de v1, v4 de
      `ae70373c`) ; peut-on conclure, bornes de même limite ou de limites différentes.
17. Cosinus ou sinus
    - M'entraîner : `ae70373c`, `a5defdbe`.
    - Me tester, à créer : limite infinie, comme x² + 3 cos x (tiré de v5) ; limite finie, quotient ou produit par une
      exponentielle (tiré de v6, v7).
18. Choisir la méthode
    - M'entraîner : `13b56c66`, `94444aff`, `ec040806` (quantité conjuguée).
    - Me tester, **4 à créer**, mêmes quatre choix partout, plusieurs formes d'expression chacun : opérations directes ;
      factoriser par le terme prépondérant ; croissances comparées ; comparer ou encadrer.

**Étudier une fonction : validé par David le 2026-12-28.** 10 modèles à créer, 54 en tout. ⚠️ La dérivée d'une composée est vue plus tard,
au chapitre « convexité » : aucun modèle de ce groupe ne doit la demander. `ba9f0b21` (Tle complémentaires seulement) n'est
donc pas pris : sa v2 dérive e^(−(x − a)²).

19. Toutes les asymptotes parallèles aux axes
    - M'entraîner : `a4d8dc52`, et le modèle neuf « homographique ».
    - Me tester, à créer : fonction homographique ; dénominateur x² − a², deux asymptotes verticales ; avec une exponentielle,
      deux asymptotes horizontales différentes.
20. Compléter un tableau de variations avec les limites
    - M'entraîner : `d6eaa761`, et les deux modèles neufs.
    - Me tester : `d6eaa761` tel quel ; à créer : fonction avec exponentielle sur ℝ ; ax + b/x sur ]0 ; +∞[.
21. Tableau de variations complet : rien d'utilisable sans la dérivée d'une composée
    - M'entraîner et me tester, à créer, dérivée jamais donnée : degré 3 ; quotient avec une valeur interdite ;
      (ax + b)eˣ.
22. Interpréter une limite
    - M'entraîner : `c7aa6bcf` (Tle complémentaires seulement, déjà dans deux séries du chapitre), `2264c9b4`, `d5dc0cd2`.
    - Me tester, à créer, limite puis signification, contextes différents de ceux de l'entraînement : grandeur qui se
      stabilise ; quotient, comme un coût moyen ou une concentration, dont une limite nulle.

## Étape 3 : les modèles neufs

- Générateur : `docs/wip/questions/objectifs-tspe-limites/` (`g1.py` à `g5.py`, un par groupe ; `specs.sh <groupe>…` lance
  les specs). Ne jamais corriger un JSON à la main ; relancé, il garde l'`id` du fichier. Passer prettier ensuite.
- Contrôles : specs vertes (40 tirages par modèle), sonde des courbes à 0 problème, formules des aperçus toutes comprises.
- Vus au format iPhone, en local : toutes les variations des 54 modèles, énoncé et correction, sur un tirage chacune. Les
  réponses n'ont pas été saisies à la main : elles sont vérifiées par les specs.
- Trouvé à l'écran, specs vertes : `\substack` n'est pas compris par MathLive (affiché en rouge) ; une fraction en exposant
  est illisible au téléphone (écrite `/`).
- Les tableaux à compléter défilent de côté sur téléphone, comme ceux du chapitre « Dérivation ».
