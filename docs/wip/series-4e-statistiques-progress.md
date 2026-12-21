# Chantier `series-4e-statistiques` — séries « Je vérifie que j'ai compris », moyenne, médiane, étendue (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : séries écrites en prod ; PR #4389 du fichier en CI._

- **État** : 15 modèles neufs publiés, 7 publiés complétés, 18 séries écrites en prod et rattachées (vérifié) ;
  PR #4389 (fichier avec ids) en CI, `pr:merger` lancé · **Prochaine action** : #4389 mergée → `git mv` du journal
  vers `docs/archive/wip/` (liens à réécrire en `../../wip/…`), commit avec `quatrieme-progress.md` (ch. 9 coché,
  déjà édité) ; dire à David que la Préparation 3e « Moyenne, médiane, étendue » peut prendre les cartes C1, C3, C5
  (`9dc7c5b6`, `81861649`, `b4c64f82`) · **En attente de David** : rien · **Pièges** : aucun · **Worktree / branche** : `../ubumaths-wt-series-4e-statistiques-fichier`.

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

### Réponse de David (2026-12-21)

« oui » : découpage et composition validés tels que proposés sur la page, recommandations comprises (**1.** deux
parties, bilans de 14 et 8 ; **2.** `e8990535` v0 en Cours, v1 en Applications ; **3.** Préparation de 5e,
`niveauxPreparation: ["5"]` ; **4.** erreurs prévues des 7 publiés repris dans le lot).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

15 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu en
base : « moyenne » `7855ef87` pour 4-039, « médiane » `97ed51ec` pour 4-040, « étendue » `ea03e599` pour 4-041 et
4-078, « Indicateurs » `54b0242b` pour 4-042, 4-043, 4-044). Titres libres en prod (vérifié). Question d'accès :
personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple** sans calcul, ou étapes à ranger (bloc `ranger`),
`intent: "method"` ; **Problèmes** = cases à écrire, sans intention. Énoncés : phrases à trou (« La moyenne de la
classe A est $?$. ») ; aucune consigne commune (aucun énoncé n'est une formule seule) ; `$$…$$` seulement en fin de
phrase ; tableaux d'effectifs en Markdown et diagrammes par le bloc ` ```barres `, comme les publiés. Les cases
choix, vrai/faux et à ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque
case à écrire en a trois, vérifiées par script sur tous les tirages (aucune égale à la bonne réponse ni à une autre
erreur de la case, sinon gardée par un `{{if}}`). Moyennes tirées pour tomber juste ou au dixième (pas de décimal
long jugé « forme non optimale »).

| Id  | Titre                                                       | Point | Variations                                                                                                                                           |
| --- | ----------------------------------------------------------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : la moyenne pondérée d'une série (carte)             | 4-039 | carte : somme des valeurs ÷ effectif total ; (x₁n₁ + x₂n₂ + …) ÷ (n₁ + n₂ + …) ; coefficients = effectifs ; entre min et max ; un exemple chiffré    |
| C2  | Cours : vrai ou faux sur la moyenne pondérée                | 4-039 | 3 : diviser par le nombre de valeurs différentes (faux) ; moyenne entre min et max (vrai) ; coefficient 2 = deux notes (vrai)                        |
| M1  | Méthode : quel calcul pour une moyenne pondérée ?           | 4-039 | 3 : tableau d'effectifs → (Σ valeur × effectif) ÷ effectif total ; coefficients 1, 2, 3 → ÷ 6 ; barre d'un diagramme → l'effectif de sa valeur       |
| C3  | Cours : la médiane d'une petite série (carte)               | 4-040 | carte : ranger ; effectif impair → valeur du milieu ; pair → moyenne des deux du milieu ; au moins la moitié ⩽, au moins la moitié ⩾                 |
| C4  | Cours : vrai ou faux sur la médiane d'une petite série      | 4-040 | 3 : ranger d'abord (vrai) ; toujours une valeur de la série (faux) ; médiane = moyenne toujours (faux)                                               |
| M2  | Méthode : trouver la médiane d'une petite série, les étapes | 4-040 | 2 (effectif impair, pair) : ranger ; compter ; repérer la ou les valeurs du milieu ; conclure                                                        |
| M3  | Méthode : la place de la médiane dans une série rangée      | 4-040 | 2 : 7 valeurs → la 4e ; 10 valeurs → moyenne des 5e et 6e (effectifs tirés)                                                                          |
| C5  | Cours : l'étendue d'une série (carte)                       | 4-041 | carte : max − min ; valeurs, pas effectifs ; mesure la dispersion ; même moyenne, étendues différentes                                               |
| C6  | Cours : vrai ou faux sur l'étendue                          | 4-078 | 3 : se calcule avec les effectifs (faux) ; même moyenne → même étendue (faux) ; étendue nulle → valeurs toutes égales (vrai)                         |
| M4  | Méthode : calculer et interpréter une étendue               | 4-041 | 2 : dans un tableau, plus grande valeur − plus petite ; la dispersion se compare par les étendues                                                    |
| C7  | Cours : une valeur extrême dans une série (carte)           | 4-042 | carte : la moyenne bouge beaucoup, la médiane peu, l'étendue augmente ; la médiane résume mieux une série avec une valeur extrême                    |
| C8  | Cours : vrai ou faux sur une valeur extrême                 | 4-042 | 3 : moyenne très changée (vrai) ; médiane très changée (faux) ; salaires avec le patron : la médiane dit mieux le salaire habituel (vrai)            |
| M5  | Méthode : quel indicateur pour comparer deux séries ?       | 4-044 | 3 : régularité → étendues ; niveau habituel avec une valeur extrême → médianes ; total sur des nombres de matchs différents → moyenne × nombre       |
| P1  | Problème : comparer les moyennes de deux classes            | 4-044 | 2 (deux tableaux ; un tableau et un diagramme en barres) : cases « moyenne de A », « moyenne de B », puis la phrase de conclusion dans la correction |
| P2  | Problème : un effectif effacé, puis la moyenne              | 4-043 | 2 (tableau ; diagramme en barres à une barre effacée) : cases « effectif manquant », « moyenne »                                                     |

Pièges des options : ceux de la composition (`questions/series-4e-statistiques-composition.py`).

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case              | Erreurs prévues                                                                                                                 |
| ------ | ----------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| P1     | moyenne de A (B)  | moyenne des valeurs sans les effectifs ; somme pondérée ÷ nombre de valeurs différentes ; moyenne des effectifs                 |
| P2     | effectif manquant | l'effectif total ; la somme des effectifs connus ; l'effectif total ÷ nombre de valeurs                                         |
| P2     | moyenne           | moyenne des valeurs sans les effectifs ; somme pondérée ÷ nombre de valeurs ; l'effectif manquant oublié dans la somme pondérée |

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David). Relues sur les variables en prod : trois listes de la composition sont précisées ici (`e4d9eb0f`, `410c104b`
v1, `7bb351d0`).

