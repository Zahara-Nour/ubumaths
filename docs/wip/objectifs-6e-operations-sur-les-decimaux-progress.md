---
title: Objectifs de « Prévoir avant de calculer : opérations sur les décimaux » (6e)
date: 2027-01-02
status: en cours
---

# Objectifs de `6e-operations-sur-les-decimaux`

## Reprendre ici

- **État** : liste et paquets validés (2027-01-02) ; 47 modèles écrits (`scripts/questions/6e-objectifs-operations-*`), vérifiés en
  local, pas encore créés en prod.
- **Prochaine action** : PR des modèles mergée → rouvrir un worktree, David crée les brouillons (`create-questions.ts`, 4 dossiers),
  commiter les `id`, migration de rangement, relecture dans `/dev/modeles`.
- **En attente de David** : rien avant le merge ; ensuite, la création des brouillons.
- **Pièges** : chapitres voisins pris par d'autres sessions (`6e-nombres-decimaux`, `6e-division`, `6e-cercle`) : ne
  modifier aucun modèle publié sans regarder s'ils s'en servent.
- **Pièges (modèles)** : générés par `docs/wip/questions/objectifs-6e-operations/g1.py` à `g4.py` ; ne plus les relancer une fois les `id`
  écrits. O21a et O21b (blocs à assembler) n'ont pas été joués : le demander à David à la relecture.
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

### Additionner et soustraire — validé par David (2027-01-02)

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

### Multiplier — validé par David (2027-01-02)

| Objectif | Modèle                                                                                             | Paquets | État     |
| -------- | -------------------------------------------------------------------------------------------------- | ------- | -------- |
| 6        | `f2b6a2bc` Méthode : multiplier un décimal par 0,01 ou par 0,001                                   | E       | existe   |
| 6        | `7c1f54d2`, `d3348c15` (0,1), `bac3e110` (0,01), `4a097db2` (0,001), `e1b540fa` (les trois)        | E       | existent |
| 6        | O6a : cas 1, sans zéro à écrire (374,5 × 0,01)                                                     | E, T    | à créer  |
| 6        | O6b : cas 2, même énoncé, zéros à écrire (3,2 × 0,001)                                             | E, T    | à créer  |
| 7        | `e3d87166` Multiplier par 0,1, c'est diviser par 10                                                | E       | existe   |
| 7        | O7a : cas 1, compléter 47,3 × 0,01 = 47,3 ÷ ?                                                      | E, T    | à créer  |
| 7        | O7b : cas 2, même énoncé, 47,3 ÷ 1 000 = 47,3 × ?                                                  | E, T    | à créer  |
| 8        | `44d352a2` Compléter une multiplication par 0,1, 0,01 ou 0,001                                     | E       | existe   |
| 8        | O8a : cas 1, trouver le nombre de départ (? × 0,01 = 3,47)                                         | E, T    | à créer  |
| 8        | O8b : cas 2, même énoncé, trouver 0,1, 0,01 ou 0,001 (52,6 × ? = 0,526)                            | E, T    | à créer  |
| 9        | `f5651c7d` Un produit de décimaux par l'aire (en deux étapes guidées)                              | E       | existe   |
| 9        | O9a : cas 1, côtés plus grands que 1 (3,4 m sur 2,5 m)                                             | E, T    | à créer  |
| 9        | O9b : cas 2, même énoncé, côtés plus petits que 1 (0,8 m sur 0,6 m)                                | E, T    | à créer  |
| 10       | `33ff7000` Dernier chiffre et décimales d'un produit de décimaux                                   | E       | existe   |
| 10       | `6268eb21` Placer la virgule dans le produit                                                       | E       | existe   |
| 10       | `571ca739` Calculer un produit à partir d'un produit connu                                         | E       | existe   |
| 10       | O10a : cas 1, « Sachant que 23 × 14 = 322, calcule 2,3 × 1,4 »                                     | E, T    | à créer  |
| 10       | O10b : cas 2, même énoncé, zéros à écrire (0,3 × 0,12)                                             | E, T    | à créer  |
| 10       | O10c : cas 3, même énoncé, le produit des entiers finit par 0 (2,5 × 1,4)                          | E, T    | à créer  |
| 11       | `a77e20d1` Méthode : les étapes du calcul d'un produit de deux décimaux                            | E       | existe   |
| 11       | `814a46a9` (entier × décimal), `3c40e59b`, `ddbce820` calculer un produit                          | E       | existent |
| 11       | `a29bf7c7` Poser la multiplication de deux nombres décimaux                                        | E       | existe   |
| 11       | `341cdac0`, `04586513` (0,5), `e8db6091` (1,5), `7607426e` (2,5)                                   | E       | existent |
| 11       | O11a : cas 1, avec les tables (0,6 × 0,07)                                                         | E, T    | à créer  |
| 11       | O11b : cas 2, même énoncé, à poser au brouillon (3,4 × 1,6)                                        | E, T    | à créer  |
| 12       | `77948f7d` Méthode : choisir les facteurs à regrouper dans un produit                              | E       | existe   |
| 12       | `918598f5`, `9826af8b`, `4b543657` Calculer astucieusement un produit                              | E       | existent |
| 12       | O12a : dans un produit de trois nombres, trouver les deux à multiplier en premier (0,25 × 7,3 × 4) | E, T    | à créer  |

14 modèles à créer. `e3d87166` et `44d352a2` mélangent les deux cas : pas dans T. L'aire d'un rectangle sert aussi au chapitre
`6e-perimetres-et-aires` : `fdd849f5` n'est pas repris, il mêle entiers, conversions et lectures de figures.

### Contrôler et résoudre — validé par David (2027-01-02)

