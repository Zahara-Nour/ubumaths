# Chantier `series-3e-statistiques` — séries « Je vérifie que j'ai compris », Médiane et quartiles (3e)

## Reprendre ici

_Mis à jour le 2026-12-14 : chantier clos._

- **État** : clos — 14 séries en prod (13 du bloc + 1 de Préparation), 12 modèles neufs publiés, 8 publiés complétés,
  `scripts/series/chapitres/3-statistiques.json` · **Prochaine action** : aucune · **En attente de David** : rien ·
  **Pièges en cours** : aucun · **Worktree / branche** : aucun.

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

Données : [`questions/series-3e-statistiques-composition.py`](../../wip/questions/series-3e-statistiques-composition.py)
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

### Réponse de David (2026-12-14)

« oui », en réponse au message qui reprenait la page et les trois recommandations : **1. oui** (une partie, un bilan de
18 questions) ; **2. oui** (tableur gardé dans le bilan) ; **3. oui** (`niveauxAcceptes` et `niveauxPreparation` =
`["4"]`).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

12 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, titres distincts des modèles de la prod.
Cartes = modèles à part (`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple** ou étapes à ranger,
sans calcul (les pièges du choix tiennent lieu d'erreurs prévues) ; cases = nombre, **3 erreurs prévues par case**
(vraies erreurs d'élèves, avec leur message). Chaque variation a un coup de pouce. Tableaux d'effectifs par le bloc
` ```effectifs `, diagrammes par ` ```barres `, boîtes par ` ```boite-a-moustaches ` (ceux des modèles publiés).
Définitions de l'appli (`96992ea8`, `acaa7317`) : médiane par le rang ((N + 1)/2, ou moyenne des rangs N/2 et
N/2 + 1) ; Q1 = plus petite valeur dont l'effectif cumulé atteint N/4. Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof). Rangement = nœud du point.

**A. Médiane** (3-056, « médiane »)

1. C1 Carte « La médiane » : partage la série rangée en deux groupes de même effectif ; au moins la moitié des valeurs
   ⩽ médiane, au moins la moitié ⩾ ; N impair : rang (N + 1)/2 ; N pair : moyenne des valeurs de rangs N/2 et
   N/2 + 1 ; avec un tableau d'effectifs, le rang se lit dans les effectifs cumulés ; exemple N = 25 → 13e valeur.
2. C2 Vrai ou faux, 3 var. : on range les valeurs avant de chercher la médiane (vrai) ; la médiane est toujours une
   valeur de la série (faux : 8 valeurs, 12 et 13 au milieu → 12,5) ; remplacer la plus grande valeur par une plus
   grande encore change la médiane (faux).
3. M1 Trouver la médiane d'une série donnée par un tableau d'effectifs : 4 étapes à ranger (effectif total N ; rang de
   la médiane ; effectifs cumulés croissants ; première valeur dont l'effectif cumulé atteint ce rang), 2 var.
   (N = 25 : 13e valeur ; N = 30 : 15e et 16e valeurs).
4. M2 « L'effectif total est 30 (25). La médiane est… », choix simple, 2 var. : la moyenne des 15e et 16e valeurs (la
   13e) ; pièges : la 15e (la 12e), la 15,5e (la 12,5e), la valeur du milieu de la ligne du tableau.
5. P1 Deux classes, un même contrôle noté sur 10 : tableau d'effectifs de la classe A (N impair), diagramme en barres
   (v2 : tableau) de la classe B (N pair, 15e et 16e valeurs égales) ; 2 cases (médiane de A, médiane de B), 2 var.
   Erreurs par case : la valeur du milieu de la ligne des notes, sans les effectifs ; la note de plus grand effectif ;
   le rang lui-même ((N + 1)/2 ou N/2) donné pour la médiane.

**B. Quartiles** (3-029, « quartiles »)

6. C3 Carte « Les quartiles » : Q1 = plus petite valeur telle qu'au moins 25 % des valeurs lui sont inférieures ou
   égales ; Q3 de même avec 75 % ; rang de Q1 : N/4 arrondi à l'entier supérieur (3N/4 pour Q3) ; Q1 et Q3 sont des
   valeurs de la série ; exemple N = 30 → Q1 = 8e valeur, Q3 = 23e.
7. C4 Vrai ou faux, 3 var. : Q1 est toujours une valeur de la série (vrai) ; environ la moitié des valeurs sont entre Q1
   et Q3 (vrai) ; Q3 − Q1 est l'étendue de la série (faux).
