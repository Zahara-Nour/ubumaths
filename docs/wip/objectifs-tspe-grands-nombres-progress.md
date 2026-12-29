---
title: Objectifs du chapitre « Loi des grands nombres » (Tle spé)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Dompter le hasard à grande échelle : la loi des grands nombres » (Tle spé)

## Reprendre ici

- **État** : étapes 1 à 4 finies : les 28 objectifs sont en prod (écrits par David le 2026-12-29), vérifiés en base (6 groupes, section « Les exercices », 92 modèles tous publiés, « conformes au fichier »). Étape 5 préparée : simulation du retrait sans refus ; les 9 séries ne servent que dans ce modèle de chapitre (ni copie de classe, ni évaluation, ni devoir, ni séance).
- **Prochaine action** : accord de David reçu → ôter les 9 séries de `scripts/series/chapitres/T_SPE-grands-nombres.json` (worktree, PR), simuler `creer-series-chapitre.ts`, donner à David la commande `retirer-series-remplacees.ts --fichier … --publier`, vérifier en base ; puis étape 6 (`objectifs-lots.md`, archivage).
- **En attente de David** : son accord pour retirer du modèle de chapitre les 9 séries « Applications » et « Problèmes » (`seriesRemplacees`).
- **Pièges** : `1043c29e`, `38001c3f` et `dbee4649` servent aussi en Terminale complémentaire ; `4ccf75c2` et `a5fd6528`
  n'ont pas le niveau `T_SPE`. Ne pas les modifier sur place.
- **Worktree** : aucun (retiré au merge de #4822) ; en rouvrir un pour l'étape 5.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29, lecture seule)

- Un seul modèle de chapitre pour ce sujet, d'après les titres des modèles `T_SPE` et `T_COMP` :
  `ca3db65f-d553-4971-af74-0c343696abc3`, en brouillon, aucune classe liée, 28 séries.
- 25 points du programme : 17 attendus, 8 approfondissements.
- Sections : Préparation, Le cours, Les exercices (`038f4058`), Méthodes, Résumé, Bilan.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle, ajouts 14, 19 et 27 et n° 28 compris)

**Somme de deux variables aléatoires**

1. Trouver les valeurs que peut prendre la somme de deux variables aléatoires
2. Calculer la probabilité que la somme de deux variables aléatoires indépendantes prenne une valeur donnée
3. Calculer l'espérance de X + Y ou de aX + bY
4. Calculer la variance et l'écart type de aX + b
5. Calculer la variance et l'écart type d'une somme de deux variables aléatoires indépendantes
6. Choisir la propriété à utiliser pour l'espérance ou la variance d'une somme

**Décomposer une variable aléatoire en somme**

7. Écrire une variable aléatoire comme somme de variables plus simples
8. Calculer l'espérance d'une variable aléatoire qui est une somme de plusieurs autres
9. Calculer la variance d'une variable aléatoire qui est une somme de plusieurs variables indépendantes
10. Résoudre un problème sur un total : gain de plusieurs parties, durée de plusieurs trajets

**Espérance et variance de la loi binomiale**

11. Calculer l'espérance, la variance et l'écart type d'une variable de Bernoulli
12. Calculer l'espérance d'une variable qui suit une loi binomiale
13. Calculer la variance et l'écart type d'une variable qui suit une loi binomiale
14. Retrouver n et p à partir de l'espérance et de la variance d'une loi binomiale (ajout)
15. Calculer l'espérance et l'écart type d'un gain ou d'un coût qui dépend d'une loi binomiale

**Somme et moyenne d'un échantillon**

16. Calculer l'espérance de la somme et de la moyenne d'un échantillon
17. Calculer la variance et l'écart type de la somme d'un échantillon
18. Calculer la variance et l'écart type de la moyenne d'un échantillon
19. Trouver la taille d'échantillon qui donne à la moyenne un écart type assez petit (ajout)

**Inégalité de Bienaymé-Tchebychev**

20. Traduire « X est entre 40 et 60 » par une inégalité sur l'écart entre X et son espérance
21. Majorer la probabilité que X s'éloigne de son espérance
22. Minorer la probabilité que X soit dans un intervalle centré sur son espérance
23. Majorer la probabilité d'un écart quand il faut d'abord calculer l'espérance et la variance

