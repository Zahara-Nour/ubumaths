# Chantier `series-6e-angles` — séries « Je vérifie que j'ai compris », les angles (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, chantier clos._

- **État** : clos. 14 modèles neufs publiés, erreurs prévues ajoutées à 2 modèles publiés, 16 séries en prod
  (15 typées + 1 Préparation), rattachées au modèle « Mesurer une ouverture : les angles » · **Prochaine action** :
  aucune ; chapitre suivant `/series-chapitre 6` · **En attente de David** : rien · **Pièges en cours** : 0
  chapitre de classe lié (séries publiées nulle part tant qu'une classe n'est pas liée) · **Worktree / branche** :
  aucun après le merge.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Mesurer une ouverture : les angles »**, `8a3f30d6-80d2-4111-a4b1-65d44c485150`, grades `6`,
  `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 6 points reliés : 6-168 (lexique et notations des angles), 6-169 (mesurer), 6-170 (construire un angle de mesure
  donnée), 6-171 (définition de la bissectrice), 6-172 (utiliser la bissectrice), 6-197 (programmer un chemin
  simple, réparti ici par le journal d'année).
- Arbre : « Grandeurs et mesures › Angles » (`97a91bc8`) et ses enfants « mesure en degrés » (`8bbc723f`),
  « construction » (`af1a8e34`) ; « Géométrie › Figures planes › médiatrice et bissectrice » (`4f60ebf4`) ;
  « Algorithmique › Préalgorithmique » (`3854295b`). Les angles et la bissectrice sont dans deux branches de
  l'arbre sans nœud commun : deux parties, chacune avec un bilan dont la notion est le nœud de sa partie.
- BO (`cycle-3/6-espace.md`, « Angles » et « Bissectrice d'un angle saillant ») : ni démonstration, ni
  approfondissement. Algorithmes : seulement 6-197 (tortue, robot).

## Inventaire (prod, publiés, 2026-12-14)

9 modèles de 6e publiés sur les 6 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf des « À savoir » à choix : c8741112 v5 à v7, e60b68f8 v2), **aucune Méthode**.

| Point | Modèles publiés (id8)                                                                 |
| ----- | ------------------------------------------------------------------------------------- |
| 6-168 | c8741112 (7 var., vocabulaire), 6ff9a5e2 (3, noms d'un angle), 47ec40d1 (6, calculer) |
| 6-169 | 87623856 (3, estimer), 3be08965 (4, rapporteur)                                       |
| 6-170 | 2291c83c (3, construire)                                                              |
| 6-171 | e60b68f8 (5, définition, calculs)                                                     |
| 6-172 | 03bf0d26 (2, construire au compas)                                                    |
| 6-197 | 94d75415 (6, tortue et robot)                                                         |

Préparation, de CM1-CM2 : 8da9f669 (sommet, côtés, nature), 4c1ce174 (noter un angle), 97f2374b (comparer),
a741e3dd (l'angle droit mesure 90°). Écartés : 5834743b (codes, sert plutôt le ch. 12) ; angles du triangle
(7a3e2bc9, 4e98c2d6, e4b77481 : ch. 12).

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : 2 cases retenues sans erreur
prévue : c8741112 v3 (supplémentaire d'un angle) et e60b68f8 v3 (angle entier d'après sa moitié). a741e3dd v2 et
v4 n'en ont pas non plus, mais ne sont pas retenues. Les autres cases sont à choix, à tracer ou à mesurer.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-angles-composition.py`](../../wip/questions/series-6e-angles-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/Au1VxRUo8aCofMC9pcDRGd (capacité `db`).

| Partie                                  | Groupes · types                                                                                                                                                                                 | Séries | À écrire |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Nommer, mesurer, construire un angle | Vocabulaire des angles C A · Calculer un angle sur une figure M A · Mesurer un angle C M A (mesure en degrés) · Construire un angle M A (construction) · Programmer un chemin Algo · Bilan (17) | 11     | 10       |
| 2. La bissectrice d'un angle            | Bissectrice d'un angle C M A · Bilan (7)                                                                                                                                                        | 4      | 4        |
| Préparation                             | Les angles au CM2 : 8da9f669 v1, v3 · 4c1ce174 v1 · 97f2374b v1 · a741e3dd v1, v3                                                                                                               | 1      | 0        |

16 séries, 81 questions (51 dans les groupes, 17 + 7 dans les bilans, 6 en Préparation). **14 modèles à écrire**
(`grades: ['6']`) : 4 cartes (angle et nature, angles adjacents / opposés / supplémentaires, rapporteur,
bissectrice), 3 vrai/faux (vocabulaire, mesure, bissectrice), 7 Méthodes (complément à 90° ou 180°, calculer plutôt
que mesurer une figure à main levée, étapes du rapporteur, quelle graduation lire, étapes pour construire un angle,
étapes de la bissectrice au compas, bissectrice au rapporteur). Notion des séries : le nœud de leur groupe, rangement
tel quel dans l'arbre. Tortue et robot (94d75415) hors bilan.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les angles au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 2 cases des modèles repris : les écrire dans ce chantier, avec une phase 0 à part ?
   Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : composition validée ; **2. oui** (Préparation « Les angles au CM2 », `niveauxPreparation: ["CM2"]`) ;
**3. oui** (erreurs prévues des modèles repris dans ce chantier, phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

14 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangés sous le nœud de leur groupe
(« Angles », « mesure en degrés », « construction », « médiatrice et bissectrice »). Formes : **Cours** = 4 cartes
(`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux ; **Méthodes** = choix **simple** de la
démarche, sans calcul, ou étapes à ranger. Chaque variation a un coup de pouce et une correction. Aucune case à
saisie : pas d'erreur prévue à écrire (une case à choix n'en prend pas) ; le piège de chaque mauvaise option est
expliqué dans la correction. Titres préfixés « Cours : », « Vrai ou faux : », « Méthode : », distincts des modèles
de la prod (vérifié par la simulation). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des
seuls admin et prof).

**A. Vocabulaire des angles · Cours** (6-168, nœud « Angles »)

1. C1 Carte « Un angle et sa nature » : sommet, deux côtés (des demi-droites), notation $\widehat{xOy}$ ou
   $\widehat{AOB}$, le sommet au milieu ; nul 0°, aigu entre 0° et 90°, droit 90° (codé par un petit carré), obtus
   entre 90° et 180°, plat 180° (côtés dans le prolongement), plein 360° ; figure : les six angles.
2. C2 Carte « Angles adjacents, opposés par le sommet, supplémentaires » : adjacents = même sommet, un côté commun,
   de part et d'autre de ce côté ; opposés par le sommet = côtés dans le prolongement l'un de l'autre (deux droites
   sécantes) ; supplémentaires = somme 180°, adjacents ou non ; figures.
3. C3 Vrai ou faux, 3 var. : « dans $\widehat{ABC}$, le sommet de l'angle est $B$ » (vrai, lettres tirées) ; « un
   angle obtus mesure plus de 180° » (faux) ; « deux angles supplémentaires sont toujours adjacents » (faux). ×2

**B. Calculer un angle sur une figure · Méthodes** (6-168, nœud « Angles »)

1. M1 « [AD) partage l'angle $\widehat{BAC}$ ; on connaît $\widehat{BAD}$. Comment trouver $\widehat{DAC}$ ? »
   choix simple, 2 var. : angle droit → 90° − $\widehat{BAD}$ ; angle plat (B, A, C alignés) → 180° −
   $\widehat{BAD}$ (pièges : l'autre soustraction ; $\widehat{BAD}$ + 90° ; le mesurer au rapporteur), mesure tirée.
   ×2
2. M2 « La figure est tracée à main levée. Pour connaître $\widehat{DAC}$, que faire ? » choix simple : le calculer
   avec les mesures données (pièges : le mesurer au rapporteur sur la figure ; l'estimer à l'œil ; on ne peut pas le
   savoir), mesures tirées. ×1

**C. Mesurer un angle · Cours** (6-169, nœud « mesure en degrés »)

1. C4 Carte « Mesurer un angle au rapporteur » : l'unité est le degré (angle droit = 90°) ; centre du rapporteur
   sur le sommet, un 0 sur un côté, lire où passe l'autre côté sur la graduation qui part de ce 0 ; estimer d'abord
   (aigu ou obtus) pour ne pas lire la mauvaise graduation ; la mesure ne dépend pas de la longueur des côtés ; figure.
2. C5 Vrai ou faux, 3 var. : « la mesure d'un angle dépend de la longueur de ses côtés » (faux) ; « on pose le
   centre du rapporteur sur le sommet de l'angle » (vrai) ; « un angle obtus se lit sur la graduation qui donne
   moins de 90° » (faux). ×2

**D. Mesurer un angle · Méthodes** (6-169, nœud « mesure en degrés »)

1. M3 « Mesurer un angle au rapporteur » : 3 étapes à ranger (placer le centre du rapporteur sur le sommet ; aligner
   un 0 sur un côté ; lire, sur la graduation qui part de ce 0, où passe l'autre côté). ×1
2. M4 « L'angle est obtus (ou aigu). Sur le rapporteur, l'autre côté passe entre les nombres 50 et 130. Quelle est
   sa mesure ? » choix simple : la graduation qui va avec la nature de l'angle (pièges : l'autre nombre ; 180° ; on ne
   peut pas savoir), nombres tirés (n et 180 − n), aigu ou obtus tiré. ×1

**E. Construire un angle · Méthodes** (6-170, nœud « construction »)

1. M5 « Construire la demi-droite [Oy) telle que $\widehat{xOy} = 65°$ » : 4 étapes à ranger (placer le centre du
   rapporteur en O ; aligner un 0 sur [Ox) ; marquer un point à 65° sur la graduation qui part de ce 0 ; tracer la
   demi-droite d'origine O qui passe par ce point), mesure tirée. ×1

**F. Bissectrice d'un angle · Cours** (6-171, nœud « médiatrice et bissectrice »)

1. C6 Carte « La bissectrice d'un angle » : la demi-droite qui part du sommet et partage l'angle en deux angles de
   même mesure ; chacun mesure la moitié de l'angle ; codage des deux angles égaux ; figure.
2. C7 Vrai ou faux, 3 var. : « la bissectrice d'un angle de 70° fait 35° avec chacun de ses côtés » (vrai, mesure
   paire tirée) ; « une demi-droite qui part du sommet est toujours la bissectrice de l'angle » (faux) ; « la
   bissectrice partage l'angle en deux angles de même mesure » (vrai). ×2

**G. Bissectrice d'un angle · Méthodes** (6-172, nœud « médiatrice et bissectrice »)

1. M6 « Construire au compas la bissectrice d'un angle $\widehat{xOy}$ » : 3 étapes à ranger (un arc de centre O
   coupe [Ox) en M et [Oy) en N ; deux arcs de même rayon, de centres M et N, se coupent en P ; tracer [OP)). ×1
2. M7 « Construire au rapporteur la bissectrice d'un angle de 64° : que faire ? » choix simple : construire, à partir
   d'un côté, un angle de 32° (pièges : un angle de 64° ; un angle de 128° ; joindre le sommet au milieu d'un segment
   qui relie deux points pris au hasard sur les côtés), mesure paire tirée. ×1

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C3, M1, M2, C5, M3, M4, M5 ; partie 2 →
C7, M6, M7.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-14)

2 modèles repris, **2 cases** sans erreur prévue (variations depuis 1). Chaque erreur a son message au tutoiement et
sa spec `incorrect` ; une erreur qui tombe sur la bonne réponse d'un tirage est ignorée par le juge. Ensuite :
export, `update-published-questions.ts` en simulation, lancé par David.

- **c8741112 v3** (supplémentaire d'un angle de a°, a de 20 à 70 ; ex. 40 → 140) : complémentaire 90 − a (50,
  confusion avec l'angle droit) ; 360 − a (320, confusion avec l'angle plein) ; a recopié (40).
- **e60b68f8 v3** (angle entier d'après sa moitié c, c de 20 à 80 ; ex. 35 → 70) : c ÷ 2 (17,5, la bissectrice
  « divise » toujours) ; c recopié (35). Deux seulement : pas de troisième erreur réelle.

### Question posée à David

Les deux phases 0 (14 modèles neufs ; erreurs prévues de 2 cases) : oui ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : les deux phases 0 validées telles quelles (14 modèles neufs ; erreurs prévues de 2 cases).

## Lot des modèles : écriture (2026-12-14)

- Worktree `../ubumaths-wt-series-6e-angles`, branche `feat/series-6e-angles`. Générateur
  `docs/wip/questions/series-6e-angles.py` → `scripts/questions/6e-series-angles/` : **14** modèles,
  `grades: ['6']`, brouillons, rangés sous « Angles », « mesure en degrés », « construction », « médiatrice et
  bissectrice ».
- Vérifié : `question:specs` 14/14 importables, specs vertes, sans avertissement ; simulation contre la prod : 14 à
  créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin
--chrome --port 5177`) de C1, C2, C4, C6 (figures) et M4 : 0 erreur de console.
- Ordre affiché des étapes (`ranger-attendus.ts`) : M3 et M6 `['2', '0', '1']`, M5 `['3', '0', '1', '2']`.
- Corrigé en route : point B de la figure de C6 hors de la fenêtre (fenêtre agrandie).

## Erreurs prévues des modèles publiés : écriture (2026-12-14)

- Générateur `docs/wip/questions/series-6e-angles-erreurs.py`, instantané `scripts/questions/6e-series-angles-publies/`
  → `scripts/questions/6e-series-angles-erreurs/` (2 modèles, 2 cases, **5** erreurs prévues), lot
  `angles-erreurs-6`. Même PR que le lot.
- Vérifié : `question:specs` 2/2 importables, plus aucun « aucune erreur prévue » ; message cassé exprès → spec
  rouge ; simulation : 2 cibles, seuls `variations` et `testSpecs` changent.

## Journal

- 2026-12-14 : chapitre retrouvé, 6 points, 9 modèles de 6e et 4 de CM exportés et lus ; composition et page publiées.
- 2026-12-14 : composition validée par David ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-14 : phases 0 validées ; lot écrit (14 modèles) et erreurs prévues (5), specs vertes, essai local.

## Écritures en prod et rangement (2026-12-14)

- `create-questions --publier` lancé par David : 14 brouillons (34b33d6e, 9afeabba, 372572f4, ec819477, bc583117,
  b25e6c84, 25c3514a, 816e2b9a, fae1647c, e071c93f, 6e26f757, 1adf60c0, 41a6f2c2, f602a2fb), ids écrits et
  commités ; vérifié en prod : brouillons, titres attendus.
- `update-published-questions --lot angles-erreurs-6 --publier` lancé par David : 2 modifiés ; vérifié en prod :
  erreurs prévues 6 → 9 (c8741112) et 11 → 13 (e60b68f8).
- Question d'accès : personne ne lit de contenu neuf (brouillons ; liens aux points lisibles par tout
  authentifié, comme pour tous les modèles rangés). Tranchée par David (« je te suis »).
- `migration-rangement.ts` → `20261214100052_questions_6e_series_angles_rangement_tags.sql` + fixture ; test
  `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis, diff vide).
- Fusion de `main` : conflit sur la liste des lots d'`update-published-questions.ts`, résolu en gardant tous les
  lots ; simulation du lot : 2 cibles identiques, specs vertes.
- `security-auditor` : aucun finding (diff avec la migration des fractions : données seules ; 14 ids en `draft`, 0
  rangé, 0 tag en prod ; points 6-168 à 6-172 sur les nœuds attendus).
- PR #4054 mergée par `pr:merger`. `migration list --linked` : seule `20261214100052` en attente.
- `db:migrate` de David : « up to date », la migration avait déjà été appliquée par le `db:migrate` d'une autre
  session ; vérifié en prod : les 14 brouillons sous leur nœud, avec leur point (6-168 ×5, 6-169 ×4, 6-170 ×1,
  6-171 ×2, 6-172 ×2). Autre brouillon de 6e en prod, hors chantier : « Trouver la largeur d'un rectangle. »
  (3a7a5711).
- Relecture des 14 brouillons validée par David (2026-12-14). Simulation `publier-lot.ts` : 14 passent le contrôle.
- Fichier des séries `scripts/series/chapitres/6-angles.json` (générateur `series-6e-angles-fichier.py`) :
  16 séries, 85 items (81 questions + 4 cartes) ; simulation avant publication : 24 refus, tous « pas publié »
  (les 14 neufs, 10 fois de plus dans les bilans).
- Essai local : modèle « Les angles 6e (essai) » `6a96e000…0001` lié au chapitre `…00d1` de la classe locale
  « NOELIE », Préparation du modèle insérée après le lien, celle par défaut ôtée ; 14 brouillons locaux publiés
  (SQL) ; 16 enregistrées, rattachées, publiées ; relance = 0 écriture ; `pnpm voir --compte prof --ordi` :
  Préparation en tête, deux parties, groupes, bilans en fin de partie, tableau du prof, 0 erreur de console.
- 14 modèles publiés par David (`publier-lot --publier`, statut relu). Simulation : 16 séries prêtes, 0 refus.
- Écriture des séries lancée par David : 16 enregistrées, 16 rattachées, 0 publication (aucun chapitre lié) ;
  vérifié en prod : ordre, types, formes, parties, groupes, notions (bilans : « Angles », « médiatrice et
  bissectrice »), Préparation dans sa section. Ids commités. Journal d'année : ch. 6 coché, ligne « Préparations
  à revoir » ajoutée ; aucune ligne « À revoir quand » d'un autre niveau ne porte sur les angles. Chantier clos,
  journal archivé.
