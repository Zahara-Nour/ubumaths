# Chantier `series-seconde-probabilites` — séries « Je vérifie que j'ai compris », Probabilités conditionnelles (2de)

## Reprendre ici

_Mis à jour le 2026-12-16, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page à cocher (validations 1 et 2) · **Prochaine action** :
  après le « oui » de David, phase 0 du lot (7 neufs, 9 publiés à compléter) · **En attente de David** : la composition
  et les 5 questions ci-dessous · **Pièges** : 209861fb passe par les probabilités totales (hors attendus de 2de) ·
  **Worktree** : aucun (journal commité depuis un worktree détaché : le dépôt principal portait le travail d'une autre
  session).

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Ne pas se laisser piéger par un test : les probabilités conditionnelles »**,
  `bdd185ce-4efd-42dd-8d02-ee05c68b4548`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série.
- 23 points reliés (ADR 0055) :
  - « Probabilités conditionnelles » (notion) : 2-390, 2-395, 2-488 ;
  - « tableaux croisés » : 2-394, 2-396 ; « arbres pondérés » : 2-391, 2-393, 2-397, 2-398, 2-399 ;
    « inversion du conditionnement » : 2-400 ;
  - « fluctuation » : 2-389 ; « simulation » : 2-392, 2-230, 2-234 ; « Variables et instructions » : 2-228 ;
  - automatismes : 2-497, 2-498 (« probabilité simple »), 2-499 (« événements »), 2-500 (« équiprobabilité ») ;
  - vocabulaire ensembliste : 2-406, 2-206 (« complémentaire »), 2-207 (« cardinal »).
- BO : aucune démonstration, aucun « Exemple d'algorithme » propre (capacité : observer la loi des grands nombres en
  Python ou tableur). « Le calcul de la probabilité d'un évènement connaissant ses probabilités conditionnelles
  relatives à une partition de l'univers n'est pas un attendu du programme. » Vocabulaire des tests demandé : faux
  positifs, faux négatifs, sensibilité, spécificité.
- Nœuds communs lus en base : « Expériences aléatoires » (probabilité simple, événements, équiprobabilité),
  « Échantillonnage » (fluctuation, simulation), « Probabilités conditionnelles » (tableaux croisés, arbres pondérés,
  inversion du conditionnement). « Ensembles » et « Probabilités » n'ont pas de nœud commun.

## Inventaire (prod, publiés, 2026-12-16)

Modèles des nœuds du chapitre, tous niveaux, et voisins de 3e, 4e, 6e ; 61 exportés et lus variation par variation
(scratchpad).

- **2de** : 32 modèles sous « Probabilités conditionnelles » et ses sous-notions (Cours, Méthodes, Applications,
  Problèmes : la plupart des types sont couverts) ; 4 automatismes ; 4 de vocabulaire ensembliste ; 1 loi des grands
  nombres ; 3 Python.
- **3e** : stabilisation des fréquences (carte 6df4332a, vrai/faux b13443bb, méthode 84f79eda, 302655b9, 6f76aeac) ;
  réunion et intersection (Préparation).
- Écartés : **209861fb** (2de, étapes d'une probabilité « inverse » par les probabilités totales, hors attendus) ;
  69a05f98, a9c71276, 37737e58 et les « probabilités totales » de 1re et Tle ; indépendance et épreuves successives
  (1re spé).
- `question:specs --template` sur les 45 retenus hors Préparation : tous verts ; **sans erreur prévue** : 994437aa,
  5676627b, 776c4918, 0a1ff14f, cf548ea1, 23ceafb0, d7507e78 (v0, v1), b28f4a68, 38fe4cd5 → **9 à compléter**.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-16)

Données : [`questions/series-seconde-probabilites-composition.py`](questions/series-seconde-probabilites-composition.py)
(30 séries + 1 de Préparation, 184 + 6 items comptés par script, cartes comprises). Page à cocher :
https://claude.ai/artifact/XXkmKqh8f9H4DmeyVmYtrD

| Partie                      | Groupe                              | Notion                       | Types                                       |
| --------------------------- | ----------------------------------- | ---------------------------- | ------------------------------------------- |
| Le modèle probabiliste      | Calculer une probabilité            | Expériences aléatoires       | Cours · Applications                        |
| Le modèle probabiliste      | Évènements et ensembles             | événements                   | Applications                                |
| Le modèle probabiliste      | —                                   | Expériences aléatoires       | Bilan (8)                                   |
| Loi des grands nombres      | Loi des grands nombres              | fluctuation                  | Cours · Méthodes · Applications             |
| Loi des grands nombres      | Simuler en Python                   | simulation                   | Algorithmes                                 |
| Loi des grands nombres      | —                                   | Échantillonnage              | Bilan (7)                                   |
| Probabilité conditionnelle  | Probabilité conditionnelle          | Probabilités conditionnelles | Cours · Méthodes · Applications             |
| Probabilité conditionnelle  | Langue naturelle et notations       | Probabilités conditionnelles | Cours · Méthodes · Applications             |
| Probabilité conditionnelle  | Probabilités dans un tableau croisé | tableaux croisés             | Cours · Méthodes · Applications · Problèmes |
| Probabilité conditionnelle  | —                                   | Probabilités conditionnelles | Bilan (16)                                  |
| Arbres pondérés             | Construire un arbre                 | arbres pondérés              | Méthodes · Problèmes                        |
| Arbres pondérés             | Calculer sur un arbre               | arbres pondérés              | Cours · Applications                        |
| Arbres pondérés             | —                                   | arbres pondérés              | Bilan (10)                                  |
| Inverser le conditionnement | Faux positifs                       | inversion du conditionnement | Cours · Méthodes · Applications · Problèmes |
| Inverser le conditionnement | —                                   | inversion du conditionnement | Bilan (8)                                   |

**7 modèles à écrire** : C1 (vrai/faux, le modèle probabiliste), C2 (vrai/faux, la loi des grands nombres), C3
(carte, l'arbre pondéré), C4 (carte, le vocabulaire d'un test), C5 (choix, sensibilité, spécificité, faux positif…),
M1 (étapes : d'un énoncé de test à P_T(M) par 10 000 personnes), P1 (problème : un test sur 10 000 personnes).
Préparation « Évènements et probabilités (4e, 3e) » : 72267870, abd1eeb7 v4, cd2ffd9b v0 v1, 2c0bc696 v0 v1 (6
items). Séries un peu longues (Cours de la probabilité conditionnelle, 10 ; bilan de la partie 3, 16) : raisons dans la
composition.

### Questions posées à David

1. Emprunter 5 modèles de 3e (`niveauxAcceptes: ["3"]`) ? Recommandation : oui.
2. Préparation « Évènements et probabilités (4e, 3e) », `niveauxPreparation: ["3", "4"]` ? Recommandation : oui.
3. Écarter 209861fb (probabilités totales) et le remplacer par M1 (tableau de 10 000 personnes) ? Recommandation : oui.
4. Ordre des parties : modèle, loi des grands nombres, probabilité conditionnelle, arbres, inverser ? Recommandation :
   oui.
5. « Évènements et ensembles » (modèles rangés sous « Ensembles ») dans la partie 1, rangé « événements » ?
   Recommandation : oui.

## Journal

- 2026-12-16 : chapitre retrouvé, 23 points relevés, 61 modèles lus, specs des 45 retenus ; découpage et composition
  publiés sur une seule page.