| Objectif | Modèle                                                                                          | Paquets | État    |
| -------- | ----------------------------------------------------------------------------------------------- | ------- | ------- |
| 13       | `6b62535b` Méthode : choisir le calcul qui donne un ordre de grandeur                           | E       | existe  |
| 13       | `7deff4e0` Contrôler par un ordre de grandeur                                                   | E       | existe  |
| 13       | O13a : cas 1, choisir un ordre de grandeur d'un produit (48,7 × 6,2 : 30, 300, 3 000)           | E, T    | à créer |
| 13       | O13b : cas 2, même énoncé, une somme ou une différence (398,7 + 51,2)                           | E, T    | à créer |
| 14       | `33305f4f` Méthode : juger un résultat avec un ordre de grandeur                                | E       | existe  |
| 14       | O14a : cas 1, trois calculs et leurs résultats, trouver l'impossible (virgule mal placée)       | E, T    | à créer |
| 14       | O14b : cas 2, même énoncé, un facteur plus petit que 1 (0,8 × 45,5 = 364)                       | E, T    | à créer |
| 15       | `60ad8893` Quelles informations servent ? (5e, 6e)                                              | E       | existe  |
| 15       | `2aae946c` Problèmes avec des données inutiles (5e, 6e)                                         | E       | existe  |
| 15       | O15a : cas 1, cocher toutes les informations utiles                                             | E, T    | à créer |
| 15       | O15b : cas 2, même énoncé, une information manque : on ne peut pas répondre                     | E, T    | à créer |
| 16       | `607ad9c5` Méthode : choisir l'opération dans un problème de produit de décimaux                | E       | existe  |
| 16       | `521c3ec8` Méthode : diviser ou multiplier dans un problème de prix                             | E       | existe  |
| 16       | O16a : cas 1, il faut multiplier, même par un nombre plus petit que 1 (0,8 L à 2,50 € le litre) | E, T    | à créer |
| 16       | O16b : cas 2, même énoncé, il faut additionner, soustraire ou diviser                           | E, T    | à créer |
| 17       | `32b7a9bc` Problèmes de produits décimaux                                                       | E       | existe  |
| 17       | O17a : cas 1, quantité plus grande que 1 (1,5 kg à 3,20 € le kilogramme)                        | E, T    | à créer |
| 17       | O17b : cas 2, quantité plus petite que 1 (0,6 kg)                                               | E, T    | à créer |
| 17       | O17c : cas 3, grammes à convertir en kilogrammes (350 g)                                        | E, T    | à créer |
| 18       | `7dcb0da1` Problèmes à plusieurs étapes avec des décimaux                                       | E       | existe  |
| 18       | O18a : cas 1, deux produits à additionner                                                       | E, T    | à créer |
| 18       | O18b : cas 2, un produit, puis ce qui reste ou ce qu'on rend                                    | E, T    | à créer |

13 modèles à créer. `607ad9c5` n'a que des multiplications : la réponse se devine, d'où O16b. `7deff4e0`, `60ad8893` et
`32b7a9bc` mélangent les cas : pas dans T. `60ad8893` et `2aae946c` servent aussi en 5e, `521c3ec8` au chapitre
`6e-division` (session en cours) : ne pas les modifier.

### Programmes de calcul — validé par David (2027-01-02)

| Objectif | Modèle                                                                                           | Paquets | État    |
| -------- | ------------------------------------------------------------------------------------------------ | ------- | ------- |
| 19       | `4aa51892` Identifier une instruction dans un programme                                          | E       | existe  |
| 19       | O19a : cas 1, « Que fait cette instruction ? » : demander, calculer ou afficher                  | E, T    | à créer |
| 19       | O19b : cas 2, même énoncé, programme avec « répéter » : à chaque tour, ou une seule fois après   | E, T    | à créer |
| 20       | `f1295102` Exécuter un programme pour un nombre de départ                                        | E       | existe  |
| 20       | O20a : cas 1, programme en phrases, nombre de départ décimal                                     | E, T    | à créer |
| 20       | O20b : cas 2, même énoncé, le nombre de départ resert à la fin (« ajouter le nombre de départ ») | E, T    | à créer |
| 20       | O20c : cas 3, même énoncé, programme en blocs                                                    | E, T    | à créer |
| 21       | `befab91c` Programme pour un résultat donné                                                      | E       | existe  |
| 21       | O21a : cas 1, un nombre choisi et son résultat (4 donne 12), tout programme juste accepté        | E, T    | à créer |
| 21       | O21b : cas 2, même énoncé, deux nombres et leurs résultats (4 donne 12, 10 donne 30)             | E, T    | à créer |

7 modèles à créer, 47 en tout. Les trois existants mélangent les cas : pas dans T. Avec un seul nombre, une addition suffit
toujours, d'où O21b. O21a et O21b : blocs à assembler, qu'`essai-du-lot.ts` ne sait pas jouer ; David les essaie à la relecture.
Écartés : `98f54315` et `42881663` (CM2 seulement), `363058b7` et `4cdf6959` (tracé et robot, pas de nombre de départ).

## Étape 3 : les modèles (2027-01-02)

- Specs des 47 modèles vertes, simulation `create-questions` sans refus, trois tirages par modèle relus.
- Photos de toutes les variations regardées. Retouches : guillemets et « ? » liés à leur mot, « 1 419,8 » avec son espace, « × 2 » d'un seul
  tenant, phrases d'O18b finies par un point.
- `essai-du-lot.ts` (une réponse juste, une fausse) : 45 modèles sur 47 ; O21a et O21b, blocs à assembler, ne se jouent pas par ce script.
- `sonde-ecritures.ts` : 0 écriture essayée, ne prouve rien.
