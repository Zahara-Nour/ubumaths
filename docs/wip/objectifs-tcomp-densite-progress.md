---
title: Objectifs de « Modéliser une durée aléatoire : les lois à densité » (Tle complémentaire)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Modéliser une durée aléatoire : les lois à densité » (Tle complémentaire)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : relevé en prod fait ; liste de 27 objectifs proposée, pas encore validée.
- **Prochaine action** : étape 2, les deux paquets du premier groupe, une fois la liste validée.
- **En attente de David** : valider la liste (étape 1).
- **Pièges** : `2bf630e5`, `b107cbf1`, `c1e35c06` servent aussi à d'autres niveaux : ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-densite`, branche `feat/objectifs-tcomp-densite`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[loi géométrique, Tle complémentaire](objectifs-tcomp-geometrique-progress.md).

## Relevé en prod (2026-12-31, lecture seule)

- Un seul modèle de chapitre sur ce sujet, d'après les titres : `f8f6c2af-766d-4805-ac63-9feb46d737a5`, en brouillon, aucune
  classe liée, aucun document, aucune fiche, aucun objectif.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 18 points du programme : 16 attendus, 2 approfondissements (algorithmes TCOMP-317 et 318).
- 20 séries : [`T_COMP-densite.json`](../../scripts/series/chapitres/T_COMP-densite.json).
- 28 modèles publiés rangés sous les notions du chapitre, tous de Tle complémentaire.

## Étape 1 : la liste (proposée le 2026-12-31, à valider)

**Densité et probabilités**

1. Dire si une grandeur aléatoire se modélise par une loi à densité ou par une loi discrète
2. Dire si une fonction est une densité de probabilité
3. Trouver le nombre k pour lequel une fonction est une densité de probabilité
4. Calculer une probabilité comme une aire sur un graphique
5. Calculer une probabilité à partir de la formule de la densité

**Fonction de répartition, espérance et variance**

6. Calculer une probabilité à partir de la fonction de répartition
7. Trouver l'expression de la fonction de répartition à partir de la densité
8. Écrire l'espérance ou la variance d'une loi à densité sous forme d'intégrale
9. Calculer l'espérance d'une loi à densité

**Loi uniforme**

10. Donner la densité d'une loi uniforme sur [a ; b]
11. Donner la fonction de répartition d'une loi uniforme sur [a ; b]
12. Calculer une probabilité avec une loi uniforme sur [a ; b]
13. Calculer l'espérance d'une loi uniforme sur [a ; b]
14. Calculer la variance et l'écart type d'une loi uniforme sur [a ; b]
15. Résoudre un problème concret avec une loi uniforme (temps d'attente, retard)

**Loi exponentielle**

16. Trouver le paramètre d'une loi exponentielle à partir de sa densité ou de sa courbe
17. Donner la densité et la fonction de répartition d'une loi exponentielle
18. Calculer P(X ≤ t) avec une loi exponentielle
19. Calculer P(X > t) avec une loi exponentielle
20. Calculer P(a ≤ X ≤ b) avec une loi exponentielle
21. Calculer une durée moyenne avec une loi exponentielle
22. Retrouver le paramètre d'une loi exponentielle quand on connait la durée moyenne

**Durées de vie et absence de mémoire**

23. Retrouver le paramètre d'une loi exponentielle quand on connait une probabilité
24. Trouver la durée au bout de laquelle une probabilité atteint une valeur donnée (demi-vie, durée médiane)
25. Calculer la probabilité de durer encore, quand on sait que l'appareil fonctionne déjà depuis un certain temps
26. Choisir entre une loi uniforme, une loi exponentielle ou aucune des deux
27. Résoudre un problème concret de durée de vie avec une loi exponentielle

### Points du programme et objectifs

| Points         | Objectifs              |
| -------------- | ---------------------- |
| TCOMP-308      | 1                      |
| TCOMP-314      | 2, 3                   |
| TCOMP-370      | 4                      |
| TCOMP-315      | 5, 12, 15, 18 à 20, 27 |
| TCOMP-309      | 6, 7                   |
| TCOMP-310, 371 | 8                      |
| TCOMP-316      | 9                      |
| TCOMP-311      | 10, 26                 |
| TCOMP-372      | 11                     |
| TCOMP-373      | 13                     |
| TCOMP-374      | 14                     |
| TCOMP-312      | 16, 17, 23, 26         |
| TCOMP-375      | 17 à 20, 24            |
| TCOMP-376      | 21, 22                 |
| TCOMP-313      | 25                     |

Les 16 points attendus ont chacun au moins un objectif. Sans objectif :

- les simulations avec `random()` (TCOMP-317, 318) : approfondissements ; leurs séries restent ;
- le calcul de la variance d'une loi à densité quelconque : le BO demande son écriture en intégrale (objectif 8) et ne demande de
  calculer que l'espérance (déjà tranché ainsi pour les séries, 2026-12-15).
