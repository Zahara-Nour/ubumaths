---
title: Objectifs de « Simplifier pour mieux calculer : les fractions » (3e)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Simplifier pour mieux calculer : les fractions » (3e)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : étapes 1 et 2 validées ; étape 3 : 16 modèles neufs en brouillon en prod (#4948), rangés et tagués par la migration
  `20261231132010` (#4956, appliquée et vérifiée le 2026-12-31).
- **Prochaine action** : après la relecture, simuler `scripts/questions/publier-lot.ts` sur les quatre dossiers `scripts/questions/3e-objectifs-fractions-*`,
  que David publie ; puis étape 4 (`scripts/objectifs/chapitres/3-fractions.json`, section « Les exercices » à proposer).
- **En attente de David** : relire les 16 brouillons (aucun autre brouillon mêlé) :
  - divisibilité (1) : `https://www.chiph.re/dev/modeles?statut=draft&noeud=3~0437884a-1089-4db7-8d0e-135585b00995`
  - écritures et comparaison (4) : `https://www.chiph.re/dev/modeles?statut=draft&noeud=3~df0b929e-ea8b-4f76-a7e3-8c19c7886184`
  - calculs et problèmes (11) : `https://www.chiph.re/dev/modeles?statut=draft&noeud=3~20b2daba-a64f-4020-96a7-8b13cad55139`
- **Pièges** : les calculs (n° 11 à 15) sont un automatisme du BO de 3e sans point de 3e ; leurs modèles sont classés
  en 4e et en 5e, à dire au moment des paquets. Modèles partagés : ne pas les découper sur place. `create-questions.ts --mettre-a-jour` ignore la
  consigne d'exercice (`exercise_instruction`) : un brouillon dont la consigne change ne la reçoit pas.
- **Worktree** : aucun (retiré après #4956) ; en rouvrir un pour l'étape 4, branche `feat/objectifs-3e-fractions-fichier`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre de 3e sur le sujet : `87b2f192-2acb-4780-93b8-39d086e98fbe`, en brouillon, aucune classe
  liée. Les chapitres de fractions de 4e, 5e et 6e sont d'autres années.
- 14 séries au fichier `scripts/series/chapitres/3-fractions.json` : 12 du bloc, 2 de Préparation.
- 3 points reliés, tous « attendu » : 3-001 (fraction irréductible), 3-003 (problèmes avec des fractions),
  3-010 (décomposer un entier en facteurs premiers).
- Automatismes du BO de 3e sans point relié : les quatre opérations sur les fractions, le dénominateur commun (pour
  additionner, soustraire, comparer), les critères de divisibilité par 2, 3, 5 et 9.

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle)

**Nombres premiers**

1. Utiliser les critères de divisibilité par 2, 3, 5 et 9
2. Dire si un nombre entier est premier
3. Décomposer un nombre entier en produit de facteurs premiers
4. Trouver le plus grand nombre de lots identiques
5. Trouver quand deux évènements réguliers se reproduisent ensemble

**Simplifier et comparer**

6. Dire si une fraction est irréductible
7. Rendre une fraction irréductible
8. Rendre irréductible une fraction avec de grands nombres
9. Mettre deux fractions au même dénominateur
10. Comparer deux fractions

**Calculer avec des fractions**

11. Additionner et soustraire des fractions
12. Multiplier des fractions
13. Donner l'inverse d'un nombre
14. Diviser des fractions
15. Calculer une expression avec plusieurs opérations sur des fractions

**Problèmes avec des fractions**

16. Choisir le calcul qui résout un problème de fractions
17. Calculer une fraction d'une quantité ou d'une autre fraction
18. Trouver la fraction qui reste
19. Résoudre un problème avec une fraction du reste
20. Retrouver une quantité quand on en connaît une fraction
21. Trouver combien de parts on peut faire dans une quantité

Couverture des points : 3-010 → 3 ; 3-001 → 6, 7, 8 ; 3-003 → 16 à 21. Automatismes : 1, 9 à 12 et 14 ; 13 et 15
reprennent la 4e. Sans point de 3e : 2, 4 et 5 (« Partages et rencontres », série gardée par David le 2026-12-12).

## Étape 2 : les paquets

### Nombres premiers (validés par David le 2026-12-31, reprises de 5e et de 2de comprises)

1. Critères de divisibilité
   - M'entraîner : `3dcfdeca` (5e, quel critère regarder), `3d0ef077` (5e, par quels nombres), `f7d51551` (3e, chiffre
     manquant).
   - Me tester : **O1a à créer** (cocher parmi 2, 3, 5 et 9 ; `cdf0c47d` de 2de demande aussi 4, absent du BO de 3e),
     `4f726d9f` (2de, chiffres possibles pour 3 ou 9).
2. Nombre premier
   - M'entraîner : `2539c3fc`, `415db113`, `00f35c55` (3e).
   - Me tester : `8443ff2e` (2de, cocher les premiers), `391b9111` (2de, premier ou divisible par 7, 11, 13).
3. Décomposer
   - M'entraîner : `afe95ea0`, `6458af89`, `77ab770d` (3e).
   - Me tester : `1550954d` (3e).
4. Lots identiques
   - M'entraîner : `57519bba` (5e, partager sans reste), `49a3d8ad` (3e).
   - Me tester : `34eaf30b` (2de).
5. Deux évènements ensemble
   - M'entraîner : `967a9f5b` (5e, multiple commun), `f4a88e1a` (3e).
   - Me tester : `b4e64f7e` (2de, dans combien de temps), `8ef5755b` (2de, à quelle heure).

Un modèle neuf. Les modèles classés en 5e ou en 2de sont repris tels quels, sans les modifier (accord de David).
`80eeb48a` (5e) est écarté : il mélange évènements et lots.

### Simplifier et comparer (validés par David le 2026-12-31, reprises d'autres niveaux comprises)

6. Dire si une fraction est irréductible
   - M'entraîner : `f15363a0`, `37ffa268` (3e, vrai ou faux corrigé par le site).
   - Me tester : `a3e32301` (2de, cocher les fractions irréductibles).
7. Rendre une fraction irréductible
   - M'entraîner : `13f6fed9`, `4f4a5c94` (4e), `acbd2280`, `c9d6c5db` (3e, dont les signes).
   - Me tester : **O7a à créer** (15/35, 63/14, 24/36 : s'arrêter trop tôt), **O7b à créer** (avec des signes moins).
8. Grands nombres
   - M'entraîner : `cd02a2c3`, `9ffa1a39`, `90dca27a` (3e).
   - Me tester : `a3043683` (2de, facteurs 2 et 3), `29bdaa0e` (2de, facteurs 7, 11, 13).
9. Même dénominateur
   - M'entraîner : `7d31c5f5` (étapes), `58af1504` (plus petit dénominateur commun), `65512a4b` (dénominateur donné), de 5e.
   - Me tester : **O9a à créer** (l'élève trouve lui-même le plus petit dénominateur commun).
10. Comparer
    - M'entraîner : `afcce2a3` (6e, choisir comment), `bc4a0af5` (5e, étapes), `80751843` (5e), `3326ea25` (2de).
    - Me tester : `46131d82` (5e, ranger trois fractions), **O10a à créer** (ranger avec des fractions négatives).

Quatre modèles neufs. Relevé des modèles de calcul et de problèmes fait en même temps (groupes 3 et 4 à proposer).

### Calculer avec des fractions (validés par David le 2026-12-31, reprises d'autres niveaux comprises)

11. Additionner et soustraire
    - M'entraîner : `9db94233` (première étape), `5156d89b` (additionner), `bd7c6362` (soustraire), de 5e.
    - Me tester : `67cbab0d` (2de, dénominateurs quelconques), `004e923e` (2de, un entier et une fraction).
12. Multiplier
    - M'entraîner : `27a04986` (par quoi commencer), `4bbe387a` (simplifier), `f705befd` (signes), de 4e.
    - Me tester : `b0e85617` (2de, simplifier avant), **O12a à créer** (avec des signes moins), **O12b à créer** (un entier
      par une fraction : multiplier aussi le dénominateur).
13. Inverse
    - M'entraîner : `3750edf5`, `62eae788`, `4115768c`, `f01928a5` (4e).
    - Me tester : `4115768c` (entier, 1/n, fraction), `f01928a5` (nombres négatifs, dont décimaux), de 4e.
14. Diviser
    - M'entraîner : `88a3bb60` (que faire), `30a906e7`, `a395f569`, `fe74cce1` (signes), de 4e.
    - Me tester : `4a06b0c3` (2de, deux fractions), `5cb79c4f` (2de, un entier et une fraction), `fe74cce1` (4e, signes).
15. Plusieurs opérations
    - M'entraîner : `b26f2413` (par où commencer), `a270c7aa`, `fe9bd8f6`, de 4e.
    - Me tester : `e4ce9977` (2de, produit prioritaire), `aba0cfc9` (2de, parenthèses).

Deux modèles neufs. Écartés : `2e15f34f` (2de, fractions à étages dans une expression), `c8b439d7` (3e, mélange somme,
produit et quotient dans un seul modèle).

### Problèmes avec des fractions (validés par David le 2026-12-31, reprises d'autres niveaux comprises)

16. Choisir le calcul
    - M'entraîner : `13c81b90` (3e), `077c297a` (4e), `74a3e618` (5e), `c848b5a4` (6e).
    - Me tester : **O16a à créer** (multiplier ou diviser : on cherche la partie, ou le tout), **O16b à créer** (1 − … − …
      ou une fraction du reste).
17. Fraction d'une quantité ou d'une fraction
    - M'entraîner : `a635df43` (4e), `eede19fb` (3e).
    - Me tester : **O17a à créer** (d'une quantité), **O17b à créer** (d'une fraction).
18. Fraction qui reste
    - M'entraîner : `92d75bb7`, `ac63bdae` (3e), `5e29a5ed` (5e, trois parts).
    - Me tester : `5b4e87ce` (2de).
19. Fraction du reste
    - M'entraîner : `845e4c44`, `1764d709` (3e), `46b95c39` (2de).
    - Me tester : `1764d709` (3e, la seconde part), `ee2d3659` (2de, ce qui reste à la fin).
20. Retrouver la quantité
    - M'entraîner : `13c81b90` (3e), **O20c à créer** (les étapes : une part, puis le tout), O20a, O20b.
    - Me tester : **O20a à créer** (on connaît la partie), **O20b à créer** (on connaît ce qui reste).
21. Nombre de parts
    - M'entraîner : **O21b à créer** (écrire la division, puis la calculer), O21a.
    - Me tester : **O21a à créer** (quantité entière ou en fraction).

Neuf modèles neufs, soit 16 pour le chapitre : O1a, O7a, O7b, O9a, O10a, O12a, O12b, O16a, O16b, O17a, O17b, O20a,
O20b, O20c, O21a, O21b. Écartés : `93998734` (3e) et `05818fa0` (4e), qui mélangent plusieurs objectifs.
