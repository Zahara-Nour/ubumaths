# Chantier `series-tcomp-convexite` — séries « Je vérifie que j'ai compris », Convexité (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, à l'ouverture._

- **État** : découpage et composition **validés** (2026-12-14), aucun modèle à écrire · **Prochaine action** : générer `scripts/series/chapitres/T_COMP-convexite.json`, simulation, essai local, `--publier` par David ·
  **En attente de David** : rien · **Pièges en
  cours** : modèle de chapitre en `draft`, 0 chapitre lié · **Worktree / branche** : `../ubumaths-wt-series-tcomp-convexite`, `feat/series-tcomp-convexite`.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Décrire la courbure d'une courbe : la convexité »**, `303246f0-9959-499e-8d56-c49d3db6dab4`,
  `T_COMP`, `draft`, 0 chapitre de classe lié, 0 série rattachée.
- 9 points reliés : TCOMP-259 (dérivée seconde), 260 (sécantes), 261 (tangentes), 262 (f′ croissante), 352 (f″ ≥ 0),
  263 (point d'inflexion), 264 (reconnaître convexe, concave), 353 (reconnaître un point d'inflexion), 265 (étudier la
  convexité). BO : ni démonstration, ni algorithme, ni approfondissement pour les fonctions convexes ; pas d'inégalité
  de convexité.
- Arbre : mêmes nœuds qu'en Tle spé — notion « Convexité » (`64989d55`) → caractérisations (`bb6041aa`), dérivée
  seconde (`1b4cc141`), point d'inflexion (`d73c91a2`).

## Inventaire (prod, publiés, 2026-12-14)

31 modèles publiés sous ces nœuds ou tagués d'un point du chapitre, 0 brouillon : 13 `T_SPE` + `T_COMP`, 18 `T_SPE`
seul (dont le lot de la convexité de Tle spé, #3999). **26 retenus** dans le bloc + 7 de 1re spé en Préparation.

Écartés : inégalités de convexité `e814175b`, `0dedd3de`, `84fa055a`, `8ce83078` et la démonstration `aa8e1716` (hors
BO de Tle comp.). Variations écartées : `fdbc6cb0` v1, v2 (Gini par une intégrale, ch. 9). Variation **gardée** :
`a3fa892a` v2 (ln, au ch. 4 de Tle comp.).

**Erreurs prévues** : `question:specs --template` sur les 33 modèles retenus : specs vertes, tirages réussis, **aucun
avertissement** « aucune erreur prévue » (le code 1 du mode `--template` ne vient que des clés `created_at`,
`updated_at`, `created_by` lues en prod). Rien à compléter.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-tcomp-convexite-composition.py`](questions/series-tcomp-convexite-composition.py).
Page à cocher, une fiche par série : https://claude.ai/artifact/Rb1XT9kkU6qBDzFy9dcM8q (capacité `db`).

| Partie    | Groupe                         | Notion            | Types                |
| --------- | ------------------------------ | ----------------- | -------------------- |
| Convexité | Dérivée seconde                | dérivée seconde   | Cours · Applications |
| Convexité | Définition et caractérisations | caractérisations  | Cours · Méthodes     |
| Convexité | Point d'inflexion              | point d'inflexion | Cours · Applications |
| Convexité | Lectures graphiques            | Convexité         | Applications         |
| Convexité | Convexité en situation         | Convexité         | Problèmes            |
| Convexité | —                              | Convexité         | Bilan                |

9 séries, 75 questions (compté par script), + 1 de Préparation, « Sécantes, tangentes et variations (rappels de 1re) »
(9 questions, Cours de 1re spé en tête). **Aucun modèle à écrire.**

### Questions posées à David

1. Niveau **T_SPE** accepté (`niveauxAcceptes`) pour les 13 modèles publiés en Tle spé seule, comme aux ch. 1 à 4 ?
   Recommandation : oui.
2. Préparation de 1re spé, `niveauxPreparation: ["1_SPE"]` ? Recommandation : oui.
3. Lorenz `fdbc6cb0` (v0, v3) en Problèmes et une question au bilan, bien que son énoncé définisse l'indice de Gini
   par une intégrale (non demandée ; intégration au ch. 9) ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui », en réponse au message qui demandait la validation du découpage et de la composition **et** une réponse aux
trois questions : **1. oui** (`niveauxAcceptes: ["T_SPE"]`) ; **2. oui** (`niveauxPreparation: ["1_SPE"]`) ; **3. oui**
(Lorenz `fdbc6cb0` v0, v3 en Problèmes, v0 au bilan). Découpage et composition validés.

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
