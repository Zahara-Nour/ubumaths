---
title: Objectifs de « Primitives et équations différentielles » (Tle complémentaires)
date: 2026-12-30
status: en cours (étape 1, liste à valider)
---

# Objectifs du chapitre « Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles » (Tle complémentaires)

## Reprendre ici

- **État** : étape 1. Relevé fait en prod, liste de 23 objectifs proposée, rien de codé.
- **Prochaine action** : après validation de la liste, proposer les paquets du groupe « Trouver une primitive ».
- **En attente de David** : la validation de la liste (étape 1).
- **Pièges** : les modèles « cas N » de Tle spé (niveau `T_SPE` seulement) mêlent parfois des formes hors programme ici
  (u′uⁿ, u′/u², u′/√u, cos, sin, y′ = ay + f) : lire les variations avant de les reprendre, ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-equa-diff`, branche `feat/objectifs-tcomp-equa-diff`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).
Chapitre voisin de Tle spé : [objectifs-tspe-equa-diff](../archive/wip/objectifs-tspe-equa-diff-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre : `2032997d-e3e6-412d-a564-581999ba2dca`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, section « Les exercices » présente (`7f662c5f`). `31099b4b` est celui de la Tle spé.
- 22 séries, dont une seule rangée dans une section (Préparation).
- 16 points du programme : 13 attendus, 3 approfondissements.
- Dans l'ordre de l'année, le logarithme est vu avant ce chapitre ; les intégrales viennent après.
- BO : seulement les formes 2uu′, u′eᵘ et u′/u ; équations y′ = ay et y′ = ay + b ; ni sinus ni cosinus.

## Étape 1 : la liste (proposée le 2026-12-30, à valider)

**Trouver une primitive**

1. Vérifier si une fonction est une primitive d'une autre
2. Trouver une primitive d'une fonction à partir d'une autre primitive
3. Trouver les variations d'une primitive de f à partir de la courbe de f
4. Trouver une primitive d'un polynôme
5. Trouver une primitive d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
6. Trouver une primitive d'une fonction qui contient eˣ
7. Trouver la primitive qui prend une valeur donnée

**Trouver une primitive d'une fonction composée**

8. Choisir la forme à reconnaître pour trouver une primitive
9. Trouver une primitive de la forme 2uu′
10. Trouver une primitive de la forme u′/u
11. Trouver une primitive de la forme u′eᵘ

**Résoudre une équation différentielle**

12. Vérifier si une fonction est solution d'une équation différentielle
13. Résoudre une équation différentielle y′ = f
14. Résoudre une équation différentielle y′ = ay
15. Trouver la solution constante d'une équation différentielle y′ = ay + b
16. Résoudre une équation différentielle y′ = ay + b
17. Trouver la solution de y′ = ay + b qui vérifie une condition initiale
18. Choisir la démarche pour résoudre une équation différentielle

**Courbes et problèmes**

19. Reconnaître l'allure de la courbe d'une solution de y′ = ay ou de y′ = ay + b
20. Retrouver une équation différentielle à partir de la courbe d'une solution
21. Traduire une situation par une équation différentielle
22. Exprimer en fonction du temps une grandeur qui vérifie une équation différentielle
23. Trouver une durée ou une valeur limite dans une évolution décrite par une équation différentielle

### Points du programme

| Objectifs | Points (TCOMP-) |
| --------- | --------------- |
| 1, 3      | 246             |
| 2         | 247             |
| 4 à 7     | 251             |
| 8         | 252, 350, 351   |
| 9         | 252             |
| 10        | 351             |
| 11        | 350             |
| 12        | 245, 250        |
| 13        | 246             |
| 14        | 253             |
| 15        | 254             |
| 16 à 18   | 248, 255        |
| 19, 20    | 249             |
| 21 à 23   | 253, 255        |

- Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 256 et 257 (deux démonstrations), 258 (méthode
  d'Euler). Les séries « Démonstrations » et « Algorithmes » restent.
- 3, 21 et 23 : aucun point ne les demande mot pour mot. 21 à 23 viennent du thème « Modèles d'évolution » du BO.
