---
title: Objectifs de « De la figure aux calculs » (Tle spé)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « De la figure aux calculs : représenter les objets de l'espace par des équations » (Tle spé)

## Reprendre ici

- **État** : liste de 28 objectifs validée.
- **Prochaine action** : étape 2, les paquets groupe par groupe.
- **En attente de David** : la validation des paquets du premier groupe.
- **Pièges** : l'intersection de deux plans, le vecteur orthogonal à deux vecteurs et les sphères sont des
  approfondissements, jamais des objectifs. `dcabc409`, `8767110f`, `4f056eb3`, `aaa16821`, `d6eebe08` servent aussi au
  chapitre du produit scalaire : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-equations-espace`, branche `feat/objectifs-tspe-equations-espace`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[produit scalaire](../archive/wip/objectifs-tspe-produit-scalaire-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `fa1c9ed9-0d46-4eea-858d-5b478e9a4296`, en brouillon, aucune classe liée, aucun document,
  20 séries (dont 6 « Applications »), aucun objectif.
- 19 points du programme : 15 attendus, 4 approfondissements.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Droites et représentations paramétriques**

1. Écrire une représentation paramétrique d'une droite
2. Donner un point et un vecteur directeur d'une droite donnée par une représentation paramétrique
3. Dire si un point appartient à une droite donnée par une représentation paramétrique
4. Dire si deux représentations paramétriques décrivent la même droite

**Plans et équations cartésiennes**

5. Donner un vecteur normal à un plan donné par une équation
6. Écrire une équation d'un plan avec un point et un vecteur normal
7. Écrire une équation d'un plan parallèle à un plan, orthogonal à une droite ou médiateur d'un segment
8. Dire si un point appartient à un plan donné par une équation
9. Reconnaître l'ensemble des points décrit par une équation
10. Choisir la démarche pour représenter une droite ou un plan

**Systèmes d'équations**

11. Écrire le système qui traduit un problème de géométrie dans l'espace
12. Dire si trois vecteurs forment une base, avec leurs coordonnées
13. Calculer les coordonnées d'un vecteur dans une base
14. Interpréter géométriquement les solutions d'un système

**Positions relatives et intersections**

15. Trouver la position relative de deux droites données par des représentations paramétriques
16. Calculer les coordonnées du point d'intersection de deux droites
17. Trouver la position relative d'une droite et d'un plan donné par une équation
18. Calculer les coordonnées du point d'intersection d'une droite et d'un plan
19. Trouver la position relative de deux plans donnés par des équations
20. Choisir la démarche pour étudier une position relative ou une intersection

**Orthogonalité, projetés et distances**

21. Dire si deux droites données par des représentations paramétriques sont orthogonales
22. Dire si une droite est orthogonale à un plan donné par une équation
23. Dire si deux plans donnés par des équations sont perpendiculaires
24. Écrire une représentation paramétrique d'une droite orthogonale à un plan
25. Calculer les coordonnées du projeté orthogonal d'un point sur un plan
26. Calculer les coordonnées du projeté orthogonal d'un point sur une droite
27. Calculer la distance d'un point à un plan donné par une équation
28. Remettre dans l'ordre les étapes du calcul d'un projeté orthogonal

### Points du programme

| Objectifs | Points (TSPE-)          |
| --------- | ----------------------- |
| 1 à 4     | 363, 365, 366           |
| 5 à 10    | 364, 367, 368, 565      |
| 11 à 14   | 371, 372, 566, 567, 568 |
| 15 à 20   | 372, 567, 568           |
| 21 à 28   | 365, 369, 370, 567      |

Attendu sans objectif : 373, la démonstration de l'équation d'un plan, qui reste dans la série Démonstrations.
Approfondissements, donc jamais objectifs : 374, 375, 376, 377.

L'alignement, la colinéarité et la coplanarité ont déjà leurs objectifs au chapitre des vecteurs (7, 8, 11, 12), avec des
coordonnées ; ici, ils n'apparaissent que comme systèmes à écrire (11). L'objectif 12 est la méthode par système que ce
chapitre-là avait laissée à celui-ci.

## Étape 2 : les deux paquets

**Droites et représentations paramétriques : proposé le 2026-12-29, à valider.** 9 modèles à créer. Les modèles repris ne
servent qu'en Tle spé, dans ce chapitre.

1. Écrire une représentation paramétrique
   - M'entraîner : `6c2e48c3`.
   - Me tester, à créer : un point et un vecteur directeur, dont une coordonnée nulle ; deux points ; un point et une
     droite parallèle donnée par une représentation paramétrique.
2. Donner un point et un vecteur directeur
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : donner un point et un vecteur directeur, avec une coordonnée constante ou sans terme constant ;
     « coche tous les vecteurs directeurs de la droite ».
3. Point d'une droite ou non
   - M'entraîner : `33be404b`.
   - Me tester, à créer : un modèle, dont le cas où une seule des trois équations échoue.
4. Même droite ou non
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : un modèle à trois choix (la même droite ; deux droites strictement parallèles ; deux droites de
     directions différentes).

`33be404b` a deux variations sur cinq qui relèvent de l'objectif 2 ; il n'est pas découpé. `0003deae` (vecteur directeur
de (AB)) n'est dans aucun paquet. `bc200726` attend l'objectif 10.
