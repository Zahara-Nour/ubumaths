---
title: Objectifs du chapitre « Calcul intégral » (Tle spé)
date: 2026-12-29
status: étape 1, liste proposée
---

# Objectifs du chapitre « Mesurer une aire, mesurer une variation : le calcul intégral » (Tle spé)

## Reprendre ici

- **État** : relevé en prod fait, liste de 32 objectifs en sept groupes proposée le 2026-12-29, pas encore validée.
- **Prochaine action** : après validation de la liste, proposer les deux paquets, groupe par groupe (étape 2).
- **En attente de David** : la validation de la liste.
- **Pièges** : beaucoup de modèles servent aussi à la Terminale complémentaire (lot `tcomp-integration`), ne pas les modifier
  sur place ; `2c643669`, `2bab4895`, `cbf68747`, `caa5cd6f` et `ef513335` n'ont que le niveau `T_COMP`.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-integrales`, branche `feat/objectifs-tspe-integrales`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `4ecf0a50-e202-435a-8f9a-262997142fb0`, en brouillon, aucune classe
  liée, 36 séries, aucun objectif, aucun document. `9fc8063d` est celui de la Terminale complémentaire.
- 30 points du programme : 23 attendus, 7 approfondissements.
- Six sections, dont « Les exercices » (`e9e5ebbd`). Seules les deux séries de préparation sont rangées dans une section.
- Les primitives, formes composées comprises, ont leurs objectifs dans le chapitre des équations différentielles, vu avant.

## Étape 1 : la liste (proposée le 2026-12-29, à valider)

**Intégrale et aire**

1. Calculer une intégrale à partir de l'aire d'une figure simple
2. Calculer une intégrale à partir d'aires quand la fonction change de signe
3. Estimer graphiquement une intégrale
4. Trouver le signe d'une intégrale

**Calculer une intégrale avec une primitive**

5. Calculer l'intégrale d'un polynôme
6. Calculer l'intégrale d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
7. Calculer l'intégrale d'une fonction qui contient eˣ, sin x ou cos x
8. Calculer l'intégrale d'une fonction composée, comme u′eᵘ ou u′/u

**Propriétés de l'intégrale**

9. Calculer l'intégrale d'une somme de fonctions à partir d'intégrales connues
10. Calculer une intégrale à partir d'intégrales de la même fonction sur d'autres intervalles
11. Trouver la dérivée d'une fonction définie par une intégrale
12. Trouver les variations d'une fonction définie par une intégrale

**Intégrer un produit**

13. Choisir entre une primitive directe et une intégration par parties
14. Choisir u et v′ pour une intégration par parties
15. Calculer l'intégrale d'un produit comme xeˣ ou x cos x
16. Calculer l'intégrale d'une fonction qui contient ln x

**Inégalités et suites d'intégrales**

17. Comparer deux intégrales
18. Encadrer une intégrale à partir d'un encadrement de la fonction
19. Majorer ou minorer une intégrale à l'aide d'une autre fonction
20. Trouver le sens de variation d'une suite d'intégrales
21. Trouver la limite d'une suite d'intégrales
22. Trouver une relation de récurrence entre deux intégrales d'une suite
23. Calculer un terme d'une suite d'intégrales à partir d'une relation de récurrence

**Calculer une aire**

24. Écrire une aire à l'aide d'intégrales
25. Calculer l'aire entre une courbe et l'axe des abscisses
26. Calculer l'aire entre deux courbes dont la position relative est connue
27. Calculer l'aire entre deux courbes dont il faut trouver la position relative

**Valeur moyenne et problèmes**

28. Calculer la valeur moyenne d'une fonction
29. Estimer graphiquement une valeur moyenne
30. Encadrer une valeur moyenne
31. Calculer une grandeur à l'aide d'une intégrale dans une situation concrète
32. Calculer une grandeur moyenne dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-) |
| --------- | -------------- |
| 1         | 475            |
| 2         | 479            |
| 3         | 485            |
| 4, 17     | 481            |
| 5 à 8     | 477, 487       |
| 9         | 480            |
| 10        | 482            |
| 11, 12    | 476            |
| 13 à 16   | 484, 488       |
| 18        | 608            |
| 19        | 489            |
| 20 à 23   | 491            |
| 24, 25    | 475, 479       |
| 26, 27    | 490            |
| 28        | 483            |
| 29        | 486            |
| 30        | 609            |
| 31        | 492            |
| 32        | 493            |

- Attendus sans objectif : 478 (existence de primitives), un théorème, donc une question de cours ; 494 et 495, deux
  démonstrations, dont les séries restent.
- Approfondissements, donc jamais objectifs : 496 (suites adjacentes), 497 (encadrement de Hₙ), 498, 610, 611 (rectangles,
  milieux, trapèzes), 499 (Monte-Carlo), 500 (Brouncker). Leurs séries restent.
- Sans modèle publié qui les travaille directement : 22 et 27. Le 21 n'a qu'une question de méthode.
