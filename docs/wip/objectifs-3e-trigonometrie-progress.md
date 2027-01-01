---
title: Objectifs de « Relier angles et longueurs : la trigonométrie » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Relier angles et longueurs : la trigonométrie » (3e)

## Reprendre ici

- **État** : étape 1 finie, liste de 16 objectifs validée ; étape 2 (les deux paquets) en cours, groupe 1.
- **Prochaine action** : paquets du groupe 1 à faire valider, puis groupes 2, 3 et 4.
- **En attente de David** : la validation des paquets du groupe 1.
- **Pièges** : `57c73be1`, `dbd5debf` et `1e018c93` servent aussi aux séries de préparation de 1re spé : ne pas les découper.
- **Worktree** : `../ubumaths-wt-objectifs-3e-trigonometrie`, branche `feat/objectifs-3e-trigonometrie`.

Démarche : skill `/objectifs-chapitre`. Gabarit : Thalès, `docs/archive/wip/objectifs-3e-thales-progress.md`.

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de 3e sur ce sujet : `79ca9a2d-f16c-4677-926a-4f0f1ef474fd`, en brouillon, aucune classe liée,
  aucun document, aucun objectif. 13 séries, dont 2 de préparation (les seules dans une section).
- 2 points du programme, tous deux attendus : 3-023 (écrire cosinus, sinus, tangente) et 3-061 (calculer une longueur ou un angle).
- 18 modèles de questions publiés reliés à ces points, tous de 3e ; aucun n'est encore dans un objectif.

## Étape 1 : la liste (validée par David le 2027-01-01, telle quelle)

**Écrire un cosinus, un sinus ou une tangente**

1. Reconnaître l'hypoténuse, le côté adjacent et le côté opposé à un angle
2. Écrire le cosinus, le sinus ou la tangente d'un angle avec les côtés du triangle
3. Calculer le cosinus, le sinus ou la tangente d'un angle quand on connaît des longueurs
4. Choisir entre le cosinus, le sinus et la tangente

**Calculer une longueur**

5. Trouver une longueur dans une égalité comme cos(35°) = AB/8
6. Calculer un côté de l'angle droit
7. Calculer l'hypoténuse
8. Calculer une longueur dans une figure qui a deux triangles rectangles

**Calculer un angle**

9. Trouver un angle dont on connaît le cosinus, le sinus ou la tangente
10. Calculer un angle quand on connaît deux côtés
11. Calculer les deux angles aigus d'un triangle rectangle
12. Choisir entre la trigonométrie, le théorème de Pythagore et la somme des angles

**Résoudre un problème avec la trigonométrie**

13. Calculer une hauteur ou une distance qu'on ne peut pas mesurer
14. Calculer l'angle d'une pente, d'une rampe ou d'une échelle
15. Vérifier qu'une règle de sécurité ou une norme est respectée
16. Résoudre un problème de trigonométrie en plusieurs étapes

### Points du programme

| Objectifs | Points (3-) |
| --------- | ----------- |
| 1 à 3     | 023         |
| 4 à 16    | 061         |

- Les 2 points sont couverts.
- Pas d'objectif, faute de point du programme de 3e : valeurs exactes de 30°, 45° et 60° ; cos² + sin² = 1 ; tan = sin/cos.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Écrire un cosinus, un sinus ou une tangente : proposé le 2027-01-01, à valider.** 9 modèles à créer. Figure toujours donnée,
triangle posé ou penché, angle droit à gauche ou à droite.

1. Reconnaître l'hypoténuse, le côté adjacent et le côté opposé à un angle
   - M'entraîner : `a8802c98`, O1a, O1b.
   - Me tester, à créer, étiquettes à associer aux trois côtés : O1a, un seul triangle, penché ; O1b, triangle coupé par sa hauteur,
     le rôle d'un côté dépend du triangle choisi.
2. Écrire le cosinus, le sinus ou la tangente d'un angle avec les côtés du triangle
   - M'entraîner : `3cbce98e` (étapes à ranger), `dbd5debf`, O2a, O2b, O2c.
   - Me tester, à créer, même énoncé (« Écris … comme un quotient de deux longueurs ») : O2a, un cosinus ou un sinus (piège : l'autre
     côté de l'angle droit) ; O2b, une tangente (pièges : hypoténuse, quotient retourné) ; O2c, triangle coupé par sa hauteur.
3. Calculer le cosinus, le sinus ou la tangente d'un angle quand on connaît des longueurs
   - M'entraîner : `dbd5debf`, O3a, O3b.
   - Me tester, à créer, fraction ou décimal exact acceptés : O3a, les trois longueurs sont données ; O3b, deux sont données et il faut
     d'abord calculer la troisième avec Pythagore.
4. Choisir entre le cosinus, le sinus et la tangente
   - M'entraîner : `999d2751`, O4a, O4b.
   - Me tester, à créer, mêmes trois choix : O4a, on cherche une longueur ; O4b, on cherche un angle.

Pas pris : `1044ba78` (carte de cours), `9a57f548` (vrai ou faux de cours) : ils restent dans leur série.
`dbd5debf` mélange l'écriture et le calcul, et sert à la 1re spé : pas découpé.
