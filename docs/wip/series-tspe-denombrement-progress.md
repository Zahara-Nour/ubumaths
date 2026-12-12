# Chantier `series-tspe-denombrement` — séries « Je vérifie que j'ai compris », Dénombrement (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-12, découpage et composition proposés._

- **État** : découpage et composition publiés sur une seule page (validations 1 et 2 réunies) · **Prochaine
  action** : après la validation, phase 0 du lot des 21 modèles à écrire · **En attente de David** : verdicts de la
  page https://claude.ai/artifact/Jc4mBFM86X8rwYEVRxPmbj et les 3 questions ci-dessous · **Pièges en cours** :
  modèle de chapitre en `draft`, 0 chapitre de classe lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Compter sans tout énumérer : le dénombrement »**, `7fdfdb25-592f-4fc5-98c9-8ebc574e9f97`,
  grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 31 points reliés au modèle (ADR 0055) : TSPE-301, 540 (n-uplets, produit cartésien) ; 305 à 308, 541 à 544
  (principes, k-uplets, parties) ; 309 à 316, 545 à 547 (arrangements, factorielle, permutations, combinaisons,
  coefficients binomiaux, Pascal) ; 317 à 319 (savoir-faire) ; démonstrations 320, 321, 548 ; approfondissements
  322 (combinaisons avec répétitions), 323 à 325 (algorithmes).
- Arbre : branche « Dénombrement » → notions Principes de dénombrement, Arrangements et permutations,
  Combinaisons, Problèmes de dénombrement. TSPE-301 et 540 sont rangés sous « Cardinal et produit cartésien >
  produit cartésien ».

## Inventaire (prod, publiés, 2026-12-12)

34 modèles publiés portent un point du chapitre (tous T_SPE ; 3 aussi T_COMP). Points sans modèle : TSPE-301
(n-uplets ; `71a12f45` T_COMP le couvre), 540, 544, 547, 317, 320 (`2bae040c` calcule la somme, ne la démontre
pas). Aucun modèle de cours en partie 2, aucune Méthode hors `f796ffc0`. Voisins : `07ebdcbe` (chemins à k succès,
T_SPE), `04e65a91`, `98ce1795` (T_COMP / T_TECHNO, écartés), `ff3a3a15`, `1534a5f4` (factorielle Python, 1re spé,
écartés). Préparation : modèles de 2de (ensembles, cardinal d'une réunion, couple de A × B, arbres, urnes) ; la
1re spé n'a aucun modèle de dénombrement.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-tspe-denombrement-composition.py`](questions/series-tspe-denombrement-composition.py)
(19 séries + 2 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par série :
https://claude.ai/artifact/Jc4mBFM86X8rwYEVRxPmbj (capacité `db`, export de 45 modèles par
`export-question-templates.ts`, page brute de `page-a-cocher.ts` regroupée par série, script jetable dans le
scratchpad).

| Partie                       | Groupe                                       | Notion                             | Types                  |
| ---------------------------- | -------------------------------------------- | ---------------------------------- | ---------------------- |
| Principes de dénombrement    | Principes additif et multiplicatif           | principes additif et multiplicatif | Cours · Applications   |
| Principes de dénombrement    | k-uplets et parties d'un ensemble            | Principes de dénombrement          | Cours · Applications   |
| Principes de dénombrement    | —                                            | Principes de dénombrement          | Bilan                  |
| Arrangements et combinaisons | Arrangements et permutations                 | Arrangements et permutations       | Cours · Applications   |
| Arrangements et combinaisons | Combinaisons                                 | combinaisons                       | Cours · Applications   |
| Arrangements et combinaisons | Coefficients binomiaux et triangle de Pascal | Combinaisons                       | Cours · Applications   |
| Arrangements et combinaisons | Démonstrations du cours                      | Dénombrement (branche)             | Démonstrations         |
| Arrangements et combinaisons | Générer et compter avec Python               | Dénombrement (branche)             | Algorithmes            |
| Arrangements et combinaisons | —                                            | Dénombrement (branche)             | Bilan                  |
| Arrangements et combinaisons | Pour aller plus loin                         | combinaisons                       | Problèmes (hors bilan) |
| Problèmes de dénombrement    | Reconnaître les objets à dénombrer           | Problèmes de dénombrement          | Méthodes               |
| Problèmes de dénombrement    | Tirages et dénombrements                     | Problèmes de dénombrement          | Applications           |
| Problèmes de dénombrement    | Dénombrer en situation                       | Problèmes de dénombrement          | Problèmes              |
| Problèmes de dénombrement    | —                                            | Problèmes de dénombrement          | Bilan                  |

19 séries, ~145 questions (104 de l'existant, bilans compris), **21 modèles à écrire** : 4 cartes, Cours (P1 : 2,
P2 : 7), Méthodes (3), 1 démonstration (TSPE-320), Problèmes (3 : informatique, génétique, jeux). Une seule série
de Méthodes (partie 3) : c'est là qu'on choisit le modèle. Préparation : P1 Ensembles (6 modèles de 2de), P2 Arbres
et tirages (3 modèles de 2de).

### Questions posées à David

1. `niveauxAcceptes: ["T_COMP"]` pour `71a12f45` (n-uplets, seul modèle de TSPE-301) ? Recommandation : oui.
2. Démonstrations, Algorithmes et bilan de la partie 2 rangés sur la branche « Dénombrement » ? Recommandation : oui.
3. Préparation : deux séries de 2de, `niveauxPreparation: ["2"]` ? Recommandation : oui.

## Journal

- 2026-12-12 : chapitre retrouvé, 31 points relevés, 45 modèles exportés et lus variation par variation ;
  découpage et composition publiés sur une seule page.
