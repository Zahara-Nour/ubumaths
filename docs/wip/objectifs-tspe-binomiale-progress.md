---
title: Objectifs du chapitre « Loi binomiale » (Tle spé)
date: 2026-12-28
status: en cours, étape 1 (liste des objectifs à valider)
---

# Objectifs du chapitre « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle spé)

## Reprendre ici

- **État** : relevé en prod fait, liste de 25 objectifs proposée.
- **Prochaine action** : après validation de la liste, préparer les deux paquets, groupe par groupe (étape 2).
- **En attente de David** : valider la liste des 25 objectifs.
- **Pièges** : beaucoup de modèles du chapitre servent aussi en 1re ou en Terminale complémentaire : ne pas les modifier
  sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-binomiale`, branche `feat/objectifs-tspe-binomiale`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28, lecture seule)

- Un seul modèle de chapitre de Tle spé, d'après les titres : `9af1f828-c0f4-4127-b89d-5efc607403e6`, brouillon, aucune
  classe liée, aucun document, aucun objectif, 24 séries, 25 points du programme (20 attendus, 5 approfondissements).
  Le modèle de même titre `3d30a181` est celui de la Terminale complémentaire.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- Aucun modèle vu dans les séries ne fait chercher un maximum, alors que TSPE-509 cite l'optimisation.
- L'espérance et la variance de la loi binomiale (TSPE-522, 528, 621, 623) sont reliées au chapitre « loi des grands
  nombres ».

## Étape 1 : la liste (proposée le 2026-12-28, à valider)

**Successions d'épreuves indépendantes**

1. Reconnaître une succession d'épreuves indépendantes
2. Écrire une issue d'une succession d'épreuves et compter toutes les issues
3. Compléter l'arbre d'une succession d'épreuves indépendantes
4. Calculer la probabilité d'une issue dans une succession d'épreuves indépendantes
5. Calculer la probabilité d'un évènement formé de plusieurs issues, comme « exactement un » ou « au moins un »

**Deux ou trois épreuves quelconques**

6. Représenter par un arbre deux ou trois épreuves dont les probabilités changent
7. Calculer la probabilité d'une issue quand les épreuves ne sont pas indépendantes (tirages sans remise)
8. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
9. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A

**Loi de Bernoulli et loi binomiale**

10. Donner la loi d'une variable aléatoire de Bernoulli
11. Dire si une expérience est un schéma de Bernoulli
12. Dire si une variable aléatoire suit une loi binomiale, et donner n et p
13. Compter les chemins qui donnent k succès dans un arbre
14. Calculer la probabilité d'obtenir exactement k succès
15. Calculer la probabilité d'obtenir au moins un succès

**Probabilités cumulées**

16. Traduire une phrase comme « plus de 3 succès » par une notation comme P(X > 3)
17. Calculer P(X ≤ k) avec une loi binomiale
18. Calculer P(X > k) ou P(X ≥ k) avec une loi binomiale
19. Calculer P(a ≤ X ≤ b) avec une loi binomiale

**Seuils, comparaisons et problèmes**

20. Trouver le plus petit k pour lequel P(X ≤ k) atteint une valeur donnée
21. Trouver un intervalle qui contient X avec une probabilité donnée
22. Trouver combien d'épreuves il faut pour avoir au moins un succès avec une probabilité donnée
23. Comparer les chances de réussite dans deux situations
24. Trouver la valeur qui rend une probabilité la plus grande possible
25. Résoudre un problème concret avec une loi binomiale (stock, places d'avion, test d'une pièce)

### Points du programme et objectifs

| Points        | Objectifs  |
| ------------- | ---------- |
| TSPE-505      | 1          |
| TSPE-612      | 2          |
| TSPE-506, 613 | 3, 6       |
| TSPE-501, 507 | 4, 5       |
| TSPE-615      | 6, 7       |
| TSPE-616      | 7, 9       |
| TSPE-617      | 8          |
| TSPE-502      | 10         |
| TSPE-503, 508 | 11         |
| TSPE-504, 618 | 12         |
| TSPE-614      | 13, 14     |
| TSPE-510      | 14, 15     |
| TSPE-619      | 16, 17, 18 |
| TSPE-620      | 19         |
| TSPE-511      | 20, 21     |
| TSPE-509      | 22 à 25    |

Sans objectif :

- Démonstration exigible TSPE-512 : un raisonnement rédigé ne se corrige pas par une réponse ; sa série reste.
- Approfondissements TSPE-513 à 517 (planche de Galton, surréservation par un algorithme, simulation d'un échantillon,
  loi géométrique, loi de Poisson) : leurs séries restent. Le n° 25 parle de places d'avion, sans algorithme.