8. M3 « L'effectif total est 30. Q1 (Q3) est la valeur de rang… », choix simple, 2 var. : 8 (23) ; pièges : 7 (22,
   arrondi au-dessous), « la moyenne des 7e et 8e valeurs », 15 (le rang de la médiane).

**C. Boîte à moustaches** (3-030 et 3-062, « boîte à moustaches »)

9. C5 Carte « La boîte à moustaches » (3-030) : minimum, Q1, médiane, Q3, maximum sur un axe gradué ; boîte de Q1 à
   Q3, trait à la médiane, moustaches jusqu'aux extrêmes ; chaque partie ≈ un quart des valeurs ; étendue =
   max − min ; écart interquartile = Q3 − Q1 ; une boîte dessinée en exemple.
10. C6 Vrai ou faux, 2 var. (3-062), boîte dessinée : la partie la plus longue contient le plus de valeurs (faux) ;
    environ la moitié des valeurs sont dans la boîte (vrai).
11. M4 Construire la boîte d'une série donnée par un tableau d'effectifs (3-030) : 4 étapes à ranger (minimum et
    maximum ; effectifs cumulés ; Q1, médiane, Q3 par leurs rangs ; axe gradué, boîte et moustaches).
12. P2 Sélection d'un club (3-062) : la boîte des temps de N nageurs est donnée ; on garde ceux dont le temps est
    ⩽ Q1 : au moins combien de nageurs gardés ? 2 var. (N = 40 → 10 ; N = 30 → 8). Erreurs : N/4 arrondi au-dessous
    (7, v2 ; v1 : 3N/4 = 30) ; la moitié (N/2) ; la valeur de Q1 (un temps) donnée pour un nombre de nageurs.

**D. Modèles publiés à compléter** (erreurs prévues seulement, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; numéros depuis 0) :

- `6acde723` (0, 1, 2) : l'effectif de la valeur seule ; le cumul arrêté à la valeur d'avant ; le cumul décroissant ;
  v2 (« au moins 3 ») : l'effectif cumulé croissant de 3, « plus de 3 » (n4 + n5), l'effectif de 3 seul.
- `96992ea8` (0, 1, 2) : la valeur du milieu de la ligne des valeurs ; la valeur de plus grand effectif ; le rang.
- `acaa7317` (0, 1, 2, deux cases pour la 2) : la médiane au lieu de Q1 (Q3) ; Q1 et Q3 inversés ; le rang arrondi
  au-dessous (quand il change la valeur).
- `1bd7378d` (0, 1, 2) : v0 Q1 ou Q3 lu pour la médiane, le milieu de l'axe ; v1 Q1 et Q3 inversés, la médiane ; v2
  l'écart interquartile Q3 − Q1, le maximum seul, max + min.
- `5c092e43` (3) : la médiane affichée, la somme des notes, la somme divisée par 6.
- Préparation `b2908d52` (0, 1) : la valeur du milieu de la liste non rangée ; une valeur voisine ; la moyenne.
- Préparation `4604b429` (0, 1, 2) : le maximum seul ; max + min ; v1, v2 : l'écart des effectifs au lieu des valeurs.
- Préparation `c2497d96` (0, 1, 2) : la moyenne des valeurs sans les effectifs ; la somme divisée par le nombre de
  valeurs distinctes ; la moyenne des effectifs.

Une erreur qui peut valoir la bonne réponse pour un tirage est écartée par une condition ou retirée (comme au
chapitre 5). Un agent `pedagogy-expert` pour les 8 publiés ; contrôle par script que seuls `expectedErrors` et les
specs ajoutées changent.

## Lot écrit (2026-12-14)

