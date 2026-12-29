---
title: Objectifs de « Calculer pour démontrer : la géométrie repérée » (1re spé)
date: 2026-12-29
status: étape 1 validée, étape 2 en cours
---

# Objectifs du chapitre « Calculer pour démontrer : la géométrie repérée » (1re spé)

## Reprendre ici

- **État** : relevé en prod fait ; liste de 22 objectifs validée par David le 2026-12-29.
- **Prochaine action** : les deux paquets de chaque objectif, groupe par groupe (étape 2).
- **En attente de David** : valider les paquets du premier groupe.
- **Pièges** : l'intersection d'un cercle ou d'une parabole avec une droite parallèle à un axe, et les points
  équidistants d'un axe et d'un point, sont des approfondissements, jamais des objectifs. `64f54fc1` sert aussi en 2de.
- **Worktree** : `../ubumaths-wt-objectifs-1spe-geometrie-reperee`, branche `feat/objectifs-1spe-geometrie-reperee`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[équations dans l'espace (Tle spé)](../archive/wip/objectifs-tspe-equations-espace-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `aa4c302c-bfd1-4ba3-b970-f155074f486f`, en brouillon, aucune classe liée, 16 séries, dont
  3 « Applications » (`b76665b7`, `9b1bd5da`, `9d168495`).
- 14 points du programme : 11 attendus, 3 approfondissements.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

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

## Étape 2 : les deux paquets

`71d10661`, `e710f32f` et `ecb6c280` servent aussi en Tle spé : ne pas les découper sur place.

**Vecteur normal et équations de droites : proposé le 2026-12-29, à valider.** 13 modèles à créer.

1. Donner un vecteur normal
   - M'entraîner : `71d10661`.
   - Me tester, à créer : équation cartésienne, avec une variable absente ou des termes des deux côtés ; équation
     réduite ; « coche tous les vecteurs normaux à la droite », vecteurs directeurs parmi les choix.
2. Droites perpendiculaires ou non
   - M'entraîner, à créer : un modèle guidé (les deux vecteurs normaux, leur produit scalaire, la conclusion).
   - Me tester, à créer, mêmes trois choix partout (perpendiculaires ; parallèles ; sécantes, mais pas
     perpendiculaires) : deux équations cartésiennes ; deux équations réduites, ou une de chaque.
3. Équation avec un point et un vecteur normal
   - M'entraîner : `03e2dd42`, `e710f32f`.
   - Me tester, à créer : un modèle, dont le cas d'une coordonnée nulle.
4. Perpendiculaire passant par un point
   - M'entraîner : `518f7f0b`.
   - Me tester, à créer : droite donnée par une équation cartésienne ; par une équation réduite ; par deux points.
5. Médiatrice ou hauteur
   - M'entraîner : `c2add21a`, `81811b59`.
   - Me tester, à créer, sans figure : médiatrice, dont « l'ensemble des points M tels que MA = MB » ; hauteur.
6. Choisir un point et un vecteur normal
   - M'entraîner : `9901905a`.
   - Me tester, à créer, mêmes quatre choix partout (vecteur AB et A ; vecteur AB et C ; vecteur AB et le milieu de
     [AB] ; vecteur BC et A) : un modèle, où l'on demande une médiatrice, une hauteur, une perpendiculaire ou une tangente.

`ecb6c280` n'est dans aucun paquet : question de cours, elle reste dans la série Cours.
