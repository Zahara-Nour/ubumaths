---
title: Objectifs de « Résoudre en étudiant le signe : les tableaux de signes » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Résoudre en étudiant le signe : les tableaux de signes » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 37 modèles neufs publiés en prod (« je valide » de David le 2026-12-30, aucun commentaire). Fichier des 19 objectifs
  écrit, simulé sans refus ; les 8 séries en double ôtées du fichier des séries.
- **Prochaine action** : après l'écriture par David, vérifier en base (19 objectifs, 3 groupes, une section), puis étape 5.
- **En attente de David** : `creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/2-tableaux-de-signes.json --publier`
  (dépôt principal à jour) ; ensuite son accord pour retirer les 8 séries (`retirer-series-remplacees.ts`, même fichier).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun après le merge.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre sur ce sujet : `c68283e0-744f-4f6a-8db3-6f38ce7b080f`, en brouillon, aucune classe liée,
  20 séries, aucun document, aucun objectif.
- 10 points du programme, tous attendus : 268, 269, 328, 330, 337, 426, 446, 449, 450, 451.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Dresser un tableau de signes**

1. Dresser le tableau de signes d'une expression comme −2x + 6
2. Donner le signe d'un produit ou d'un quotient pour une valeur de x
3. Dresser le tableau de signes d'un produit comme (2x − 4)(x + 3)
4. Dresser le tableau de signes d'un produit comme −3(x − 2)(x + 1) ou (x − 1)²(x + 4)
5. Factoriser une expression comme x² − 4 ou 2x² − 6x pour dresser son tableau de signes
6. Dresser le tableau de signes d'un quotient comme (2x − 4)/(x + 3)
7. Retrouver l'expression qui correspond à un tableau de signes

**Inéquations avec un produit**

8. Lire dans un tableau de signes les solutions d'une équation ou d'une inéquation
9. Résoudre une inéquation comme (2x − 4)(x + 3) > 0
10. Résoudre une inéquation comme (x − 1)²(x + 4) ⩽ 0 ou x(x − 2)(x + 5) > 0
11. Résoudre une inéquation comme x² > 3x, en se ramenant à un produit
12. Résoudre un problème avec une inéquation produit

**Équations et inéquations avec un quotient**

13. Trouver les valeurs interdites d'un quotient
14. Résoudre une équation comme (x + 4)/(x − 2) = 0
15. Résoudre une équation comme (2x + 1)/(x − 3) = 5
16. Résoudre une inéquation comme (2x − 6)/(x + 1) ⩾ 0
17. Résoudre une inéquation comme (x + 5)/(x − 1) ⩽ 2
18. Résoudre un problème avec une inéquation quotient
19. Choisir la première étape pour résoudre une équation ou une inéquation

### Points du programme

| Objectifs  | Points (2-)                              |
| ---------- | ---------------------------------------- |
| 1          | 328                                      |
| 2          | 268 (produit), 426 (quotient)            |
| 3, 4, 5    | 268, 330                                 |
| 6          | 426, 446                                 |
| 7          | 328, 330, 446                            |
| 8          | 337, 449 (f(x) = 0), 450, 451 (f(x) > 0) |
| 9 à 12     | 450                                      |
| 13, 14, 15 | 269 ; 449 pour le 14                     |
| 16 à 18    | 451                                      |
| 19         | 269, 450, 451                            |

- Les 10 points sont couverts.
- Les n° 11 et 17 demandent une transformation avant le tableau (factoriser, réduire au même dénominateur) : le point
  du programme dit « lorsque f est un produit ou un quotient ». Les fiches « Méthode » du chapitre le font déjà.
- Le n° 1 recoupe « Dire où une fonction affine est positive » (« variations et extrémums ») ; ici, l'élève remplit le
  tableau. L'équation produit nul est au chapitre « équations et inéquations ».

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Dresser un tableau de signes : validé par David le 2026-12-30.** 14 modèles à créer.

1. Tableau d'une expression comme −2x + 6
   - M'entraîner : `0f673c27`, O1a, O1b.
   - Me tester, à créer, même énoncé, tout est à remplir : O1a, coefficient de x négatif, valeur entière ; O1b, valeur
     en fraction, coefficient positif ou négatif.
