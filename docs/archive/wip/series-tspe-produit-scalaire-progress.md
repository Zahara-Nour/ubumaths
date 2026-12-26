# Chantier `series-tspe-produit-scalaire` — séries « Je vérifie que j'ai compris », Produit scalaire (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4051 (clos)._

- **État** : **chantier clos** : 25 séries en prod rattachées au modèle (23 du bloc, 2 de Préparation), fichier
  `scripts/series/chapitres/T_SPE-produit-scalaire.json` avec ids (#4051) ; chapitre 8 coché dans le journal d'année ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`,
  0 chapitre lié (séries publiées nulle part) ; outil n° 124 · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Mesurer l'espace : le produit scalaire »**, `88ac2990-d8e7-4651-b875-940a5a558737`, grades
  `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 32 points reliés (ADR 0055), tous sous la notion « Orthogonalité et distances dans l'espace » (`77bce7c1`) :
  - produit scalaire dans l'espace (`5d0029cf`) : TSPE-342, 555, 556, 343, 344, 345, 557, 346, 347, 558 ; 362
    (Leibniz, approfondissement) ;
  - orthogonalité de droites et plans (`693da656`) : 348, 559, 351, 352, 353, 357, 563 ;
  - vecteur normal et équation cartésienne (`f3a922c4`) : 349, 560, 358 ;
  - projeté orthogonal (`dacfeff0`) : 350, 561, 356, 562, 359 (démonstration) ;
  - angles (`f9f20b89`) : 354, 355 ; la notion elle-même : 625 (grandeurs et mesures) ;
  - sphère (`6a3afdaa`) : 360, 564, 361 (approfondissements).
- Une démonstration au BO (TSPE-359), aucun exemple d'algorithme → pas de série Algorithmes.

## Inventaire (prod, publiés, 2026-12-13)

37 modèles publiés rangés sous la notion ou tagués d'un point du chapitre, tous `T_SPE`, 0 brouillon.

- **Retenus** (21) : `f727b567`, `f42d3f90`, `49b2182f`, `1277a5b6`, `119b9148`, `62e446cb`, `49fc94d2`, `2af3814b`,
  `7c8bd127` (partie 1) ; `294206b9`, `dcabc409` (v1), `f81bbacb`, `8767110f` (v1) (partie 2) ; `4f056eb3` (v1),
  `274804ba` (démonstration), `ca36b9c4`, `2edf8213`, `aaa16821` (v1, v2), `b6392aeb`, `31d52b00`, `d6eebe08` (v3)
  (partie 3).
- **Écartés** : tout ce qui demande une équation cartésienne de plan, une représentation paramétrique ou une équation
  de sphère (ch. 10) — `23644a9c`, `31b49cdf`, `536db399`, `c22cea08` (points du ch. 8, mais en équations), `34b03dee`
  (sphère et plan) ; les modèles des points du ch. 10 (`eae25eba`, `95f04c3e`, `646b4cd3`, `15f1bdd0`, `bf13ac32`,
  `0dacdcc5`, `d192da3e`, `35697e01`, `86efd357`, `2b240d8c`, `91c7b083`). Détail : `ECARTES` du fichier de composition.
- **Points sans modèle** : TSPE-342 (définition), 348 (droites orthogonales), 349 et 560 (vecteur normal), 350 et 561
  (projeté orthogonal). Aucune carte, aucune Méthode.
- **Sans erreur prévue** sur une case d'écriture (variations retenues) : 15 modèles de Tle spé et 5 de 1re spé repris
  en Préparation (`SANS_ERREUR` du fichier de composition) : à compléter dans le lot.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-produit-scalaire-composition.py`](../../wip/questions/series-tspe-produit-scalaire-composition.py)
