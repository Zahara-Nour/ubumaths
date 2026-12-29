---
title: Objectifs de « Calculer pour démontrer : la géométrie repérée » (1re spé)
date: 2026-12-29
status: étape 1, liste proposée, en attente de validation
---

# Objectifs du chapitre « Calculer pour démontrer : la géométrie repérée » (1re spé)

## Reprendre ici

- **État** : relevé en prod fait ; liste de 22 objectifs proposée, pas encore validée.
- **Prochaine action** : après la validation de la liste, les deux paquets du premier groupe (étape 2).
- **En attente de David** : valider la liste ci-dessous (étape 1).
- **Pièges** : l'intersection d'un cercle ou d'une parabole avec une droite parallèle à un axe, et les points
  équidistants d'un axe et d'un point, sont des approfondissements, jamais des objectifs. `64f54fc1` sert aussi en 2de.
- **Worktree** : `../ubumaths-wt-objectifs-1spe-geometrie-reperee`, branche `feat/objectifs-1spe-geometrie-reperee`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[équations dans l'espace (Tle spé)](../archive/wip/objectifs-tspe-equations-espace-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `aa4c302c-bfd1-4ba3-b970-f155074f486f`, en brouillon, aucune classe liée, 16 séries, dont
  3 « Applications » (`b76665b7`, `9b1bd5da`, `9d168495`).
- 14 points du programme : 11 attendus, 3 approfondissements.

## Étape 1 : la liste (proposée le 2026-12-29, à valider)

**Vecteur normal et équations de droites**

1. Donner un vecteur normal à une droite
2. Dire si deux droites données par leurs équations sont perpendiculaires
3. Écrire une équation d'une droite avec un point et un vecteur normal
4. Écrire une équation de la perpendiculaire à une droite passant par un point
5. Écrire une équation d'une médiatrice ou d'une hauteur
6. Choisir un point et un vecteur normal pour écrire une équation de droite

**Projeté orthogonal et distance**

7. Dire si un point est le projeté orthogonal d'un autre sur une droite
8. Calculer les coordonnées du projeté orthogonal d'un point sur une droite
9. Calculer la distance d'un point à une droite
10. Calculer les coordonnées du symétrique d'un point par rapport à une droite

**Équations de cercles**

11. Écrire une équation d'un cercle avec son centre et son rayon
12. Écrire une équation d'un cercle avec son centre et un point, ou avec un diamètre
13. Lire le centre et le rayon d'un cercle sur son équation
14. Trouver le centre et le rayon d'un cercle à partir de son équation développée
15. Dire si une équation est celle d'un cercle, d'un point ou de l'ensemble vide
16. Dire si un point est sur un cercle, à l'intérieur ou à l'extérieur
17. Écrire une équation de la tangente à un cercle en un point

**Étudier une figure dans un repère**

18. Choisir un repère adapté à une figure
19. Donner les coordonnées des points d'une figure dans un repère choisi
20. Trouver la nature d'un triangle ou d'un quadrilatère avec des coordonnées
21. Résoudre un problème concret à l'aide d'un repère
22. Résoudre un problème qui enchaîne droites, projeté orthogonal et cercle

### Points du programme

| Objectifs | Points (1SPE-)          |
| --------- | ----------------------- |
| 1 à 6     | 327, 330, 417           |
| 7 à 10    | 328, 331                |
| 11 à 17   | 329, 332, 333, 418, 419 |
| 18 à 22   | 437                     |

Tous les points attendus sont couverts. Approfondissements, donc jamais objectifs : 334, 335, 420.

Le programme ne nomme ni le symétrique (10) ni la tangente à un cercle (17) : ce sont des usages du projeté et du
vecteur normal. La tangente a déjà des modèles dans le chapitre (`9901905a` v4, `c244ebc1`), le symétrique aucun.