- Générateurs : [`questions/series-3e-statistiques.py`](../../wip/questions/series-3e-statistiques.py) → 12 modèles dans
  `scripts/questions/3-series-statistiques/` ; [`questions/series-3e-statistiques-publies.py`](../../wip/questions/series-3e-statistiques-publies.py)
  → les 8 publiés exportés de la prod dans `scripts/questions/3-series-statistiques-publies/` (51 erreurs prévues, 49
  specs ajoutées ; contrôle contre l'export : seuls `expectedErrors` et `testSpecs` changent), lot
  `statistiques-erreurs-3` dans `update-published-questions.ts`.
- `question:specs` : 20 importables ; plus d'avertissement « aucune erreur prévue » sur les variations retenues.
  Simulation contre la prod : 12 à créer, 0 homonyme ; `update-published-questions --lot statistiques-erreurs-3` :
  8 cibles prêtes.
- Base locale : 12 brouillons (copie) ; aperçu admin (`pnpm voir`, iPhone) de P1, P2, C5, C6 : tableau d'effectifs,
  diagramme en barres, boîtes à moustaches rendus, 0 erreur de console (hors l'avertissement ResizeObserver du
  navigateur).
- **Écarts à la phase 0** (publiés) : erreurs écartées quand un tirage peut les rendre justes — le mode (`96992ea8`),
  la médiane au lieu du quartile (`acaa7317`), la médiane affichée (`5c092e43`), la moyenne (`b2908d52`), la moyenne sans
  les effectifs (`c2497d96` v0, v1), le cumul décroissant (`6acde723` v0, v1) ; remplacées quand une autre erreur sûre
  existait (rang (N + 1)/2 ou N/2, milieu de l'axe, somme). Deux erreurs seulement dans plusieurs cases ; une seule pour
  `4604b429` v2 (le minimum peut valoir 0 : max seul et max + min tombent juste).
- **Commandes pour David, après le merge** (chemins absolus du worktree, ids écrits sur la branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-3e-statistiques-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-3e-statistiques-rangement/scripts/questions/3-series-statistiques --publier`
  puis, depuis le dépôt principal à jour : `pnpm tsx scripts/update-published-questions.ts --lot statistiques-erreurs-3 --publier`.

## Journal

- 2026-12-14 : chapitre retrouvé, 6 points relevés, 21 modèles exportés et lus (12 retenus) ; erreurs prévues
  manquantes relevées ; page unique publiée.
- 2026-12-14 : découpage et composition validés (« oui », trois recommandations) ; phase 0 du lot proposée.
- 2026-12-14 : phase 0 du lot validée (« oui »). Lot écrit (12 neufs ; 8 publiés complétés par un agent
  `pedagogy-expert`, contrôle rejoué), essai local, PR ouverte.
- 2026-12-14 : #4055 mergée. Worktree de rangement ouvert sur `origin/main` (`data/series-3e-statistiques-rangement`).
  Création des brouillons et mise à jour des publiés demandées à David.
- 2026-12-14 : 12 brouillons créés en prod par David (C1 `2eef19dd` … P2 `8d89ae4e`, ids dans les fichiers) ; 8 publiés
  mis à jour (`statistiques-erreurs-3`, 8/8 relus conformes). Migration de rangement générée
  (`20261214095614_questions_3_series_statistiques_rangement_tags.sql`) ; `migrations-rangement-tags.test.ts` vert avec
  (640 passés), rouge sans (5 échecs). `security-auditor` : aucun finding bloquant (prod lue : 12 brouillons sans nœud
  ni tag, aucune autre migration en attente).
- 2026-12-14 : #4057 mergée (un job navigateur rouge pour une panne du lanceur, `wrapDynamicImport`, relancé vert).
  `migration list --linked` : `20261214095614` en attente, avec `20261214100052` (rangement de `series-6e-angles`,
  mergée) ; `db:migrate` demandé à David.
- 2026-12-14 : `db:migrate` passé par David (avec `20261214100052` de `series-6e-angles`). Vérifié en prod : 12 brouillons
  rangés et tagués (5 « médiane » 3-056, 3 « quartiles » 3-029, 4 « boîte à moustaches » 3-030/3-062). Relecture
  demandée.
- 2026-12-14 : relecture validée (« je valide ») ; `publier-lot` : simulation propre, `garde-niveaux-tags` : aucun niveau
  manquant ; 12 modèles publiés par David (12/12 relus). Fichier des séries généré
  (`questions/series-3e-statistiques-fichier.py`) : 13 séries du bloc (12 + bilan ; « 12 du bloc » plus haut oubliait le
  bilan) + 1 de Préparation, 77 questions. Simulation en prod : 14 prêtes, 0 chapitre lié. Essai local (copie, modèle
  « Médiane et quartiles 3e (essai) » lié à un chapitre de la classe JADE, 12 brouillons locaux publiés) : 14
  enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof : Préparation en tête, groupes, bilan en fin
  de partie, 0 erreur de console.
- 2026-12-14 : séries écrites en prod par David (14 enregistrées, 14 rattachées, 0 chapitre lié) ; vérifié en prod
  (notion, partie, groupe de chaque série ; Préparation dans sa section). Préparations des niveaux suivants : le chapitre
  « Statistiques » de 2de n'est pas fait, aucune ligne à compléter ; ses Préparations pourront prendre les cartes C1, C3,
  C5 (médiane, quartiles, boîte). Chantier clos, journal archivé.