(25 séries dont 2 de Préparation, 135 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/3qQpT5ynxQmH2btwwUgaF8 (capacité `db`).

| Partie                                  | Groupe                          | Notion                                   | Types                                  |
| --------------------------------------- | ------------------------------- | ---------------------------------------- | -------------------------------------- |
| Le produit scalaire dans l'espace       | Définition et propriétés        | produit scalaire dans l'espace           | Cours · Applications                   |
| Le produit scalaire dans l'espace       | Coordonnées en base orthonormée | produit scalaire dans l'espace           | Cours · Applications                   |
| Le produit scalaire dans l'espace       | Normes et polarisation          | produit scalaire dans l'espace           | Cours · Applications                   |
| Le produit scalaire dans l'espace       | Calculer un produit scalaire    | produit scalaire dans l'espace           | Méthodes                               |
| Le produit scalaire dans l'espace       | —                               | produit scalaire dans l'espace           | Bilan (13)                             |
| Orthogonalité dans l'espace             | Droites et plans orthogonaux    | orthogonalité de droites et plans        | Cours · Méthodes · Applications        |
| Orthogonalité dans l'espace             | Vecteur normal à un plan        | vecteur normal et équation cartésienne   | Cours · Applications                   |
| Orthogonalité dans l'espace             | —                               | Orthogonalité et distances dans l'espace | Bilan (10)                             |
| Projeté orthogonal, distances et angles | Projeté orthogonal et distances | projeté orthogonal                       | Cours · Méthodes · Applications · Démo |
| Projeté orthogonal, distances et angles | Angles et longueurs             | angles                                   | Méthodes · Applications                |
| Projeté orthogonal, distances et angles | Grandeurs et configurations     | Orthogonalité et distances dans l'espace | Problèmes                              |
| Projeté orthogonal, distances et angles | —                               | Orthogonalité et distances dans l'espace | Bilan (11)                             |
| Projeté orthogonal, distances et angles | Pour aller plus loin            | Orthogonalité et distances dans l'espace | Problèmes (hors bilan)                 |

**23 modèles à écrire** (N1 à N23 du fichier de composition), tous `T_SPE` : 6 cartes, 6 Cours (vrai/faux, choix),
4 Méthodes, 5 Applications, 2 Problèmes (cube). Préparation : « Le produit scalaire dans le plan » et « Orthogonalité
et projeté dans le plan » (9 questions chacune, modèles de 1re spé).

### Réponse de David (2026-12-14)

« oui » : découpage et composition validés tels quels (page à cocher : aucune fiche refusée), et oui aux trois questions
ci-dessous (ch. 10 écarté, deux Préparations de 1re spé, erreurs prévues des 5 modèles de 1re spé aussi).

### Questions posées à David

1. Écarter les modèles et variations qui demandent une équation de plan, une représentation paramétrique ou une
   équation de sphère, et les laisser au ch. 10 ? Recommandation : oui.
2. Préparation : deux séries de modèles de 1re spé, `niveauxPreparation: ["1_SPE"]` ? Recommandation : oui.
3. Erreurs prévues : compléter aussi les 5 modèles de 1re spé de la Préparation ? Recommandation : oui.

## Lot des modèles : phase 0 (proposée le 2026-12-14)

Tous `grades: ['T_SPE']`, un point chacun. Erreurs prévues : trois par case (jusqu'à cinq) pour les cases d'écriture ;
pour les choix, un message par mauvaise option qui dit le piège. Les cartes n'ont pas d'erreur (non évaluables).

### Partie 1 — Le produit scalaire dans l'espace

| N   | Série               | Ce qu'il demande                                                                                                      | Forme        | Point    | Erreurs prévues (pièges visés)                                                         |
| --- | ------------------- | --------------------------------------------------------------------------------------------------------------------- | ------------ | -------- | -------------------------------------------------------------------------------------- |
| N1  | Définition · Cours  | Carte : définition (dans un plan qui contient les deux vecteurs), u⃗·u⃗ = ‖u⃗‖², symétrie, bilinéarité, orthogonalité | carte        | TSPE-342 | —                                                                                      |
| N2  | Définition · Cours  | Vrai ou faux sur les règles de calcul (4 var.)                                                                        | vrai/faux    | TSPE-555 | « produit nul ⇒ un vecteur nul » (confusion avec les réels) ; distributivité mal faite |
| N3  | Coordonnées · Cours | Carte : base et repère orthonormés, xx′ + yy′ + zz′, norme, distance, cosinus                                         | carte        | TSPE-344 | —                                                                                      |
| N4  | Coordonnées · Cours | Choix sur les formules (4 var.)                                                                                       | choix simple | TSPE-345 | xy′ + yx′ ; norme sans racine ; somme des coordonnées ; base orthogonale non normée    |
| N5  | Normes · Cours      | Carte : ‖u⃗ ± v⃗‖², formules de polarisation                                                                          | carte        | TSPE-347 | —                                                                                      |
| N6  | Normes · Cours      | Vrai ou faux (4 var.)                                                                                                 | vrai/faux    | TSPE-558 | « Pythagore toujours » ; inégalité triangulaire prise pour une égalité                 |
| N7  | Calculer · Méthodes | « Quelle expression du produit scalaire ? » selon les données (coordonnées, normes, cube, angle)                      | choix simple | TSPE-342 | méthode faisable mais pas adaptée aux données (message : ce qui manque)                |

### Partie 2 — Orthogonalité dans l'espace

| N   | Série                           | Ce qu'il demande                                                                                   | Forme               | Point    | Erreurs prévues (pièges visés)                                                                            |
| --- | ------------------------------- | -------------------------------------------------------------------------------------------------- | ------------------- | -------- | --------------------------------------------------------------------------------------------------------- |
| N8  | Droites et plans · Cours        | Carte : droites orthogonales / perpendiculaires, droite orthogonale à un plan                      | carte               | TSPE-348 | —                                                                                                         |
| N9  | Droites et plans · Cours        | Vrai ou faux (4 var.)                                                                              | vrai/faux           | TSPE-559 | « orthogonales ⇒ sécantes » ; une seule droite du plan suffit                                             |
| N10 | Droites et plans · Méthodes     | « Quelle démarche ? » pour montrer une orthogonalité (4 var.)                                      | choix simple        | TSPE-352 | une seule droite du plan ; deux vecteurs colinéaires du plan ; produit avec un point au lieu d'un vecteur |
| N11 | Droites et plans · Applications | Cube (bloc solide) : la droite est-elle orthogonale au plan ? choix avec la raison (3 var.)        | choix simple        | TSPE-563 | « oui » par une seule droite du plan ; « non » par une non-sécance                                        |
| N12 | Vecteur normal · Cours          | Carte : vecteur normal, plan par A de normal n⃗, plans perpendiculaires, plan médiateur            | carte               | TSPE-349 | —                                                                                                         |
| N13 | Vecteur normal · Cours          | Choix (3 var.)                                                                                     | choix simple        | TSPE-560 | un seul vecteur du plan ; deux colinéaires ; ensemble = droite ou sphère ; parallèles ⇔ orthogonaux       |
| N14 | Vecteur normal · Applications   | n⃗ normal à (ABC) ? cases n⃗·AB⃗, n⃗·AC⃗, puis oui/non (2 var.)                                    | cases + choix       | TSPE-349 | AB⃗ pris à l'envers (signe) ; somme xx′ + yy′ sans z ; « oui » sur un seul produit nul                    |
| N15 | Vecteur normal · Applications   | M dans le plan par A de normal n⃗ ? case AM⃗·n⃗ puis choix ; ou coordonnée manquante de M (2 var.) | case + choix / case | TSPE-560 | OM⃗·n⃗ au lieu de AM⃗·n⃗ ; erreur de signe en isolant ; MA⃗ au lieu de AM⃗ (opposé)                       |

### Partie 3 — Projeté orthogonal, distances et angles

| N   | Série                  | Ce qu'il demande                                                                            | Forme         | Point    | Erreurs prévues (pièges visés)                                                                    |
| --- | ---------------------- | ------------------------------------------------------------------------------------------- | ------------- | -------- | ------------------------------------------------------------------------------------------------- |
| N16 | Projeté · Cours        | Carte : projeté sur une droite, sur un plan ; point le plus proche ; distance               | carte         | TSPE-350 | —                                                                                                 |
| N17 | Projeté · Cours        | Choix : caractériser le projeté, la distance (3 var.)                                       | choix simple  | TSPE-561 | MH⃗ colinéaire au directeur ; orthogonal à un seul vecteur du plan ; MA pour A quelconque         |
| N18 | Projeté · Méthodes     | Ranger les étapes : distance à une droite, à un plan donné par A et n⃗ (2 var.)             | ranger        | TSPE-356 | (ordre seul)                                                                                      |
| N19 | Projeté · Applications | Distance de M au plan par A de normal n⃗, sans équation : cases t, puis distance (2 var.)   | cases         | TSPE-562 | t de signe opposé ; ‖n⃗‖ oubliée (distance = \|t\|) ; MA au lieu de MH                            |
| N20 | Projeté · Applications | Cube : projeté d'un sommet sur une face, sur un plan diagonal (choix sur la figure, 3 var.) | choix simple  | TSPE-561 | sommet le plus proche « à l'œil » ; milieu d'une arête ; centre de la mauvaise face               |
| N21 | Angles · Méthodes      | « Quelle démarche ? » angle, longueur, distance, aire (4 var.)                              | choix simple  | TSPE-354 | Pythagore sans triangle rectangle ; Al-Kashi sans longueur ; distance à un point quelconque       |
| N22 | Grandeurs · Problèmes  | Cube d'arête a : coordonnées de AG⃗, BD⃗, BE⃗, produits scalaires, (AG) ⊥ (BDE)             | cases + choix | TSPE-563 | coordonnées de G inversées ; BD⃗ = D − B mal fait ; conclusion par un seul produit nul            |
| N23 | Grandeurs · Problèmes  | Même cube : volume de ABDE (a³/6), aire de BDE, distance de A à (BDE)                       | cases         | TSPE-625 | a³/3 (base × hauteur sans 1/3 ou avec 1/2 oublié) ; aire √3/2 a² sans le carré de BD ; a/√3 ↔ a√3 |

### Erreurs prévues des modèles publiés (complétées dans le même lot)

Export (`export-question-templates.ts`), ajout des `expectedErrors` (et de leurs specs) aux cases d'écriture des
variations retenues, contrôle par script que rien d'autre ne change, puis `update-published-questions.ts` lancé par David.

- Tle spé (15) : `f42d3f90` bilinéarité (v1–v3), `49b2182f` symétrie (v1, v2), `1277a5b6` calculer (v1, v2),
  `119b9148` norme (v1), `62e446cb` distance (v1), `2af3814b` ‖u + v‖² (v1–v3), `7c8bd127` polarisation (v1),
  `294206b9` paramètre (v1, v2), `4f056eb3` distance point–droite (v1), `274804ba` démonstration (v1),
  `ca36b9c4` angle (v1, v2), `2edf8213` longueur (v1, v2), `aaa16821` aire et volume (v1, v2), `b6392aeb` Leibniz
  (v2, v3), `31d52b00` sphère circonscrite (v1, v2, v4).
- 1re spé (5, Préparation) : `ba8ae428` normes et angle (v1–v4), `fe407c88` coordonnées (v1–v4), `d520539a`
  bilinéarité (v1–v3), `74363137` norme d'une somme (v1–v3), `f7c15433` Al-Kashi (v1–v4).
- Un modèle dont une case n'admet aucune erreur d'élève prévisible est dit ici, avec la raison, au lieu d'une erreur
  inventée.

## Lot écrit (2026-12-14)

- Phase 0 validée par David (« oui »). Worktree `../ubumaths-wt-series-tspe-produit-scalaire`.
- Instantané de prod des 20 publiés : `scripts/questions/tspe-series-produit-scalaire-publies/`.
- Générateurs : `docs/wip/questions/series-tspe-produit-scalaire-a.py` (N1–N15), `-b.py` (N16–N23) →
  `scripts/questions/tspe-series-produit-scalaire/` ; `-erreurs.py` → `scripts/questions/tspe-series-produit-scalaire-erreurs/`.
- **23 neufs** : `question:specs` 23/23 (code 0, specs vertes, tous les tirages réussis, aucun avertissement) ;
  `create-questions` en simulation : 23 à créer, 0 déjà en base. Essai en base locale (copie dans le scratchpad) : 23
  créés ; aperçus admin de N11, N20, N22 (`pnpm voir --compte admin --chrome`) : cube, droite et plan teinté dessinés, 0
  erreur de console.
- **Écarts à la phase 0** :
  - Les cases choix et vrai/faux **n'ont pas de message par mauvaise option** : le générateur refuse une erreur prévue
    sur une case choix écrite par l'auteur (`expectedErrorOfChoice` ne sert qu'au QCM tiré des erreurs prévues). Le
    piège de chaque option est dit dans la correction. Outil n° 124 ajouté à `outils-manquants.md`.
  - N15 a 3 variations (M dans le plan, M hors du plan, coordonnée manquante) : avec un seul tirage, AM⃗·n⃗ = 0 rendait
    « MA⃗ au lieu de AM⃗ » égal à la bonne réponse. « Vecteur à l'envers » remplacé, là où le produit vaut 0, par
    « coordonnées du point » et « somme au lieu de différence ». N15 v3 : 4 erreurs.
  - N22 : les deux cases qui valent 0 (cote de BD⃗, ordonnée de BE⃗) ont deux erreurs, pas trois (la troisième aurait été
    inventée).
- **Erreurs prévues des publiés** : **113 erreurs sur 19 modèles**, une spec chacune ; `question:specs` 19/19 verts ;
  contrôle par script : seuls `expectedErrors` et des specs en fin de `testSpecs` changent ; chaque erreur parcourue
  sur 120 000 à 400 000 tirages : jamais égale à la bonne réponse. Lot `produit-scalaire-erreurs-tspe` de
  `update-published-questions.ts`, simulation : 19 cibles, preuves rouges sur le contenu actuel, aucun arrêt.
  - **Sans erreur sûre** (l'avertissement de `question:specs` reste) : `62e446cb` (distance AB : AB² = AB quand AB = 1,
    z oublié égal quand z_A = z_B…), `1277a5b6` v2 (une coordonnée ou le produit peut être nul).
  - **Une seule erreur sûre** : `1277a5b6` v1, `7c8bd127`, `4f056eb3`, `274804ba` (réponse 0, sans variable : MH × HN).
    Les autres candidates égalent la bonne réponse sur un tirage (produit nul, longueur 1, triangle isocèle).

## Brouillons en prod, migration, PR (2026-12-14)

- David a créé les 23 brouillons en prod (`create-questions --publier`) : 23 créés, 0 mis à jour.
- `migration-rangement.ts` : 23 « rangé », aucun refus → `20261214070316_questions_tspe_series_produit_scalaire_rangement_tags.sql`.
  Test `migrations-rangement-tags.test.ts` rouge sans elle (5 échecs), vert avec. Question d'accès : personne ne lit rien
  de neuf (brouillons). `security-auditor` : aucun finding bloquant (corps identique à la migration sœur des vecteurs de
  2de hors ids ; remarque hors sujet : `question_template_points` lisible par tout `authenticated`, tags de brouillons
  compris, déjà le cas avant).
- PR #4047 : CI verte ; `pr:merger` arrêté par le diff > 20 000 lignes (HTTP 406), contrôles lus (aucun non-`pass`
  hors « skipping »), puis `gh pr merge --merge` : MERGED. Fusion de `main` : conflit sur la liste des lots de
  `update-published-questions.ts`, les deux lots gardés, simulation 19 cibles.
