# Chantier `series-tcomp-geometrique` — séries « Je vérifie que j'ai compris », Loi géométrique (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, après la validation de la composition._

- **État** : découpage, composition et questions 1 à 5 validés par David (« oui ») · **Prochaine action** : proposer
  la phase 0 du lot (W1 à W10 du fichier de composition, une ligne par modèle, un point, trois erreurs prévues par
  case ; plus les erreurs prévues de `13e2d419`, `76b4061b`, `7d3632bb`), puis attendre son « oui » · **En attente de
  David** : rien pour l'instant · **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (rien ne sera
  publié dans une classe) · **Worktree / branche** : aucun ; worktree `ubumaths-wt-series-tcomp-geometrique` à ouvrir
  au premier fichier hors `docs/`.

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Prévoir l'attente du premier succès : la loi géométrique »**,
  `d9e62784-857e-4fb6-b455-2aed529e2000`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 9 points reliés : TCOMP-293 (définition), 364 (expression), 365 (espérance admise), 366 (représentation
  graphique), 294 (loi sans mémoire), 368 (identifier), 298 (P(X = k), P(X ⩽ k)), 301 (absence de mémoire en
  situation), 307 (démonstration possible : caractérisation par l'absence de mémoire).
- Aucun point d'algorithme ; « Exemple d'algorithme » du thème d'étude « Temps d'attente » : simulation d'une
  variable de loi géométrique à partir du schéma de Bernoulli.
- Arbre : Probabilités > Autres lois > loi géométrique ; Probabilités > Autres lois > absence de mémoire.

## Inventaire (prod, publiés, 2026-12-14)

12 modèles retenus (exportés, lus variation par variation) : `592249c4`, `6ed30b1a`, `13e2d419`, `162adccd`,
`ea8d7ae6`, `30b597c3` (v1), `76b4061b`, `fea56448` (v1, v4 : variations géométriques laissées par le ch. 3),
`c8e91340`, `7d3632bb`, `d3b10d41` (démonstration), `92efdd46` (v2, Python de 2de). Écarté : `88202a40` (loi
exponentielle, ch. 10). Préparation : 7 modèles de 2de et de 1re spé.

Manquent : les deux cartes de cours, toutes les Méthodes, le seuil par ln, l'espérance dans les deux sens, binomiale
ou géométrique, l'absence de mémoire en situation, les problèmes du thème « Temps d'attente », la simulation.

**Sans erreur prévue** (`question:specs`) : `13e2d419` (3 cases), `76b4061b`, `7d3632bb` → à compléter dans le lot.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tcomp-geometrique-composition.py`](questions/series-tcomp-geometrique-composition.py).
Page à cocher, une fiche par modèle rangée par série : https://claude.ai/artifact/WYCsfdF8wdh3XYDuESYweD (capacité `db`).

Une partie, « Loi géométrique » :

| Groupe (rangement)                           | Types · questions                                                  | À écrire          |
| -------------------------------------------- | ------------------------------------------------------------------ | ----------------- |
| Définition et expression (loi géométrique)   | Cours 6 · Méthodes 7                                               | W1 · W3, W4       |
| Calculer des probabilités (loi géométrique)  | Applications 9                                                     | W6 (seuil par ln) |
| Représentation graphique (loi géométrique)   | Applications 4                                                     | —                 |
| Identifier la loi (loi géométrique)          | Applications 6                                                     | W5                |
| Espérance (loi géométrique)                  | Applications 5                                                     | W7                |
| Absence de mémoire (absence de mémoire)      | Cours 5 · Démonstrations 6 · Applications 4                        | W2 · — · W8       |
| Simuler la loi géométrique (loi géométrique) | Algorithmes 3                                                      | W10               |
| Temps d'attente (Autres lois)                | Problèmes 4                                                        | W9                |
| Bilan (Autres lois)                          | 18                                                                 | —                 |
| Préparation                                  | « Probabilités conditionnelles et épreuves répétées (rappels) », 9 | —                 |

13 séries (12 + Préparation), 86 questions, **10 modèles à écrire** (W1 à W10, décrits dans le fichier de
composition) et **3 publiés à compléter d'erreurs prévues**.

### Questions posées à David

1. Préparation faite de modèles de 2de (probabilités conditionnelles) et de 1re spé (épreuves indépendantes) :
   `niveauxPreparation: ["2", "1_SPE"]`. Recommandation : oui.
2. `niveauxAcceptes: ["2"]` pour `92efdd46` (fonction Python `attente(k)`, série Algorithmes). Recommandation : oui.
3. Série Algorithmes sans point relié, tirée de l'exemple d'algorithme du thème « Temps d'attente ». Recommandation :
   la garder.
4. Seuil par ln (W6) dans ce chapitre (ln est au ch. 4, avant). Recommandation : oui.
5. Notion du bilan et des Problèmes « Temps d'attente » : « Autres lois » (nœud commun à loi géométrique et absence
   de mémoire). Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » au message qui reprenait la composition et les cinq recommandations : composition validée ; **1. oui**
(`niveauxPreparation: ["2", "1_SPE"]`) ; **2. oui** (`niveauxAcceptes: ["2"]`) ; **3. oui** (série Algorithmes
gardée) ; **4. oui** (seuil par ln, W6) ; **5. oui** (bilan et Problèmes sous « Autres lois »).

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
- 2026-12-14 : composition et questions 1 à 5 validées (« oui ») ; prochaine étape : phase 0 du lot.
