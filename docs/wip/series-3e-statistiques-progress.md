# Chantier `series-3e-statistiques` — séries « Je vérifie que j'ai compris », Médiane et quartiles (3e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page unique · **Prochaine action** : phase 0 du lot après la
  réponse de David · **En attente de David** : validation 1 et 2 (page + 3 questions) · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Résumer une série : médiane et quartiles »**, `927de39e-4f5e-49e4-b068-3fa9a315002d`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 6 points reliés : **3-028** (effectifs cumulés croissants ; nœud « fréquences cumulées » `765e86f9`, sous
  « Représenter des données »), **3-056** (médiane ; « médiane » `97ed51ec`), **3-029** (quartiles ; « quartiles »
  `afbcd648`), **3-030** et **3-062** (construire, lire une boîte à moustaches ; « boîte à moustaches » `f2167091`),
  **3-032** (tableur : moyenne, médiane, étendue ; « Indicateurs » `54b0242b`). Nœud commun : « Statistiques »
  (`e00fbb8a`).
- BO : automatismes de 3e (moyenne, médiane d'une petite série, étendue) sans point de 3e → Préparation (4e) ;
  « Comprendre et interpréter des données statistiques » sans point → Problèmes. Aucun prolongement.

## Inventaire (prod, publiés, 2026-12-14)

6 modèles de 3e, un par point (sauf 3-062/3-030 : un chacun) : `6acde723` effectifs cumulés (4 var.), `96992ea8`
médiane d'une série à effectifs (5 var.), `acaa7317` quartiles (4 var.), `9a9026fc` construire une boîte (3 var.),
`1bd7378d` lire une boîte (7 var.), `5c092e43` formules du tableur (4e et 3e, 5 var.). Voisins : 4e (médiane,
étendue, moyenne pondérée, interpréter la médiane, valeur extrême, comparer deux séries), 2de (quartile, écart
interquartile, boîtes comparées : niveau suivant, non repris). Aucun Cours ni Méthode de 3e.

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0 ; l'avertissement
numérote depuis 1) : `6acde723` (0, 1, 2), `96992ea8` (0, 1, 2), `acaa7317` (0, 1, 2), `1bd7378d` (0, 1, 2),
`5c092e43` (3) ; Préparation `b2908d52` (0, 1), `4604b429` (0, 1, 2), `c2497d96` (0, 1, 2) → complétés dans le lot.
`9a9026fc` et les variations à choix : rien à compléter.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-statistiques-composition.py`](questions/series-3e-statistiques-composition.py)
(`--total` : 68 questions dans le bloc, plus 5 cartes ; 6 en Préparation).
Page unique : https://claude.ai/artifact/PyezezrZNSM3KMpLfcTA9i (découpage et composition en tête, puis les 12 modèles
publiés retenus ; les tableaux d'effectifs n'y sont pas dessinés, l'appli les dessine).

| Partie               | Groupe               | Notion              | Types                           |
| -------------------- | -------------------- | ------------------- | ------------------------------- |
| Médiane et quartiles | Effectifs cumulés    | fréquences cumulées | Applications                    |
| Médiane et quartiles | Médiane              | médiane             | Cours · Méthodes · Applications |
| Médiane et quartiles | Quartiles            | quartiles           | Cours · Méthodes · Applications |
| Médiane et quartiles | Boîte à moustaches   | boîte à moustaches  | Cours · Méthodes · Applications |
| Médiane et quartiles | Avec le tableur      | Indicateurs         | Applications                    |
| Médiane et quartiles | Comparer deux séries | Indicateurs         | Problèmes                       |
| Médiane et quartiles | —                    | Statistiques        | Bilan (18 q.)                   |

12 séries du bloc ; **12 modèles à écrire** (`grades: ['3']`) : 3 cartes (médiane, quartiles, boîte à moustaches),
3 vrai/faux, 4 Méthodes (2 médiane, 1 quartiles, 1 boîte), 2 Problèmes (médianes de deux classes ; sélection par Q1).
Préparation : « Moyenne, médiane, étendue » (6 q., 4e).

### Questions posées à David

1. Une seule partie, un seul bilan (18 questions) ? Recommandation : oui (68 questions en tout, une notion).
2. Tableur (`5c092e43`, une formule, pas un programme) gardé dans le bilan ? Recommandation : oui.
3. Modèles de 4e dans les séries (`e8990535`, `410c104b`, `3afa8d97`) et en Préparation : `niveauxAcceptes` et
   `niveauxPreparation` = `["4"]` ? Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 6 points relevés, 21 modèles exportés et lus (12 retenus) ; erreurs prévues
  manquantes relevées ; page unique publiée.
