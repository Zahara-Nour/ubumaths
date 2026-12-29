---
title: Objectifs de « Répéter une expérience : l'indépendance » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Répéter une expérience : l'indépendance » (1re générale)

## Reprendre ici

- **État** : étapes 1 à 3 finies (5 modèles neufs publiés le 2026-12-29). PR #4842 : fichier des 14 objectifs et retrait des
  6 séries en double (accord de David le 2026-12-29).
- **Prochaine action** : après l'écriture par David, vérifier en base (nombre, groupes, ordre, section), puis simuler
  `retirer-series-remplacees.ts` ; après le retrait, étape 6 (aperçu, `objectifs-lots.md`, archivage).
- **En attente de David** : lancer `creer-objectifs-chapitre.ts --publier`, puis `retirer-series-remplacees.ts --publier`,
  depuis le dépôt principal à jour.
- **Pièges** : les modèles « Me tester » écrits pour la 1re spé n'ont pas le niveau `1_GEN` ; ne pas les prendre sans le
  dire à David, ni les modifier sans regarder où ils servent.
- **Worktree** : `../ubumaths-wt-objectifs-1gen-independance`, branche `feat/objectifs-1gen-independance-fichier`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[quantifier le hasard, 1re spé](../archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md).

## Relevé en prod (2026-12-29, lecture seule)

- Un seul modèle de chapitre de 1re générale sur ce sujet, d'après les titres :
  `2410d7cc-4c64-4937-b38f-fce28f6cb667`, brouillon, aucune classe liée, aucun document, 19 séries, aucun objectif.
- 9 points du programme reliés, tous attendus : 3 connaissances, 6 savoir-faire. Aucun approfondissement.
- Le chapitre de 1re spé « Quantifier le hasard » (`c7546180`) a déjà des objectifs sur les mêmes notions (ses n° 1 à
  17), avec leurs modèles publiés.

## Les 14 objectifs (validés par David le 2026-12-29)

**Probabilités conditionnelles**

1. Dire quelle probabilité décrit une phrase ou un pourcentage : celle de A, de « A et B », de B sachant A ou de A sachant B
2. Calculer une probabilité conditionnelle dans un tableau croisé
3. Calculer la probabilité de « A et B » quand je connais celle de B sachant A
4. Calculer la probabilité de B sachant A quand je connais celle de « A et B »

**Arbres pondérés**

5. Construire un arbre pondéré à partir d'un énoncé
6. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
7. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
8. Résoudre un problème concret avec des probabilités conditionnelles

**Indépendance et répétitions**

9. Dire si deux évènements sont indépendants
10. Calculer une probabilité avec deux évènements indépendants
11. Dire si les répétitions d'une épreuve sont indépendantes
12. Compléter l'arbre d'une épreuve de Bernoulli répétée deux, trois ou quatre fois
13. Calculer une probabilité quand on répète une épreuve de Bernoulli, jusqu'à quatre fois
14. Résoudre un problème concret où une épreuve se répète

### Couverture du programme

- Les 9 points sont touchés : probabilité conditionnelle (1 à 8), tableau croisé (2), arbre (5 à 8), indépendance de deux
  évènements (9, 10), répétition d'épreuves de Bernoulli (11 à 14).
- Le n° 11 n'est pas nommé par le programme ; il le suppose (« épreuves identiques et indépendantes »).
- Objectifs de la 1re spé non repris : partition de l'univers ; probabilité manquante dans un arbre ; deux épreuves
  différentes (arbre, tableau, calcul). Aucun des 9 points ne les demande.

## Les deux paquets de chaque objectif (étape 2)

(ids courts)

**Probabilités conditionnelles : validé par David le 2026-12-29.** Les mêmes paquets que les n° 1 à 4 de la 1re spé, rien à
créer. Les modèles marqués * ont les niveaux `2` et `1_SPE`, sans `1_GEN` ; pris tels quels, sans modifier le modèle.

1. Quelle probabilité décrit une phrase ou un pourcentage
   - M'entraîner : `23b6bb77`, `406224a9`, `31096bae`.
   - Me tester : B sachant A, `f6af5e47`* ; A sachant B, `a694b7f7`* ; A et B, `d641fc64`*.
2. Probabilité conditionnelle dans un tableau croisé
   - M'entraîner : `2745226e`, `4016b05c`, `77d6fedc`, `94b22887`.
   - Me tester : sachant la colonne, `f3e68e4b` ; sachant la ligne, `9afaf63d`* ; tableau sans totaux, `95da97a4`*.
3. P(A et B) quand je connais B sachant A
   - M'entraîner : `8513366b`, `15216ac9`*.
   - Me tester : choisir le bon produit, `c199622b`* ; énoncé en pourcentages, `e4e08488`*.
4. B sachant A quand je connais P(A et B)
   - M'entraîner : `462d5ee0`, `e0517333`*.
   - Me tester : choisir le bon quotient, `77dbd7ee`* ; énoncé en pourcentages, `cd9bec57`*.

