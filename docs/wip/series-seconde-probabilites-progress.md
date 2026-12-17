# Chantier `series-seconde-probabilites` — séries « Je vérifie que j'ai compris », Probabilités conditionnelles (2de)

## Reprendre ici

_Mis à jour le 2026-12-17, PR #4202 mergée (lot, ids des brouillons, migration de rangement)._

- **État** : 7 brouillons en prod ; migration `20261217071947_…_rangement_tags.sql` sur `main`, seule en attente en
  prod ; erreurs prévues des 9 publiés prêtes (lot `series-2de-probabilites`) ; générateur du fichier des séries prêt
  (31 séries, 190 items ; simulation : seuls refus, les 7 brouillons) · **Prochaine action** : après les deux
  écritures de David, relecture des brouillons ; publication (`publier-lot`) ; puis worktree
  `ubumaths-wt-series-seconde-probabilites-fichier`, générateur `docs/wip/questions/series-seconde-probabilites-fichier.py`
  · **En attente de David** : `pnpm db:migrate` puis `pnpm tsx scripts/update-published-questions.ts --lot
  series-2de-probabilites --publier`, depuis le dépôt principal ; relecture dans `/dev/modeles?noeud=2&statut=draft` ·
  **Pièges** : `$P(A)$` seul dans un message est réécrit : l'écrire en mots · **Worktree** : aucun (lot mergé).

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

**Réponse de David (2026-12-16)** : « oui » : la composition et les cinq recommandations (`niveauxAcceptes: ["3"]` ;
Préparation « Évènements et probabilités (4e, 3e) », `niveauxPreparation: ["3", "4"]` ; 209861fb écarté, remplacé par
M1 ; ordre des parties ; « Évènements et ensembles » rangé « événements »).

## Lot des modèles : phase 0 (validation 3, validée le 2026-12-16)

