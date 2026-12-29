---
title: Objectifs du chapitre « Équations différentielles » (Tle spé)
date: 2026-12-29
status: étape 1, liste proposée
---

# Objectifs du chapitre « Trouver une fonction à partir de sa vitesse de variation : les équations différentielles » (Tle spé)

## Reprendre ici

- **État** : relevé fait, liste de 27 objectifs en cinq groupes proposée le 2026-12-29, pas encore validée.
- **Prochaine action** : après la validation, étape 2, paquets du premier groupe.
- **En attente de David** : validation de la liste (étape 1).
- **Pièges** : beaucoup de modèles servent aussi à la Terminale complémentaire (lot `tcomp-equa-diff`), ne pas les modifier
  sur place ; 9 des modèles de Méthodes, de Cours ou de Problèmes n'ont que le niveau `T_COMP`, le dire en les prenant.
- **Worktree / branche** : `../ubumaths-wt-objectifs-tspe-equa-diff`, `feat/objectifs-tspe-equa-diff`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `31099b4b-89cc-4bb6-af7d-657a3c614333`, en brouillon, aucune classe
  liée, 26 séries, aucun objectif, aucun document, 20 points du programme (18 attendus, 2 approfondissements). `2032997d` est
  celui de la Terminale complémentaire (lot `tcomp-equa-diff`).
- Six sections, dont « Les exercices » (`3bd010c4`). Seule la série de préparation est rangée dans une section.
- Le logarithme et la trigonométrie sont vus avant ce chapitre ; les intégrales viennent après.

## Étape 1 : la liste (proposée le 2026-12-29, à valider)

**Trouver une primitive**

1. Vérifier si une fonction est une primitive d'une autre
2. Trouver une primitive d'une fonction à partir d'une autre primitive
3. Trouver les variations d'une primitive de f à partir de la courbe de f
4. Trouver une primitive d'un polynôme
5. Trouver une primitive d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
6. Trouver une primitive d'une fonction qui contient eˣ, sin x ou cos x
7. Trouver la primitive qui prend une valeur donnée

**Trouver une primitive d'une fonction composée**

8. Choisir la forme à reconnaître pour trouver une primitive
9. Trouver une primitive de la forme u′uⁿ ou u′/u²
10. Trouver une primitive de la forme u′/u ou u′/√u
11. Trouver une primitive de la forme u′eᵘ
12. Trouver une primitive de la forme u′ cos u ou u′ sin u

**Résoudre une équation différentielle**

13. Vérifier si une fonction est solution d'une équation différentielle
14. Résoudre une équation différentielle y′ = f
15. Résoudre une équation différentielle y′ = ay
16. Trouver la solution constante d'une équation différentielle y′ = ay + b
17. Résoudre une équation différentielle y′ = ay + b
18. Trouver la solution de y′ = ay + b qui vérifie une condition initiale

**Résoudre une équation y′ = ay + f**

19. Choisir la démarche pour résoudre une équation différentielle
20. Trouver une solution particulière de y′ = ay + f dont la forme est donnée
21. Trouver toutes les solutions de y′ = ay + f à partir d'une solution particulière
22. Trouver la solution de y′ = ay + f qui vérifie une condition initiale

**Courbes et problèmes**

23. Reconnaître l'allure de la courbe d'une solution de y′ = ay ou de y′ = ay + b
24. Retrouver une équation différentielle à partir de la courbe d'une solution
25. Traduire une situation par une équation différentielle
26. Exprimer en fonction du temps une grandeur qui vérifie une équation différentielle
27. Trouver une durée ou une valeur limite dans une évolution décrite par une équation différentielle

### Points du programme

| Objectifs | Points (TSPE-)     |
| --------- | ------------------ |
| 1, 3      | 462                |
| 2         | 602                |
| 4, 5, 7   | 463, 603, 467      |
| 6, 7      | 604, 605, 606, 467 |
| 8 à 12    | 468                |
| 13        | 461, 464, 466      |
| 14        | 461                |
| 15        | 464                |
| 16        | 469                |
| 17, 18    | 466, 607           |
| 19 à 22   | 470                |
| 23, 24    | 465                |
| 25 à 27   | 464, 466           |

- Attendus sans objectif : 471 (deux primitives diffèrent d'une constante) et 472 (résolution de y′ = ay), deux
  démonstrations ; les séries « Démonstrations » restent.
- Approfondissements, donc jamais objectifs : 473 (équation logistique, autres équations) et 474 (méthode d'Euler). Les séries
  « Algorithmes » et « Pour aller plus loin » restent.
- L'existence des primitives d'une fonction continue est admise : question de cours, sans objectif.
- 25 et 27 sont des ajouts : aucun point ne les demande, mais le programme lie ces équations à la modélisation. Le chapitre n'a
  qu'un modèle de problème (`2595443d`, niveau Tle complémentaires).
- 23 et 24 vont un peu au-delà de 465, qui ne cite que y′ = ay ; un modèle publié (`624bf511`) traite déjà y′ = ay + b.