Dans aucun paquet : `289a085b` (mélange les n° 3 et 4) et `cf548ea1` (P(A) et P(A et B) dans un tableau, programme de 2de).

**Arbres pondérés : validé par David le 2026-12-29.** Rien à créer. Même convention : * = sans `1_GEN`, pris tel quel.

5. Construire un arbre pondéré à partir d'un énoncé
   - M'entraîner : `1317fe6f`, `9d7c4d98`, `b28f4a68`, `6dd2f133` (corrige P(D) ou P(M), pas l'arbre).
   - Me tester : que mettre au premier niveau, `1317fe6f` ; compléter les pondérations, `4bea8daf`* (données directes) et
     `73bd7b5d`* (une donnée porte sur le contraire).
6. Évènement au bout de plusieurs branches
   - M'entraîner : `1cfc575d` (un seul chemin), `ca014a7e`*, `5ba712bc`.
   - Me tester : deux branches de départ, `d9644b58`* ; trois branches de départ, `65523dd1`*.
7. A sachant B quand l'arbre donne B sachant A
   - M'entraîner : `209861fb`, `69a05f98`.
   - Me tester : sachant B, `3de32945`* ; sachant le contraire de B, `3443eeb2`*.
8. Problème concret
   - M'entraîner et me tester : `2c116f4d` (données directes), `a9c71276` (dépistage), `201e64fd`* (P(A et B) donnée ou demandée).

Dans aucun paquet : `57847ca4` (sa v3 parle de « partition de l'univers », hors programme ici) et `d7507e78` (mélange lecture d'une
branche et branches à retrouver).

**Indépendance et répétitions : validé par David le 2026-12-29.** 5 à créer. Même convention : * = sans `1_GEN`.

9. Dire si deux évènements sont indépendants
   - M'entraîner : `3b882e87`, `ebe7e788`, `ab35bb06`*.
   - Me tester : tableau d'effectifs, `ab35bb06`* ; indépendants, `fcddb1e8`* ; non indépendants, `0df1d9d2`* ; incompatibles,
     `5d747014`* ; **1 à créer** : énoncé en pourcentages, comparer P(B) et B sachant A (définition donnée par le programme).
10. Calculer avec deux évènements indépendants
    - M'entraîner : `f213edb3`, `36010981`.
    - Me tester : intersection et réunion, `36010981` ; retrouver P(B), `903b9fd5`* ; évènement contraire, `b78c1386`*.
11. Répétitions indépendantes ou non
    - M'entraîner et me tester : `9a3a524b`* (niveau `T_SPE` : avec ou sans remise, roue, cartes, délégués).
12. Arbre d'une épreuve de Bernoulli répétée
    - M'entraîner : `42bb2d66`, `dd63a30a`*.
    - Me tester : deux tirages avec remise, `dd63a30a`* ; trois épreuves, `4c79583b`* ; quatre épreuves, nombre de chemins,
      `9dc2432e`*.
13. Probabilité d'une répétition, jusqu'à quatre fois
    - M'entraîner : `55f98836`, `f2ed0ea0`, `d8c9cb60`, `d5780995`.
    - Me tester : ordre donné, `8e705807`* ; exactement k succès, `b0734588`* ; au moins un succès, `ce25e6b7`*.
14. Problème concret où une épreuve se répète (la probabilité du succès est à trouver dans la situation)
    - M'entraîner : `a8ada6c5` ; **1 à créer** : la partie interrompue de Pascal et Fermat (cité par le programme).
    - Me tester, **3 à créer** : que des succès ou aucun ; au moins un ; exactement k.

Dans aucun paquet : `303aeac2` (univers noté avec un exposant) et `8f21362d` (arbre de trois épreuves différentes), de Tle spé ;
`b535b8fd` et `4bd92a32` (approfondissements en 1re spé) ; `fe6f5606`, `2f4f4ae0`, `22332630`, `38fe4cd5` (deux épreuves différentes).

## Étape 3 : les 5 modèles neufs (2026-12-29)

- Écrits par `docs/wip/questions/objectifs-1gen-independance.py`, avec les outils communs de la 1re spé.
- Vu à l'écran (base locale, format iPhone) : les 11 variations, chacune avec une réponse juste (acceptée) et une erreur prévue
  (refusée, message affiché). Non vues à l'écran : les étapes détaillées des corrections (relues en texte) et les coups de pouce.

## Étape 5 : séries retirées (accord de David, 2026-12-29)

- Retirées du modèle : Probabilité conditionnelle · Applications ; Arbres pondérés · Applications et Problèmes ; Indépendance ·
  Applications ; Répétition d'une épreuve de Bernoulli · Applications et Problèmes. Aucune ne sert ailleurs.
- Gardée : « Deux épreuves indépendantes · Applications » (deux épreuves différentes, aucun objectif ne les couvre).
- Ne sont plus ni dans un objectif ni dans une série du chapitre : `cf548ea1`, `d7507e78`, `82e6baff`.
