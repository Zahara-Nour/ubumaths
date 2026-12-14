# Chantier `series-tspe-equations-espace` — séries « Je vérifie que j'ai compris », Équations de l'espace (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, PR #4077 ouverte (fichier avec ses ids)._

- **État** : 22 séries écrites en prod par David (20 du bloc, 2 de Préparation), rattachées au modèle `fa1c9ed9`,
  0 publication (aucun chapitre de classe lié) ; fichier avec ses ids en PR #4077 (`pr:merger` lancé) · **Prochaine
  action** : merge de #4077 (vérifier `MERGED`), puis archiver ce journal dans `docs/archive/wip/`
  · **En attente de David** : rien (question 2 sans réponse : série de 11 questions gardée entière) · **Pièges en
  cours** : aucun · **Worktree / branche** : `../ubumaths-wt-series-tspe-equations-espace-fichier` (retiré au merge).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« De la figure aux calculs : représenter les objets de l'espace par des équations »**,
  `fa1c9ed9-0d46-4eea-858d-5b478e9a4296`, grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée.
- 19 points reliés (ADR 0055) :
  - représentation paramétrique (`635fd87a`, sous « Espace ») : TSPE-363, 365, 366 ;
  - vecteur normal et équation cartésienne (`f3a922c4`, sous « Orthogonalité et distances dans l'espace ») : 364,
    367, 368, 565, 373 (démonstration), 375 (approfondissement) ;
  - projeté orthogonal (`dacfeff0`) : 369, 370 ;
  - Espace (`8f7d9107`, la notion) : 371, 566, 567 ;
  - positions relatives et intersections (`2fa8e507`) : 372, 568 ; 374 (approfondissement) ;
  - sphère (`6a3afdaa`) : 376, 377 (approfondissements).
- « Espace » et « Orthogonalité et distances dans l'espace » sont deux notions sœurs sous **Géométrie** (`808d6f9c`) :
  le nœud commun des bilans est la branche.
- Une démonstration au BO (TSPE-373), aucun exemple d'algorithme → pas de série Algorithmes.

## Inventaire (prod, publiés, 2026-12-14)

44 modèles publiés rangés sous les sous-notions du chapitre ou tagués d'un de ses points, tous `T_SPE`, 0 brouillon.
Déjà pris par le ch. 4 (vecteurs) : `177e8d74`, `88d8eb70`, `f61cd451`, `d6d9d5f7`, `14a02a32`, `bca34573` ; par le
ch. 8 (produit scalaire) : `d25dadc4`, `cb0d7778`, `274804ba`, `2cd0196f`, `952dbc31`, `fa5d969f`, `b20e0d47`,
`01f39693`, `6630dddb`, `7d44b657`, `31d52b00` (et les variations sans équation de `4f056eb3`, `dcabc409`,
`8767110f`, `aaa16821`, `d6eebe08`). Le ch. 8 a laissé au ch. 10 tout ce qui demande une équation de plan, une
représentation paramétrique ou une équation de sphère.

- **Retenus** : 30 de Tle spé, plus 7 de 2de et 1re spé en Préparation (détail : `S` du fichier de composition). Écartés : `0003deae` (doublon de
  `6c2e48c3` v2), `bca34573` (ch. 4), `fa5d969f` (ch. 8).
- **Points sans Cours ni Méthode** : aucune carte, aucun Cours, aucune Méthode sur les représentations paramétriques,
  les équations de plan, l'interprétation des solutions d'un système, le projeté en coordonnées.
- **Sans erreur prévue** sur une case d'écriture (variations retenues, relevé par script sur l'export de prod) :
  `0027cea7` v1 · `0808e518` v1–v3 · `0dacdcc5` v2 · `15f1bdd0` v1, v2 · `2b240d8c` v1, v2 · `31b49cdf` v1 ·
  `33be404b` v1–v4 · `34b03dee` v1, v2 · `35697e01` v1, v2 · `646b4cd3` v1–v4 · `86efd357` v3 · `8767110f` v2, v3 ·
  `91c7b083` v1–v3 · `95f04c3e` v1, v2 · `b9696ffd` v1, v3 · `bf13ac32` v1 · `c22cea08` v1 · `d192da3e` v1–v4, v6 ·
  `d6eebe08` v1, v2 · `eae25eba` v1, v2 (20 modèles). Les 7 modèles de Préparation (2de, 1re spé) en ont tous.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-tspe-equations-espace-composition.py`](questions/series-tspe-equations-espace-composition.py)
(22 séries dont 2 de Préparation, 137 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/QLz5Ag5f6aytpraBMVBuBL (capacité `db`).

| Partie                                   | Groupe                                   | Notion                                   | Types                                  |
| ---------------------------------------- | ---------------------------------------- | ---------------------------------------- | -------------------------------------- |
| Représenter droites et plans             | Représentation paramétrique d'une droite | représentation paramétrique              | Cours · Méthodes · Applications        |
| Représenter droites et plans             | Équation cartésienne d'un plan           | vecteur normal et équation cartésienne   | Cours · Méthodes · Applications · Démo |
| Représenter droites et plans             | —                                        | Géométrie                                | Bilan (10)                             |
| Représenter droites et plans             | Pour aller plus loin                     | Orthogonalité et distances dans l'espace | Problèmes (hors bilan)                 |
| Systèmes et configurations dans l'espace | Bases et coordonnées                     | Espace                                   | Méthodes · Applications                |
| Systèmes et configurations dans l'espace | Positions relatives et intersections     | positions relatives et intersections     | Cours · Méthodes · Applications        |
| Systèmes et configurations dans l'espace | Orthogonalité en repère                  | orthogonalité de droites et plans        | Applications                           |
| Systèmes et configurations dans l'espace | Projeté orthogonal en coordonnées        | projeté orthogonal                       | Méthodes · Applications                |
| Systèmes et configurations dans l'espace | Configurations dans un solide            | Géométrie                                | Problèmes                              |
| Systèmes et configurations dans l'espace | —                                        | Géométrie                                | Bilan (22)                             |
| Systèmes et configurations dans l'espace | Pour aller plus loin                     | Géométrie                                | Problèmes (hors bilan)                 |

**13 modèles à écrire** (N1 à N13 du fichier de composition), tous `T_SPE` : 3 cartes, 3 vrai/faux de Cours,
5 Méthodes (4 choix, 1 à ranger), 2 Problèmes (cube, tétraèdre). Préparation : « Équations de droites dans le plan »
(9 questions, 2de et 1re spé) et « Systèmes de deux équations » (3 questions, 2de).

### Questions posées à David

1. Bilans et « Configurations dans un solide » rangés sous **Géométrie** (pas de notion commune plus petite) ?
2. « Positions relatives et intersections · Applications » à 11 questions : la garder entière ? Recommandation : oui.
3. Préparation : `niveauxPreparation: ["1_SPE", "2"]` ? Recommandation : oui.
4. Erreurs prévues : compléter les 20 modèles publiés repris qui n'en ont pas, approfondissements compris ?
   Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : découpage et composition validés, aucune case décochée sur la page (`verdicts` vide). Questions 1, 3 et 4 :
oui (bilans et « Configurations dans un solide » sous Géométrie ; `niveauxPreparation: ["1_SPE", "2"]` ; erreurs
prévues des 20 publiés complétées). Question 2 (garder ou couper « Positions relatives · Applications », 11
questions) : un « oui » ne choisit pas entre les deux ; je garde le fichier tel qu'il est (série entière, rien ne
change) et la question reste ouverte jusqu'au fichier des séries.

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `T_SPE`, rangés par une migration sous le nœud de leur groupe, tagués d'**un** point. Cartes, vrai/faux et
choix écrits par l'auteur : **pas d'erreur prévue** (le générateur la refuse) ; le piège de chaque option va dans la
correction. Cases à écrire : **3 erreurs prévues par case** (jusqu'à 5), de vraies erreurs d'élèves, chacune
vérifiée par script sur les tirages (jamais égale à la bonne réponse).

| #   | Série                                     | Ce qu'il demande                                                                                                                                                                              | Forme            | Point    | Erreurs prévues                                                                                                                                     |
| --- | ----------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| N1  | Représentation paramétrique · Cours       | Carte : représentation paramétrique de la droite par A de vecteur directeur u⃗ ; un point ↔ une valeur de t ; infinité de représentations                                                     | carte            | TSPE-363 | —                                                                                                                                                   |
| N2  | Représentation paramétrique · Cours       | Vrai ou faux, 4 variations (une seule représentation ? coefficients de t = vecteur directeur ; t = 0 donne A ; deux valeurs de t pour un point ?)                                             | vrai/faux        | TSPE-366 | —                                                                                                                                                   |
| N3  | Représentation paramétrique · Méthodes    | « Quelle démarche ? », 4 variations (M ∈ d ? ; représentation de (AB) ; parallèle à d′ par A ; même droite ?)                                                                                 | choix simple     | TSPE-365 | —                                                                                                                                                   |
| N4  | Équation cartésienne · Cours              | Carte : vecteur normal n⃗(a ; b ; c) ↔ ax + by + cz + d = 0, réciproque, plans x = k, y = k, z = k                                                                                            | carte            | TSPE-364 | —                                                                                                                                                   |
| N5  | Équation cartésienne · Cours              | Vrai ou faux, 4 variations (2x − y + 3 = 0 est une droite ? ; infinité d'équations ; (1 ; 2 ; 3) normal à x + 2y + 3z = 4 ; (a ; b ; d) normal ?)                                             | vrai/faux        | TSPE-565 | —                                                                                                                                                   |
| N6  | Équation cartésienne · Méthodes           | « Quelle démarche ? », 4 variations (point + normal ; parallèle à un plan ; plan médiateur ; orthogonal à une droite)                                                                         | choix simple     | TSPE-367 | —                                                                                                                                                   |
| N7  | Bases et coordonnées · Méthodes           | « Quel système écrire ? », 3 variations (base ? ; coordonnées dans une base ; quatre points coplanaires ?)                                                                                    | choix simple     | TSPE-371 | —                                                                                                                                                   |
| N8  | Positions relatives · Cours               | Carte : intersection droite/plan, deux plans ; une solution, une infinité (paramètre), équation toujours vraie, aucune                                                                        | carte            | TSPE-568 | —                                                                                                                                                   |
| N9  | Positions relatives · Cours               | Vrai ou faux, 4 variations (deux plans non parallèles → droite ; deux plans en un point ? ; 0 = 3 → strictement parallèles ; droites non parallèles sécantes ?)                               | vrai/faux        | TSPE-568 | —                                                                                                                                                   |
| N10 | Positions relatives · Méthodes            | « Quelle démarche ? », 4 variations (droite/plan par u⃗·n⃗ ; deux droites ; deux plans ; point d'intersection droite/plan)                                                                    | choix simple     | TSPE-567 | —                                                                                                                                                   |
| N11 | Projeté orthogonal · Méthodes             | Ranger les étapes, 2 variations (projeté sur un plan ; projeté sur une droite)                                                                                                                | étapes à ranger  | TSPE-369 | —                                                                                                                                                   |
| N12 | Configurations dans un solide · Problèmes | Cube ABCDEFGH, repère (A ; AB⃗, AD⃗, AE⃗) : représentation de (EC), (BDG) d'équation x + y − z − 1 = 0, un point de (BDG) ? (choix), intersection de (EC) et (BDG) : t = 2/3 puis coordonnées | cases + un choix | TSPE-567 | t : signe de z mal remplacé (−(1 − t) → −1 − t), d oublié, t = 1/3 ; point : coordonnées avec t = 1/3, A au lieu de E comme origine (3 par case)    |
| N13 | Configurations dans un solide · Problèmes | Tétraèdre OABC, A(a ; 0 ; 0), B(0 ; b ; 0), C(0 ; 0 ; c) tirés : vecteur normal à (ABC), équation de (ABC), projeté H de O, distance OH                                                       | cases            | TSPE-369 | normal (a ; b ; c) au lieu de (1/a ; 1/b ; 1/c) ; équation x + y + z = 1 ; OH² au lieu de OH ; H pris égal au centre de gravité de ABC (3 par case) |

**Erreurs prévues des 20 modèles publiés** (liste de l'inventaire, variations retenues seulement) : export de prod
(`export-question-templates.ts`), 1 à 3 erreurs par case ajoutées, parcourues sur les tirages par script ; deux agents
`pedagogy-expert` (un par partie, ids disjoints) ; puis un script vérifie que seuls `expectedErrors` et les specs ont
changé ; simulation d'`update-published-questions`, puis **David lance `--publier`**. Une case où aucune erreur d'élève
ne se prévoit (ou où toute candidate coïncide avec la réponse sur un tirage) garde l'avertissement, avec sa raison ici.

Ensuite : brouillons créés en prod par David (`create-questions --publier`, chemin absolu du worktree), migration de
rangement (`db:migrate` par David), relecture dans `/dev/modeles?noeud=T_SPE&statut=draft`, publication par David.

## Lot écrit (2026-12-14)

- Phase 0 validée par David (« oui »). Worktree `../ubumaths-wt-series-tspe-equations-espace`, branche
  `feat/series-tspe-equations-espace`.
- Générateur `docs/wip/questions/series-tspe-equations-espace.py` → `scripts/questions/tspe-series-equations-espace/`
  (13 neufs). `question:specs` 13/13 en code 0, specs vertes, tous les tirages réussis. `create-questions` en
  simulation contre la prod : 13 à créer, 0 déjà en base. Essai en base locale (copie dans le scratchpad) : 13 créés ;
  aperçus admin de N11, N12, N13 (`pnpm voir --compte admin --chrome`) : cube, droite (EC) et plan (BDG) teinté dessinés,
  0 erreur de console.
- **Écarts à la phase 0** :
  - N9 renommé « Cours : vrai ou faux sur les intersections de droites et de plans » : le titre prévu existait déjà
    (`88d8eb70`, ch. 4).
  - N13 : données fixes (3 variations : A(2;0;0), B(0;3;0), C(0;0;6) ; A(1;0;0), B(0;2;0), C(0;0;2) ; A(4;0;0),
    B(0;4;0), C(0;0;2)), vecteur normal **donné** (un vecteur normal n'est défini qu'à un facteur près : une case de
    coordonnées serait ambiguë). Cases : constante d, paramètre t du projeté, distance OH. Erreurs : signe, coefficient
    oublié, x/a + y/b + z/c = 1 (pour d) ; signe, somme des coordonnées au lieu de la somme des carrés, division
    oubliée (pour t) ; OH², norme oubliée, OA (pour OH). Pas de figure : le bloc solide n'a pas de tétraèdre
    trirectangle (`pyramide triangle` est régulière).
  - N12 : les cases du vecteur EC⃗ ont 2 erreurs (sens inverse, sommet mal lu) ; t et K en ont 3.
- **Erreurs prévues des publiés** (deux agents, générateurs `-erreurs-a.py` et `-erreurs-b.py` →
  `scripts/questions/tspe-series-equations-espace-erreurs/`) : **72 erreurs sur 17 modèles**, une spec chacune ;
  `question:specs` vert sur les 17 ; tirages parcourus (énumération complète, 300 000 tirages pour `0808e518`) :
  aucune erreur égale à la bonne réponse. Contrôle par script (refait par moi) : seuls `expectedErrors` et des specs
  en fin de `testSpecs` changent. Lot `equations-espace-erreurs-tspe` de `update-published-questions.ts`,
  simulation : 17 cibles, preuves rouges sur le contenu actuel, aucun arrêt.
  - **Sans erreur sûre** (l'avertissement reste ; raisons dans l'en-tête des générateurs) : `35697e01` (M peut être
    l'origine : réponse 0, toute erreur donne 0), `0027cea7` (coefficients nuls ou égaux à 1), `c22cea08` (candidates
    colinéaires au vecteur normal sur un tirage). Cases partielles : coordonnée tirée nulle (33be404b, 0808e518,
    95f04c3e, eae25eba, b9696ffd, 646b4cd3, d6eebe08, 34b03dee, 8767110f) ou rayon 1 (r² = r).

## Brouillons en prod, migration, PR (2026-12-14)

- David a créé les 13 brouillons en prod (`create-questions --publier`) : 13 créés, 0 mis à jour. Ids commités.
- `update-published-questions --lot equations-espace-erreurs-tspe --publier` par David : 17 cibles, 17 modifiées,
  relues conformes.
- `migration-rangement.ts` : 13 « rangé », aucun refus → `20261214170219_questions_tspe_series_equations_espace_rangement_tags.sql`.
  Test `migrations-rangement-tags.test.ts` rouge sans elle (4 échecs), vert avec. Question d'accès : personne ne lit
  rien de neuf (brouillons). `security-auditor` : aucun finding (corps identique à la sœur du produit scalaire hors
  données ; prod mesurée : 13 brouillons sans nœud ni tag).
- PR #4074 : CI verte ; `pr:merger` arrêté par le diff > 20 000 lignes (HTTP 406), contrôles lus (aucun non-`pass`
  hors « skipping »), `gh pr merge --merge` : MERGED ; worktree et branche retirés.
- Prod (lecture) : dernière migration jouée `20261214121203` ; la nôtre seule en attente.
- `db:migrate` par David : la nôtre seule appliquée. Vérifié en prod : 13 modèles, 13 rangés, 13 tagués, 13
  brouillons ; ce sont les seuls brouillons de Tle spé.
- Relecture des 13 brouillons : validée par David (« je valide », 2026-12-14). `publier-lot` en simulation : 13 passent.

## Fichier des séries (2026-12-14)

- Générateur `docs/wip/questions/series-tspe-equations-espace-fichier.py` → `scripts/series/chapitres/T_SPE-equations-espace.json` :
  22 séries (20 du bloc, 2 de Préparation), **137 questions** (compte du générateur, égal à celui de la composition),
  `niveauxPreparation: ["1_SPE", "2"]`. Question 2 non tranchée : série « Positions relatives · Applications » gardée
  entière (11 questions).
- Simulation en prod avant publication : 23 refus, tous « pas publié » (13 places des neufs + 10 dans le bilan de la
  partie 2).
- Essai local : le vrai modèle de chapitre `fa1c9ed9` existe en local (avec sa Préparation `2bc999d7`) ; chapitre
  d'essai `b1a0b1a0-…-e1` dans la classe locale de Tle spé, lié au modèle, Préparation du chapitre reliée à celle du
  modèle ; 13 neufs publiés en local (SQL). 22 enregistrées, 22 rattachées, 22 publiées ; relance : 0 écriture. Vu côté
  prof (`pnpm voir --compte prof --ordi --chrome`) : Préparation (2 séries), deux parties, groupes, Pour aller plus loin
  puis Bilan en fin de chaque partie, « Non classé » vide, 0 erreur de console.

## Écriture en prod et clôture (2026-12-14)

- `publier-lot --publier` (David) : 13/13 publiés. Simulation du fichier : 22 séries prêtes, 0 refus.
- `creer-series-chapitre --publier` (David) : 22 enregistrées, 22 rattachées, 0 publication (0 chapitre lié).
- Vérifié en prod (lecture seule) : 22 séries rattachées à `fa1c9ed9`, 20 typées avec notion et partie, 2 de
  Préparation ; 0 chapitre lié.
- Question 2 restée sans réponse : « Positions relatives et intersections · Applications » gardée entière (11 q.),
  comme annoncé avant l'écriture.
- Fichier avec ses ids : PR #4077. Journal d'année : ch. 10 coché, ligne « Préparations à revoir » remplie. Pas de
  niveau suivant après la Terminale : aucune Préparation d'autre année à relire.