2. Signe d'un produit ou d'un quotient pour une valeur de x
   - M'entraîner : `6bb5ff09`, `80826238`, O2a, O2b.
   - Me tester, à créer, même énoncé et mêmes choix (strictement positif, strictement négatif, nul, n'existe pas) : O2a,
     la règle des signes ; O2b, la valeur annule un facteur, le numérateur ou le dénominateur.
3. Tableau d'un produit comme (2x − 4)(x + 3)
   - M'entraîner : `f0163416`, O3a, O3b.
   - Me tester, à créer, même énoncé, tout est à remplir : O3a, un des deux coefficients de x est négatif ; O3b, un facteur
     est x seul, l'autre s'annule en une fraction.
4. Tableau d'un produit comme −3(x − 2)(x + 1) ou (x − 1)²(x + 4)
   - M'entraîner : `f0163416`, O4a, O4b.
   - Me tester, à créer, même énoncé : O4a, un nombre négatif devant ; O4b, un facteur au carré.
5. Factoriser pour dresser le tableau
   - M'entraîner : `cb5d24e6`, `0b5105fa` (factoriser seulement), O5a, O5b.
   - Me tester, à créer, même énoncé, le tableau n'a que la ligne de f(x), pour ne pas donner les facteurs : O5a,
     différence de deux carrés (x² − 4, 9 − x²) ; O5b, facteur commun (2x² − 6x, 6x − 2x²).
6. Tableau d'un quotient comme (2x − 4)/(x + 3)
   - M'entraîner : `9c7ab1c7`, O6a, O6b.
   - Me tester, à créer, même énoncé, tout est à remplir : O6a, un des deux coefficients de x est négatif ; O6b,
     numérateur constant (−4/(x − 3)), donc aucun 0 dans la ligne du quotient.
7. Retrouver l'expression d'un tableau
   - M'entraîner : `0f673c27`, O7a, O7b.
   - Me tester, à créer, même énoncé, quatre expressions dont des produits et des quotients : O7a, la réponse est un
     produit ; O7b, un quotient. Pièges : valeurs de signe opposé, signes inversés, 0 et double barre confondus.

- Modèles partagés, donc jamais modifiés ici : `6bb5ff09`, `f0163416` (préparation de 1re spé et de 1re générale), `cb5d24e6`
  et `0b5105fa` (calcul algébrique).
- Pas dans « Me tester » : `0f673c27`, `f0163416`, `9c7ab1c7` (chacun mélange des tableaux entiers et des questions plus courtes) ;
  `6bb5ff09` et `80826238` (deux choix seulement dans certaines variations).
- Pas pris : `bba95c2d` (deux images figées au choix : une chance sur deux) ; `4cc21ccd` et `c7cdca01` (« si x est positif,
  quel est le signe de… », sans tableau) ; les fiches « Méthode », qui restent dans leurs séries.

**Inéquations avec un produit : validé par David le 2026-12-30.** 10 modèles à créer.

8. Lire les solutions dans un tableau de signes
   - M'entraîner : `2a7201af`, `d80a7d42`, `284bc012`, O8a, O8b.
   - Me tester, à créer, même énoncé : le tableau n'a que la ligne de f(x), l'élève donne les solutions de f(x) = 0, puis
     d'une inéquation (<, ⩽, > ou ⩾). O8a, seulement des 0 ; O8b, un 0 et une double barre, crochet toujours ouvert.
9. Résoudre une inéquation comme (2x − 4)(x + 3) > 0
   - M'entraîner : `71174c9c`, O9a, O9b.
   - Me tester, à créer, même énoncé, les quatre signes, coefficients de x positifs ou négatifs : O9a, la solution est un
     seul intervalle ; O9b, une réunion de deux intervalles.
10. Résoudre (x − 1)²(x + 4) ⩽ 0 ou x(x − 2)(x + 5) > 0
    - M'entraîner : `71174c9c`, O10a, O10b.
    - Me tester, à créer, même énoncé : O10a, un facteur au carré, donc parfois un nombre isolé à ajouter ou à enlever ;
      O10b, trois facteurs.
11. Résoudre une inéquation comme x² > 3x
    - M'entraîner : `5e610a7e`, `0ebf2e70` (l'équation correspondante), O11a à O11c.
    - Me tester, à créer, même énoncé : O11a, x en facteur (piège : diviser par x) ; O11b, un facteur commun entre
      parenthèses, comme (x − 1)(x + 4) > 3(x − 1) ; O11c, une différence de deux carrés, comme (x + 1)² < 9.
12. Résoudre un problème avec une inéquation produit
    - M'entraîner : `cc5b27a9`, O12a.
    - Me tester : `cc5b27a9` (la forme factorisée est donnée, il faut tenir compte de la situation) ; à créer, O12a : recette
      et coût donnés, l'élève écrit l'inéquation et factorise.

- Modèles partagés, donc jamais modifiés ici : `71174c9c` (préparation de 1re spé), `5e610a7e` et `0ebf2e70` (équations et
  inéquations).
- Pas dans « Me tester » : `d80a7d42` et `284bc012` (l'équation seule, expression donnée) ; `71174c9c` (il mélange les
  objectifs 8, 9 et 10) ; `2a7201af` (choix, valeurs fixes).
- Pas pris : les équations produit nul `bb3b8e76`, `ae04a28c`, `39ad8de0`, `2296fd79` (« équations et inéquations »).

**Équations et inéquations avec un quotient : validé par David le 2026-12-30.** 13 modèles à créer.

13. Trouver les valeurs interdites d'un quotient
    - M'entraîner : `9723b1e4`, `9c2d6688`, `584a0f72`, `02facc0a`.
    - Me tester : `9c2d6688` (dénominateur du premier degré), `584a0f72` (produit), `02facc0a` (x² − 9, x² + 9). Rien à créer :
      ce sont les paquets de « Trouver l'ensemble de définition d'un quotient » (« notion de fonction »).
