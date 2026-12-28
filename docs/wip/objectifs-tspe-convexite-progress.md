---
title: Objectifs du chapitre « Convexité » (Tle spé)
date: 2026-12-28
status: étape 2, les deux paquets de chaque objectif, groupe par groupe
---

# Objectifs du chapitre « Décrire la courbure d'une courbe : la convexité » (Tle spé)

## Reprendre ici

- **État** : liste de 23 objectifs validée par David le 2026-12-28, telle quelle. Étape 2 commencée : inventaire du
  groupe « Composer et dériver ».
- **En attente de David** : rien tant que les paquets de ce groupe ne lui sont pas proposés.
- **Prochaine action** : proposer les paquets, une validation par groupe (étape 2 du skill `/objectifs-chapitre`).
- **Pièges** : le logarithme, sinus et cosinus arrivent plus tard dans l'année ; beaucoup de modèles servent aussi à la
  Terminale complémentaire, ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-convexite`, branche `feat/objectifs-tspe-convexite`.

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `05e90f1f-0310-4b18-b275-d3c76b8078ed`, en brouillon, aucune
  classe liée, 21 séries, 25 points du programme (22 attendus, 3 approfondissements). `303246f0`, de même titre, est
  celui de la Terminale complémentaire (lot `tcomp-convexite`).
- `74d73d4e` (fonction auxiliaire) : sa v1 demande ln a, alors que le logarithme vient deux chapitres plus loin.
  À régler à l'étape 2.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Composer et dériver**

1. Calculer l'expression d'une fonction composée
2. Écrire une fonction comme la composée de deux fonctions
3. Dériver une fonction composée : puissance, exponentielle ou racine carrée
4. Dériver un produit ou un quotient qui contient une fonction composée
5. Choisir la formule adaptée pour dériver une fonction
6. Trouver l'équation d'une tangente à la courbe d'une fonction composée

**Étudier une fonction**

7. Étudier le signe de la dérivée d'une fonction composée
8. Dresser le tableau de variations d'une fonction composée
9. Dresser le tableau de variations complet d'une fonction composée, limites comprises
10. Trouver le signe d'une dérivée à l'aide d'une fonction auxiliaire

**Étudier la convexité par le calcul**

11. Calculer une dérivée seconde
12. Trouver où une fonction est convexe ou concave à partir des variations de f′ ou du signe de f″
13. Étudier la convexité d'une fonction à partir de son expression
14. Trouver les points d'inflexion d'une courbe par le calcul

**Lire la convexité sur un graphique**

15. Lire sur la courbe de f où f est convexe ou concave, et ses points d'inflexion
16. Lire sur la courbe de f′ où f est convexe ou concave, et ses points d'inflexion
17. Lire sur la courbe de f″ où f est convexe ou concave, et ses points d'inflexion
18. Lire sur la courbe de f le signe de f′(a) et celui de f″(a)
19. Reconnaître l'allure d'une courbe à partir du tableau de f, de f′ ou de f″

**Inégalités et problèmes**

20. Dire où une courbe est au-dessus ou en dessous d'une tangente ou d'une sécante
21. Établir une inégalité à l'aide d'une tangente
22. Établir une inégalité à l'aide d'une sécante
23. Interpréter la convexité ou un point d'inflexion dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-) |
| --------- | -------------- |
| 1, 2      | 407            |
| 3 à 6     | 408, 413, 414  |
| 7, 8, 10  | 416            |
| 9         | 415, 416       |
| 11        | 409            |
| 12, 13    | 585, 586, 420  |
| 14        | 412, 420       |
| 15, 18    | 419, 587       |
| 16        | 588, 589       |
| 17        | 590, 591       |
| 19        | 418            |
| 20        | 410, 411       |
| 21, 22    | 417            |
| 23        | 420            |

- Attendu sans objectif : 421 (démonstration « si f″ est positive, la courbe est au-dessus de ses tangentes »). La série
  « Démonstrations » reste.
- 418 dit « esquisser l'allure » : l'objectif 19 dit « reconnaître », ce que la réponse peut montrer.
- Approfondissements, donc jamais objectifs : 422 (courbe de Lorenz), 423 (dérivée n-ième), 424 (inégalité
  arithmético-géométrique). La série « Pour aller plus loin » reste.
- Composées avec ln, sin ou cos : laissées aux chapitres « logarithme » et « trigonométrie ».
