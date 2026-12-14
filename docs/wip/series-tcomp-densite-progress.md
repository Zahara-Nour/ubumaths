# Chantier `series-tcomp-densite` — séries « Je vérifie que j'ai compris », Lois à densité (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés (page à cocher publiée) · **Prochaine action** : la
  réponse de David aux six questions ci-dessous, puis la phase 0 du lot (13 modèles neufs, erreurs prévues de 12
  publiés) · **En attente de David** : validations 1 et 2 (découpage et composition) · **Pièges en cours** : modèle de
  chapitre sans chapitre de classe lié (0 publication) ; titres « Term Comp · Loi uniforme · … » déjà pris par la loi
  uniforme discrète (ch. 3), d'où « Loi uniforme sur [a ; b] » · **Worktree / branche** : aucun (journal sur `main`).

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Modéliser une durée aléatoire : les lois à densité »**,
  `f8f6c2af-766d-4805-ac63-9feb46d737a5`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 18 points reliés : TCOMP-308 (notion de densité), 370 (probabilité = aire), 309 (fonction de répartition), 310, 371
  (espérance, variance en intégrales), 311, 372, 373, 374 (loi uniforme : densité, répartition, espérance, variance),
  312, 375, 376 (loi exponentielle : densité, répartition, espérance), 313 (absence de mémoire), 314 (est-ce une
  densité ?), 315 (calculer des probabilités), 316 (calculer l'espérance), 317, 318 (exemples d'algorithme :
  Bernoulli ou dé à partir de U[0 ; 1], somme de n variables).
- BO : ni démonstration, ni approfondissement. Thème d'étude « Temps d'attente » : désintégration radioactive (demi-vie),
  durée de vie d'un composant, durée entre deux appels, bus et paradoxe de l'inspection ; exemple d'algorithme
  « simulation d'une loi exponentielle à partir d'une loi uniforme ».
- Arbre (sous « Probabilités › Autres lois » `5c6cb025`) : densité et aire (`dffd548b`), fonction de répartition
  (`c9e0c49a`), espérance et variance (`d3759728`), loi uniforme continue (`81dc08e8`), loi exponentielle (`a91e2bf0`),
  absence de mémoire (`e50f72be`, partagé avec la géométrique).

## Inventaire (prod, publiés, 2026-12-15)

20 modèles publiés `T_COMP` (dont 3 aussi T_SPE ou 1re), exportés et lus variation par variation ; tous retenus :

| Nœud                     | Modèles                                                                                                                                |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| densité et aire          | `d0082259` Cours (4 var.), `3cfcc718` constante k (2), `6b26aba3` aire (1), `c6b5894c` expo (3), `89e16891` uniforme (3)               |
| espérance et variance    | `00363538` Cours E (4), `85cdeead` Cours V (4), `df88eea9` E par une intégrale (3)                                                     |
| fonction de répartition  | `402235c3` (5 : 2 choix, 3 calculs)                                                                                                    |
| loi uniforme continue    | `dcb2ce9c` densité (4), `7e7533e9` variance (4), `d9ac0141` répartition (1), `441d7ed2` attente moyenne (1)                            |
| loi exponentielle        | `ee932813` densité (5), `970c2469` répartition (5), `63ee5d66` durée moyenne (1)                                                       |
| absence de mémoire       | `88202a40` (1)                                                                                                                         |
| simulation, échantillons | `2bf630e5` Bernoulli par random() (3, 1re spé + Tle comp.), `b107cbf1`, `c1e35c06` moyenne d'un échantillon (3 + 3, T_SPE + Tle comp.) |

Aucune carte de cours, aucune Méthode, aucun problème de demi-vie ni de bus en dehors de `441d7ed2`, rien sur la
simulation d'un dé à partir de random() ni d'une loi exponentielle : à écrire (W1 à W13).

