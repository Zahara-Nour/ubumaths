# Chantier `series-tcomp-ajustement` — séries « Je vérifie que j'ai compris », Ajustement (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés (29 séries, 20 modèles à écrire), page à cocher
  publiée · **Prochaine action** : réponse de David aux questions 1 à 5 ci-dessous, puis phase 0 du lot ·
  **En attente de David** : validations 1 et 2 (découpage et composition) et questions 1 à 5 · **Pièges en cours** :
  aucun · **Worktree / branche** : aucun (journal sur `main`).

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Chercher une loi dans un nuage de points : l'ajustement »**,
  `032b7a56-c274-4140-8dec-555f481c11e1`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Comp ».
- 13 points reliés : TCOMP-202 (déciles), 331 (rapport interdécile), 319 et 325 (nuage), 320 et 326 (point moyen),
  321, 324, 327, 328 (ajustement affine, interpoler, extrapoler), 322 (corrélation), 323 (changement de variable),
  329 (démonstration de la droite des moindres carrés).
- Arbre : Statistiques > Statistique à deux variables (`492d0ee4`) > nuage de points, point moyen, ajustement affine,
  coefficient de corrélation, changement de variable ; Statistiques > Indicateurs > déciles et rapport interdécile.
- BO : aucun exemple d'algorithme dans la rubrique ; thèmes d'étude « Corrélation et causalité » (loi d'Ohm,
  désintégration, médicament, climat, loi de Moore) et « Répartition des richesses, inégalités » (déciles).

## Inventaire (prod, publiés, 2026-12-13)

21 modèles publiés sous les nœuds du chapitre (tous niveaux), exportés dans le scratchpad et lus variation par
variation ; recherche par titre hors de ces nœuds : rien d'autre (suites sur un nuage de 1re, Lorenz et Gini de Tle
spé). **20 retenus** pour les séries (6 de Tle techno), 10 de 2de pour la Préparation. Écartés : `3fec6b41` (droite
de Mayer, ajustement au jugé : hors BO), log décimal, programmes Python et formules de tableur des modèles de Tle
techno, `fdbc6cb0` (Lorenz et Gini, ch. 9) — liste dans `ECARTES`.

Manquent : toutes les cartes et les questions de cours (nuage, point moyen, corrélation, moindres carrés,
interpoler, changement de variable, déciles), toutes les Méthodes, corrélation et causalité, des problèmes
d'extrapolation et d'ajustement exponentiel en contexte, la comparaison de deux répartitions.

**Erreurs prévues** : presque aucun modèle retenu n'en a (cases d'écriture mathématique de 1c65d58e, e65efb64,
a573d517, 17f35a67, 80850db7, 68ee10e5, 007822c5, f88cc70d, 43f1fd84 v1, 4f328c8c v1, 337d4c9f, d0970fef v1 en
partie, et la Préparation). Le compte exact par `question:specs --file` au lot.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-ajustement-composition.py`](questions/series-tcomp-ajustement-composition.py).
Page à cocher, une fiche par modèle rangée par série : https://claude.ai/artifact/HmCavSJ5Br8Z3iiqbK5ujG (capacité
`db`).

| Partie                            | Groupes (rangement) · types                                                                                                                                  | Séries | À écrire |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. Nuage de points et corrélation | Nuage de points (nuage de points) C A · Point moyen (point moyen) C A · Corrélation (coefficient de corrélation) C A P · Bilan (9)                           | 8      | 6        |
| 2. Ajuster un nuage               | Droite des moindres carrés (ajustement affine) C M A Démo · Interpoler, extrapoler (ajustement affine) C M A P · Changement de variable C M A P · Bilan (19) | 13     | 10       |
| 3. Mesurer les inégalités         | Déciles C M A · Rapport interdécile C A P (déciles et rapport interdécile) · Bilan (8)                                                                       | 7      | 4        |
| Préparation                       | Droites et indicateurs (rappels de 2de) : pente, équation réduite, fonction affine, moyenne, quartile (10)                                                   | 1      | 0        |

29 séries, 147 questions, **20 modèles à écrire** : cartes N1, N2, N4, N7, N10, N13, N17, N19 ; cours N3, N5, N8,
N14 ; méthodes N9, N11, N15, N18 ; problèmes N6 (corrélation et causalité), N12 (extrapoler), N16 (ajustement
exponentiel), N20 (comparer deux répartitions). Aucune série au-delà de la dizaine (la plus longue : Applications
des moindres carrés, 9). Pas de série Algorithmes (aucun exemple d'algorithme dans la rubrique).

### Questions posées à David

1. Partie 3 « Mesurer les inégalités » (déciles, rapport interdécile) en fin de chapitre, avec deux groupes et son
   bilan. Recommandation : oui (elle vient du thème « Répartition des richesses », à part des deux variables).
2. `niveauxAcceptes: ["T_TECHNO"]` pour 6 modèles (43f1fd84, f88cc70d : sens de « moindres carrés » ; 80850db7,
   68ee10e5, 007822c5, 50bf587d : changements de variable z = 1/y, t = x²). Recommandation : oui.
3. Préparation « Droites et indicateurs (rappels de 2de) », `niveauxPreparation: ["2"]`. Recommandation : oui.
4. Notion des bilans : parties 1 et 2 → « Statistique à deux variables » ; partie 3 → « déciles et rapport
   interdécile ». Recommandation : oui.
5. Changements de variable autres que z = ln y (t = x², z = 1/y) : le BO dit « changement de variable » sans le
   restreindre. Recommandation : les garder en Applications et Méthodes, pas dans les problèmes.

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition et page à cocher.
