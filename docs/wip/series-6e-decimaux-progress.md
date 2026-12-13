# Chantier `series-6e-decimaux` — séries « Je vérifie que j'ai compris », Nombres décimaux (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, 18 séries écrites en prod._

- **État** : chapitre fini : 18 séries écrites en prod par David, vérifiées (18 rattachées au modèle, types,
  parties, groupes, notions, Préparation dans sa section) ; journal d'année coché · **Prochaine action** : merge de
  la PR du fichier, puis versement du journal (archive) · **En attente de David** : rien · **Pièges en cours** : 0
  chapitre de classe lié (aucune publication tant qu'une classe n'est pas liée) ; 0ce253ea a des graduations à
  15 px sur téléphone ; `question_template_points` lisible de tout élève connecté (hors PR) · **Worktree /
  branche** : `../ubumaths-wt-series-6e-decimaux-fichier`, `feat/series-6e-decimaux-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Écrire plus précis que l'unité : les nombres décimaux »**,
  `43097a09-d04c-47d1-b52d-becd26386393`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 6e ».
- 11 points reliés : 6-101, 6-102, 6-103, 6-104, 6-107, 6-108, 6-109, 6-110, 6-111, 6-113, 6-202.
- Arbre (branche Nombres et calculs) : « Décimaux : numération » (décomposition, droite graduée, ordre, arrondis et
  ordres de grandeur, encadrement) ; 6-101 et 6-103 sont sous « Entiers : numération » (décomposition, écritures).

## Inventaire (prod, publiés, 2026-12-13)

20 modèles de 6e publiés sur les 11 points (chacun au moins un), lus variation par variation, plus les voisins de
CM2 (lus pour la Préparation) : 6-101 → `d9c8ff67`, `4d825d44`, `9e3a862a`, `4bcbbaae`, `b7d28fdd`, `8166ccbf`,
`67954fbb`, `e831225e` ; 6-102 → `2c5bae8f`, `111ba9c5` ; 6-103 → `8d7edbde` (+ `e76ab26f`, CM2/6) ; 6-104 →
`d7781eed` ; 6-107 → `0ce253ea` ; 6-108 → `6dba93c8`, `8adac6d1` ; 6-109 → `a1b46489` ; 6-110 → `92db5823` ;
6-111 → `e75cb1a3` ; 6-113 → `030e3554` ; 6-202 → `2e982062`. **Aucun Cours, aucune Méthode, aucun Problème en
contexte.** Aucun brouillon de 6e ou CM2 en cours sur ces nœuds.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-decimaux-composition.py`](questions/series-6e-decimaux-composition.py) (17 séries

- 1 de Préparation, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher, découpage,
  questions, composition par série et 25 fiches : https://claude.ai/artifact/2ePWhrbM2CLDEyXTYoVWNG (capacité `db`).

| Partie                         | Groupes (rangement)                                                                                                                                                      | Séries | À écrire |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. Écrire les nombres          | Chiffres et rangs (Décimaux : numération) C M A · Lire et écrire les nombres (Entiers : numération) M A · Bilan (15, Nombres et calculs)                                 | 6      | 7        |
| 2. Repérer, comparer, arrondir | Demi-droite graduée (droite graduée) C M A · Comparer et ranger (ordre) C M A P · Arrondir et encadrer (Décimaux : numération) C M A · Bilan (18, Décimaux : numération) | 11     | 13       |
| Préparation                    | Les nombres décimaux du CM2 : `25b269de` ×2, `bc2cc245`, `4a2edffb`, `fdf0418e`, `e28629a0`                                                                              | 1      | 0        |

18 séries, **20 modèles à écrire** (`grades: ['6']`) : 5 cartes (rangs, nombre décimal, demi-droite graduée,
comparer, arrondir et encadrer), 4 vrai/faux, 10 Méthodes (nombre de / chiffre des, décimal ?, écrire en chiffres,
classe vide, petit intervalle, zoom, comparer en étapes, quel raisonnement, quel chiffre regarder, intercaler),
1 Problème (classer en contexte). Ni Démonstrations ni Algorithmes (rien au BO ; pensée informatique au ch. 2),
pas de « Pour aller plus loin ».

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les nombres décimaux du CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
3. Série de Problèmes « Comparer et ranger » (P1, 3 questions en contexte) ? Recommandation : oui ; sinon P1 va
   dans les Applications.

### Réponse de David (2026-12-13)

« Je valide », en réponse au message qui reprenait la composition et les trois recommandations : composition
validée ; **2. oui** (Préparation « Les nombres décimaux du CM2 », `niveauxPreparation: ["CM2"]`) ; **3. oui**
(série de Problèmes « Comparer et ranger », P1).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

20 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle. Formes : **Cours** = 5 cartes à
retourner (`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux ; **Méthodes** = choix **simple**
de la démarche, sans calcul, ou étapes à ranger ; **Problème** = choix ou rangement en contexte. Chaque variation a
un coup de pouce ; chaque case, ses erreurs prévues. Titres distincts des modèles de la prod. Question d'accès :
personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point : 6-101 →
« décomposition » (Entiers : numération) ; 6-102 → « décomposition » (Décimaux : numération) ; 6-103 →
« écritures » ; 6-104 → « Décimaux : numération » ; 6-107, 6-108 → « droite graduée » ; 6-109, 6-110 → « ordre » ;
6-111 → « arrondis et ordres de grandeur » ; 6-202 → « encadrement ».

**A. Chiffres et rangs · Cours**

1. C1 Carte « Les rangs » : tableau du millier au millième ; 1 unité = 10 dixièmes = 100 centièmes = 1 000
   millièmes ; chaque rang vaut 10 fois celui de droite. (6-102)
2. C2 Carte « Nombre décimal » : s'écrit avec une fraction décimale (347/100) ou avec une virgule (3,47) ; partie
   entière, partie décimale ; un entier est un décimal. (6-104)
3. C3 Vrai ou faux, 4 var. : « dans 3,52, le chiffre des centièmes est 5 » (faux) ; « 4,70 = 4,7 » (vrai) ;
   « 0,3 = 3/100 » (faux) ; « 4,07 = 4,7 » (faux), nombres tirés. ×3 (6-101)

**B. Chiffres et rangs · Méthodes**

1. M1 « Nombre de dizaines de 4 567,8 : que faire ? » choix simple : garder tous les chiffres jusqu'à ce rang (456)
   (pièges : lire le seul chiffre de ce rang ; compter les chiffres ; arrondir) ; 2 var. (entier : dizaines,
   centaines ; décimal : dixièmes de 3,47 → 34). ×2 (6-101)
2. M3 « 7/20 est-il décimal : que chercher ? » choix simple : une fraction égale de dénominateur 10, 100 ou 1 000
   (pièges : le numérateur est-il pair ; 20 est-il un multiple de 10 ; la division tombe-t-elle juste sur un
   entier) ; 2 var. (7/20, 3/25). ×1 (6-104)

**C. Lire et écrire les nombres · Méthodes**

1. M2 Écrire en chiffres « trois mille quarante et une unités et cinq centièmes » : 4 étapes à ranger (couper au
   mot « mille » ; écrire la classe des mille ; écrire la classe des unités sur trois chiffres, 041 ; écrire la
   partie décimale au bon rang, 05). ×1 (6-101)
2. M5 « 3 milliards 40 millions : que faire de la classe des mille, vide ? » choix simple : l'écrire 000 (pièges :
   la sauter ; écrire un seul 0) ; 2 var. (classe des mille vide, classe des millions vide). ×1 (6-103)

**D. Demi-droite graduée · Cours**

1. C5 Carte « Demi-droite graduée » : origine 0, une unité reportée régulièrement, abscisse d'un point ; plus un
   point est à droite, plus son abscisse est grande. (6-108)
2. C6 Vrai ou faux, 3 var. : « plus un point est à droite, plus son abscisse est grande » (vrai) ; « un petit
   intervalle vaut toujours 0,1 » (faux) ; « une unité partagée en 10 donne des intervalles de 0,1 » (vrai). ×2
   (6-108)

**E. Demi-droite graduée · Méthodes**

1. M6 « Que vaut un petit intervalle ? » choix simple, droite dessinée sans réponse demandée : l'écart entre deux
   nombres écrits divisé par le nombre d'intervalles (pièges : divisé par le nombre de traits ; toujours 0,1 ;
   l'écart lui-même) ; 2 var. (écart 1 en 5, écart 0,1 en 10). ×2 (6-108)
2. M7 « Placer 3,47 sur une droite graduée au dixième : que faire ? » choix simple : zoomer entre 3,4 et 3,5 et
   partager en 10 (pièges : le placer sur 3,4 ; sur 3,5 ; au milieu de 3 et 4). ×1 (6-107)

**F. Comparer et ranger · Cours**

1. C7 Carte « Comparer deux décimaux » : parties entières d'abord, puis rang par rang depuis les dixièmes ; des
   zéros ajoutés à droite ne changent rien (2,5 = 2,50). (6-109)
2. C8 Vrai ou faux, 3 var. : « 3,15 > 3,9 car 15 > 9 » (faux) ; « 2,5 = 2,50 » (vrai) ; « le nombre qui a le plus
   de chiffres est le plus grand » (faux, contre-exemple tiré). ×2 (6-109)

**G. Comparer et ranger · Méthodes**

1. M8 Comparer 12,307 et 12,31 : 4 étapes à ranger (parties entières égales ; dixièmes égaux ; centièmes 0 < 1 ;
   donc 12,307 < 12,31), nombres tirés. ×1 (6-109)
2. M9 « 4,7 ou 4,25 : quel raisonnement est juste ? » choix simple : 7 dixièmes > 2 dixièmes, donc 4,7 > 4,25
   (pièges : 25 > 7 donc 4,25 > 4,7 ; 4,25 a plus de chiffres ; on ne peut pas comparer) ; 2 var. ×2 (6-109)

**H. Comparer et ranger · Problèmes**

1. P1 Classer en contexte, 3 var. : sauts en longueur (4,08 m, 4,8 m, 4,75 m) — qui gagne ? (choix) ; temps d'une
   course (12,35 s, 12,4 s, 12,305 s) — ranger du premier au dernier (ranger) ; prix au kilo — le moins cher ?
   (choix). ×3 (6-110)

**I. Arrondir et encadrer · Cours**

1. C9 Carte « Arrondir et encadrer » : encadrer au dixième (3,4 < 3,47 < 3,5) ; l'arrondi est la borne la plus
   proche ; chiffre suivant 5 ou plus → borne du dessus ; entre deux décimaux, on peut toujours en intercaler un.
   (6-111)
2. C10 Vrai ou faux, 3 var. : « l'arrondi au dixième de 5,96 est 5,10 » (faux, 6,0) ; « entre 3,4 et 3,5 il n'y a
   aucun nombre » (faux) ; « 3,4 < 3,47 < 3,5 est un encadrement au dixième » (vrai). ×3 (6-111, le point de la
   carte : les trois points du groupe se touchent, un seul par modèle)

**J. Arrondir et encadrer · Méthodes**

1. M10 « Pour arrondir 12,347 au dixième, quel chiffre regarder ? » choix simple : celui du rang juste après, les
   centièmes (pièges : celui du rang demandé ; le dernier chiffre ; le chiffre des unités) ; 3 var. (unité, dixième,
   centième). ×2 (6-111)
2. M11 « Intercaler un nombre entre 3,4 et 3,5 : que faire ? » choix simple : les écrire 3,40 et 3,50, puis prendre
   un nombre entre (pièges : « impossible, ils se suivent » ; ajouter 1 au dernier chiffre) ; 2 var. ×1 (6-202)

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C3, M1, M3, M2, M5 ; partie 2 → C6,
M6, M7, C8, M8, M9, P1, C10, M10, M11.

### Réponse de David (2026-12-13)

« Je valide » : phase 0 validée telle quelle (20 modèles).

## Lot des modèles : écriture (2026-12-13)

- Générateur `docs/wip/questions/series-6e-decimaux.py` → `scripts/questions/6e-series-decimaux/` : **20** modèles,
  `grades: ['6']`, brouillons, rangement = nœud du point (chemins relevés en prod). Simulation contre la prod : 20 à
  créer, 0 déjà en base (titres libres).
- Vérifié : `question:specs` 20/20 importables, sans avertissement ; `sonde-horloges` 0 problème (droites de M6,
  M7) ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin --chrome`) de
  M6, M7, P1, C3 : droites lisibles, virgules décimales, 0 erreur de console ; page à cocher : seules alertes
  « sans point · sans nœud » (levées par la migration) et « bloc ranger non dessiné » (M2, M8, P1).
- Ordre affiché des étapes à ranger (`ranger-attendus.ts`) : M2 et M8 `['3', '0', '1', '2']`, P1 v1
  `['2', '0', '1']`.
- Aucune case à saisie dans le lot (choix, vrai/faux, ranger, cartes) : pas d'erreur prévue à écrire, les pièges
  sont les propositions fausses.
- Corrigé en route : tirages de C3 resserrés à 2..9 (« $1$ dixièmes ») ; phrase fausse de M1 (« milliers et unités
  de mille »).
- **Question à David** — règle du 2026-12-13 (`series-chapitre` § 4) : un modèle publié repris dans une série et
  sans erreur prévue se complète dans le même lot. Relevé en prod (cases comptées dans les
  `blanks`, choix compris) : sur les 35 modèles publiés repris, **19 n'en ont aucune**, dont 5 sans case
  (03c5df14, 0ce253ea, 92db5823, 9e3a862a, de29bf83) ; **9 n'en ont que sur une partie** de leurs cases
  (36991abb, 8d7edbde, d7781eed, e75cb1a3, e76ab26f, 4bcbbaae, 2c5bae8f, 7deff4e0, 8adac6d1) ; 7 sont complets. Au
  plus 23 modèles à compléter, moins les cases à choix (sans erreur prévue possible). La phase 0 validée ne le prévoyait pas.

## Rangement en prod (2026-12-13)

- `create-questions --publier` lancé par David sur le worktree : 20 brouillons créés, ids écrits dans les fichiers.
- `migration-rangement.ts` → `20261213083838_questions_6e_series_decimaux_rangement_tags.sql` + fixture ;
  `test:integration tests/integration/migrations-rangement-tags.test.ts` vert (535 passés, le lot compris).
- `security-auditor` : aucun finding bloquant ; question d'accès : personne ne lit de contenu neuf (brouillons
  réservés au prof et à l'admin). Non bloquant, existant : `question_template_points_read_authenticated` laisse
  un élève connecté lire les paires (modèle, point) des brouillons ; correction possible hors PR (restreindre aux
  publiés, comme pour `anon`).

## Migration de rangement en prod (2026-12-13)

- #3951 mergée par `pr:merger` (worktree `../ubumaths-wt-series-6e-decimaux` retiré).
- 4 conditions : question d'accès tranchée (phase 0) ; test **rouge sans la migration** (5 tests du lot en échec,
  fichier écarté puis restauré) et vert avec ; `security-auditor` sans bloquant ; additive, rollback en commentaire.
