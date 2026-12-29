---
title: Objectifs de « Évoluer au même taux : les suites géométriques » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Évoluer au même taux : les suites géométriques » (1re générale)

## Reprendre ici

- **État** : étape 1 ; liste de 14 objectifs proposée. Rien d'écrit en prod.
- **Prochaine action** : après la validation de la liste, proposer les paquets du groupe « Suites géométriques ».
- **En attente de David** : valider la liste (étape 1).
- **Pièges** : termes strictement positifs seulement (BO) : des modèles de 1re spé tirent des termes ou des raisons
  négatifs (`cea65372`, `fcf1057e`, `727fb88a`, `cf51cb93`, `e67b1cbd` v3, `fc921674` v1), ne pas les prendre.
  Notation u(n) avant u_n. Ni logarithme, ni somme de termes, ni algorithme, ni démonstration. Fonctions exponentielles
  et taux moyen : lot voisin `1gen-exponentielles`.
- **Worktree** : `../ubumaths-wt-objectifs-1gen-geometriques`, branche `feat/objectifs-1gen-geometriques`.

Démarche : skill `/objectifs-chapitre`. Gabarits les plus proches :
[suites (1re spé)](../archive/wip/objectifs-1spe-suites-progress.md) et le lot `1gen-variation-lineaire`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `c26b9e6b-1987-47a0-bb5f-8656d2a41e23`, en brouillon, aucune classe liée, aucun objectif.
- 12 points du programme, tous attendus, aucun approfondissement.
- Séries : 17 dans [`1_GEN-geometriques.json`](../../scripts/series/chapitres/1_GEN-geometriques.json) et le
  [journal des séries](../archive/wip/series-1gen-geometriques-progress.md).

## Étape 1 : la liste (proposée le 2026-12-29, à valider)

**Suites géométriques**

1. Reconnaître une suite géométrique
2. Trouver la raison d'une suite géométrique
3. Exprimer le terme général d'une suite géométrique en fonction de n
4. Calculer n'importe quel terme d'une suite géométrique
5. Donner le sens de variation d'une suite géométrique
6. Placer les premiers termes d'une suite géométrique sur un graphique
7. Retrouver une suite géométrique à partir de son nuage de points

**Modéliser une évolution exponentielle**

8. Dire si une évolution est linéaire, exponentielle, ou ni l'une ni l'autre
9. Passer d'un pourcentage d'évolution à la raison d'une suite géométrique, et inversement
10. Traduire une situation par une suite géométrique
11. Trouver la formule d'un motif multiplié par le même nombre à chaque étape
12. Calculer la valeur d'un placement à intérêts composés
13. Trouver à partir de quand une évolution exponentielle franchit un seuil
14. Trouver à partir de quand une évolution exponentielle dépasse une évolution linéaire

### Points du programme

| Objectifs | Points (1GEN-)        |
| --------- | --------------------- |
| 1, 2      | 028                   |
| 3         | 029                   |
| 4         | 039, 057              |
| 5         | 030                   |
| 6, 7      | 031, 041, 058         |
| 8         | 038 (partie discrète) |
| 9 à 12    | 056 (partie discrète) |
| 13        | 044, 061, 058 (nuage) |

Les 12 points sont couverts pour les suites ; la partie « continu » de 038, 056, 044 et 061 revient au chapitre des
fonctions exponentielles. L'objectif 14 ne vient d'aucun point : il vient de la situation « modèle de Malthus » du BO.
