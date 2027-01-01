---
title: Objectifs de « Relier angles et longueurs : la trigonométrie » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Relier angles et longueurs : la trigonométrie » (3e)

## Reprendre ici

- **État** : étapes 1 et 2 finies ; étape 3 : 35 modèles mergés (#4982), créés en brouillon en prod, rangés et tagués (#4989,
  migration `20270101121314` appliquée le 2027-01-01, 35 rangés et 35 points contrôlés en base).
- **Prochaine action** : relecture par David (adresses en bas de ce journal), corrections, publication lot par lot
  (`publier-lot.ts --publier`, David), puis étape 4 : `scripts/objectifs/chapitres/3-trigonometrie.json`.
  Ne plus relancer `g1.py` à `g4.py` : ils effaceraient les ids. Corriger les JSON directement.
- **En attente de David** : la relecture des 35 modèles, puis leur publication.
- **Pièges** : `57c73be1`, `dbd5debf` et `1e018c93` servent aussi aux séries de préparation de 1re spé : ne pas les découper.
- **Worktree** : aucun (retiré au merge) ; en rouvrir un depuis `origin/main` pour la suite.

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

**Écrire un cosinus, un sinus ou une tangente : validé par David le 2027-01-01.** 9 modèles à créer. Figure toujours donnée,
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

**Calculer une longueur : validé par David le 2027-01-01.** 9 modèles à créer. Même énoncé partout (« Calcule …, arrondie au
dixième »), l'unité est déjà écrite après la case.

5. Trouver une longueur dans une égalité comme cos(35°) = AB/8
   - M'entraîner : `4484919e`, O5a, O5b.
   - Me tester, à créer, cosinus, sinus ou tangente au hasard : O5a, la longueur cherchée est au numérateur ; O5b, au dénominateur
     (piège : multiplier au lieu de diviser).
6. Calculer un côté de l'angle droit
   - M'entraîner : `7b3c989e` (étapes à ranger), `1e018c93`, `57c73be1`, O6a, O6b, O6c.
   - Me tester, à créer, figure donnée : O6a, l'hypoténuse est connue, cosinus ou sinus ; O6b, tangente, on cherche le côté opposé ;
     O6c, tangente, on cherche le côté adjacent (piège : multiplier).
7. Calculer l'hypoténuse
   - M'entraîner : `1e018c93`, `57c73be1`, O7a, O7b.
   - Me tester, à créer : O7a, figure donnée ; O7b, sans figure, l'élève fait son schéma (piège : se tromper de côté adjacent).
8. Calculer une longueur dans une figure qui a deux triangles rectangles
   - M'entraîner et me tester, à créer (aucun modèle existant), une seule réponse, la dernière : O8a, trigonométrie dans les deux
     triangles, qui ont un côté commun ; O8b, trigonométrie dans l'un, Pythagore dans l'autre. L'énoncé demande de garder les
     valeurs exactes dans la calculatrice jusqu'au dernier calcul.

`4484919e` et `57c73be1` mélangent longueurs et angles ; ils servent aux séries : pas découpés. `a81d1cdc` (Pythagore ou
trigonométrie) va à l'objectif 12.

**Calculer un angle : validé par David le 2027-01-01.** 7 modèles à créer. Angles arrondis au degré.

9. Trouver un angle dont on connaît le cosinus, le sinus ou la tangente
   - M'entraîner : `158b4daf` (quelle touche), `4484919e`, O9a, O9b.
   - Me tester, à créer, cosinus, sinus ou tangente au hasard : O9a, la valeur est un nombre décimal ; O9b, c'est un quotient.
10. Calculer un angle quand on connaît deux côtés
    - M'entraîner : `a79ffbc3` (étapes à ranger), `57c73be1`, O10a, O10b.
    - Me tester, à créer, figure donnée : O10a, l'hypoténuse est l'un des deux côtés ; O10b, les deux côtés de l'angle droit
      (piège : quotient retourné, qui donne l'autre angle).
11. Calculer les deux angles aigus d'un triangle rectangle
    - M'entraîner : `ed662be1` (deux triangles accolés), O11a.
    - Me tester, à créer : O11a, deux côtés connus, deux réponses.
12. Choisir entre la trigonométrie, le théorème de Pythagore et la somme des angles
    - M'entraîner : `a81d1cdc` (propose aussi Thalès), O12a, O12b.
    - Me tester, à créer, mêmes trois choix : O12a, on cherche une longueur ; O12b, on cherche un angle.

Pas pris : `9e4abbae` (carte de cours), `2e48a11b` (vrai ou faux de cours) : ils restent dans leur série.

**Résoudre un problème avec la trigonométrie : validé par David le 2027-01-01.** 10 modèles à créer, dans des situations
différentes de celles des modèles publiés. Figure toujours donnée.

13. Calculer une hauteur ou une distance qu'on ne peut pas mesurer
    - M'entraîner : `1338d0cc` (échelle, toboggan), `2fd12448`, O13a, O13b, O13c.
    - Me tester, à créer : O13a, une hauteur (clocher, immeuble) ; O13b, une distance au sol (bateau vu d'un phare ; piège :
      multiplier) ; O13c, une longueur en pente (câble, tyrolienne).
14. Calculer l'angle d'une pente, d'une rampe ou d'une échelle
    - M'entraîner : `4e11c2b2` (route, rampe d'accès), O14a, O14b.
    - Me tester, à créer : O14a, la longueur en pente est connue (sinus ou cosinus) ; O14b, la hauteur et la distance au sol sont
      connues (tangente).
15. Vérifier qu'une règle de sécurité ou une norme est respectée
    - M'entraîner : `4e11c2b2`, O15a, O15b.
    - Me tester, à créer, réponse oui / non, les deux possibles : O15a, on compare un angle à la règle ; O15b, on compare une longueur.
16. Résoudre un problème de trigonométrie en plusieurs étapes
    - M'entraîner : `2fd12448`, O16a, O16b, O16c.
    - Me tester, à créer, une seule réponse, la dernière : O16a, différence de deux hauteurs (antenne sur un toit) ; O16b, une
      longueur puis une durée ou un prix ; O16c, un angle dans un triangle, puis une longueur dans un autre.

`2fd12448` mélange longueurs et angles et sert aux séries : pas découpé.

Total des quatre groupes : 35 modèles à créer.

## Relecture (ouverte le 2027-01-01)

- rapports et choix (notion), 8 modèles : `https://www.chiph.re/dev/modeles?noeud=3~8809d4ee-ab67-4036-b312-868a4e848110&statut=draft`
- calcul de longueurs, 17 modèles : `https://www.chiph.re/dev/modeles?noeud=3~cb12c9a6-fd51-42ef-92ac-12c5e41d8e94&statut=draft`
- calcul d'angles, 10 modèles : `https://www.chiph.re/dev/modeles?noeud=3~27425ad9-ea54-4b6d-89aa-fb79616e8dda&statut=draft`