**Sans erreur prévue** (`question:specs`) : `3cfcc718`, `6b26aba3`, `c6b5894c`, `89e16891`, `df88eea9`, `63ee5d66`,
`88202a40`, `d9ac0141`, `441d7ed2`, `2bf630e5` (v0) (10) ; Préparation : `2af6296f`, `bad86bec` (2).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-tcomp-densite-composition.py`](questions/series-tcomp-densite-composition.py).
Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/JVZvJJXmn2W94wpbSij7NU (capacité `db`).

| Partie                   | Groupe (rangement)                                         | Types · questions                                      | À écrire                |
| ------------------------ | ---------------------------------------------------------- | ------------------------------------------------------ | ----------------------- |
| Lois à densité           | Densité et probabilité (densité et aire)                   | Cours 5 · Méthodes 4 · Applications 7                  | W1 · W2 · W3            |
| Lois à densité           | Fonction de répartition (fonction de répartition)          | Cours 3 · Applications 3                               | W4 · —                  |
| Lois à densité           | Espérance et variance (espérance et variance)              | Cours 9 · Applications 3                               | W5 · —                  |
| Lois à densité           | Bilan (Autres lois)                                        | 9                                                      | —                       |
| Loi uniforme sur [a ; b] | Loi uniforme sur [a ; b] (loi uniforme continue)           | Cours 6 · Applications 10 · Problèmes 5                | W6, W7 · — · W8         |
| Loi uniforme sur [a ; b] | Simuler une variable avec random() (loi uniforme continue) | Algorithmes 6                                          | W12                     |
| Loi uniforme sur [a ; b] | Simuler une somme de variables (Autres lois)               | Algorithmes 6                                          | —                       |
| Loi uniforme sur [a ; b] | Bilan (Autres lois)                                        | 8                                                      | —                       |
| Loi exponentielle        | Loi exponentielle (loi exponentielle)                      | Cours 8 · Applications 9 · Problèmes 7 · Algorithmes 3 | W9, W10 · — · W11 · W13 |
| Loi exponentielle        | Bilan (loi exponentielle)                                  | 8                                                      | —                       |
| Préparation              | « Loi, variance et écart type (rappels de 1re) »           | 10                                                     | —                       |

**20 séries (19 + Préparation), 129 questions** (119 au bloc, 10 en Préparation ; compte du script), **13 modèles à
écrire** et **10 publiés à compléter d'erreurs prévues** (+ 2 de la Préparation).

Bilans relus modèle par modèle : ni carte, ni programme (`2bf630e5`, W12, `b107cbf1`, `c1e35c06`, W13), aucune
démonstration dans le chapitre. Aucun titre de série déjà pris dans `scripts/series/chapitres/T_COMP-*.json`.

### Questions posées à David

1. Trois parties (Lois à densité · Loi uniforme sur [a ; b] · Loi exponentielle), les algorithmes du BO (Bernoulli,
   dé, somme de n variables) dans la partie 2, puisqu'ils partent de random(), loi uniforme sur [0 ; 1].
   Recommandation : oui.
2. Préparation « Loi, variance et écart type (rappels de 1re) » (`niveauxPreparation: ["1_SPE"]`, 10 questions) :
   somme des probabilités, complémentaire, variance et écart type d'une loi discrète, que la densité reprend par
   analogie. L'espérance discrète est déjà en Préparation du ch. 3 ; les intégrales (ch. 9) sont de la même année et
   restent dans les séries. Recommandation : oui.
3. Groupe « Simuler une somme de variables » rangé sous « Autres lois » : ses deux modèles sont rangés sous
   « échantillons » (« Sommes et concentration »), hors du chapitre ; le bilan de la partie 2 prend alors « Autres
   lois ». Recommandation : oui.
4. W13 « simuler une loi exponentielle par −ln(1 − random())/λ » : exemple d'algorithme du thème d'étude « Temps
   d'attente », pas de la rubrique ; série Algorithmes de 3 questions en partie 3, hors bilan. Recommandation : oui.
5. Variance d'une loi à densité : écrite (Cours), calculée seulement pour la loi uniforme (le BO ne demande de calculer
   que l'espérance) ; pas de modèle neuf de calcul de variance. Recommandation : oui.
6. Erreurs prévues des 10 publiés du bloc et des 2 de la Préparation, écrites dans ce lot. Recommandation : oui.

## Journal

- 2026-12-15 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
