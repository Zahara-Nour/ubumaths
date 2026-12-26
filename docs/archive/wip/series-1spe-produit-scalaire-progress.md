# Chantier `series-1spe-produit-scalaire` — séries « Je vérifie que j'ai compris », Produit scalaire (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-13, chantier clos._

- **État** : 27 séries écrites en prod et rattachées au modèle de chapitre ; chantier clos, journal archivé ·
  **Prochaine action** : aucune (suite de l'année : `docs/wip/premiere-spe-progress.md`, ch. 8) · **En attente de
  David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : retirés au merge.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Calculer angles et longueurs dans tout triangle : le produit scalaire »**,
  `62cbc583-86ab-46a9-8d85-83194574a28c`, `1_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 23 points reliés (ADR 0055), tous de la rubrique « Calcul vectoriel et produit scalaire ».

## BO (transcription `1_SPE.md`)

- Contenus : produit scalaire par la projection orthogonale et par le cosinus, caractérisation de l'orthogonalité ;
  bilinéarité, symétrie, expressions en base orthonormée (produit scalaire, norme, orthogonalité, coordonnées) ;
  développements de ‖u⃗ ± v⃗‖², Al-Kashi ; transformation de MA⃗·MB⃗.
- Capacités : démontrer une orthogonalité, calculer un angle, une longueur (318–320) ; calculer un produit
  scalaire en choisissant la méthode (321) ; résoudre un problème géométrique (436).
- **Démonstrations** : Al-Kashi (322) ; ensemble des points M tels que MA⃗·MB⃗ = 0 (323).
- **Approfondissements** : loi des sinus (324), concourance des hauteurs (325), médianes et centre de gravité (326).
- **Pas d'algorithme.**

## Points et rangement (prod)

| Rangement                                                | Points                                           |
| -------------------------------------------------------- | ------------------------------------------------ |
| sous-notion expressions du produit scalaire (`3779c173`) | 310, 412, 313, 414, 314, 321                     |
| sous-notion propriétés (`b5b42982`)                      | 311, 312, 413, 415, 318                          |
| sous-notion angles et longueurs (`35cfd263`)             | 315, 416, 316, 319, 320, 322 [démo], 324 [appr.] |
| sous-notion lieux de points (`26b15bc5`)                 | 317, 323 [démo]                                  |
| notion Produit scalaire (`13322c55`)                     | 436, 325 [appr.]                                 |
| notion Vecteurs (`c3205350`)                             | 326 [appr.]                                      |

## Inventaire (prod, publiés, 2026-12-13)

37 modèles publiés de 1re spé (tous les points en ont au moins un), exportés et lus variation par variation
(`export-question-templates.ts`, scratchpad). **Aucune carte de cours, aucune Méthode, aucun Problème en contexte.**
Des « à savoir » à choix existent (7bf472bc, 4f8c7b91, 24ca7584, 52a3ad9b, 9af16245, 71205949, et une variation à
choix de 8bc17308, d43747e1, 6ba40e95, 1608d73f, 1ef71e63) : ils vont en Cours (`variations` pour séparer).
Prérequis publiés : 2de (5a97d95a coordonnées de AB⃗, cf08f061 norme, 576e8aed distance, 09007e44 base
orthonormée), 3e (dbd5debf, 57c73be1 trigonométrie du triangle rectangle), 4e (22d947f4 Pythagore).

## Découpage et composition (validations 1 et 2 réunies)

Page à cocher par série : https://claude.ai/artifact/1zAkiy2cXxHcuXkAG8BQPz (capacité `db`). Données :
[`questions/series-1spe-produit-scalaire-composition.py`](../../wip/questions/series-1spe-produit-scalaire-composition.py).
**25 séries en trois parties + 2 de Préparation ; 18 modèles à écrire** (7 cartes, 4 Cours à choix, 5 Méthodes dont
2 étapes à ranger, 2 Problèmes).

| Partie                       | Groupe                          | Rangement                       | Nom de groupe | Types                                            |
| ---------------------------- | ------------------------------- | ------------------------------- | ------------- | ------------------------------------------------ |
| Calculer un produit scalaire | Projection et cosinus           | expressions du produit scalaire | oui           | Cours · Applications                             |
| Calculer un produit scalaire | Coordonnées en base orthonormée | expressions du produit scalaire | oui           | Cours · Applications                             |
| Calculer un produit scalaire | Bilinéarité et symétrie         | propriétés                      | oui           | Cours · Applications                             |
| Calculer un produit scalaire | Orthogonalité                   | propriétés                      | oui           | Cours · Méthodes · Applications                  |
| Calculer un produit scalaire | Bilan (~19 q.)                  | Produit scalaire                | —             | Bilan                                            |
| Angles et longueurs          | Carré scalaire et normes        | angles et longueurs             | oui           | Cours · Applications                             |
| Angles et longueurs          | Choisir la méthode de calcul    | expressions du produit scalaire | oui           | Méthodes · Applications                          |
| Angles et longueurs          | Al-Kashi et calcul d'angles     | angles et longueurs             | oui           | Cours · Méthodes · Applications · Démonstrations |
| Angles et longueurs          | Bilan (~13 q.)                  | Produit scalaire                | —             | Bilan                                            |
| Lieux de points et problèmes | Lieux de points                 | lieux de points                 | non           | Cours · Applications · Démonstrations            |
| Lieux de points et problèmes | Problèmes géométriques          | Produit scalaire                | oui           | Problèmes                                        |
| Lieux de points et problèmes | Pour aller plus loin            | Produit scalaire                | oui           | Problèmes (hors bilan)                           |
| Lieux de points et problèmes | Bilan (~7 q.)                   | Produit scalaire                | —             | Bilan                                            |

Préparation (`niveauxPreparation: ["2", "3", "4"]`) : « Vecteurs et distances dans un repère orthonormé » (2de, 7 q.) ;
« Cosinus et Pythagore dans un triangle rectangle » (3e, 4e, 6 q.).

Modèles à écrire : A1 carte projection et cosinus, A2 signe du produit scalaire ; B1 carte base orthonormée ; C1
règles de calcul, C2 carte ; D1 carte orthogonalité, D2 quel calcul pour démontrer une perpendicularité, D3 étapes
(triangle rectangle par les coordonnées) ; E1 produit scalaire à partir des normes, E2 carte ; F1 quelle expression
utiliser ; G1 carte Al-Kashi, G2 que calculer dans un triangle, G3 étapes (angle par les coordonnées) ; H1
MA⃗·MB⃗ = MI² − IA², H2 carte ; J1 travail d'une force, J2 charpente (Al-Kashi). Détail : page et fichier de données.

Recommandations : bilans sans démonstration (322, 323), sans approfondissement, sans carte ni étapes à ranger ;
séries courtes acceptées (Bilinéarité · Applications 5 q., Lieux de points · Applications 6 q.) ; au-delà d'une
dizaine (11 q.) : Projection et cosinus · Applications (cinq gestes), Carré scalaire · Applications (deux gestes
inverses), Al-Kashi · Applications (angle, longueur, vecteurs, aire). Écarté : 31177044 (aire ½ab sin C, 2de).

### Questions (validations 1 et 2)

1. Trois parties, ou deux (la troisième fondue dans la deuxième, bilan coupé) ? Recommandation : trois.
2. « Choisir la méthode de calcul » (321) en groupe à part au début de la partie 2, une fois les quatre expressions
   vues ? Recommandation : oui.
3. Problèmes en contexte J1 (travail d'une force, cité par le BO) et J2 (charpente) ? Recommandation : les deux.
4. « Pour aller plus loin » avec la démonstration des médianes (d4db2207, rangé sous Vecteurs), notion de la série
   = Produit scalaire ? Recommandation : oui.
5. Préparation : deux séries de 2de, 3e et 4e ? Les valeurs exactes de cos 30°, 45°, 60° viennent du chapitre de
   trigonométrie (même année), pas en Préparation.

## Réponse de David (validations 1 et 2, 2026-12-13)

« Je valide » : découpage et composition validés tels que proposés, 25 séries + 2 de Préparation, 18 modèles à
écrire. Les cinq questions n'ont pas de réponse séparée : retenu le choix listé (qui était la recommandation) —
trois parties (Q1), « Choisir la méthode de calcul » en groupe à part (Q2), J1 et J2 (Q3), les médianes en « Pour
aller plus loin », notion Produit scalaire (Q4), deux séries de Préparation, `niveauxPreparation: ["2", "3", "4"]`
(Q5). Elles sont reposées avec la phase 0.

## Lot des modèles : phase 0 (validation 3)

**18 modèles neufs**, en brouillon, `grades: ['1_SPE']`, un point de 1re spé par modèle, rangés sous le nœud de leur
point (migration de rangement). Marqueur « question de cours » sur les Cours et les Méthodes ; **7 cartes**
(`courseCard`, modèles à part, jamais en bilan). Chaque variation a un coup de pouce ; chaque case d'écriture
mathématique, ses erreurs prévues. Méthodes : choix simple ou étapes à ranger, jamais de calcul. Angles en degrés
(comme les modèles publiés du chapitre), valeurs exactes des angles remarquables. Pas de variable `e`. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Projection et cosinus · Cours** (2)

1. Carte : produit scalaire par la projection orthogonale (H projeté de C sur (AB) : AB⃗·AC⃗ = AB × AH si AH⃗ et AB⃗
   sont de même sens, −AB × AH sinon) et par le cosinus (u⃗·v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos(u⃗, v⃗)) — 1SPE-310
2. Signe du produit scalaire : angle (u⃗, v⃗) aigu → positif, obtus → négatif, droit → nul ; lu sur la position du
   projeté H (du côté de B, du côté opposé, en A) — choix, 3 var. — 1SPE-412

**B. Coordonnées en base orthonormée · Cours** (1)

1. Carte : en base orthonormée, u⃗·v⃗ = xx' + yy', ‖u⃗‖ = √(x² + y²), x = u⃗·i⃗ et y = u⃗·j⃗ — 1SPE-313

**C. Bilinéarité et symétrie · Cours** (2)

1. Règles de calcul : (k u⃗)·v⃗ = k (u⃗·v⃗) ; u⃗·(v⃗ + w⃗) = u⃗·v⃗ + u⃗·w⃗ ; u⃗·u⃗ = ‖u⃗‖² ; pièges : (u⃗ + v⃗)·w⃗ vu comme
   un produit, (k u⃗)·(k v⃗) = k (u⃗·v⃗), u⃗·u⃗ = 2‖u⃗‖ — choix, 3 var. — 1SPE-312
2. Carte : symétrie, bilinéarité, carré scalaire — 1SPE-413

**D. Orthogonalité · Cours et Méthodes** (3)

1. Carte : u⃗ ⊥ v⃗ ⇔ u⃗·v⃗ = 0 ; en base orthonormée, xx' + yy' = 0 ; le vecteur nul est orthogonal à tout vecteur ;
   (AB) ⊥ (CD) ⇔ AB⃗·CD⃗ = 0 — 1SPE-311
2. Méthode : pour démontrer que (AB) ⊥ (CD), que ABC est rectangle en A, ou que les diagonales d'un quadrilatère
   sont perpendiculaires : quel calcul ? (un produit scalaire nul ; pièges : déterminant nul, qui dit la
   colinéarité ; longueurs égales ; coefficients directeurs égaux) — choix simple, 3 var. — 1SPE-318
3. Méthode : démontrer que ABC est rectangle en A à partir des coordonnées de A, B, C : étapes à ranger
   (coordonnées de AB⃗ et AC⃗ ; AB⃗·AC⃗ = xx' + yy' ; le résultat est 0 ; donc AB⃗ ⊥ AC⃗ et ABC est rectangle en A) —
   1SPE-318

**E. Carré scalaire et normes · Cours** (2)

1. Produit scalaire à partir des normes : u⃗·v⃗ = ½(‖u⃗ + v⃗‖² − ‖u⃗‖² − ‖v⃗‖²) ; u⃗·v⃗ = ½(‖u⃗‖² + ‖v⃗‖² − ‖u⃗ − v⃗‖²) ;
   dans un triangle, AB⃗·AC⃗ = ½(AB² + AC² − BC²) ; pièges : signe, oubli du ½ — choix, 3 var. — 1SPE-416
2. Carte : ‖u⃗ + v⃗‖² = ‖u⃗‖² + 2 u⃗·v⃗ + ‖v⃗‖², ‖u⃗ − v⃗‖² = ‖u⃗‖² − 2 u⃗·v⃗ + ‖v⃗‖², produit scalaire à partir des
   normes — 1SPE-315

**F. Choisir la méthode de calcul · Méthodes** (1)

1. On connaît … : quelle expression du produit scalaire utiliser ? (figure avec le pied d'une hauteur →
   projection ; coordonnées → xx' + yy' ; deux longueurs et l'angle → cosinus ; les trois côtés du triangle →
   normes) — choix simple, 4 var. — 1SPE-321

**G. Al-Kashi et calcul d'angles · Cours et Méthodes** (3)

1. Carte : formule d'Al-Kashi BC² = AB² + AC² − 2 AB × AC × cos BAC (Pythagore quand l'angle est droit) ;
   cos(u⃗, v⃗) = u⃗·v⃗ / (‖u⃗‖ × ‖v⃗‖) — 1SPE-316
2. Méthode : dans un triangle, on connaît … : que peut-on calculer, et avec quoi ? (deux côtés et l'angle compris →
   le troisième côté par Al-Kashi ; les trois côtés → un angle par Al-Kashi ; les coordonnées des sommets → un angle
   par le produit scalaire et le cosinus) ; pièges : Pythagore hors triangle rectangle, trigonométrie du triangle
   rectangle — choix simple, 3 var. — 1SPE-319
3. Méthode : mesurer l'angle BAC à partir des coordonnées de A, B, C : étapes à ranger (AB⃗·AC⃗ par les coordonnées ;
   AB et AC ; cos BAC = AB⃗·AC⃗ / (AB × AC) ; la calculatrice donne l'angle) — 1SPE-319

**H. Lieux de points · Cours** (2)

1. Avec I milieu de [AB] : MA⃗·MB⃗ = MI² − IA² ; MA⃗·MB⃗ = 0 ⇔ M est sur le cercle de diamètre [AB] ; pièges : MI² +
   IA², cercle de centre A, cercle de rayon AB — choix, 3 var. — 1SPE-317
2. Carte : transformation de MA⃗·MB⃗ par le milieu I, cercle de diamètre [AB] — 1SPE-317

**J. Problèmes géométriques · Problèmes** (2, Saisie, en contexte)

1. Travail d'une force : un chariot tiré par une corde, force F (en N) faisant un angle θ remarquable avec le
   déplacement AB (en m) : W = F × AB × cos θ en valeur exacte (J) ; une variation avec force et déplacement en
   coordonnées — case, 3 var. — 1SPE-436
2. Charpente : un toit dont la coupe est un triangle de côtés donnés (pans de longueurs a et b, largeur c), angle
   au faîtage par Al-Kashi, arrondi au degré — case, 2 var. — 1SPE-436

### Questions (validation 3)

Réponse de David (2026-12-13) : « je valide » (phase 0 telle que listée).

Q1 à Q5 de la composition, sans réponse séparée, ont pris le choix listé (la recommandation) : à me dire si l'un
d'eux ne te va pas (trois parties ; groupe « Choisir la méthode » ; J1 et J2 ; médianes en « Pour aller plus
loin » ; Préparation de 2de, 3e, 4e).

## Lot : essai (2026-12-13)

- Générateur `docs/wip/questions/series-1spe-produit-scalaire.py` → 18 fichiers dans
  `scripts/questions/1spe-series-produit-scalaire/`. Étapes à ranger (D3, G3) : ordre affiché `['3','0','1','2']`
  relevé par `ranger-attendus.ts`.
- `question:specs` : 18 importables. Corrigé en route : J1 v1, un travail de 15 000√3 J était jugé « forme non
  optimale » (nombre de 5 chiffres sans espace des milliers) → force et distance plus petites (≤ 4 000√3) ; spec
  « coordonnées croisées » recalculée (−10).
- Titres : aucun des 18 n'existe en prod (MCP, lecture seule).
- Base locale : 18 brouillons créés (copie du dossier dans le scratchpad, ids locaux hors du dépôt). Page à cocher
  tirée de la base locale : https://claude.ai/artifact/Va9qu5SW95r1PwmN33znxy (capacité `db`). Aperçu admin (serveur
  du worktree, `pnpm voir --chrome`) de A2, D3, E1, J1 : rendu correct, 0 erreur de console ; « non rangé » attendu.
- **Commande pour David** (brouillons en prod, ids écrits sur ma branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-produit-scalaire/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-1spe-produit-scalaire/scripts/questions/1spe-series-produit-scalaire --publier`

## Brouillons en prod et rangement (2026-12-13)

- David a lancé `create-questions --publier` (chemin absolu du worktree) : 18 créés en brouillon, ids écrits sur la
  branche ; dépôt principal propre.
- `migration-rangement.ts` : 18 « rangé » (nœud + tag, un point de 1re spé chacun),
  `20261213083654_questions_1spe_series_produit_scalaire_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts`
  vert (pile de test). Question d'accès : personne ne lit rien de neuf.
- Relecture du lot validée par David (2026-12-13, « je valide », page à cocher).
- `security-auditor` (2026-12-13) : aucun finding bloquant (SQL identique à la migration sœur de la trigonométrie hors
  données ; 18 ids seulement ; gardes tout-ou-rien, aucun rangement écrasé ; rollback juste ; prod mesurée : 18
  brouillons sans nœud ni tag, nœuds et points résolus). Avant `db:migrate` : `migration list --linked`.
- PR #3950 mergée (CI verte, `pr:merger`), worktree et branche retirés. `migration list --linked` : une seule
  migration en attente, la nôtre (`20261213083654`).
- Commandes pour David : `pnpm db:migrate`, puis
  `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/1spe-series-produit-scalaire --publier`.
- Générateur du fichier des séries `questions/series-1spe-produit-scalaire-fichier.py` (composition + ids lus en
  prod) ; essai à sec : 27 séries, 189 questions, comptes conformes à la composition.
- 2026-12-13 : `db:migrate` et `publier-lot --publier` lancés par David. Vérifié en prod : migration
  `20261213083654` jouée ; 18 modèles rangés, tagués, publiés.

## Fichier des séries (2026-12-13)

- `questions/series-1spe-produit-scalaire-fichier.py` → 27 séries (dont 2 de Préparation), 189 questions (bilans
  19, 13, 7). `niveauxPreparation: ["2", "3", "4"]`.
- Simulation contre la prod : 27 séries prêtes, 0 refus ; modèle de chapitre à 0 chapitre lié.
- Essai local (copie dans le scratchpad ; modèle « … le produit scalaire (essai) » `5ca1a000-…-0001` lié au
  chapitre « Produit scalaire (essai) » de la classe locale 1SPE 1 ; 18 brouillons locaux publiés en local ; 5
  modèles de prod absents en local, ôtés de la copie) : 27 enregistrées, rattachées, publiées ; relance = 0
  écriture ; vu côté élève (`pnpm voir --ordi --chrome --compte eleve`) : Préparation (2 séries), trois parties,
  groupes, bilans en fin de partie, 0 erreur de console. Piège : le lien modèle → chapitre doit précéder le
  `source_id` de la section « Préparation » (trigger `modele_lien_garde`).
- **Commande pour David** : `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-produit-scalaire-fichier/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-produit-scalaire-fichier/scripts/series/chapitres/1_SPE-produit-scalaire.json --publier`
- 2026-12-13 : écriture en prod par David : 27 enregistrées, 27 rattachées, 0 publication (0 chapitre lié), ids et
  `base` écrits dans le fichier. Vérifié en prod (lecture seule) : 27 séries, 27 rattachements au modèle dont 2 dans
  la section « Préparation », 0 série typée sans notion ni partie, 0 dans un chapitre de classe. Chantier clos,
  journal archivé.
