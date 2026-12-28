---
title: Objectifs de « Mesurer l'espace : le produit scalaire » (Tle spé)
date: 2026-12-28
status: en cours
---

# Objectifs du chapitre « Mesurer l'espace : le produit scalaire » (Tle spé)

## Reprendre ici

- **État** : étape 3, 71 brouillons en prod, migration de rangement `20261228212620` mergée (#4796), pas encore jouée.
  Étape 4 préparée : `scripts/objectifs/chapitres/T_SPE-produit-scalaire.json` (28 objectifs, 93 modèles, section
  « Les exercices »), les 7 séries « Applications » ôtées du JSON des séries.
- **Prochaine action** : `security-auditor` sans bloquant → `pnpm db:migrate` → vérifier en base 71 modèles rangés →
  adresses de relecture. Après la relecture : simuler `publier-lot` puis `creer-objectifs-chapitre`, PR.
- **En attente de David** : la relecture des 71 modèles dans `/dev/modeles`, puis leur publication (`publier-lot`).
- **Pièges** : `dcabc409`, `8767110f`, `4f056eb3`, `aaa16821`, `d6eebe08` servent aussi au chapitre « équations » : ne pas
  les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-produit-scalaire`, branche `feat/objectifs-tspe-produit-scalaire-fichier`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[vecteurs de l'espace](../archive/wip/objectifs-tspe-vecteurs-de-l-espace-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre : `88ac2990-d8e7-4651-b875-940a5a558737`, en brouillon, aucune classe liée, aucun document,
  25 séries, aucun objectif, 32 points du programme (28 attendus, 4 approfondissements).

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Calculer un produit scalaire**

1. Calculer un produit scalaire avec des longueurs et un angle
2. Calculer un produit scalaire sur une figure (cube, pavé, tétraèdre)
3. Calculer un produit scalaire avec les règles de calcul
4. Calculer la norme d'une somme ou d'une différence de vecteurs
5. Calculer un produit scalaire à partir de normes
6. Choisir l'expression du produit scalaire adaptée aux données

**Dans un repère orthonormé**

7. Dire si une base ou un repère de l'espace est orthonormé
8. Calculer un produit scalaire avec des coordonnées
9. Calculer la norme d'un vecteur avec ses coordonnées
10. Calculer la distance entre deux points avec leurs coordonnées

**Droites et plans orthogonaux**

11. Dire si deux vecteurs de l'espace sont orthogonaux
12. Trouver une coordonnée inconnue pour obtenir une orthogonalité
13. Dire si deux droites de l'espace sont orthogonales
14. Dire si une droite est orthogonale à un plan
15. Choisir la démarche pour démontrer une orthogonalité
16. Remettre dans l'ordre la démonstration d'une orthogonalité

**Vecteur normal et plans**

17. Dire si un vecteur est normal à un plan
18. Dire si un point appartient à un plan donné par un point et un vecteur normal
19. Dire si deux plans sont perpendiculaires
20. Reconnaître un ensemble de points de l'espace (plan médiateur, plan, sphère)

**Projeté orthogonal et distances**

21. Trouver le projeté orthogonal d'un point sur une droite ou sur un plan, dans un solide
22. Calculer la distance d'un point à une droite
23. Calculer la distance d'un point à un plan
24. Remettre dans l'ordre les étapes du calcul d'une distance

**Angles, longueurs, aires et volumes**

25. Calculer un angle dans l'espace
26. Calculer une longueur dans un solide
27. Calculer une aire ou un volume dans l'espace
28. Choisir la démarche pour calculer un angle, une longueur, une distance ou une aire

### Points du programme

| Objectifs | Points (TSPE-)               |
| --------- | ---------------------------- |
| 1 à 6     | 342, 347, 555, 556, 558      |
| 7 à 10    | 344, 345, 346, 557           |
| 11 à 16   | 343, 348, 352, 357, 559, 563 |
| 17 à 20   | 349, 351, 353, 358, 560      |
| 21 à 24   | 350, 356, 561, 562           |
| 25 à 28   | 354, 355, 625                |

Attendu sans objectif : 359, la démonstration « le projeté orthogonal est le point le plus proche », qui reste dans la
série Démonstrations. Approfondissements, donc jamais objectifs : 360, 361, 362, 564.

Laissés au chapitre « équations », où le BO les range : coordonnées d'un projeté orthogonal, équation d'un plan,
droites données par une représentation paramétrique.

## Étape 2 : les deux paquets

**Calculer un produit scalaire : validé par David le 2026-12-28.** 17 modèles à créer. Les modèles repris
ne servent qu'en Tle spé, dans ce chapitre.

1. Avec des longueurs et un angle
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : angle donné, aigu ou obtus ; vecteurs colinéaires, de même sens ou de sens contraires ; vecteurs
     qui ne partent pas du même point (l'angle n'est pas celui du triangle).
2. Sur une figure
   - M'entraîner, à créer : un modèle guidé (relation de Chasles).
   - Me tester, à créer : cube, arêtes et diagonales ; pavé droit, avec un milieu ; tétraèdre régulier.
3. Avec les règles de calcul
   - M'entraîner : `f42d3f90`, `49b2182f`.
   - Me tester, à créer : `u · (a v + b w)` ; `(a u + b v) · (c u + d v)`, avec les normes à élever au carré.
4. Norme d'une somme ou d'une différence
   - M'entraîner : `2af3814b`.
   - Me tester, à créer : norme de `u + v` ou de `u − v` ; norme de `a u + b v`.
5. À partir de normes
   - M'entraîner : `7c8bd127`.
   - Me tester, à créer : avec la norme de `u + v` ; avec celle de `u − v` ; avec les trois longueurs d'un triangle.
6. Choisir l'expression adaptée
   - M'entraîner : `a684cde0`.
   - Me tester, à créer, même question et mêmes quatre choix (coordonnées, normes, angle, relation de Chasles) : données
     sans figure ; dans un solide. Une seule expression doit utiliser directement les données.

**Dans un repère orthonormé : validé par David le 2026-12-28.** 11 modèles à créer.

7. Base ou repère orthonormé ou non
   - M'entraîner : `49fc94d2`.
   - Me tester, à créer, même question et mêmes choix : sur une figure (cube, pavé droit), où une arête peut ne pas mesurer
     1 et deux vecteurs ne pas être orthogonaux ; avec des coordonnées dans un repère orthonormé.
8. Produit scalaire avec des coordonnées
   - M'entraîner : `1277a5b6`.
   - Me tester, à créer : deux vecteurs donnés ; vecteurs entre des points ; combinaison linéaire de vecteurs.
9. Norme d'un vecteur
   - M'entraîner : `119b9148`.
   - Me tester, à créer : vecteur donné, avec des coordonnées négatives ; combinaison linéaire de deux vecteurs.
10. Distance entre deux points
    - M'entraîner : `62e446cb`, et un modèle neuf guidé.
    - Me tester, à créer : distance entre deux points ; nature d'un triangle par ses trois longueurs ; coordonnée
      inconnue d'un point à une distance donnée, avec ses deux solutions.

**Droites et plans orthogonaux : validé par David le 2026-12-28.** 15 modèles à créer.

11. Deux vecteurs orthogonaux ou non
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer, même question et mêmes choix : avec des coordonnées ; sur une figure.
12. Coordonnée inconnue pour obtenir une orthogonalité
    - M'entraîner : `294206b9`.
    - Me tester, à créer : l'inconnue dans les deux vecteurs ; un triangle à rendre rectangle en un sommet donné.
13. Deux droites orthogonales ou non
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer, même question et mêmes trois choix (perpendiculaires ; orthogonales mais non sécantes ; pas
      orthogonales) : sur une figure ; avec des coordonnées.
14. Droite orthogonale à un plan ou non
    - M'entraîner : `ea68e63e`, `3a324bb5`.
    - Me tester, à créer, même question et mêmes choix : sur une figure ; avec des coordonnées, dont le cas où la droite
      n'est orthogonale qu'à un seul des deux vecteurs du plan.
15. Choisir la démarche
    - M'entraîner : `6d817132`.
    - Me tester, à créer, mêmes quatre choix partout (un produit scalaire nul ; deux produits scalaires nuls ; une droite
      orthogonale à un plan qui contient l'autre ; deux vecteurs colinéaires) : deux droites ; une droite et un plan.
16. Démonstration à remettre dans l'ordre
    - M'entraîner, à créer : un modèle avec coup de pouce.
    - Me tester, à créer, sur une figure : droite orthogonale à un plan ; deux droites orthogonales en passant par un plan.

`dcabc409` n'est dans aucun paquet : une de ses deux variations utilise des représentations paramétriques (chapitre
« équations »). `23644a9c` (équation d'un plan) : de même. `f727b567` reste dans la série Cours.

**Vecteur normal et plans : validé par David le 2026-12-28.** 10 modèles à créer.

17. Vecteur normal à un plan ou non
    - M'entraîner : `7d44b657`.
    - Me tester, à créer : avec des coordonnées, plan donné par trois points ; sur une figure, « coche tous les vecteurs
      normaux au plan ».
18. Point d'un plan donné par un point et un vecteur normal
    - M'entraîner : `6630dddb`.
    - Me tester, à créer, même question et mêmes choix : avec des coordonnées ; sur une figure.
19. Deux plans perpendiculaires ou non
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer, même question et mêmes trois choix (perpendiculaires ; parallèles ; sécants mais pas
      perpendiculaires) : avec les vecteurs normaux ; sur une figure.
20. Reconnaître un ensemble de points
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer, même question et mêmes choix (plan médiateur de [AB] ; plan passant par A et normal à AB ;
      sphère de centre A ; sphère de diamètre [AB]) : condition sur des distances ; condition sur un produit scalaire.

Dans aucun paquet : `536db399` et `8767110f` demandent des équations de plans (chapitre « équations ») ; `f81bbacb`
commence par une question de cours, il reste dans les séries.

**Projeté orthogonal et distances : validé par David le 2026-12-28.** 9 modèles à créer.

21. Projeté orthogonal dans un solide
    - M'entraîner : `952dbc31`.
    - Me tester, à créer : sur un plan ; sur une droite.
22. Distance d'un point à une droite
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer : avec des coordonnées, droite donnée par un point et un vecteur directeur ; dans un solide.
23. Distance d'un point à un plan
    - M'entraîner : `2cd0196f`.
    - Me tester, à créer : avec des coordonnées, plan donné par un point et un vecteur normal ; dans un solide.
24. Étapes du calcul d'une distance à remettre dans l'ordre
    - M'entraîner : `fa5d969f`.
    - Me tester, à créer, avec des données chiffrées : distance à une droite ; distance à un plan.

Dans aucun paquet : `4f056eb3` (une variation avec une représentation paramétrique) et `31b49cdf` (équation d'un plan),
chapitre « équations ».

**Angles, longueurs, aires et volumes : validé par David le 2026-12-28.** 9 modèles à créer.

25. Angle dans l'espace
    - M'entraîner : `ca36b9c4`.
    - Me tester, à créer : avec les coordonnées de trois points, angle aigu ou obtus ; dans un solide.
26. Longueur dans un solide
    - M'entraîner : `2edf8213`.
    - Me tester, à créer : pavé droit, avec un milieu ; tétraèdre dont on connaît deux arêtes et leur angle.
27. Aire ou volume
    - M'entraîner : `8cde36ca`.
    - Me tester, à créer : aire d'un triangle rectangle, sans dire en quel sommet ; aire d'un triangle quelconque ;
      volume d'un tétraèdre dont une arête est orthogonale à une face.
28. Choisir la démarche
    - M'entraîner : `4c1ddaa2`.
    - Me tester, à créer, mêmes quatre choix partout (cosinus par le produit scalaire ; développer le carré d'une norme ;
      chercher un projeté orthogonal ; vérifier un angle droit par un produit scalaire nul) : angle ou longueur ;
      distance ou aire.

Dans aucun paquet : `aaa16821`, une de ses trois variations donne l'équation d'un plan (chapitre « équations »).

**Total : 71 modèles à créer** (17, 11, 15, 10, 9, 9).

## Étape 3 : les 71 modèles (2026-12-28)

Générateurs `docs/wip/questions/objectifs-tspe-prodscal-<groupe>.py`, briques dans `objectifs_prodscal_commun.py`,
contrôles par `controler-prodscal.sh <groupe>`. Dossiers `scripts/questions/tspe-objectifs-produit-scalaire-<groupe>/` :
calculer (17), repere (11), orthogonalite (15), normal (10), distances (9), grandeurs (9).

- Specs vertes, 0 refus en simulation, 0 débordement sur téléphone, essai réel : 71 réponses justes acceptées, 71
  fausses refusées.
- Vu à l'écran seulement, specs vertes : `\timesm` (espace oubliée devant une lettre), `centre BDG` (le bloc solide ne
  prend que le centre d'une face), un projeté nommé H dans un cube qui a déjà un sommet H, une étape à ranger qui
  pouvait se placer à plusieurs endroits.

## Étape 5 : les séries en double (accord de David, 2026-12-28)

À retirer du modèle de chapitre après l'écriture des objectifs : les 7 séries « Applications ». Leurs 5 questions hors
objectifs (`f727b567`, `dcabc409`, `f81bbacb`, `8767110f`, `4f056eb3`) restent dans les Bilans. Les 18 autres séries restent.