- `schema_migrations` lu en prod : seule la nôtre en attente (produit scalaire déjà jouée). `db push --dry-run` puis
  `pnpm db:migrate` depuis le worktree `-erreurs` (lien `supabase/.temp` copié du dépôt principal, qui avait du
  retard sur `origin/main` à cause d'un commit local d'une autre session) ; vérifié en prod : 20/20 rangés, tagués,
  brouillons.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-13)

David : « oui » à la recommandation (compléter dans ce chantier, à part du lot neuf). Export de prod dans
`scripts/questions/6e-series-decimaux-publies/` (23 modèles). `question:specs` signale **16 modèles** (environ 45
cases) ; les 7 autres n'ont rien à recevoir (cases à choix, ou déjà complets) : 2e982062, 7deff4e0, a1b46489,
a733232c, d7781eed, e76ab26f, fdf0418e. Toutes les variations du modèle, pas seulement celles des séries. Chaque
erreur a son message au tutoiement et sa spec `incorrect` ; une erreur qui tombe sur la bonne réponse d'un tirage est
ignorée par le juge. Ensuite : `update-published-questions.ts` en simulation, puis lancé par David.

**Encadrer** (030e3554, 32724446, 6379fa20 ; ex. encadrer 3,472 au dixième) : borne du bas → bornes inversées (3,5),
le nombre recopié, encadrement à l'unité (3) ; borne du haut → bornes inversées (3,4), 1 ajouté au dernier chiffre
du nombre (3,473), unité suivante (4).