| Modèle                                | Var.   | Erreurs prévues                                                                            |
| ------------------------------------- | ------ | ------------------------------------------------------------------------------------------ |
| `c2497d96` coefficients 1, 2, 3       | v3     | (p + q + r) ÷ 3 (sans coefficients) ; (p + 2q + 3r) ÷ 3 ; p + 2q + 3r (non divisée)        |
| `e4d9eb0f` plus haute note = L + E    | v1     | E (l'étendue seule) ; E − L ; L (la plus basse)                                            |
| `410c104b` nouvelle moyenne           | v0     | l'ancienne moyenne ; somme des sept ÷ 6 ; (ancienne moyenne + valeur ajoutée) ÷ 2          |
| `410c104b` nouvelle médiane           | v1     | l'ancienne médiane (moyenne des deux du milieu) ; la valeur ajoutée ; la valeur de rang 3  |
| `7bb351d0` somme des notes = N × m    | v1     | m (la moyenne seule) ; N + m ; N                                                           |
| `c73289f0` moyenne (Préparation, 5e)  | v0, v1 | la somme non divisée ; somme ÷ (n − 1) ; somme ÷ (n + 1)                                   |
| `087c7c9c` moyenne non entière (5e)   | v0, v1 | la somme non divisée ; somme ÷ (n − 1) ; le quotient tronqué à l'unité                     |
| `21ebfb57` fréquence en fraction (5e) | v0     | n / a (renversée) ; a / (n − a) (sur les autres) ; a / 100                                 |
| `21ebfb57` pourcentage (5e)           | v2     | b (l'effectif pris pour un pourcentage) ; b / n (la fréquence sans × 100) ; 100 − 100b / n |

Une erreur qui peut valoir la bonne réponse sur un tirage est gardée par un `{{if}}` (repli sur une autre vraie
erreur) ou retirée, et le journal le dira. Un agent `pedagogy-expert` (Sonnet) pour les 7 publiés ; contrôle par
script que seuls `expectedErrors` et les specs ajoutées changent.

## Lot écrit (2026-12-21)

- Générateurs : `questions/series-4e-statistiques.py` → 15 modèles dans `scripts/questions/4-series-statistiques/` ;
  `questions/series-4e-statistiques-erreurs.py` → les 7 publiés exportés de la prod
  (`scripts/questions/4-series-statistiques-publies/`) complétés dans `scripts/questions/4-series-statistiques-erreurs/`
  (33 specs ajoutées ; contrôle contre l'export : seuls `expectedErrors` et `testSpecs` changent), lot
  `statistiques-erreurs-4` dans `update-published-questions.ts`.
- `question:specs` : 22 importables, specs vertes ; plus d'avertissement « aucune erreur prévue » sur les variations
  retenues (reste `21ebfb57` v1, non retenue). Erreurs vérifiées sur tous les tirages (jusqu'à 1,2 million par
  variation) : aucune égale à la bonne réponse, à une autre erreur de la case, ni décimal illimité. Simulation contre
  la prod : 15 à créer, 0 homonyme ; `update-published-questions --lot statistiques-erreurs-4` : 7 cibles prêtes,
  preuves rouges sur le contenu actuel.
- Base locale : 15 brouillons (copie) ; aperçu admin (`pnpm voir`) de P1, P2, M2, C5 : diagramme en barres, tableau
  d'effectifs, tableau à effectif effacé, étapes à ranger rendus, 0 erreur de console.
- **Écarts à la phase 0** : P2 v1 est un tableau (buts encaissés par une équipe), pas un diagramme à barre effacée :
  le bloc ` ```barres ` n'a pas de barre inconnue. Gardes `{{if}}` (doublon inerte sur les tirages où l'erreur
  tomberait juste, sur une autre erreur, ou sur un décimal illimité) : `c2497d96` v3 (sans coefficients, actif sur
  180 tirages sur 840), `e4d9eb0f` v1 (la plus basse, sauf E = 2L), `410c104b` v0 (somme ÷ 6, quand 3 divise M),
  `c73289f0` (÷ 3 et ÷ 6 quand le quotient est entier), `087c7c9c` v0 (÷ 3 quand la somme est multiple de 3),
  `21ebfb57` v2 (le complément, sauf 50 %). Réponses de P1, P2 en `{{eval:a/b;d}}`, comme les publiés.

## Journal

- 2026-12-21 : chapitre retrouvé, 9 points relevés, 18 modèles exportés et lus (14 retenus) ; erreurs prévues
  manquantes relevées ; page unique créée, validation demandée.
- 2026-12-21 : découpage et composition validés (« oui », quatre recommandations) ; phase 0 du lot proposée.
- 2026-12-21 : phase 0 du lot validée (« oui »). Lot écrit, essai local, PR #4384 ouverte.
- 2026-12-21 : #4384 mergée. Worktree de rangement ouvert ; simulations refaites (15 à créer, 7 cibles) ; création des brouillons et mise à jour des publiés demandées à David.
- 2026-12-21 : 15 brouillons créés en prod par David (C1 `9dc7c5b6` … P2 `9b450250`, ids dans les fichiers) ; 7 publiés mis à jour (`statistiques-erreurs-4`, 7/7 relus conformes). Migration de rangement `20261221090625_questions_4_series_statistiques_rangement_tags.sql` (15/15 rangés) ; `migrations-rangement-tags.test.ts` vert avec (963 passés), rouge sans (5 échecs). PR #4387 ouverte.
- 2026-12-21 : #4387 mergée ; security-auditor : aucun finding bloquant ; `db:migrate` passé par David (seule migration en attente). Vérifié en prod : 15 brouillons rangés et tagués (3 « moyenne » 4-039, 4 « médiane » 4-040, 3 « étendue » 4-041/4-078, 5 « Indicateurs » 4-042/4-043/4-044). Relecture demandée.
- 2026-12-21 : relecture validée par David ; `publier-lot --publier` par David (15/15 publiés). Fichier des séries
  (`scripts/series/chapitres/4-statistiques.json`, générateur `questions/series-4e-statistiques-fichier.py`) : 18
  séries, 94 items (90 questions + 4 cartes). Essai local (modèle « Statistiques 4e (essai) », chapitre dans « 6B West
  Bay ») : 18 enregistrées, rattachées, publiées, relance sans écriture, page du chapitre vue (0 erreur de console).
  Simulation prod : 18 prêtes ; `--publier` par David : 18 enregistrées, 18 rattachées, 0 chapitre lié. Vérifié en
  prod : 18 rattachements, aucune série sans notion ni partie. PR #4389. Chapitre 9 coché dans le journal d'année.
