# Chantier `series-4e-statistiques` — séries « Je vérifie que j'ai compris », moyenne, médiane, étendue (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés._

- **État** : découpage et composition proposés sur une page unique (validations 1 et 2 réunies), rien d'écrit en
  prod · **Prochaine action** : sur le « oui » de David, phase 0 du lot (15 modèles neufs + erreurs prévues de 7
  publiés) · **En attente de David** : validation du découpage et de la composition, et des quatre questions
  ci-dessous · **Pièges** : aucun · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 9 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Comparer des séries : moyenne, médiane, étendue »**,
  `8aac489a-92a8-40c4-a6b0-0e21cc0d9b6f`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 9 points reliés, tous sous « Indicateurs » (`54b0242b`, sous « Statistiques » `e00fbb8a`) : **4-039** (moyenne
  pondérée ; nœud « moyenne » `7855ef87`), **4-040** et **4-077** (médiane, l'interpréter ; « médiane » `97ed51ec`),
  **4-041** et **4-078** (étendue, l'interpréter ; « étendue » `ea03e599`), **4-042** (valeur extrême), **4-043**
  (problèmes), **4-044** (comparer deux séries), **4-045** (tableur) sur « Indicateurs ».
- BO : automatismes de 4e (moyenne de très peu de valeurs, effectif manquant, fréquence simple) → Préparation (5e)
  et P2 ; ni démonstration ni approfondissement (prolongement historique seulement) ; aucun point de pensée
  informatique : pas d'Algorithmes.

## Inventaire (prod, publiés, 2026-12-21)

| Série visée                    | Publiés de 4e                                                                  | Manque                |
| ------------------------------ | ------------------------------------------------------------------------------ | --------------------- |
| Moyenne                        | `c2497d96` (6 var., 4-039)                                                     | Cours, Méthodes       |
| Médiane                        | `b2908d52` (3, 4-040), `e8990535` (2, 4-077)                                   | Cours, Méthodes       |
| Étendue                        | `4604b429` (4, 4-041), `e4d9eb0f` (2, 4-078)                                   | Cours, Méthodes       |
| Avec le tableur                | `5c092e43` (5, 4e et 3e, 4-045)                                                | —                     |
| Valeur extrême                 | `410c104b` (3, 4-042)                                                          | Cours                 |
| Comparer deux séries           | `3afa8d97` (3, 4-044), `10559df3` (3, 4-040)                                   | Méthodes, un problème |
| Problèmes avec les indicateurs | `7bb351d0` (3, 4-043)                                                          | effectif manquant     |
| Préparation (5e)               | `c73289f0`, `087c7c9c` (moyenne), `8190200a` (interpréter), `21ebfb57` (fréq.) | Cours de 5e (ch. 12)  |

Aucun Cours ni Méthode de 4e ; ceux de 3e (`2eef19dd`, `f9145921`, `f51430d2`) passent par le rang (N + 1)/2 et les
effectifs cumulés, niveau suivant. Specs vertes partout (`question:specs`). Sans erreur prévue sur les variations
retenues (numéros depuis 0) : `c2497d96` v3, `e4d9eb0f` v1, `410c104b` v0, v1, `7bb351d0` v1 ; Préparation
`c73289f0` v0, v1, `087c7c9c` v0, v1, `21ebfb57` v0, v2 → complétés dans le lot. Les choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-statistiques-composition.py`](questions/series-4e-statistiques-composition.py)
(`--total` : 90 questions et 4 cartes, 18 séries dont 1 de Préparation, 15 modèles à écrire).
Page unique : https://claude.ai/artifact/FbMrWB1etJRRQ2uJExiVLU

| Partie                   | Groupe                         | Notion      | Types                           |
| ------------------------ | ------------------------------ | ----------- | ------------------------------- |
| Calculer les indicateurs | Moyenne                        | moyenne     | Cours · Méthodes · Applications |
| Calculer les indicateurs | Médiane                        | médiane     | Cours · Méthodes · Applications |
| Calculer les indicateurs | Étendue                        | étendue     | Cours · Méthodes · Applications |
| Calculer les indicateurs | Avec le tableur                | Indicateurs | Applications                    |
| Calculer les indicateurs | —                              | Indicateurs | Bilan (14 q.)                   |
| Interpréter et comparer  | Valeur extrême                 | Indicateurs | Cours · Applications            |
| Interpréter et comparer  | Comparer deux séries           | Indicateurs | Méthodes · Problèmes            |
| Interpréter et comparer  | Problèmes avec les indicateurs | Indicateurs | Problèmes                       |
| Interpréter et comparer  | —                              | Indicateurs | Bilan (8 q.)                    |

**15 modèles à écrire** (`grades: ['4']`) : 4 cartes (C1 moyenne pondérée, C3 médiane, C5 étendue, C7 valeur
extrême), 4 vrai/faux (C2, C4, C6, C8), 5 Méthodes (M1 à M5), 2 Problèmes (P1 comparer deux séries à effectifs, P2
effectif manquant puis moyenne). Préparation « Moyenne et fréquences en 5e » (6 questions de 5e).

### Questions posées à David

1. Deux parties (calculer, puis interpréter et comparer), bilans de 14 et 8 questions ? Recommandation : oui (le BO
   sépare le calcul de chaque indicateur de son usage ; un bilan unique ferait 22 questions sur deux gestes).
2. `e8990535` v0 (« Quelle affirmation est vraie ? » sur une médiane) en **Cours** de la médiane, v1 en Applications ?
   Recommandation : oui (un À savoir à choix va en Cours).
3. Préparation « Moyenne et fréquences en 5e » (6 questions de 5e, sans Cours : le chapitre 12 de 5e n'est pas
   fait), `niveauxPreparation: ["5"]` ? Recommandation : oui.
4. Erreurs prévues des 7 publiés repris qui n'en ont pas (4 de 4e, 3 de 5e en Préparation, liste sur la page), dans
   le même lot ? Recommandation : oui.

## Journal

- 2026-12-21 : chapitre retrouvé, 9 points relevés, 18 modèles exportés et lus (14 retenus) ; erreurs prévues
  manquantes relevées ; page unique créée, validation demandée.