**Moyenne d'un échantillon et loi des grands nombres**

24. Majorer la probabilité que la moyenne d'un échantillon s'éloigne de l'espérance
25. Choisir la démarche : une seule variable, une moyenne, ou une taille d'échantillon à trouver
26. Trouver la taille d'échantillon qui garantit une précision et un risque donnés
27. Trouver la précision garantie par une taille d'échantillon et un risque donnés (ajout)
28. Dire ce que la loi des grands nombres permet d'affirmer, ou non, dans une situation concrète

### Points du programme et objectifs

| Points        | Objectifs    |
| ------------- | ------------ |
| TSPE-518      | 1, 2         |
| TSPE-519      | 3, 6         |
| TSPE-520      | 5, 6         |
| TSPE-521      | 4, 5         |
| TSPE-522      | 11, 12       |
| TSPE-621      | 11, 13       |
| TSPE-523, 524 | 16           |
| TSPE-622      | 17, 18, 19   |
| TSPE-525      | 7            |
| TSPE-526      | 3, 8, 10, 15 |
| TSPE-527      | 5, 9, 10, 15 |
| TSPE-530      | 20 à 23, 25  |
| TSPE-531      | 24, 25, 27   |
| TSPE-532      | 28           |
| TSPE-533      | 26           |

Sans objectif :

- Démonstrations exigibles TSPE-528 et 623 (espérance et variance de la loi binomiale) : un raisonnement rédigé ne se
  corrige pas par une réponse ; leur série reste.
- Approfondissements TSPE-529, 534 à 539 et 624 : leurs séries (Algorithmes, « Pour aller plus loin ») restent.

Aucun modèle vu dans les séries du chapitre pour les n° 14 et 19. Le n° 27 n'existe que dans v3 de `5d1fe092`. Pour le
n° 28, `dc08795e` a une variation en situation (le dé), les deux autres sont des questions de cours.

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1. « Tiré de » = modèle neuf à côté ; l'original reste, le Bilan
s'en sert.

**Somme de deux variables aléatoires : validé par David le 2026-12-29**, `4643b941` (1re spé) compris. 14 modèles neufs.

1. Valeurs possibles d'une somme
   - M'entraîner : `c413489d`, `4643b941` (`1_SPE` seul : total de deux tours de roue).
   - Me tester, **1 à créer** : écrire l'ensemble des valeurs de X + Y ; deux couples donnent parfois la même somme.
2. Probabilité que la somme prenne une valeur donnée
   - M'entraîner : `c413489d`.
   - Me tester : les deux lois données (tiré de v1) ; situation concrète, lois à trouver soi-même (tiré de v2).
3. Espérance de X + Y ou de aX + bY
   - M'entraîner : `7974722d`.
   - Me tester : E(X) et E(Y) données, un coefficient parfois négatif (tiré de v1) ; situation concrète où l'élève écrit
     lui-même la somme, variables non indépendantes (**à créer**).
4. Variance et écart type de aX + b
   - M'entraîner : `32bf80ae`.
   - Me tester : la variance, pièges de a non mis au carré et de b ajouté (tiré de v2) ; l'écart type, a négatif (tiré de v3).
5. Variance et écart type d'une somme de variables indépendantes
   - M'entraîner : `71cb8ab7`.
   - Me tester : V(X − Y), piège de la soustraction (tiré de v2) ; V(aX + bY) (tiré de v3) ; σ(X + Y) à partir des deux
     écarts types (tiré de v4).
6. Choisir la propriété
   - M'entraîner : `02e88f5b`.
   - Me tester, **4 à créer**, même énoncé et mêmes choix : linéarité de l'espérance, sans indépendance ; variances qui
     s'ajoutent ; V(aX + b) ; variables non indépendantes, aucune de ces formules ne donne la variance de la somme.

Dans aucun paquet : `7a8a67fa` et `26e12581` (questions de cours à choix ; ils restent dans les séries de Cours et le Bilan).

**Décomposer une variable aléatoire en somme : validé par David le 2026-12-29.** 12 modèles neufs, dont 3 d'entraînement avec coup de pouce, un pour chacun des n° 7 à 9 : `e8e14e8f` mélange ces trois objectifs, il n'est dans aucun paquet et reste dans le Bilan.

