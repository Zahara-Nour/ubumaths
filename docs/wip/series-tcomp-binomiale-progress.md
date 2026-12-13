# Chantier `series-tcomp-binomiale` — séries « Je vérifie que j'ai compris », Loi binomiale (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, composition proposée (aucune PR encore)._

- **État** : découpage et composition proposés à David (page à cocher), questions 1 à 5 posées · **Prochaine
  action** : sa réponse, puis phase 0 du lot (12 neufs + 44 modèles publiés à compléter d'erreurs prévues) ·
  **En attente de David** : validation de la composition et des questions 1 à 5 · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun (journal sur `main`) ; worktree `../ubumaths-wt-series-tcomp-binomiale` au premier
  fichier hors `docs/`.

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Prévoir le nombre de succès sur plusieurs essais : la loi binomiale »**,
  `3d30a181-6516-4df1-b270-f18f78f6e98a`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Comp ».
- 29 points reliés : connaissances TCOMP-201, 330, 285, 357, 286, 358, 359, 287, 360, 288, 361, 362, 289, 290, 291,
  363, 292 ; capacités 295, 367, 296, 297, 299, 300, 302, 303 ; démonstrations 304, 369, 305, 306. **Aucun point
  d'algorithme** : les seuls algorithmes sont les « Exemples d'algorithme » du thème « Répétition d'expériences »
  (triangle de Pascal, probabilités, intervalle, simulation).
- Hors chapitre : loi géométrique (ch. 7), seuils par ln (ch. 4).
- Arbre : Probabilités > Loi binomiale (schéma de Bernoulli, expression de la loi, espérance et variance,
  intervalle de fluctuation) ; Probabilités > Autres lois > loi uniforme discrète ; Probabilités > Probabilités
  conditionnelles ; Dénombrement > Combinaisons (coefficients binomiaux, triangle de Pascal) ; Ensembles > Cardinal
  et produit cartésien > produit cartésien.

## Inventaire (prod, publiés, 2026-12-13)

Chaque point a au moins un modèle publié. 117 candidats exportés (`export-question-templates.ts`) et lus variation
par variation (2de, 1re spé, Tle spé, Tle comp., Tle techno). **85 retenus**, 27 écartés (liste `ECARTES` du fichier
de composition : ln, loi géométrique, démonstrations et formules de Tle spé, Tle techno seule, doublons).

Manquent : cartes de cours (loi de Bernoulli, loi uniforme, coefficients binomiaux, loi binomiale, formule de
Bayes), écart type d'une loi de Bernoulli, toutes les Méthodes propres à la loi binomiale, les problèmes du BO
(surréservation, test d'une pièce, décider avec l'espérance).

**Erreurs prévues** (`question:specs --file`, 10 tirages) : **44 des 85 retenus** n'en ont pas sur au moins une
case — à compléter dans le lot (règle du 2026-12-13) : bd9b293f ef34cc66 4ccf75c2 1043c29e 42bb2d66 f2ed0ea0
7e357962 d8c9cb60 d5780995 b535b8fd e82450c7 3cb90b97 b71b4874 07ebdcbe 4dcbae71 970dab52 04e65a91 ef3c495c 9fa1b0e9
4ff9d049 a95a9c0d 4943ca05 7a58b19e f0c8c1fc dbee4649 38001c3f bacd052e 6c80b4ec 96be181c a29488bc 88d644e6 9d7c4d98
1cfc575d 5ba712bc 6dd2f133 69a05f98 f3e68e4b 4016b05c a9c71276 94b22887 2c116f4d 77d6fedc 8354a0e7 6fbc355c.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-binomiale-composition.py`](questions/series-tcomp-binomiale-composition.py)
(33 séries + 1 de Préparation, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher,
une fiche par modèle rangée par série : https://claude.ai/artifact/HYtvsTREg3qDBaQKWTFNxK (capacité `db`).

| Partie                          | Groupes (rangement) · types                                                                                                                                                                                                  | Séries | À écrire |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Épreuves répétées            | n-uplets (produit cartésien) C A · Loi de Bernoulli (schéma de Bernoulli) C A Démo · Schéma de Bernoulli C A P · Loi uniforme (loi uniforme discrète) C A Démo · Bilan (22, notion Probabilités)                             | 12     | 4        |
| 2. Loi binomiale                | Coefficients binomiaux (Combinaisons) C A · Loi binomiale C M A P · Espérance et écart type (espérance et variance) A Démo P · Intervalle de fluctuation M P · Programmer la loi binomiale (Loi binomiale) Algo · Bilan (27) | 13     | 7        |
| 3. Probabilités conditionnelles | Arbres et probabilités totales C M A · Inverser le conditionnement C M A P · Bilan (29), tous rangés sous Probabilités conditionnelles                                                                                       | 8      | 1        |
| Préparation                     | Variables aléatoires et espérance (rappels de 1re) : `1544f4b2`, `8354a0e7` ×2, `6fbc355c` ×2, `74f338e2` ×2, `a3f92832` ×2, `52798214`                                                                                      | 1      | 0        |

34 séries, 294 questions, **12 modèles à écrire** : cartes de la loi de Bernoulli, de la loi uniforme, des
coefficients binomiaux, de la loi binomiale et de la formule de Bayes ; écart type d'une loi de Bernoulli ; « loi
uniforme ou non ? » ; méthodes « justifier qu'une variable suit une loi binomiale » et « quel calcul pour cette
probabilité ? » ; problème « décider avec l'espérance » ; méthode « plus petit k tel que P(X ⩽ k) ⩾ 1 − α » ;
problème « surréservation et test d'une pièce avec une table ».

Une série dépasse nettement la dizaine : Loi binomiale · Applications (12), qui porte les trois gestes du BO
(identifier n et p, calculer à la main, à la calculatrice et à la table) ; coupable en deux si David le préfère.

### Questions posées à David

1. Série Algorithmes « Programmer la loi binomiale » (10 questions de Tle spé : triangle de Pascal, Galton,
   surréservation), sans point d'algorithme relié au chapitre. Recommandation : la garder.
2. `niveauxAcceptes: ["2", "1_SPE", "T_SPE"]`. Recommandation : oui.
3. Préparation « Variables aléatoires et espérance (rappels de 1re) », `niveauxPreparation: ["1_SPE"]`.
   Recommandation : oui.
4. Partie 3 « Probabilités conditionnelles » faite surtout de modèles de 2de et de 1re spé. Recommandation : oui.
5. Notion des bilans 1 et 2 (groupes sans nœud commun) : « Probabilités ». Recommandation : oui.

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
