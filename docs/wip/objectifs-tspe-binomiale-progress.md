---
title: Objectifs du chapitre « Loi binomiale » (Tle spé)
date: 2026-12-28
status: en cours, étape 2 (paquets de chaque objectif)
---

# Objectifs du chapitre « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle spé)

## Reprendre ici

- **État** : liste des 25 objectifs validée par David le 2026-12-28.
- **Prochaine action** : groupe 1 validé, proposer les paquets du groupe 2 (n° 6 à 9).
- **En attente de David** : valider les paquets du groupe 1 (n° 1 à 5).
- **Pièges** : beaucoup de modèles du chapitre servent aussi en 1re ou en Terminale complémentaire : ne pas les modifier
  sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-binomiale`, branche `feat/objectifs-tspe-binomiale`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28, lecture seule)

- Un seul modèle de chapitre de Tle spé, d'après les titres : `9af1f828-c0f4-4127-b89d-5efc607403e6`, brouillon, aucune
  classe liée, aucun document, aucun objectif, 24 séries, 26 points du programme (21 attendus, 5 approfondissements).
  Le modèle de même titre `3d30a181` est celui de la Terminale complémentaire.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- Aucun modèle vu dans les séries ne fait chercher un maximum, alors que TSPE-509 cite l'optimisation.
- L'espérance et la variance de la loi binomiale (TSPE-522, 528, 621, 623) sont reliées au chapitre « loi des grands
  nombres ».

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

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

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1. « Tiré de » = modèle neuf à côté ; l'original reste, les Bilans
s'en servent.

**Successions d'épreuves indépendantes : proposé le 2026-12-28, à valider.** 10 modèles neufs.

1. Reconnaître une succession d'épreuves indépendantes
   - M'entraîner : `303aeac2`, `eb12ac14`, `d5491ef9`.
   - Me tester : cocher, parmi quatre expériences, toutes celles qui conviennent, avec le piège des épreuves différentes mais
     indépendantes (**à créer**) ; arbre pondéré de trois épreuves, indépendantes ou non (tiré de v2 de `eb12ac14`).
2. Écrire une issue et compter les issues
   - M'entraîner : `bd9b293f`, `21822e75`.
   - Me tester : cocher les écritures qui sont une issue (tiré de v3 de `bd9b293f`) ; compter les issues de trois épreuves
     différentes, piège de la somme (tiré de v1) ; compter les issues d'une épreuve répétée n fois, pièges n × k et nᵏ (tiré de v2).
3. Compléter l'arbre
   - M'entraîner : `4c79583b` (1re spé), `42bb2d66` (1re, `T_COMP`), et le modèle neuf ci-dessous.
   - Me tester : trois épreuves différentes, probabilités à trouver dans l'énoncé (tiré de v1 de `883c9922`). L'original n'est pas
     pris ici : sa v2 porte sur des épreuves qui ne sont pas indépendantes (n° 6).
4. Probabilité d'une issue
   - M'entraîner : `7e357962` (aussi `T_COMP`).
   - Me tester : trois épreuves différentes (tiré de v1) ; une épreuve répétée 5 à 7 fois, succès et échecs mêlés (tiré de v2).
5. Évènement formé de plusieurs issues
   - M'entraîner : `e82450c7`, `b535b8fd` (1re spé), `d5780995` (1re).
   - Me tester : « exactement un » avec trois probabilités différentes, piège d'un seul chemin (tiré de v3 de `e82450c7`) ;
     « au moins un » (tiré de v2).
