---
title: Objectifs de « Résumer une série : médiane et quartiles » (3e)
date: 2026-12-31
status: étapes 1 et 2 validées, étape 3 — objectifs écrits en prod, séries en double retirées, reste une question du Bilan
---

# Objectifs du chapitre « Résumer une série : médiane et quartiles » (3e)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : 11 objectifs et paquets validés. Les 26 modèles sont en prod, rangés sur leur nœud et leur point
  (#4952, #4955, migration `20261231134931` appliquée et vérifiée en base le 2026-12-31).
- **Publication** : les 26 modèles relus et publiés par David le 2026-12-31.
- **Étape 4** : `scripts/objectifs/chapitres/3-statistiques.json` (#4963) écrit en prod par David le 2026-12-31 : 11
  objectifs, 35 modèles, relus en base.
- **Étape 5** : six séries retirées par David le 2026-12-31 (#4968), relu en base : 8 séries restent, objectifs conformes.
- **Prochaine action** : si David l'accorde, ôter du Bilan (`06d9b0ab`) la variation 5 de `1bd7378d` (`[0,1,2,6]`, simulation
  verte) : petite PR, puis `creer-series-chapitre.ts --retoucher … --publier` par David. Ensuite étape 6 : aperçu, lot « fait »,
  journal archivé (les pièges sont déjà dans la skill).
- **En attente de David** : son avis sur cette question du Bilan (écart interquartile, au programme de 2de seulement).
- **Pièges** : les modèles de 3e servent aussi à la 2de (Préparation, Bilan, Cours) et ceux de 4e au chapitre de 4e : créer à
  côté, jamais découper sur place. L'écart interquartile n'est pas au programme de 3e (il est en 2de).
- **Worktree** : aucun ; en ouvrir un pour la retouche du Bilan.

Démarche : skill `/objectifs-chapitre`. Voisin : [statistiques de 2de](../archive/wip/objectifs-2de-statistiques-progress.md).

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre de statistiques en 3e : `927de39e-4f5e-49e4-b068-3fa9a315002d`, en brouillon, aucune classe
  liée, 13 séries.
- 6 points du programme (3-028, 029, 030, 032, 056, 062), tous attendus, aucun approfondissement.
- Séries : [`3-statistiques.json`](../../scripts/series/chapitres/3-statistiques.json).

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle)

**Effectifs cumulés, médiane et quartiles**

1. Calculer des effectifs cumulés croissants
2. Dire combien de valeurs sont plus petites ou plus grandes qu'un nombre donné
3. Trouver la médiane d'une série donnée par un tableau d'effectifs ou un diagramme en barres
4. Trouver les quartiles d'une série donnée par un tableau d'effectifs ou un diagramme en barres
5. Dire ce que signifient la médiane et les quartiles d'une série

**Boîtes à moustaches**

6. Lire la médiane, les quartiles et l'étendue sur une boîte à moustaches
7. Dire quelle part des valeurs se trouve entre deux repères d'une boîte à moustaches
8. Construire la boîte à moustaches d'une série
9. Comparer deux séries avec leurs boîtes à moustaches

**Avec le tableur**

10. Choisir la formule de tableur qui calcule une moyenne, une médiane ou une étendue
11. Trouver le nombre affiché par une formule de tableur

### Points du programme

| Objectifs | Points (3-)                                                              |
| --------- | ------------------------------------------------------------------------ |
| 1, 2      | 028                                                                      |
| 3         | 056                                                                      |
| 4         | 029                                                                      |
| 6         | 062                                                                      |
| 8         | 030                                                                      |
| 10, 11    | 032                                                                      |
| 5, 7, 9   | BO : « comprendre et interpréter », « utiliser des boites » (sans point) |

Les 6 points sont couverts. Hors de la liste : moyenne pondérée, médiane d'une petite série, étendue d'une liste, valeur
extrême (4e, dans « Préparation ») ; écart interquartile (2de).

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Effectifs cumulés, médiane et quartiles : validé par David le 2026-12-31.** 12 modèles à créer.

1. Effectifs cumulés croissants
   - Me tester, à créer : O1a depuis un tableau, plusieurs cumuls à donner ; O1b depuis un diagramme en barres. Erreurs :
     effectif seul recopié, cumul arrêté une valeur trop tôt.
2. Combien de valeurs plus petites ou plus grandes
   - Me tester, à créer : O2a « k ou moins » / « moins de k » ; O2b « k ou plus » / « plus de k ». Erreurs : k compté à tort
     ou oublié, mauvais côté.
3. Médiane
   - M'entraîner : `96992ea8` (5 variations, toutes sur l'objectif), `f51430d2` (le rang), `2461c13c` (deux classes).
   - Me tester, à créer : O3a tableau, une valeur centrale ou deux égales ; O3b tableau, deux valeurs centrales différentes
     (absent de `96992ea8`, qui écarte ce cas) ; O3c diagramme en barres.
