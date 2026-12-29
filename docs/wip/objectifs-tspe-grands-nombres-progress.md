---
title: Objectifs du chapitre « Loi des grands nombres » (Tle spé)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Dompter le hasard à grande échelle : la loi des grands nombres » (Tle spé)

## Reprendre ici

- **État** : étape 1, liste de 28 objectifs proposée, pas encore validée.
- **Prochaine action** : une fois la liste validée, proposer les deux paquets du premier groupe (étape 2).
- **En attente de David** : la validation de la liste, avec les ajouts n° 14, 19 et 27, et le n° 28.
- **Pièges** : `1043c29e`, `38001c3f` et `dbee4649` servent aussi en Terminale complémentaire ; `4ccf75c2` et `a5fd6528`
  n'ont pas le niveau `T_SPE`. Ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-grands-nombres`, branche `feat/objectifs-tspe-grands-nombres`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29, lecture seule)

- Un seul modèle de chapitre pour ce sujet, d'après les titres des modèles `T_SPE` et `T_COMP` :
  `ca3db65f-d553-4971-af74-0c343696abc3`, en brouillon, aucune classe liée, 28 séries.
- 25 points du programme : 17 attendus, 8 approfondissements.
- Sections : Préparation, Le cours, Les exercices (`038f4058`), Méthodes, Résumé, Bilan.

## Étape 1 : la liste (proposée le 2026-12-29, PAS validée)

**Somme de deux variables aléatoires**

1. Trouver les valeurs que peut prendre la somme de deux variables aléatoires
2. Calculer la probabilité que la somme de deux variables aléatoires indépendantes prenne une valeur donnée
3. Calculer l'espérance de X + Y ou de aX + bY
4. Calculer la variance et l'écart type de aX + b
5. Calculer la variance et l'écart type d'une somme de deux variables aléatoires indépendantes
6. Choisir la propriété à utiliser pour l'espérance ou la variance d'une somme

**Décomposer une variable aléatoire en somme**

7. Écrire une variable aléatoire comme somme de variables plus simples
8. Calculer l'espérance d'une variable aléatoire qui est une somme de plusieurs autres
9. Calculer la variance d'une variable aléatoire qui est une somme de plusieurs variables indépendantes
10. Résoudre un problème sur un total : gain de plusieurs parties, durée de plusieurs trajets

**Espérance et variance de la loi binomiale**

11. Calculer l'espérance, la variance et l'écart type d'une variable de Bernoulli
12. Calculer l'espérance d'une variable qui suit une loi binomiale
13. Calculer la variance et l'écart type d'une variable qui suit une loi binomiale
14. Retrouver n et p à partir de l'espérance et de la variance d'une loi binomiale (ajout)
15. Calculer l'espérance et l'écart type d'un gain ou d'un coût qui dépend d'une loi binomiale

**Somme et moyenne d'un échantillon**

16. Calculer l'espérance de la somme et de la moyenne d'un échantillon
17. Calculer la variance et l'écart type de la somme d'un échantillon
18. Calculer la variance et l'écart type de la moyenne d'un échantillon
19. Trouver la taille d'échantillon qui donne à la moyenne un écart type assez petit (ajout)

**Inégalité de Bienaymé-Tchebychev**

20. Traduire « X est entre 40 et 60 » par une inégalité sur l'écart entre X et son espérance
21. Majorer la probabilité que X s'éloigne de son espérance
22. Minorer la probabilité que X soit dans un intervalle centré sur son espérance
23. Majorer la probabilité d'un écart quand il faut d'abord calculer l'espérance et la variance

**Moyenne d'un échantillon et loi des grands nombres**

24. Majorer la probabilité que la moyenne d'un échantillon s'éloigne de l'espérance
25. Choisir la démarche : une seule variable, une moyenne, ou une taille d'échantillon à trouver
26. Trouver la taille d'échantillon qui garantit une précision et un risque donnés
27. Trouver la précision garantie par une taille d'échantillon et un risque donnés (ajout)
28. Dire ce que la loi des grands nombres permet d'affirmer, ou non, dans une situation concrète

### Points du programme et objectifs

| Points        | Objectifs    |
| ------------- | ------------ |
| TSPE-518      | 1, 2         |
| TSPE-519      | 3, 6         |
| TSPE-520      | 5, 6         |
| TSPE-521      | 4, 5         |
| TSPE-522      | 11, 12       |
| TSPE-621      | 11, 13       |
| TSPE-523, 524 | 16           |
| TSPE-622      | 17, 18, 19   |
| TSPE-525      | 7            |
| TSPE-526      | 3, 8, 10, 15 |
| TSPE-527      | 5, 9, 10, 15 |
| TSPE-530      | 20 à 23, 25  |
| TSPE-531      | 24, 25, 27   |
| TSPE-532      | 28           |
| TSPE-533      | 26           |

Sans objectif :

- Démonstrations exigibles TSPE-528 et 623 (espérance et variance de la loi binomiale) : un raisonnement rédigé ne se
  corrige pas par une réponse ; leur série reste.
- Approfondissements TSPE-529, 534 à 539 et 624 : leurs séries (Algorithmes, « Pour aller plus loin ») restent.

Aucun modèle vu dans les séries du chapitre pour les n° 14 et 19. Le n° 27 n'existe que dans v3 de `5d1fe092`. Pour le
n° 28, `dc08795e` a une variation en situation (le dé), les deux autres sont des questions de cours.
