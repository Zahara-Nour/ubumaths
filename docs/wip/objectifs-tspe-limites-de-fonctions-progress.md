---
title: Objectifs de « Décrire le comportement aux bords » (Tle spé)
date: 2026-12-28
status: étape 1 validée ; étape 2, paquets du premier groupe proposés
---

# Objectifs du chapitre « Décrire le comportement aux bords : les limites de fonctions » (Tle spé)

## Reprendre ici

- **État** : étape 1 validée par David le 2026-12-28 (22 objectifs). Étape 2 : paquets de « Lire des limites et des
  asymptotes » proposés, pas encore validés.
- **Prochaine action** : après l'accord de David, proposer les paquets de « Calculer une limite ».
- **En attente de David** : valider les paquets du premier groupe.
- **Pièges** : `6d611634`, `806c10f4`, `04ec9518` et `a4d8dc52` ont aussi le niveau Tle complémentaires : ne pas les
  découper sur place. `tspe-suites` est mené en parallèle : ses objectifs 8, 10, 16 et 17 portent sur les limites de suites.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-limites-de-fonctions`, branche `feat/objectifs-tspe-limites-de-fonctions`.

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

**Lire des limites et des asymptotes : proposé le 2026-12-28.** 9 modèles à créer. `1b97da49`, `5ab2aee2` et `a4d8dc52`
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
