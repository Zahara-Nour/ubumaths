---
title: Objectifs de « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle complémentaire)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle complémentaire)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 31 objectifs écrits et relus en base ; retrait des 14 séries validé par David, fichiers prêts, simulation verte.
- **Prochaine action** : après le retrait lancé par David, vérifier en base (20 séries restent), puis étape 6 (`objectifs-lots.md`,
  archivage de ce journal).
- **En attente de David** : lancer `retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/T_COMP-binomiale.json --publier`
  depuis le dépôt principal à jour.
- **Pièges** : ne pas confondre avec le modèle de même titre en Tle spé (`9af1f828`, objectifs déjà faits). Beaucoup de
  modèles de questions sont partagés avec la 1re et la Tle spé : ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-binomiale-retrait`, branche `feat/objectifs-tcomp-binomiale-retrait`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[loi binomiale, Tle spé](../archive/wip/objectifs-tspe-binomiale-progress.md).

## Relevé en prod (2026-12-30, lecture seule)

- Un seul modèle de chapitre de Tle complémentaire sur ce sujet, d'après les titres :
  `3d30a181-6516-4df1-b270-f18f78f6e98a`, en brouillon, aucune classe liée, aucun document, aucune fiche, aucun objectif.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 29 points du programme : 25 attendus, 4 approfondissements (démonstrations TCOMP-304, 305, 306, 369).
- Séries : [`T_COMP-binomiale.json`](../../scripts/series/chapitres/T_COMP-binomiale.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Épreuves répétées et loi uniforme**

1. Écrire les couples ou les triplets formés avec plusieurs ensembles, et les compter
2. Écrire une issue d'une succession d'épreuves et compter toutes les issues
3. Dire si une variable aléatoire suit une loi uniforme
4. Calculer une probabilité avec une loi uniforme
5. Calculer l'espérance d'une loi uniforme

**Épreuve et schéma de Bernoulli**

6. Dire si une variable aléatoire suit une loi de Bernoulli, et donner cette loi
7. Calculer l'espérance et l'écart type d'une loi de Bernoulli
8. Dire si une expérience est un schéma de Bernoulli
9. Compléter l'arbre d'un schéma de Bernoulli
10. Calculer la probabilité d'une issue dans une succession d'épreuves indépendantes
11. Calculer la probabilité d'un évènement formé de plusieurs issues, comme « exactement un » ou « au moins un »

**Coefficients binomiaux et loi binomiale**

12. Compter les chemins qui donnent k succès dans un arbre
13. Trouver un coefficient binomial avec le triangle de Pascal
14. Trouver un coefficient binomial sans calcul, par symétrie ou parce que c'est un cas particulier
15. Dire si une variable aléatoire suit une loi binomiale, et donner n et p
16. Calculer la probabilité d'obtenir exactement k succès
17. Calculer la probabilité d'obtenir au moins un succès

**Probabilités cumulées et diagramme**

18. Traduire une phrase comme « plus de 3 succès » par une notation comme P(X > 3)
19. Calculer P(X ≤ k) avec une loi binomiale
20. Calculer P(X > k) ou P(X ≥ k) avec une loi binomiale
21. Calculer P(a ≤ X ≤ b) avec une loi binomiale
22. Lire le diagramme en bâtons d'une loi binomiale

**Espérance, seuils et décisions**

23. Calculer l'espérance et l'écart type d'une loi binomiale
24. Utiliser une espérance pour prévoir ou pour décider
25. Trouver le plus petit k pour lequel P(X ≤ k) atteint une valeur donnée
26. Trouver un intervalle qui contient X avec une probabilité donnée
27. Résoudre un problème concret avec une loi binomiale (stock, places d'avion, test d'une pièce)

**Probabilités conditionnelles**

28. Construire un arbre pondéré à partir d'un énoncé
29. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
30. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
31. Résoudre un problème concret avec des probabilités conditionnelles (test de dépistage, contrôle de qualité)

### Points du programme et objectifs

| Points         | Objectifs  |
| -------------- | ---------- |
| TCOMP-201, 330 | 1, 2       |
| TCOMP-285      | 3, 4       |
| TCOMP-357      | 5          |
| TCOMP-286, 295 | 6          |
| TCOMP-358, 359 | 7          |
| TCOMP-287      | 8          |
| TCOMP-360      | 9          |
| TCOMP-303      | 10, 11     |
| TCOMP-288      | 12         |
| TCOMP-296, 361 | 13         |
| TCOMP-362      | 14         |
| TCOMP-289, 367 | 15         |
| TCOMP-290      | 16, 17     |
| TCOMP-297      | 16 à 21    |
| TCOMP-292      | 22         |
| TCOMP-291, 363 | 23         |
| TCOMP-300      | 24         |
| TCOMP-299      | 25, 26, 27 |
| TCOMP-302      | 28 à 31    |

Les 25 points attendus ont chacun au moins un objectif. Sans objectif :

- les quatre démonstrations TCOMP-304, 305, 306, 369 : approfondissements ; leurs séries restent ;
- la programmation en Python (triangle de Pascal, planche de Galton, surréservation) : aucun point relié au chapitre n'en
  parle ; sa série reste.

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1.

**Épreuves répétées et loi uniforme : validé par David le 2026-12-30** (sept modèles classés en Tle spé seulement compris). 7 modèles
neufs.

1. Écrire les couples ou les triplets formés avec plusieurs ensembles, et les compter
   - M'entraîner : `71a12f45`, `db8b5dc8`, `21822e75` (Tle spé).
   - Me tester : cocher les éléments de A × B, `2f7df238` (Tle spé) ; cocher ceux de A², `0f524b2e` (Tle spé) ; compter les
     couples ou les triplets, piège de la somme (**à créer**).
2. Écrire une issue d'une succession d'épreuves et compter toutes les issues
   - M'entraîner : `bd9b293f` (Tle spé).
   - Me tester, rien à créer : `2568ec77`, `b6df13de`, `dae1702b` (Tle spé).
3. Dire si une variable aléatoire suit une loi uniforme
   - M'entraîner : `37ae6b00`.
   - Me tester, **3 à créer**, même énoncé et mêmes choix : loi uniforme ; probabilités inégales ; probabilités égales, mais
     valeurs autres que 1, 2, …, n (cas absent de `37ae6b00`).
4. Calculer une probabilité avec une loi uniforme
   - M'entraîner : `3cb90b97`.
   - Me tester, **2 à créer**, situation concrète, loi non donnée : « au moins k », « plus de k » ; « entre a et b, compris ».
5. Calculer l'espérance d'une loi uniforme
   - M'entraîner : `b71b4874`.
   - Me tester, **1 à créer** : situation concrète, loi non donnée, piège de n/2.

**Épreuve et schéma de Bernoulli : validé par David le 2026-12-30** (modèles de 1re et de Tle spé compris). 1 modèle neuf.

6. Dire si une variable aléatoire suit une loi de Bernoulli, et donner cette loi
   - M'entraîner : `ef34cc66`, `77498f1b`.
   - Me tester : cocher les variables qui suivent une loi de Bernoulli, pièges d'un gain à deux valeurs autres que 0 et 1 et d'un
     nombre de succès sur plusieurs épreuves (**à créer**) ; donner P(X = 1) et P(X = 0), `1978aebc` (Tle spé).
7. Calculer l'espérance et l'écart type d'une loi de Bernoulli
   - M'entraîner : `4ccf75c2`, `1043c29e`, `a5fd6528`.
   - Me tester, rien à créer : `c5973dfb` (Tle spé), qui demande aussi la variance.
8. Dire si une expérience est un schéma de Bernoulli
   - M'entraîner : `c9413261`.
   - Me tester, rien à créer : `5c7519bf`, `4c370b7c`, `b0d0ef53` (Tle spé).
9. Compléter l'arbre d'un schéma de Bernoulli
   - M'entraîner : `42bb2d66`, `4d0ee639`.
   - Me tester, rien à créer : `4c79583b` (1re spé).
10. Calculer la probabilité d'une issue dans une succession d'épreuves indépendantes
    - M'entraîner : `7e357962`, `f2ed0ea0`.
    - Me tester, rien à créer : `b278031a`, `991f71d7` (Tle spé).
11. Calculer la probabilité d'un évènement formé de plusieurs issues
    - M'entraîner : `d8c9cb60`, `d5780995` (1re), `b535b8fd` (1re spé), `e82450c7` (Tle spé).
    - Me tester, rien à créer : `cfa45942` (« exactement un »), `22ed9bcd` (« au moins un ») (Tle spé), trois probabilités
      différentes. La même épreuve répétée est testée aux n° 16 et 17.

**Coefficients binomiaux et loi binomiale : validé par David le 2026-12-30** (modèles de Tle spé et techno compris). 1 modèle neuf. Le calcul de coefficients
par les factorielles (`9cdc25f2`, `68d53698`, Tle spé) n'est pas pris : hors du programme de ce niveau.

12. Compter les chemins qui donnent k succès dans un arbre
    - M'entraîner : `4d0ee639`, `07ebdcbe`.
    - Me tester, rien à créer : `24c08ff5` (Tle spé).
13. Trouver un coefficient binomial avec le triangle de Pascal
    - M'entraîner : `04e65a91`, `ef3c495c`, `98ce1795` (Tle techno).
    - Me tester : passer d'une ligne donnée à la suivante, `55dc4adf` (Tle spé) ; aucune ligne donnée, l'élève construit le triangle
      jusqu'à la bonne ligne, pièges d'une ligne ou d'une colonne de décalage (**à créer**).
14. Trouver un coefficient binomial sans calcul
    - M'entraîner : `4dcbae71`, `970dab52`.
    - Me tester, rien à créer : `aeae81dd` (cas particuliers), `4d7c07ba` (symétrie) (Tle spé).
15. Dire si une variable aléatoire suit une loi binomiale, et donner n et p
    - M'entraîner : `9fa1b0e9`, `50fec39e`, `30b597c3`, `4ff9d049`.
    - Me tester, rien à créer : `a125d2bd`, `7284b1b3`, `7f589107` (Tle spé).
16. Calculer la probabilité d'obtenir exactement k succès
    - M'entraîner : `e56be9b5` (Tle spé, techno), `a95a9c0d`, `a3aa8f4a` (Tle spé).
    - Me tester, rien à créer : `067df4b5`, `3c80bd46` (Tle spé).
17. Calculer la probabilité d'obtenir au moins un succès
    - M'entraîner : `d8c9cb60`, `a95a9c0d`, `a3aa8f4a` (Tle spé).
    - Me tester, rien à créer : `fc407a50`, `3f020576` (Tle spé).

**Probabilités cumulées et diagramme : validé par David le 2026-12-30** (modèles de 1re et de Tle spé compris). 2 modèles neufs. « Me tester » des n° 19 à 21 : à
la calculatrice, sans table, dans une situation concrète.

18. Traduire une phrase par une notation
    - M'entraîner : `3bd19f82`, `9c04693a` (1re spé et techno).
    - Me tester, rien à créer : `45981bfb`, `bb974bc5` (1re spé).
19. Calculer P(X ≤ k)
    - M'entraîner : `1220760b` (Tle spé).
    - Me tester, rien à créer : `bcaeb7a6`, `a5cf16f8` (Tle spé).
20. Calculer P(X > k) ou P(X ≥ k)
    - M'entraîner : `796e5353` (Tle spé), `f7aa89d4`, `f0c8c1fc`, `1220760b` (Tle spé).
    - Me tester, rien à créer : `8195c7ab`, `c4f411f5` (Tle spé).
21. Calculer P(a ≤ X ≤ b)
    - M'entraîner : `4943ca05`, `7a58b19e`, `1220760b` (Tle spé).
    - Me tester, rien à créer : `3740a4fb`, `76a86ffc` (Tle spé).
22. Lire le diagramme en bâtons d'une loi binomiale
    - M'entraîner : `bacd052e` (sa v3 fait compléter le programme Python qui trace le diagramme).
    - Me tester, **2 à créer** : calculer une probabilité comme P(X ≤ 2) en ajoutant des bâtons ; retrouver p parmi trois valeurs,
      d'après la place des plus grands bâtons.

**Espérance, seuils et décisions : validé par David le 2026-12-30** (modèles de Tle spé compris). 4 modèles neufs. `72bd0a54` (Tle spé) n'est pas
pris : sa v1 cherche un nombre d'épreuves, ce qui n'est pas un objectif de ce chapitre.

23. Calculer l'espérance et l'écart type d'une loi binomiale
    - M'entraîner : `dbee4649`, `38001c3f`.
    - Me tester, rien à créer : `26989834` (espérance), `19c6f263` (écart type) (Tle spé), situations concrètes.
24. Utiliser une espérance pour prévoir ou pour décider
    - M'entraîner : `480b58aa` ; prix équitable et gain moyen (**à créer**, tiré de v1, v3 et v4 de `fea56448`, sans la loi
      géométrique).
    - Me tester, **3 à créer**, loi non donnée : gain moyen d'un jeu avec une mise, loi binomiale ; prix qui rend un jeu équitable,
      loi uniforme ou de Bernoulli ; choisir entre deux offres en comparant deux espérances.
25. Trouver le plus petit k pour lequel P(X ≤ k) atteint une valeur donnée
    - M'entraîner : `9c6e9e04`, `6c80b4ec`.
    - Me tester, rien à créer : `e8694f14`, `0ceeb367` (Tle spé).
26. Trouver un intervalle qui contient X avec une probabilité donnée
    - M'entraîner : `9c6e9e04`, `6c80b4ec`.
    - Me tester, rien à créer : `8d9d2c8f`, `0accc508` (Tle spé).
27. Résoudre un problème concret avec une loi binomiale
    - M'entraîner : `ac0b2c8f`.
    - Me tester, rien à créer : `84edae7b` (avion), `45d7126c` (stock), `6c7e406a` (pièce) (Tle spé).

**Probabilités conditionnelles : validé par David le 2026-12-30** (modèles de 2de, de 1re et de Tle spé compris). 1 modèle neuf (16 en tout). Presque tous les modèles
existants sont ceux de 1re, déjà dans les séries du chapitre.

28. Construire un arbre pondéré à partir d'un énoncé
    - M'entraîner : `1317fe6f` (2de, 1re générale), `6dd2f133` (1re).
    - Me tester, rien à créer : `4bea8daf`, `73bd7b5d` (2de, 1re spé).
29. Calculer la probabilité d'un évènement au bout de plusieurs branches
    - M'entraîner : `ca014a7e`, `57847ca4`, `5ba712bc` (1re).
    - Me tester, rien à créer : `d9644b58` (arbre donné, 1re spé), `556eba1f` (trois machines, sans arbre, Tle spé).
30. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
    - M'entraîner : `209861fb` (2de, 1re générale), `69a05f98`.
    - Me tester, rien à créer : `3de32945`, `3443eeb2` (1re spé).
31. Résoudre un problème concret avec des probabilités conditionnelles
    - M'entraîner : `a9c71276`, `2c116f4d`, `94b22887`, `201e64fd` (1re, sauf le premier, aussi `T_COMP`).
    - Me tester : contrôle de qualité à trois machines, `7273068d` (Tle spé) ; test de dépistage, `f0239d72` (Tle spé) ; le même
      test dans deux populations, comparer P_T(M) et conclure (**à créer**, d'après le thème du programme sur les tests).

Écarté : `fea56448` (utiliser l'espérance), dont v2 et v5 portent sur la loi géométrique, un autre chapitre. Un objectif prend un
modèle entier, sans choisir ses variations : à découper pour le n° 24.

## Étape 3 : les modèles neufs (2026-12-30)

Dossiers `scripts/questions/tcomp-objectifs-binomiale-uniforme/` (7 : n° 1, 3, 4, 5), `…-loi/` (4 : n° 6, 13, 22) et
`…-decisions/` (5 : n° 24, 31), écrits par `g1.py`, `g2.py`, `g3.py` ([dossier](questions/objectifs-tcomp-binomiale/)). Ne plus
relancer ces scripts une fois les `id` écrits.

- Specs vertes ; simulation de création en prod : 16 à créer, 0 refus.
- Essai en base locale : les 41 variations vues au format iPhone, énoncé et correction ; aucune correction trop large.
- Le contrôle `formules.mjs` signale `\unit{€}` comme inconnu : c'est une commande de l'appli, bien affichée à l'écran.
- Brouillons créés en prod par David le 2026-12-30 (7 + 4 + 5). Rangement : 16 rangés, 0 refus ; test d'intégration vert.
- À regarder pendant la relecture : O22a pose P(X ≤ 2), mais aussi P(X ≥ 4) et P(2 ≤ X ≤ 4).
- Revue de sécurité de la migration de rangement : rien de bloquant.

## Relecture des 16 brouillons (validée par David le 2026-12-30, puis publiés : 7 + 4 + 5)

`https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~<branche>` :

- Probabilités (n° 3 à 6, 22, 24, 31), 14 : `99d61abc-f362-43c1-b745-d3e3da9003dd`
- Dénombrement (n° 13), 1 : `069f81b0-ec73-461e-85e4-9759baa37bb2`
- Ensembles (n° 1), 1 : `9bf01295-e760-4f2d-9054-55abe581a376`

## Étape 4 : le fichier des objectifs

[`gen-objectifs.mts`](questions/objectifs-tcomp-binomiale/gen-objectifs.mts) `<racine> <sortie>` écrit
`scripts/objectifs/chapitres/T_COMP-binomiale.json`. Il met d'office les séries Applications et Problèmes dans
`seriesRemplacees` : ce n'est qu'une proposition, à trancher avec David à l'étape 5. Son affichage liste, par série, les modèles
qui ne sont dans aucun objectif (surtout dans les deux groupes de probabilités conditionnelles, et `fea56448`).

## Étape 5 : séries retirées (validé par David le 2026-12-30)

Les 14 séries Applications et Problèmes, rattachées à ce seul chapitre. Neuf de leurs modèles ne sont dans aucun objectif, mais
restent chacun dans un Bilan : `fea56448`, `9d7c4d98`, `1cfc575d`, `0bcf9fae`, `b90cefd3`, `f3e68e4b`, `4016b05c`, `289a085b`,
`77d6fedc`. Restent 20 séries : Préparation, Cours, Méthodes, Démonstrations, Algorithmes et Bilans.