**Changer d'unité** (25b269de v1-3, 2c5bae8f v1-5 ; ex. 1 centième = ? millièmes) : un zéro de trop (100), un
zéro de moins (1), division au lieu de multiplication (0,1). 25b269de v4 (47 centièmes = ? dixièmes et ?
centièmes) : chiffres inversés (7 et 4), nombre recopié (47).

**Arrondir** (e28629a0, e75cb1a3, 36991abb ; ex. arrondi au dixième de 12,367) : troncature (12,3), arrondi au
mauvais rang (12,37 ou 12), arrondi par excès (12,4 quand il faut 12,3). Cas propres : 5,96 au dixième → « 5,10 »
(e75cb1a3 v4) ; 39,7 à l'unité → « 30 » (retenue oubliée, e28629a0 v2) ; π → 3,15 / 3,2 / 4 et le mauvais rang.

**Repérer sur une droite** (4a2edffb v1-3, 8adac6d1 v1-3 ; ex. 3 graduations après 2 au pas 0,1) : pas pris pour
0,01 (2,03), graduations comptées comme des unités (5), pas pris pour 0,1 sur une droite au centième ; demis et
quarts (8adac6d1 v3) : pas pris pour 0,1, nombre de graduations seul.

**Nombre de… / chiffre des…** (4bcbbaae v1-2 ; ex. nombre de dizaines de 4 567) : le chiffre seul (6), le rang
voisin (45 centaines, ou 4 567 unités), la division exacte (456,7). **Chiffre d'un rang** (4d825d44 v1-2, 5cc22ecd v1-7,
8e1f6003 v1 ; ex. chiffre des dixièmes de 1 234,567) : rang voisin à gauche, à droite, rang symétrique autour de la
virgule (dizaines au lieu de dixièmes : 3). **Valeur d'un chiffre** (8e1f6003 v2 ; ex. le 5 de 352 761 = 50 000
unités) : un zéro de trop, un de moins, le chiffre seul.