Tous `grades: ['2']`, un point chacun, **sur le nœud du modèle** (`node_id` lus en prod : 2-497 sur « probabilité
simple », 2-389 sur « fluctuation », 2-398 sur « arbres pondérés », 2-400 sur « inversion du conditionnement »).
Titres vérifiés absents de la prod le 2026-12-16 (voisin : « Test de dépistage », 1re spé). Intention : `course` (C1 à
C5), `method` (M1), rien pour P1. Énoncés selon [enonces-redaction.md](../pratiques/enonces-redaction.md) : phrase à
trou plutôt que question ; aucun énoncé n'est une formule seule, donc pas d'`exerciseInstruction`. Cartes, vrai/faux,
choix et étapes : pas d'erreur prévue (cases écrites par l'auteur, outil n° 124), le piège de chaque option dans la
correction. P1 : trois erreurs prévues par case, parcourues sur tous les tirages (aucune ne vaut la réponse, deux
erreurs d'une case jamais égales) ; pourcentage au dixième (`acceptDecimal`), effectifs sous 10 000.

| N   | Série                            | Titre                                                           | Forme                | Point | Nœud                         |
| --- | -------------------------------- | --------------------------------------------------------------- | -------------------- | ----- | ---------------------------- |
| C1  | Calculer une probabilité · Cours | Cours : le modèle probabiliste, vrai ou faux                    | vrai/faux, 5 var.    | 2-497 | probabilité simple           |
| C2  | Loi des grands nombres · Cours   | Cours : la loi des grands nombres, vrai ou faux                 | vrai/faux, 5 var.    | 2-389 | fluctuation                  |
| C3  | Calculer sur un arbre · Cours    | Cours : l'arbre pondéré                                         | carte                | 2-398 | arbres pondérés              |
| C4  | Faux positifs · Cours            | Cours : le vocabulaire d'un test de dépistage                   | carte                | 2-400 | inversion du conditionnement |
| C5  | Faux positifs · Cours            | Cours : sensibilité, spécificité, faux positifs                 | choix simple, 5 var. | 2-400 | inversion du conditionnement |
| M1  | Faux positifs · Méthodes         | Méthode : d'un test de dépistage à P_T(M), par 10 000 personnes | étapes, 2 var.       | 2-400 | inversion du conditionnement |
| P1  | Faux positifs · Problèmes        | Problème : un test de dépistage sur 10 000 personnes            | saisie, 3 var.       | 2-400 | inversion du conditionnement |

Contenu : celui de la composition validée. Erreurs prévues de P1 (maladie rare, alcootest, détecteur de fraude ;
p % de malades ou d'infractions, sensibilité s %, spécificité t %) :

- case 1, nombre de vrais positifs : s % de 10 000 (oubli de « parmi les malades ») ; p % de 10 000 (le nombre de
  malades) ; malades − s % des malades (les faux négatifs).
- case 2, nombre de tests positifs : les vrais positifs seuls (faux positifs oubliés) ; t % des non-malades ajouté (la
  spécificité prise pour le taux de faux positifs) ; s % de 10 000.
- case 3, P_T(M) en % : s (P_M(T), le conditionnement inversé) ; vrais positifs ÷ 10 000 (P(M ∩ T)) ; vrais positifs
  ÷ faux positifs (les deux groupes de positifs comparés).

**Erreurs prévues de 9 modèles publiés** (`export-question-templates.ts`, puis `update-published-questions.ts
--publier` lancé par David), trois par case d'écriture quand l'erreur se prévoit :

- 994437aa (Ā dans un dé) : A recopié ; Ω entier ; Ā sans un élément de bord (« supérieur ou égal à 5 » → {1;2;3}).
- 5676627b (complémentaire dans E) : A recopié ; complémentaire de B au lieu de A ; A ∪ B̄ / éléments de B seuls.
- 776c4918 (A privé de B) : A ∩ B ; B privé de A ; A entier ; v2 (∅) : A, B privé de A.
- 0a1ff14f (Card d'une réunion) : a + b (intersection comptée deux fois) ; a + b − 2c ; n − (a + b) ; pour « aucune » :
  n − a − b, n − c ; pour Card(A ∩ B) : Card(A ∪ B) − a, Card(A ∪ B) − b, a + b.
- cf548ea1 (P(A ∩ B), P(A) dans un tableau) : a ÷ (a + b) (P_A(B)) ; a ÷ (a + c) ; a seul ; pour P(A) : (a + b) ÷ effectif
  d'une colonne, a ÷ total.
- 23ceafb0 (tableau croisé d'un énoncé, puis probabilité) : p % de l'effectif total au lieu des filles ; p + q ; le
  pourcentage recopié ; pour la probabilité : effectif sans division, filles en club ÷ total.
- d7507e78 v0, v1 (lire P_Ā(B), retrouver P_A(B)) : P_A(B) lu sur la mauvaise branche ; P(Ā) ; 1 − la réponse ; v1 :
  P(A ∩ B) × P(A), P(A ∩ B) recopié, P(A ∩ B) ÷ P(Ā).
- b28f4a68 (compléter l'arbre, 6 cases) : pourcentage non converti (30 au lieu de 0,3) ; probabilité du chemin à la place
  de la branche (0,3 × 0,4) ; complément oublié.
- 38fe4cd5 (deux épreuves indépendantes) : 1/2 + r/n (branches ajoutées) ; r ÷ n (une seule branche) ; bl ÷ 2n (l'autre
  couleur).

Chaque erreur est parcourue sur tous les tirages ; un avertissement gardé seulement avec sa raison écrite ici.

Lot neuf dans `scripts/questions/2-series-probabilites/`, erreurs des publiés dans
`scripts/questions/2-series-probabilites-publies/` (générateurs Python sous `docs/wip/questions/`), dans le worktree
`ubumaths-wt-series-seconde-probabilites`. Puis : simulation, essai en base locale, brouillons créés en prod par David,
migration de rangement, relecture dans `/dev/modeles`, publication par David.

## Journal

- 2026-12-16 : chapitre retrouvé, 23 points relevés, 61 modèles lus, specs des 45 retenus ; découpage et composition
  publiés sur une seule page.
- 2026-12-16 : composition validée par David (« oui », cinq recommandations) ; phase 0 du lot proposée.
- 2026-12-16 : phase 0 du lot validée par David (« oui ») ; worktree du lot ouvert.
- 2026-12-16 : lot écrit. Générateurs `questions/series-seconde-probabilites.py` (7 neufs) et
  `questions/series-seconde-probabilites-publies.py` (9 publiés). P1 : coïncidences écartées par deux conditions
  (`s != t` : « sensibilité sur l'effectif total » = « spécificité prise pour les faux positifs » ; `pt != s`).
  Publiés : chaque erreur gardée par un `{{if}}` (éteinte = la bonne réponse) là où elle coïncide, tous les tirages
  parcourus (cf548ea1 : 2,3 millions par variation) ; seuls `expectedErrors` et les specs changent (contrôlé contre
  l'export). Écart à la phase 0 : 0a1ff14f case 1, troisième erreur « les deux au lieu d'au moins une » (c) au
  lieu de n − (a + b), qui n'est pas une erreur de cette case ; 23ceafb0 : erreurs réparties sur ses 4 cases (dont
  « moyenne des pourcentages ») ; b28f4a68 : trois erreurs sur chacune des 6 cases. Aperçus admin locaux de P1, M1,
  C3, C4, C5 : 0 erreur de console.