- Prod (lecture) : dernière migration jouée `20261214064353` ; la nôtre seule en attente.
- `db:migrate` par David : la nôtre seule appliquée. Vérifié en prod : 23 modèles, 23 rangés, 23 tagués, 23 brouillons.
- Relecture des 23 brouillons : validée par David (« je valide », 2026-12-14). `publier-lot` en simulation : 23 passent.
- `update-published-questions --lot produit-scalaire-erreurs-tspe --publier` par David : 19 cibles, 19 modifiées,
  relues conformes.

## Fichier des séries (2026-12-14)

- Générateur `docs/wip/questions/series-tspe-produit-scalaire-fichier.py` → `scripts/series/chapitres/T_SPE-produit-scalaire.json` :
  25 séries (23 du bloc, 2 de Préparation), 135 questions, `niveauxPreparation: ["1_SPE"]`, aucun `niveauxAcceptes`.
- Simulation en prod avant publication : 40 refus, tous « pas publié » (23 places des neufs + 17 dans les bilans).
- Essai local : modèle « Produit scalaire Tle spé (essai) » `95ca1000…01`, chapitre `…c1` de la classe locale de Tle
  spé, Préparation insérée dans le modèle après le lien (recopiée par trigger), Préparation par défaut du chapitre ôtée ;
  23 brouillons locaux publiés (base locale) ; 2 modèles de 1re spé absents en local ôtés de la copie (Préparation
  « Orthogonalité et projeté »). 25 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof
  (`pnpm voir --compte prof --ordi`) : Préparation (2 séries), trois parties, groupes, Pour aller plus loin puis Bilan
  en fin de partie 3, 0 erreur de console.
- Publication des 23 par David (23/23). Simulation : 25 prêtes, 0 refus. Écriture en prod par David : 25
  enregistrées, 25 rattachées, 0 publication (0 chapitre lié). Vérifié en prod (lecture seule) : 25 séries rattachées
  au modèle, 23 typées avec notion et partie, 2 de Préparation.
- PR #4051 mergée par `pr:merger`.

## Clôture (2026-12-14)

- Pièges neufs versés dans le skill `series-chapitre` (choix d'auteur sans erreur prévue, erreurs qui coïncident sur un
  tirage, `{{eval:…}}` oublié). Rien de neuf pour `docs/systeme/`.
- Préparations des autres années : Tle spé est le dernier niveau, aucun journal d'année suivant à relire.
