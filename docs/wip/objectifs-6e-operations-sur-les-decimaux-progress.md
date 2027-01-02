---
title: Objectifs de « Prévoir avant de calculer : opérations sur les décimaux » (6e)
date: 2027-01-02
status: en cours
---

# Objectifs de `6e-operations-sur-les-decimaux`

## Reprendre ici

- **État** : liste des 21 objectifs validée (2027-01-02) ; paquets du groupe 1 proposés.
- **Prochaine action** : après validation du groupe 1, proposer les paquets du groupe 2 (Multiplier).
- **En attente de David** : valider les paquets du groupe 1, « Additionner et soustraire » (étape 2).
- **Pièges** : chapitres voisins pris par d'autres sessions (`6e-nombres-decimaux`, `6e-division`, `6e-cercle`) : ne
  modifier aucun modèle publié sans regarder s'ils s'en servent.
- **Worktree** : `../ubumaths-wt-objectifs-6e-operations-sur-les-decimaux`, branche
  `feat/objectifs-6e-operations-sur-les-decimaux`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2027-01-02)

- Un seul modèle de chapitre de 6e sur le sujet : `e4e551f6-c9a3-4b9c-97ac-cd47e321a602`, en brouillon, aucune classe
  liée. Section prévue : « Les exercices ».
- 11 points reliés, tous attendus : 6-114, 6-115, 6-116, 6-117, 6-118, 6-119, 6-120, 6-194, 6-195, 6-198, 6-210.
- 20 séries : `scripts/series/chapitres/6-operations-sur-les-decimaux.json`.

## Étape 1 : la liste (validée par David le 2027-01-02, telle quelle)

**Additionner et soustraire**

1. Additionner des nombres décimaux (6-114)
2. Soustraire des nombres décimaux (6-198)
3. Choisir les nombres à regrouper pour calculer plus vite une somme (6-114)
4. Remplacer un calcul comme 7,4 + 1,9 par un calcul plus simple (6-114, 6-198)
5. Résoudre un problème avec des additions et des soustractions de décimaux (6-114, 6-198)

**Multiplier**

6. Multiplier un nombre par 0,1, par 0,01 ou par 0,001 (6-115)
7. Remplacer une multiplication par 0,1 par une division par 10, et de même pour 0,01 et 0,001 (6-116)
8. Trouver le nombre qui manque dans une multiplication par 0,1, par 0,01 ou par 0,001 (6-115, 6-116)
9. Calculer l'aire d'un rectangle dont les côtés sont des nombres décimaux (6-117)
10. Placer la virgule dans le résultat d'une multiplication (6-118)
11. Calculer le produit de deux nombres décimaux (6-118)
12. Choisir les nombres à multiplier en premier pour calculer plus vite un produit (6-118)

**Contrôler et résoudre**

13. Donner un ordre de grandeur du résultat d'un calcul (6-119)
14. Repérer un résultat impossible (6-119)
15. Trouver les informations utiles dans un problème (6-120)
16. Choisir l'opération qui résout un problème (6-120)
17. Résoudre un problème avec une multiplication de décimaux (6-120)
18. Résoudre un problème à plusieurs étapes avec des décimaux (6-120)

**Programmes de calcul**

19. Reconnaître le rôle d'une instruction dans un programme (6-194)
20. Trouver le résultat d'un programme de calcul pour un nombre de départ donné (6-195)
21. Écrire un programme qui donne un résultat demandé (6-210)

Les 11 points sont couverts. Laissés de côté : multiplier par 0,5, 1,5 ou 2,5 (entraînement de l'objectif 11) ; retrouver le
nombre de départ d'un programme (chapitre `6e-nombre-cache-schemas-et-motifs`) ; la division (chapitre `6e-division`).

## Étape 2 : les paquets

E = « M'entraîner », T = « Me tester ».

### Additionner et soustraire — proposé le 2027-01-02, à valider

| Objectif | Modèle                                                                                   | Paquets | État     |
| -------- | ---------------------------------------------------------------------------------------- | ------- | -------- |
| 1        | `51c8a618` Reconnaître une addition de décimaux bien posée                               | E       | existe   |
| 1        | `e69cfdc9` Place les nombres et calcule une addition de décimaux                         | E       | existe   |
| 1        | `b586bdf8` Additionner des nombres décimaux                                              | E       | existe   |
| 1        | O1a : cas 1, pas le même nombre de chiffres après la virgule, avec retenue (12,7 + 3,58) | E, T    | à créer  |
| 1        | O1b : cas 2, un entier et un décimal (34 + 2,75)                                         | E, T    | à créer  |
| 2        | `5ae38a8a` Reconnaître une soustraction de décimaux bien posée                           | E       | existe   |
| 2        | `01bdf786` Place les nombres et calcule une soustraction de décimaux                     | E       | existe   |
| 2        | `4b0b03b7` Soustraire des nombres décimaux                                               | E       | existe   |
| 2        | `7d57fb3b` Calculer une différence                                                       | E       | existe   |
| 2        | O2a : cas 1, il manque un chiffre au premier nombre (8,3 − 2,47)                         | E, T    | à créer  |
| 2        | O2b : cas 2, un entier moins un décimal (12 − 3,75)                                      | E, T    | à créer  |
| 2        | O2c : cas 3, un zéro aux dixièmes (5,04 − 2,37)                                          | E, T    | à créer  |
| 3        | `61ecc488` Méthode : choisir les termes à regrouper dans une somme de décimaux           | E       | existe   |
| 3        | `0a93ac99`, `6adcd053` calculer une somme en regroupant                                  | E       | existent |
| 3        | O3a : cas 1, trouver les deux nombres à regrouper, dixièmes (2,7 + 5,4 + 1,3)            | E, T    | à créer  |
| 3        | O3b : cas 2, même énoncé, centièmes (3,25 + 1,85 + 4,75 ; piège : 3,25 et 1,85)          | E, T    | à créer  |
| 4        | `d1f8ef29` Méthode : ajouter ou soustraire 1,9 de tête en compensant                     | E       | existe   |
| 4        | `85c1b573`, `a2ba4759` ajouter, soustraire 0,9 ; 1,9 ; 2,9                               | E       | existent |
| 4        | O4a : cas 1, choisir le calcul égal à 7,4 + 1,9                                          | E, T    | à créer  |
| 4        | O4b : cas 2, même énoncé, 7,4 − 1,9 (le signe de la correction change)                   | E, T    | à créer  |
| 4        | O4c : compléter 12,6 + 3,98 = 12,6 + 4 − ?                                               | E       | à créer  |
| 5        | O5a : une addition (masse, longueur, prix)                                               | E       | à créer  |
| 5        | O5b : « de plus que » dans l'énoncé, mais il faut soustraire                             | E, T    | à créer  |
| 5        | O5c : deux achats, puis la monnaie rendue                                                | E, T    | à créer  |

13 modèles à créer. `b586bdf8` et `4b0b03b7` mélangent trois cas : pas dans T. Écartés : `6a16303a` (proche de `7d57fb3b`),
`08bbf1c6` (sert au Grand Prix), les grilles à rayer `92c614f3` et `967b47ac` (jeu de recherche). Les modèles de problèmes
additifs du CM2 (`f0f354c8`, `fd017309`, `960e6a84`) n'ont pas la 6e dans leurs niveaux et mêlent fractions et grands nombres.
