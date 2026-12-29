---
title: Objectifs de « Calculer angles et longueurs dans tout triangle : le produit scalaire » (1re spé)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Calculer angles et longueurs dans tout triangle : le produit scalaire » (1re spé)

## Reprendre ici

- **État** : 61 brouillons créés et rangés en prod (#4829, #4830, migration `20261229132202` appliquée). Fichier des 27
  objectifs généré (`scripts/objectifs/chapitres/1_SPE-produit-scalaire.json`, 93 modèles) : simulation refusée
  seulement parce que les 61 modèles ne sont pas publiés.
- **Prochaine action** : corriger d'après la relecture ; simuler `publier-lot.ts` pour les 6 dossiers, David publie ; PR du
  fichier des objectifs ; puis étape 5 (`seriesRemplacees` est vide : proposer les 8 séries Applications).
- **En attente de David** : relire les 61 brouillons (adresses en fin de journal) ; valider la section « Les exercices ».
- **Pièges** : les chapitres voisins « géométrie repérée » (1re spé) et « produit scalaire » (Tle spé) ont leurs
  propres modèles : vérifier où sert un modèle avant de le reprendre ou de le modifier.
- **Worktree** : `../ubumaths-wt-objectifs-1spe-produit-scalaire`, branche
  `feat/objectifs-1spe-produit-scalaire-fichier`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[produit scalaire de Tle spé](../archive/wip/objectifs-tspe-produit-scalaire-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `62cbc583-86ab-46a9-8d85-83194574a28c`, en brouillon, aucune classe liée, 27 séries,
  23 points du programme (20 attendus, 3 approfondissements).
- Séries : 8 Applications, 7 Cours, 3 Méthodes, 2 Démonstrations, 2 Problèmes (dont « Pour aller plus loin »), 3 Bilans,
  2 Préparation.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Calculer un produit scalaire**

1. Calculer un produit scalaire avec un projeté orthogonal
2. Calculer un produit scalaire avec des longueurs et un angle
3. Calculer un produit scalaire sur un quadrillage
4. Calculer un produit scalaire dans une figure usuelle (carré, rectangle, triangle équilatéral, parallélogramme)
5. Donner le signe d'un produit scalaire
6. Choisir l'expression du produit scalaire adaptée aux données

**Règles de calcul et normes**

7. Calculer un produit scalaire avec les règles de calcul
8. Calculer la norme d'une somme ou d'une différence de vecteurs
9. Calculer un produit scalaire à partir de normes

**Dans une base orthonormée**

10. Calculer un produit scalaire avec des coordonnées
11. Calculer la norme d'un vecteur avec ses coordonnées
12. Trouver les coordonnées d'un vecteur à partir de produits scalaires

**Orthogonalité**

13. Dire si deux vecteurs sont orthogonaux
14. Trouver une coordonnée inconnue pour obtenir une orthogonalité
15. Dire si deux droites sont perpendiculaires
16. Dire si un triangle est rectangle, et en quel sommet
17. Remettre dans l'ordre la démonstration d'une orthogonalité

**Angles, longueurs et aires**

18. Calculer une longueur dans un triangle quelconque
19. Calculer un angle dans un triangle dont on connaît les trois côtés
20. Calculer un angle avec des coordonnées
21. Calculer l'aire d'un triangle
22. Choisir la formule pour calculer une longueur ou un angle

**Ensembles de points et problèmes**

23. Calculer MA·MB à l'aide du milieu de [AB]
24. Trouver l'ensemble des points M tels que MA·MB = 0
25. Trouver l'ensemble des points M tels que MA·MB = k
26. Calculer le travail d'une force
27. Résoudre un problème concret de longueur ou d'angle

### Points du programme

| Objectifs | Points (1SPE-)          |
| --------- | ----------------------- |
| 1 à 6     | 310, 412, 321           |
| 7 à 9     | 312, 413, 315, 416, 321 |
| 10 à 12   | 313, 414, 314           |
| 13 à 17   | 311, 415, 318           |
| 18 à 22   | 316, 319, 320           |
| 23 à 27   | 317, 436                |

Attendus sans objectif : 322 et 323, les deux démonstrations (Al-Kashi, ensemble MA·MB = 0), qui restent dans les séries
Démonstrations. Approfondissements, donc jamais objectifs : 324 (loi des sinus), 325 (hauteurs), 326 (médianes).

Laissés au chapitre « géométrie repérée » : vecteur normal, projeté orthogonal par les coordonnées, équation de cercle.

## Étape 2 : les deux paquets

**Calculer un produit scalaire : validé par David le 2026-12-29.** 16 modèles à créer. Tous les modèles
repris sont publiés et de niveau 1re spé ; `ba8ae428` sert aussi à une série Préparation de Tle spé : ne pas le modifier.

1. Avec un projeté orthogonal
   - M'entraîner : `9c7f7ef0`, `b4a813ae`.
   - Me tester, à créer : projeté du même côté ; projeté de l'autre côté (résultat négatif) ; vecteurs qui ne partent pas
     du même point.
2. Avec des longueurs et un angle
   - M'entraîner : `ba8ae428`, `f114cc04`.
   - Me tester, à créer : angle aigu ou obtus, en degrés ou en radians ; vecteurs colinéaires, de même sens ou de sens
     contraires ; vecteurs qui ne partent pas du même point.
3. Sur un quadrillage
   - M'entraîner : `e25be0a4`.
   - Me tester, à créer : un des vecteurs suit les lignes ; les deux vecteurs sont obliques.
4. Dans une figure usuelle
   - M'entraîner : `b73923a1`.
   - Me tester, à créer : carré ou rectangle ; triangle équilatéral ; parallélogramme ou losange.
5. Signe d'un produit scalaire
   - M'entraîner : `2459c177` ; à créer : un modèle sur une figure, avec coup de pouce.
   - Me tester, à créer, mêmes choix (positif, négatif, nul) : sur une figure ; sans figure (angle ou place du projeté).
6. Choisir l'expression adaptée
   - M'entraîner : `99cc647a`.
   - Me tester, à créer, même question et mêmes quatre choix (projeté, normes et angle, coordonnées, normes seules) :
     données sans figure ; données lues sur une figure.

**Règles de calcul et normes : validé par David le 2026-12-29.** 8 modèles à créer. `d520539a` et `74363137`
servent aussi à une série Préparation de Tle spé : ne pas les modifier.

Validé en même temps, pour tout le chapitre (groupe 1 compris) : les modèles neufs de « Me tester » servent aussi à
« M'entraîner » et portent un coup de pouce, comme en trigonométrie de Tle spé ; les modèles publiés qui n'en ont pas
restent ainsi.

7. Avec les règles de calcul
   - M'entraîner : `d520539a`, `6ba40e95`.
   - Me tester, à créer : `u · (a v + b w)` ; `(a u + b v) · (c u + d v)` ; dans une figure, avec la relation de Chasles.
8. Norme d'une somme ou d'une différence
   - M'entraîner : `74363137`.
   - Me tester, à créer : norme de `u + v` ou de `u − v` ; norme de `a u + b v`.
9. À partir de normes
   - M'entraîner : `d787d8c0`, `affe59f7`.
   - Me tester, à créer : avec la norme de `u + v` ; avec celle de `u − v` ; avec les trois longueurs d'un triangle.

Écartés : `1608d73f` et `1ef71e63` (développements), qui mélangent une question de cours et la recherche d'une norme.

**Dans une base orthonormée : validé par David le 2026-12-29.** 7 modèles à créer. `fe407c88` sert aussi à une
série Préparation de Tle spé : ne pas le modifier.

10. Produit scalaire avec des coordonnées
    - M'entraîner : `fe407c88`.
    - Me tester, à créer : deux vecteurs donnés ; vecteurs entre des points ; coordonnées lues sur une figure.
11. Norme d'un vecteur
    - M'entraîner : `8bc17308`.
    - Me tester, à créer : vecteur donné, avec des coordonnées négatives ; vecteur entre deux points.
12. Coordonnées à partir de produits scalaires
    - M'entraîner : `d43747e1`.
    - Me tester, à créer : produits scalaires avec `i` et `j` ; produits scalaires avec un multiple ou une somme de `i` et `j`.

Écarté : `cf08f061` (norme d'un vecteur), modèle de 2de, déjà dans la série Préparation du chapitre.

**Orthogonalité : validé par David le 2026-12-29.** 11 modèles à créer. `f2cc01fc` sert aussi à une série
Préparation de Tle spé : ne pas le modifier.

13. Dire si deux vecteurs sont orthogonaux
    - M'entraîner : `f2cc01fc`.
    - Me tester, à créer, calculer le produit scalaire puis conclure : avec des coordonnées ; sans repère, avec des normes.
14. Trouver une coordonnée inconnue
    - M'entraîner : `2bfbf2fc`.
    - Me tester, à créer : l'inconnue dans un seul vecteur ; dans les deux vecteurs ; dans les coordonnées d'un point.
15. Dire si deux droites sont perpendiculaires
    - M'entraîner : `042b5afc`, `6058963e`.
    - Me tester, à créer : avec les coordonnées de quatre points ; dans une figure sans repère (carré, rectangle).
16. Dire si un triangle est rectangle, et en quel sommet
    - M'entraîner, à créer : un modèle pas à pas.
    - Me tester, à créer : un seul modèle, mêmes choix (rectangle en A, en B, en C, non rectangle).
17. Remettre dans l'ordre la démonstration d'une orthogonalité
    - M'entraîner : `31af88ed`.
    - Me tester, à créer : avec des coordonnées ; avec la relation de Chasles.

**Angles, longueurs et aires : validé par David le 2026-12-29.** 9 modèles à créer. `f7c15433` sert aussi à une
série Préparation de Tle spé : ne pas le modifier.

18. Longueur dans un triangle quelconque
    - M'entraîner : `721324f9`.
    - Me tester, à créer : valeur exacte, angle remarquable aigu ou obtus ; valeur arrondie, triangle qui ne s'appelle pas ABC.
19. Angle dans un triangle dont on connaît les trois côtés
    - M'entraîner : `f7c15433`.
    - Me tester, à créer : un seul modèle, sommet variable, angle aigu ou obtus.
20. Angle avec des coordonnées
    - M'entraîner : `bf5dadf6`, `4ef1f870`.
    - Me tester, à créer : deux vecteurs donnés ; trois points.
21. Aire d'un triangle
    - M'entraîner : `18ff9913`.
    - Me tester, à créer : avec les coordonnées des sommets ; avec les trois longueurs.
22. Choisir la formule
    - M'entraîner : `78573563`.
    - Me tester, à créer, même question et mêmes quatre choix (Al-Kashi pour une longueur, Al-Kashi pour un angle, produit
      scalaire avec des coordonnées, triangle rectangle) : données sans figure ; données lues sur une figure.

**Ensembles de points et problèmes : validé par David le 2026-12-29.** 10 modèles à créer (61 en tout pour le
chapitre). Les modèles repris ne servent que dans ce chapitre.

23. Calculer MA·MB à l'aide du milieu de [AB]
    - M'entraîner : `1a9dabc1` ; à créer : un modèle pas à pas.
    - Me tester, à créer : un seul modèle, MI et AB donnés, résultat positif, négatif ou nul.
24. Ensemble des points M tels que MA·MB = 0
    - M'entraîner : `044a3ae3`.
    - Me tester, à créer : reconnaître l'ensemble parmi des choix ; donner son centre et son rayon avec des coordonnées.
25. Ensemble des points M tels que MA·MB = k
    - M'entraîner : `a6f0ca3f`.
    - Me tester, à créer : nature de l'ensemble selon k (cercle, un seul point, vide), mêmes choix ; centre et rayon.
26. Travail d'une force
    - M'entraîner : `04fd3737`.
    - Me tester, à créer : force et angle, travail moteur ou résistant ; force et déplacement donnés par leurs coordonnées.
27. Problème concret
    - M'entraîner : `4df68d0d`.
    - Me tester, à créer : trouver une longueur ; trouver un angle.

## Étape 3 : les 61 modèles (2026-12-29)

Générateurs `docs/wip/questions/objectifs-1spe-prodscal-<groupe>.py`, briques dans `objectifs_1spe_prodscal_commun.py`,
contrôles par `controler-1spe-prodscal.sh <groupe>`. Dossiers `scripts/questions/1spe-objectifs-produit-scalaire-<groupe>/` :
calculer (16), normes (8), base (7), orthogonalite (11), angles (9), lieux (10).

- Specs vertes, 0 refus en simulation, 319 variations photographiées, 0 débordement sur téléphone ; essai réel : 61
  réponses justes acceptées, 61 fausses refusées.
- `photos-du-lot.ts` : attend la fin du chargement des figures, et signale une formule coupée au bord de la carte (elle ne
  sortait pas de l'écran, le détecteur ne la voyait pas).
- Un nombre à 6 chiffres sans espace est jugé mal écrit (`unoptimal_form`) : garder des résultats plus petits.

Adresses de relecture : `https://www.chiph.re/dev/modeles?statut=draft&noeud=1_SPE~<notion>` (aucun autre brouillon mêlé,
relevé du 2026-12-29) :

- toute la notion, 61 : `13322c55-ec45-43c5-9c84-3fb034df583e` ; les 6 rangés à la racine : ajouter `&point=1SPE-436` ;
- expressions, 23 : `3779c173-0f56-45f8-9c44-0e4b841c5fb1` ;
- propriétés, 14 : `b5b42982-2c36-44bf-a658-8a2d4ae6e941` ;
- angles et longueurs, 12 : `35cfd263-d25e-4680-ae51-471ef852b8ac` ;
- lieux de points, 6 : `26b15bc5-3885-432e-9cb7-518da9d73fd0`.
