---
title: Objectifs de « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle complémentaire)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle complémentaire)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : liste de 31 objectifs validée ; étape 2 (paquets) en cours.
- **Prochaine action** : proposer les paquets groupe par groupe (étape 2) ; groupe 1 validé, proposer le groupe 2.
- **En attente de David** : rien.
- **Pièges** : ne pas confondre avec le modèle de même titre en Tle spé (`9af1f828`, objectifs déjà faits). Beaucoup de
  modèles de questions sont partagés avec la 1re et la Tle spé : ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-binomiale`, branche `feat/objectifs-tcomp-binomiale`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[loi binomiale, Tle spé](../archive/wip/objectifs-tspe-binomiale-progress.md).

## Relevé en prod (2026-12-30, lecture seule)

- Un seul modèle de chapitre de Tle complémentaire sur ce sujet, d'après les titres :
  `3d30a181-6516-4df1-b270-f18f78f6e98a`, en brouillon, aucune classe liée, aucun document, aucune fiche, aucun objectif.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 29 points du programme : 25 attendus, 4 approfondissements (démonstrations TCOMP-304, 305, 306, 369).
- Séries : [`T_COMP-binomiale.json`](../../scripts/series/chapitres/T_COMP-binomiale.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Épreuves répétées et loi uniforme**

1. Écrire les couples ou les triplets formés avec plusieurs ensembles, et les compter
2. Écrire une issue d'une succession d'épreuves et compter toutes les issues
3. Dire si une variable aléatoire suit une loi uniforme
4. Calculer une probabilité avec une loi uniforme
5. Calculer l'espérance d'une loi uniforme

**Épreuve et schéma de Bernoulli**

6. Dire si une variable aléatoire suit une loi de Bernoulli, et donner cette loi
7. Calculer l'espérance et l'écart type d'une loi de Bernoulli
8. Dire si une expérience est un schéma de Bernoulli
9. Compléter l'arbre d'un schéma de Bernoulli
10. Calculer la probabilité d'une issue dans une succession d'épreuves indépendantes
11. Calculer la probabilité d'un évènement formé de plusieurs issues, comme « exactement un » ou « au moins un »

**Coefficients binomiaux et loi binomiale**

12. Compter les chemins qui donnent k succès dans un arbre
13. Trouver un coefficient binomial avec le triangle de Pascal
14. Trouver un coefficient binomial sans calcul, par symétrie ou parce que c'est un cas particulier
15. Dire si une variable aléatoire suit une loi binomiale, et donner n et p
16. Calculer la probabilité d'obtenir exactement k succès
17. Calculer la probabilité d'obtenir au moins un succès

**Probabilités cumulées et diagramme**

18. Traduire une phrase comme « plus de 3 succès » par une notation comme P(X > 3)
19. Calculer P(X ≤ k) avec une loi binomiale
20. Calculer P(X > k) ou P(X ≥ k) avec une loi binomiale
21. Calculer P(a ≤ X ≤ b) avec une loi binomiale
22. Lire le diagramme en bâtons d'une loi binomiale

**Espérance, seuils et décisions**

23. Calculer l'espérance et l'écart type d'une loi binomiale
24. Utiliser une espérance pour prévoir ou pour décider
25. Trouver le plus petit k pour lequel P(X ≤ k) atteint une valeur donnée
26. Trouver un intervalle qui contient X avec une probabilité donnée
27. Résoudre un problème concret avec une loi binomiale (stock, places d'avion, test d'une pièce)

**Probabilités conditionnelles**

28. Construire un arbre pondéré à partir d'un énoncé
29. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
30. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
31. Résoudre un problème concret avec des probabilités conditionnelles (test de dépistage, contrôle de qualité)

### Points du programme et objectifs

| Points         | Objectifs  |
| -------------- | ---------- |
| TCOMP-201, 330 | 1, 2       |
| TCOMP-285      | 3, 4       |
| TCOMP-357      | 5          |
| TCOMP-286, 295 | 6          |
| TCOMP-358, 359 | 7          |
| TCOMP-287      | 8          |
| TCOMP-360      | 9          |
| TCOMP-303      | 10, 11     |
| TCOMP-288      | 12         |
| TCOMP-296, 361 | 13         |
| TCOMP-362      | 14         |
| TCOMP-289, 367 | 15         |
| TCOMP-290      | 16, 17     |
| TCOMP-297      | 16 à 21    |
| TCOMP-292      | 22         |
| TCOMP-291, 363 | 23         |
| TCOMP-300      | 24         |
| TCOMP-299      | 25, 26, 27 |
| TCOMP-302      | 28 à 31    |

Les 25 points attendus ont chacun au moins un objectif. Sans objectif :

- les quatre démonstrations TCOMP-304, 305, 306, 369 : approfondissements ; leurs séries restent ;
- la programmation en Python (triangle de Pascal, planche de Galton, surréservation) : aucun point relié au chapitre n'en
  parle ; sa série reste.

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1.

**Épreuves répétées et loi uniforme : validé par David le 2026-12-30** (sept modèles classés en Tle spé seulement compris). 7 modèles
neufs.

1. Écrire les couples ou les triplets formés avec plusieurs ensembles, et les compter
   - M'entraîner : `71a12f45`, `db8b5dc8`, `21822e75` (Tle spé).
   - Me tester : cocher les éléments de A × B, `2f7df238` (Tle spé) ; cocher ceux de A², `0f524b2e` (Tle spé) ; compter les
     couples ou les triplets, piège de la somme (**à créer**).
2. Écrire une issue d'une succession d'épreuves et compter toutes les issues
   - M'entraîner : `bd9b293f` (Tle spé).
   - Me tester, rien à créer : `2568ec77`, `b6df13de`, `dae1702b` (Tle spé).
3. Dire si une variable aléatoire suit une loi uniforme
   - M'entraîner : `37ae6b00`.
   - Me tester, **3 à créer**, même énoncé et mêmes choix : loi uniforme ; probabilités inégales ; probabilités égales, mais
     valeurs autres que 1, 2, …, n (cas absent de `37ae6b00`).
4. Calculer une probabilité avec une loi uniforme
   - M'entraîner : `3cb90b97`.
   - Me tester, **2 à créer**, situation concrète, loi non donnée : « au moins k », « plus de k » ; « entre a et b, compris ».
5. Calculer l'espérance d'une loi uniforme
   - M'entraîner : `b71b4874`.
   - Me tester, **1 à créer** : situation concrète, loi non donnée, piège de n/2.

Écarté : `fea56448` (utiliser l'espérance), dont v2 et v5 portent sur la loi géométrique, un autre chapitre. Un objectif prend un
modèle entier, sans choisir ses variations : à découper pour le n° 24.