7. Écrire une variable comme somme
   - M'entraîner : **1 à créer**, avec coup de pouce (d'après les variations de `e8e14e8f` sur ce sujet).
   - Me tester, même énoncé (« Quelle écriture est juste ? ») : un nombre de succès, pièges de nX₁, du produit et de la
     moyenne (tiré de v1) ; un total dont une partie a un coefficient, comme S = D + 4P (**à créer**).
8. Espérance d'une somme de plusieurs variables
   - M'entraîner : **1 à créer**, avec coup de pouce (d'après les variations de `e8e14e8f` sur ce sujet).
   - Me tester : n variables de même loi, à calculer d'abord pour une seule (tiré de v2) ; succès de deux sortes, avec deux
     probabilités (tiré de v3).
9. Variance d'une somme de plusieurs variables indépendantes
   - M'entraîner : **1 à créer**, avec coup de pouce (d'après les variations de `e8e14e8f` sur ce sujet).
   - Me tester : n variables de même loi, piège de n² (**à créer**) ; succès de deux sortes (tiré de v4).
10. Problème sur un total, espérance et écart type demandés
    - M'entraîner : `067236d7`.
    - Me tester, un par situation, tirés de `067236d7` : gain de n parties (v1) ; score formé de deux hasards différents
      (v2) ; durée de plusieurs allers et retours (v3).

**Espérance et variance de la loi binomiale : validé par David le 2026-12-29**, `4ccf75c2` et `a5fd6528` (pas de niveau `T_SPE`) compris. 11 modèles neufs.

11. Espérance, variance et écart type d'une variable de Bernoulli
    - M'entraîner : `4ccf75c2` (`T_COMP`, 1re techno), `1043c29e`, `a5fd6528` (`T_COMP`).
    - Me tester, **1 à créer** : situation concrète, les trois nombres demandés ; le pourcentage porte parfois sur le contraire.
12. Espérance d'une loi binomiale
    - M'entraîner : `dbee4649`.
    - Me tester : n et p donnés (tiré de v1) ; situation concrète, n et p à trouver (tiré de v2).
13. Variance et écart type d'une loi binomiale
    - M'entraîner : `38001c3f`.
    - Me tester : la variance, n et p donnés (tiré de v1) ; l'écart type dans une situation concrète (tiré de v2).
14. Retrouver n et p. Aucun modèle existant.
    - M'entraîner, **1 à créer**, avec coup de pouce.
    - Me tester, **2 à créer** : E(X) et V(X) données, piège de p = V/E ; E(X) et σ(X) données, piège de σ non mis au carré.
15. Gain ou coût qui dépend d'une loi binomiale
    - M'entraîner : `6f6edeac` (la forme aX + b y est donnée).
    - Me tester, l'élève trouve lui-même la forme aX + b, tirés de `6f6edeac` : points gagnés et perdus (v1) ; coût avec une
      partie fixe (v2) ; montant qui dépend des échecs, donc a négatif (v3).

**Somme et moyenne d'un échantillon : validé par David le 2026-12-29.** 11 modèles neufs.

16. Espérance de la somme et de la moyenne
    - M'entraîner : `de8fa591` (la somme seule) ; **1 à créer** sur la moyenne, avec coup de pouce.
    - Me tester, **1 à créer** : situation concrète, E(S) et E(M) demandées, piège de E(M) divisée par n.
17. Variance et écart type de la somme
    - M'entraîner : **1 à créer**, avec coup de pouce (d'après v1 de `aced2e6c`).
    - Me tester : V(S), piège de n² (tiré de v1 de `aced2e6c`) ; σ(S) à partir de σ, piège de nσ (**à créer**).
18. Variance et écart type de la moyenne
    - M'entraîner : **1 à créer**, avec coup de pouce (d'après v2 et v3 de `aced2e6c`).
    - Me tester : V(M) (tiré de v2) ; σ(M), piège de σ/n (tiré de v3).
19. Taille d'échantillon pour un écart type assez petit. Aucun modèle existant.
    - M'entraîner, **1 à créer**, avec coup de pouce.
    - Me tester, **2 à créer** : plus petit n tel que σ(M) soit au plus égal à une valeur ; par combien multiplier n pour
      diviser σ(M) par 2, 3 ou 10, piège de multiplier par ce même nombre.