4. Quartiles
   - M'entraîner : `acaa7317` (4 variations, dont une liste de valeurs), `fd34227a` (le rang).
   - Me tester, à créer, Q1 et Q3 demandés ensemble : O4a tableau, effectif total multiple de 4 ; O4b tableau, effectif total
     non multiple de 4 ; O4c diagramme en barres.
5. Signification de la médiane et des quartiles
   - M'entraîner : `e8990535` (modèle de 4e, la médiane).
   - Me tester, à créer : O5a choisir la phrase juste (médiane, Q1 ou Q3) ; O5b « au moins combien d'élèves… ».

Écartés : `6acde723` (mêle 1 et 2 ; reste dans le Bilan) ; `7de4ad1d` et `80a36c86` (quartiles seulement, écrits pour la 2de,
contexte de lycée) ; `82ba1365` (2de, sans contexte).

**Boîtes à moustaches : validé par David le 2026-12-31.** 9 modèles à créer.

6. Lire une boîte
   - Me tester, à créer : O6a médiane, Q1 et Q3 ensemble ; O6b l'étendue. Erreurs : repères échangés, bouts de la boîte pris
     pour les bouts des moustaches.
7. Part des valeurs entre deux repères
   - M'entraîner : `8d89ae4e` (sélection par le premier quartile).
   - Me tester, à créer : O7a le pourcentage (« environ ») ; O7b le nombre d'élèves, l'effectif total étant donné. Erreurs :
     partie longue prise pour une partie nombreuse, une part comptée en trop ou en moins.
8. Construire
   - M'entraîner : `9a9026fc` (indicateurs, liste, tableau), `c2dec3b3` (les étapes).
   - Me tester, à créer : O8a les cinq indicateurs donnés dans le désordre ; O8b une liste de valeurs ; O8c un tableau
     d'effectifs.
9. Comparer deux séries
   - Me tester, à créer : O9a la plus grande médiane et la plus grande étendue ; O9b dans quelle classe au moins la moitié (ou
     les trois quarts) des élèves ont 12 ou plus.

Écartés : `1bd7378d` (mêle 6, 7, 9 et l'écart interquartile ; reste dans le Bilan, sa variation 5 est à en ôter à l'étape 5) ;
`ed230d35` (cours) ; `b73677c8`, `adfcb8ae`, `7703f666` (2de ; les deux premiers demandent l'écart interquartile).

**Avec le tableur : validé par David le 2026-12-31.** 5 modèles à créer.

10. Choisir la formule
    - Me tester, à créer : O10a moyenne ou médiane ; O10b étendue (MAX − MIN). Erreurs : `;` au lieu de `:`, fonction
      confondue, plage fausse, MAX seul, dernière cellule moins la première.
11. Trouver le nombre affiché
    - Me tester, à créer : O11a `=MOYENNE(…)` ; O11b `=MEDIANE(…)`, colonne non rangée ; O11c `=MAX(…)-MIN(…)`. Erreurs :
      somme non divisée, valeur du milieu de la colonne, dernière moins première.

Écarté : `5c092e43` (quatre variations sur 10, une sur 11 ; partagé avec la 4e ; reste dans le Bilan).