**Grands nombres** (8d7edbde v1-2) : v1, les classes écrites sans leurs zéros (« 3 milliards 40 millions 7 » → 3407) ; v2 (5 milliards = ? millions) : trois zéros de trop, trois de moins, deux zéros au lieu de trois (500).

**Lire et écrire un décimal** (bc2cc245 v1-2 ; ex. « trois unités et sept centièmes ») : le zéro oublié (3,7) ; le
mauvais rang (3,007).

### Question posée à David

Cette liste d'erreurs : oui ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui » : liste validée.

## Erreurs prévues des modèles publiés : écriture (2026-12-13)

- Worktree `../ubumaths-wt-series-6e-decimaux-erreurs`, branche `feat/series-6e-decimaux-erreurs` (partie de
  `feat/series-6e-decimaux`, à remettre sur `main` après le merge de #3951).
- Script `docs/wip/questions/series-6e-decimaux-erreurs.py` : instantané `6e-series-decimaux-publies/` →
  `scripts/questions/6e-series-decimaux-erreurs/` (16 modèles) ; **140** erreurs prévues, une spec `incorrect` avec
  message par erreur. Formules en entiers (pas de `floor(x*10)` flottant).
- Vérifié : `question:specs` 16/16 importables, sans avertissement ; un message cassé exprès rend la spec rouge
  (les specs contrôlent bien le message) ; diff : fichiers identiques à l'instantané hors `expectedErrors` et specs
  ajoutées.
- Lot `decimaux-erreurs-6` ajouté à `scripts/update-published-questions.ts` ; simulation : 16 cibles, seuls
  `variations` et `testSpecs` changent ; specs neuves rouges sur le contenu actuel de la prod (preuve rouge).
- Une ou deux erreurs seulement là où il n'y en a pas trois de réelles : 25b269de v4, 4a2edffb v3, 5cc22ecd v1 et
  v4 et v7, 36991abb v3 (π), 8d7edbde v1 (classes sans zéros), bc2cc245 v1 et v2.

## Erreurs prévues en prod (2026-12-13)

- David a lancé `update-published-questions.ts --lot decimaux-erreurs-6 --publier` : 16 modifiés, relus conformes.
- Vérifié en prod : 16 modèles toujours publiés, 181 erreurs prévues (140 ajoutées + 41 d'avant) ;
  `question:specs --template` : specs vertes, plus aucun « aucune erreur prévue » sur les 16.
- Piège : `question:specs --template` dit « NON importable — Unrecognized keys: created_at, updated_at, created_by »
  sur tout modèle lu en base (même un modèle non touché) : défaut de l'outil, sans lien avec le contenu.

## Publication (2026-12-13)

- David : « je valide » (aucun verdict cliqué dans `/dev/modeles`). `publier-lot.ts` en simulation : 20 passent le
  contrôle ; `garde-niveaux-tags.ts` : aucun niveau manquant. David a lancé `--publier` : 20/20 publiés, vérifié en
  prod.

## Fichier des séries (2026-12-13)

- Générateur `questions/series-6e-decimaux-fichier.py` (composition + ids lus en prod, 25 existants tous publiés ;
  20 neufs lus dans `scripts/questions/6e-series-decimaux/`) → `scripts/series/chapitres/6-nombres-decimaux.json` :
  17 séries + 1 de Préparation, 121 questions ; `niveauxAcceptes: []` (les existants des séries sont tous de 6e),
  `niveauxPreparation: ["CM2"]`.
- Nom de groupe « Demi-droite graduée » donné aux 3 séries de ce groupe (`g=None` dans la composition) : sans lui,
  la page montrait le nom du nœud, « droite graduée », entre des groupes nommés. Nom du découpage validé ;
  rangement inchangé.
- Simulation contre la prod : 18 prêtes, 0 refus, 0 chapitre lié.
- Essai local (copie dans le scratchpad) : modèle « Nombres décimaux 6e (essai) » `6dec0000…0001` lié à un
  chapitre de la classe locale « NOELIE » (6e), section « Préparation » du modèle propagée par trigger (la
  « Préparation » par défaut du chapitre ôtée) ; 26 brouillons locaux publiés (SQL, base locale) ; 18
  enregistrées, rattachées, publiées ; relance = 0 écriture ; `pnpm voir --compte prof` : Préparation en tête,
  bloc en deux parties, groupes, bilans en fin de partie, 0 erreur de console.

## Écriture en prod (2026-12-13)

- David a lancé `creer-series-chapitre.ts --publier` sur le fichier de la branche : 18 enregistrées, 18 rattachées,
  0 publication (0 chapitre lié) ; ids et `base` écrits dans le fichier.
- Vérifié en prod (lecture seule) : 18 `chapter_series` du modèle, 17 typées (type, partie, groupe sauf bilans,
  notion) dans l'ordre du bloc, la Préparation dans sa section, formes Flash-cards / Saisie / Contrôle blanc.

## Journal

- 2026-12-13 : chapitre retrouvé, 11 points, 32 modèles exportés et lus variation par variation ; composition et
  page à cocher publiées.
- 2026-12-13 : composition validée par David ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 validée ; copies non suivies du dépôt principal retirées (accord de David).
- 2026-12-13 : lot écrit (20 modèles), specs vertes, essayé en base locale ; branche poussée.
- 2026-12-13 : erreurs prévues des modèles publiés, « oui » de David ; phase 0 proposée (16 modèles).
- 2026-12-13 : brouillons créés en prod ; migration de rangement, test vert, audit sans bloquant ; PR.
- 2026-12-13 : phase 0 des erreurs prévues validée ; 140 erreurs écrites sur 16 modèles publiés, simulation propre.
- 2026-12-13 : #3951 mergée, migration de rangement appliquée et vérifiée en prod ; PR des erreurs prévues.
- 2026-12-13 : #3956 mergée ; écriture du lot d'erreurs prévues en prod demandée à David.
- 2026-12-13 : erreurs prévues écrites en prod par David et vérifiées (16 modèles, 181 erreurs).
- 2026-12-13 : 20 modèles publiés par David, vérifié en prod.
- 2026-12-13 : fichier des séries généré, simulation prod 0 refus, essai local vu ; écriture en prod demandée à David.
- 2026-12-13 : 18 séries écrites en prod par David et vérifiées ; journal d'année coché.