Dans aucun paquet : `aced2e6c` (mélange les n° 17 et 18 ; reste dans le Bilan) et `044036b4` (vrai ou faux de cours).

**Inégalité de Bienaymé-Tchebychev : validé par David le 2026-12-29.** 12 modèles neufs.

20. Traduire un encadrement par un écart à l'espérance. Aucun modèle existant.
    - M'entraîner, **1 à créer**, avec coup de pouce.
    - Me tester, **3 à créer**, même énoncé : X strictement entre deux valeurs, piège de la largeur de l'intervalle ; X en
      dehors ; X à valeurs entières et bornes comprises (41 ≤ X ≤ 59 veut dire un écart strictement inférieur à 10).
21. Majorer la probabilité d'un écart
    - M'entraîner : **1 à créer**, avec coup de pouce (d'après v1, v4 et v5 de `0943e867`).
    - Me tester : la variance est donnée, piège de δ non mis au carré (tiré de v1) ; l'écart type est donné (tiré de v4).
22. Minorer la probabilité d'un intervalle centré
    - M'entraîner : **1 à créer**, avec coup de pouce (d'après v2 et v3 de `0943e867`).
    - Me tester, un seul modèle : l'intervalle est donné, pièges du contraire oublié et de la largeur (tiré de v3).
23. Majorer quand il faut d'abord calculer l'espérance et la variance
    - M'entraîner : **1 à créer**, avec coup de pouce (d'après v6 de `0943e867`).
    - Me tester : X suit une loi binomiale (**à créer**) ; somme de n variables indépendantes de même loi (tiré de v6).

Dans aucun paquet : `0943e867` (mélange les n° 21 à 23 ; reste dans le Bilan) et `b527b6f1` (vrai ou faux de cours).

**Moyenne d'un échantillon et loi des grands nombres : validé par David le 2026-12-29.** 14 modèles neufs (74 en tout).

24. Majorer la probabilité que la moyenne s'éloigne de l'espérance
    - M'entraîner : `95f73515` (v2 demande un minorant).
    - Me tester : la variance est donnée, pièges de n oublié et de δ non mis au carré (tiré de v1) ; fréquence de succès dans
      une situation concrète, variance p(1 − p) à calculer (**à créer**).
25. Choisir la démarche
    - M'entraîner : `b5fdf7c5`.
    - Me tester, **3 à créer**, même énoncé et mêmes choix : une seule variable ; la moyenne d'un échantillon ; une taille
      d'échantillon à trouver.
26. Taille d'échantillon
    - M'entraîner : `91db0034`, `5d1fe092` (v3 porte sur le n° 27).
    - Me tester : la variance est donnée, piège de l'arrondi par défaut (tiré de v1 de `91db0034`) ; proportion, variance
      p(1 − p) à calculer (tiré de v1 de `5d1fe092`) ; la probabilité donnée est celle d'être proche, « au moins 0,95 », piège
      de 0,95 pris pour le risque (**à créer**).
27. Précision garantie
    - M'entraîner : **1 à créer**, avec coup de pouce.
    - Me tester, un seul modèle : trouver δ, piège de la racine carrée oubliée (tiré de v3 de `5d1fe092`).
28. Ce que la loi des grands nombres permet d'affirmer
    - M'entraîner : **1 à créer**, en situation, avec coup de pouce.
    - Me tester, **3 à créer**, en situation, même énoncé, un par idée fausse : le hasard « se rattrape » après une longue
      série ; le nombre de succès se rapproche de np (c'est la fréquence qui se rapproche de p) ; la fréquence finit par
      être égale à p.

Dans aucun paquet : `dc08795e` (deux variations de cours sur trois ; reste dans la série de Cours et le Bilan).

## Relecture des 74 brouillons

`https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~<notion>` (aucun autre brouillon mêlé, relevé du 2026-12-29) :

- Sommes et concentration (objectifs 1 à 10, 16 à 28), 63 : `4b942a44-3384-4c6b-aad5-b4824b0b8df1`
- Loi binomiale (objectifs 11 à 15), 11 : `7f0932c3-16c8-4311-9864-f98d073bef9c`