14. Résoudre une équation comme (x + 4)/(x − 2) = 0
    - M'entraîner : `9ed8c72e`, `717ad142`, O14a, O14b.
    - Me tester, à créer, même énoncé, sans rappeler la valeur interdite : O14a, la solution convient ; O14b, une valeur qui
      annule le numérateur est interdite, il faut l'écarter.
15. Résoudre une équation comme (2x + 1)/(x − 3) = 5
    - M'entraîner : `9ed8c72e`, `717ad142`, O15a, O15b.
    - Me tester, à créer, même énoncé : O15a, un quotient égal à un nombre ; O15b, deux quotients égaux.
16. Résoudre une inéquation comme (2x − 6)/(x + 1) ⩾ 0
    - M'entraîner : `118c4696`, O16a, O16b.
    - Me tester, à créer, même énoncé, les quatre signes : O16a, la solution est un seul intervalle ; O16b, une réunion.
17. Résoudre une inéquation comme (x + 5)/(x − 1) ⩽ 2
    - M'entraîner : `3e94dee8` (étapes à ranger), O17a, O17b.
    - Me tester, à créer, même énoncé (piège : multiplier par x − 1) : O17a, numérateur du premier degré ; O17b, numérateur
      constant, comme 3/(x − 2) > 1.
18. Résoudre un problème avec une inéquation quotient
    - M'entraîner : `d982e7d4`, O18a.
    - Me tester : `d982e7d4` (la forme réduite est donnée) ; à créer, O18a : l'élève écrit l'inéquation et réduit lui-même
      (coût moyen, concentration).
19. Choisir la première étape
    - M'entraîner : `549b656e`, `717ad142`, O19a à O19d.
    - Me tester, à créer, même énoncé et mêmes cinq choix : O19a, dresser tout de suite le tableau de signes ; O19b, tout
      passer à gauche puis factoriser ; O19c, tout passer à gauche puis réduire au même dénominateur (inéquation) ; O19d,
      multiplier par le dénominateur (équation, valeur interdite écartée). Cinquième choix, toujours faux : développer.

- Modèles partagés, donc jamais modifiés ici : `9723b1e4`, `9c2d6688`, `584a0f72`, `02facc0a` (notion de fonction).
- Pas dans « Me tester » : `9ed8c72e` (il demande d'abord la valeur interdite et mélange les objectifs 14 et 15) ; `118c4696`
  (8 variations sur 10 donnent déjà le tableau) ; `3e94dee8`, `717ad142`, `549b656e` (valeurs fixes).
- Pas pris : les cinq « Choisir la première étape pour résoudre une équation » (`cfd0b806` à `4f77166a`, « équations et
  inéquations ») ; leurs choix ne parlent pas de tableau de signes.

## Étape 3 : les modèles (2026-12-30)

- Scripts : `docs/wip/questions/objectifs-2de-signes/` (`socle.py`, `g1.py` à `g3.py`, `essai.sh`). Dossiers :
  `scripts/questions/2de-objectifs-signes-dresser` (14), `-produit` (10), `-quotient` (13) ; 577 specs, 128 variations.
- Vu au format iPhone (base locale) : les 128 variations photographiées, énoncé et correction, sans formule en erreur ; une
  soixantaine d'images lues. Aucune réponse n'a été tapée à la main dans le navigateur : les réponses sont jugées par les specs.
- Écart assumé avec la liste : l'objectif 1 n'a qu'une ligne f(x) dans son tableau (la ligne de l'expression faisait doublon).
- Objectif 18 : taxi, sirop, perfusion (grandeurs continues, pour que la réponse soit un intervalle).

### Relecture : adresses (`/dev/modeles`, brouillons seulement)

| Sous-notion                                        | Modèles | Adresse                                                      |
| -------------------------------------------------- | ------- | ------------------------------------------------------------ |
| Fonctions affines, variations et signe             | 2       | `?noeud=2~8e239f0a-1c56-4f29-a3cd-870cb2787f0c&statut=draft` |
| Inéquations produit et quotient, tableau de signes | 30      | `?noeud=2~38aa84a9-03fc-4cbe-8ea6-d9035e251b4d&statut=draft` |
| Équations, équation quotient                       | 5       | `?noeud=2~401e157f-9477-41ab-b86d-4e8b3b45eb40&statut=draft` |

## Étape 4 : le fichier des objectifs (2026-12-30)

- `scripts/objectifs/chapitres/2-tableaux-de-signes.json` : 19 objectifs, 61 modèles, section « Les exercices » ; chaque modèle neuf
  sert dans les deux paquets.
- Séries à retirer (étape 5) : les Applications de « Signe de mx + p », « Signe d'un produit », « Signe d'un quotient »,
  « Équations et inéquations produit », « Inéquations quotient », « Équation quotient », et les deux Problèmes. Restent 12 séries :
  Cours, Méthodes, Bilans, Préparation.
