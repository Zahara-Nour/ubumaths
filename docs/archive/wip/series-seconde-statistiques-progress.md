# Chantier `series-seconde-statistiques` — séries « Je vérifie que j'ai compris », Statistiques (2de)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : ✅ chantier clos (2026-12-15). 22 séries (21 + 1 de Préparation) créées en prod et rattachées au
  modèle de chapitre, `scripts/series/chapitres/2-statistiques.json` ; 17 modèles neufs publiés, 14 publiés complétés.
- **Prochaine action** : aucune ; chapitre suivant de 2de : `/series-chapitre 2` (Fonctions de référence).
- **En attente de David** : rien.
- **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe : les séries seront diffusées quand un
  chapitre de classe lui sera lié.
- **Worktree / branche** : `../ubumaths-wt-series-seconde-statistiques-fichier` (retiré au merge).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Comparer deux séries : moyenne, médiane, dispersion »**,
  `ed666574-7068-4e80-bc6e-d5007aea392a`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée.
- 16 points reliés (ADR 0055) : moyenne 2-369, 2-371, 2-380, 2-481 ; médiane 2-479, 2-381, 2-482 ; quartiles
  2-402 (automatisme) ; écart type 2-370 ; représentations 2-372 (histogramme), 2-480 (polygone des fréquences
  cumulées) ; comparer deux séries 2-382, 2-483, 2-484 ; Python 2-233, 2-417.
- BO : aucune démonstration, aucun approfondissement dans « Information chiffrée et statistique descriptive ».
- Rangement : « moyenne », « médiane », « quartiles », « écart-type » sous « Indicateurs » ; 2-372 et 2-480 sur
  « Représenter des données » ; 2-382, 2-483, 2-484 sur « Indicateurs » ; Python sur « Fonctions Python »
  (Algorithmique). « Indicateurs » et « Représenter des données » sont deux notions de la branche « Statistiques ».

## Inventaire (prod, publiés, 2026-12-15)

~60 modèles lus (nœuds de la branche Statistiques, tous niveaux, et modèles tagués d'un point du chapitre), 48
exportés et lus variation par variation (scratchpad). En 2de : un modèle par point, **aucun Cours ni aucune
Méthode** ; au collège (3e), cartes et vrai/faux de la médiane, des quartiles et de la boîte à moustaches, et
trois Méthodes (rangs, étapes). Aucun Cours de moyenne ni d'écart type, à aucun niveau (ceux de 1re spé portent
sur les variables aléatoires). Aucun problème de comparaison de séries en 2de.

Écartés : 77305937 (histogramme à classes inégales : le BO dit « classes de même amplitude ») ; 8190200a (5e,
interpréter une moyenne : un niveau de plus pour une question) ; 3afa8d97, 410c104b, 10559df3 (4e, moyenne et
étendue, couverts par les modèles de 2de) ; étendue (4e) ; boîte à moustaches à construire (9a9026fc, pas de case
évaluable) ; 5c092e43 (tableur).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) :
`ba0925ce` (v1, v2), `a4de4154` (v1), `7bb351d0` (v0, v2), `3c411c3b` (v0 à v2), `e8990535` (v1), `ef92701a`
(v0, v1), `4ce02817` (v0, v2), `f77e86cf` (v1), `6b2b7055` (v0), `7ca1d2da` (v0, v1), `7a56029d` (v0, v1),
`03d8f171` (v0), `90e2e7d8` (v0), `8d94fd69` (v0) : **14 à compléter** (`c2497d96` v3 écarté par `variations`).

Alertes de la page à cocher : blocs `effectifs` et `ranger` non dessinés par la page (6 fiches) ; à voir dans
l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-statistiques-composition.py`](../../wip/questions/series-seconde-statistiques-composition.py)
(21 séries + 1 de Préparation, 116 + 10 questions comptées par script). Page à cocher, composition en tête puis une
fiche par modèle publié retenu (31) : https://claude.ai/artifact/AYrfmggaVWyfVEUUPks1X1

| Partie                                   | Groupe                                          | Notion                  | Types                                       |
| ---------------------------------------- | ----------------------------------------------- | ----------------------- | ------------------------------------------- |
| Indicateurs de position et de dispersion | Moyenne                                         | moyenne                 | Cours · Méthodes · Applications             |
| Indicateurs de position et de dispersion | Médiane et quartiles                            | Indicateurs             | Cours · Méthodes · Applications             |
| Indicateurs de position et de dispersion | Écart type                                      | écart-type              | Cours · Applications                        |
| Indicateurs de position et de dispersion | Moyenne et écart type en Python                 | Indicateurs             | Algorithmes                                 |
| Indicateurs de position et de dispersion | Comparer deux séries                            | Indicateurs             | Cours · Méthodes · Applications · Problèmes |
| Indicateurs de position et de dispersion | —                                               | Indicateurs             | Bilan (18)                                  |
| Séries regroupées en classes             | Histogramme et polygone des fréquences cumulées | Représenter des données | Cours · Applications                        |
| Séries regroupées en classes             | Moyenne et médiane d'une série en classes       | Indicateurs             | Cours · Méthodes · Applications · Problèmes |
| Séries regroupées en classes             | —                                               | Statistiques            | Bilan (12)                                  |

**17 modèles à écrire** : 5 cartes (moyenne ; écart type ; comparer deux séries ; histogramme et polygone ; série
en classes), 5 vrai/faux, 4 Méthodes (moyenne : que faire ? ; quel couple d'indicateurs ? ; série en classes :
que faire ? ; étapes pour estimer la médiane en classes), A1 (série en classes lue sur un histogramme), P1
(choisir en comparant deux séries), P2 (comparer deux séries en classes sur des représentations). Préparation :
« Moyenne, médiane et quartiles (4e, 3e) » (10 questions).

### Questions posées à David

1. Emprunter dix modèles du collège (3e : cartes, vrai/faux, rangs de la médiane et des quartiles ; 4e :
   `7bb351d0`, `e8990535`) ; `niveauxAcceptes: ["3", "4"]` ? Recommandation : oui.
2. Préparation : une série « Moyenne, médiane et quartiles (4e, 3e) », `niveauxPreparation: ["4", "3"]` ?
   Recommandation : oui.
3. Deux parties (« Indicateurs de position et de dispersion », « Séries regroupées en classes ») ?
   Recommandation : oui (le BO sépare « Statistiques à une variable » et « Regroupement par classes »).

**Réponse de David (2026-12-15)** : « je valide » : composition et trois recommandations (`niveauxAcceptes:
["3", "4"]`, Préparation « Moyenne, médiane et quartiles (4e, 3e) » avec `niveauxPreparation: ["4", "3"]`, deux
parties).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

Tous `grades: ['2']`, un point chacun (le point impose le niveau). Titres sur la règle des Cours de 2de, aucun déjà en
prod (vérifié le 2026-12-15). Cartes, vrai/faux, choix simples et étapes à ranger : pas d'erreur prévue (cases écrites
par l'auteur, outil n° 124) ; le piège de chaque option va dans la correction. A1, P1 et P2 : trois erreurs prévues par
case d'écriture, vérifiées sur les tirages. Contenu : celui de la composition validée
([fichier](../../wip/questions/series-seconde-statistiques-composition.py)).

| N   | Série                            | Titre proposé                                                          | Forme                  | Point | Nœud                    |
| --- | -------------------------------- | ---------------------------------------------------------------------- | ---------------------- | ----- | ----------------------- |
| C1  | Moyenne · Cours                  | Cours : moyenne, linéarité et ajout d'une valeur                       | carte                  | 2-369 | moyenne                 |
| C2  | Moyenne · Cours                  | Cours : moyenne, vrai ou faux                                          | vrai/faux, 5 var.      | 2-371 | moyenne                 |
| M1  | Moyenne · Méthodes               | Méthode : moyenne, que faire ?                                         | choix simple, 5 var.   | 2-371 | moyenne                 |
| C3  | Écart type · Cours               | Cours : écart type d'une série                                         | carte                  | 2-370 | écart-type              |
| C4  | Écart type · Cours               | Cours : écart type, vrai ou faux                                       | vrai/faux, 5 var.      | 2-370 | écart-type              |
| C5  | Comparer deux séries · Cours     | Cours : comparer deux séries                                           | carte                  | 2-382 | Indicateurs             |
| C6  | Comparer deux séries · Cours     | Cours : comparer deux séries, vrai ou faux                             | vrai/faux, 5 var.      | 2-483 | Indicateurs             |
| M2  | Comparer deux séries · Méthodes  | Méthode : comparer deux séries, quel couple d'indicateurs ?            | choix simple, 5 var.   | 2-483 | Indicateurs             |
| P1  | Comparer deux séries · Problèmes | Problème : choisir en comparant deux séries                            | saisie + choix, 3 var. | 2-382 | Indicateurs             |
| C7  | Histogramme et polygone · Cours  | Cours : histogramme et polygone des fréquences cumulées                | carte                  | 2-372 | Représenter des données |
| C8  | Histogramme et polygone · Cours  | Cours : histogramme et polygone, vrai ou faux                          | vrai/faux, 5 var.      | 2-480 | Représenter des données |
| C9  | Série en classes · Cours         | Cours : série regroupée en classes, moyenne et médiane                 | carte                  | 2-481 | moyenne                 |
| C10 | Série en classes · Cours         | Cours : série regroupée en classes, vrai ou faux                       | vrai/faux, 5 var.      | 2-381 | médiane                 |
| M3  | Série en classes · Méthodes      | Méthode : série regroupée en classes, que faire ?                      | choix simple, 5 var.   | 2-380 | moyenne                 |
| M4  | Série en classes · Méthodes      | Méthode : estimer la médiane d'une série en classes, ranger les étapes | ranger, 2 var.         | 2-482 | médiane                 |
| A1  | Série en classes · Applications  | Série en classes lue sur un histogramme                                | saisie, 3 var.         | 2-481 | moyenne                 |
| P2  | Série en classes · Problèmes     | Problème : comparer deux séries regroupées en classes                  | saisie + choix, 3 var. | 2-484 | Indicateurs             |

Nœud : le point doit être sur le nœud du modèle ou sur sa notion (`question_template_points_check_rules`) ; les
modèles de séries en classes sont donc rangés sur la sous-notion de leur point (moyenne, médiane), pas sur
« Indicateurs ». La série, elle, garde son rangement validé.

**Erreurs prévues de 14 modèles publiés** repris dans les séries (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David) : trois par case d'écriture, vérifiées sur les tirages
(aucune qui coïncide avec la bonne réponse) ; un avertissement gardé seulement avec sa raison écrite ici. Les deux
modèles de 4e (`7bb351d0`, `e8990535`) gardent leurs niveaux.

| Modèle   | Titre                                                 | Variations | Pistes d'erreurs                                                                               |
| -------- | ----------------------------------------------------- | ---------- | ---------------------------------------------------------------------------------------------- |
| ba0925ce | Linéarité de la moyenne                               | v1, v2     | rapport inversé (s/t) ; moyenne inchangée ; 1,8m sans + 32, ou (m + 32) × 1,8                  |
| a4de4154 | Moyenne après l'ajout ou le retrait d'une valeur      | v1         | division par n au lieu de n − 1 ; (m + v)/2 ; m − v/n                                          |
| 7bb351d0 | Problèmes avec les indicateurs (4e)                   | v0, v2     | q − m ; 5q − 4m mal posé (q + (q − m)) ; moyenne des moyennes (a + b)/2 ; pondération inversée |
| 3c411c3b | Médiane après l'ajout ou le retrait d'une valeur      | v0 à v2    | ancienne médiane ; valeur du milieu de la liste non rangée ; une seule valeur centrale         |
| e8990535 | Interpréter la médiane (4e)                           | v1         | N/2 arrondi en dessous ; N − p ; p                                                             |
| ef92701a | Écart type d'une série                                | v0, v1     | variance (carré) ; moyenne des écarts sans carré ; division par n − 1                          |
| 4ce02817 | Lire une fonction Python qui renvoie une moyenne      | v0, v2     | somme sans division ; division par 3 ; moyenne sans les coefficients                           |
| f77e86cf | Lire une fonction Python qui renvoie un écart type    | v1         | d² (variance) ; 2d ; 0                                                                         |
| 6b2b7055 | Comparer deux séries : médiane et écart interquartile | v0         | Q3 − médiane ; médiane − Q1 ; Q3 + Q1                                                          |
| 7ca1d2da | Lire un histogramme                                   | v0, v1     | classe voisine ; nombre de classes ; total sans une classe                                     |
| 7a56029d | Lire un polygone des fréquences cumulées              | v0, v1     | 100 − fréquence ; fréquence de la classe seule ; ordonnée 50 lue en abscisse                   |
| 03d8f171 | Moyenne à partir des moyennes des classes             | v0         | moyenne des moyennes ; centres des classes au lieu des moyennes ; division par 3               |
| 90e2e7d8 | Moyenne d'une série regroupée en classes              | v0         | bornes inférieures au lieu des centres ; centres sans effectifs ; division par 5               |
| 8d94fd69 | Estimer la médiane d'une série regroupée en classes   | v0         | centre de la classe médiane ; borne inférieure ; proportion inversée                           |

**Pas de migration de déplacement** : aucun modèle du chapitre rangé sous un autre chapitre. La migration de
rangement de la PR du lot range les 17 neufs (question d'accès : aucune, seul le rangement de modèles change).

## Journal

- 2026-12-15 : chapitre retrouvé (9e de l'année), 16 points relevés, 48 modèles exportés et lus ; découpage et
  composition publiés sur une seule page.
- 2026-12-15 : composition et trois recommandations validées par David (« je valide ») ; phase 0 du lot proposée
  (17 neufs, 14 publiés à compléter).
- 2026-12-15 : phase 0 du lot validée par David (« oui ») ; 14 publiés à compléter, pas 15 (`b7c71958` a déjà ses
  erreurs prévues, cité par erreur dans le message à David). Worktree `../ubumaths-wt-series-seconde-statistiques`
  ouvert ; lot en cours d'écriture.
- 2026-12-15 : lot écrit (deux agents `pedagogy-expert`, relus). **17 neufs**
  (`docs/wip/questions/series-seconde-statistiques.py` → `scripts/questions/2-series-statistiques/`) : specs vertes,
  aucun avertissement ; erreurs de A1, P1, P2 parcourues sur tous les tirages (19 604), aucune collision (gardes
  `{{if}}` sur A1 v0, A1 v1, P2 v0, P2 v2). Écarts à la composition : A1 v1 reçoit une case d'écriture (effectif
  cumulé lu) avant la classe médiane (case choix) ; P1 v2 donne les quartiles par deux boîtes à moustaches.
  Simulation prod : 17 à créer, aucun titre en base. Essai local (copie) : 17 brouillons ; aperçu admin de A1, P1,
  P2 sur petit téléphone : 0 erreur de console ; dernière graduation du polygone coupée au bord, défaut du bloc
  (déjà sur `7a56029d`) inscrit au registre (V288). **14 publiés**
  (`docs/wip/questions/series-seconde-statistiques-publies.py` → `scripts/questions/2-series-statistiques-publies/`,
  lot `series-2de-statistiques`) : 3 erreurs par case sur 23 cases, specs vertes ; simulation : 14 cibles, 88 preuves
  rouges, aucun refus ; seuls `expectedErrors` et des specs ajoutées changent. Gardes : `4ce02817` v0, `f77e86cf` v1,
  `3c411c3b` v2, `7ca1d2da` v0, `7a56029d` v0 et v1, `03d8f171`, `90e2e7d8` (« centres sans effectifs » remplacée sur
  ~20 % des tirages), `8d94fd69`. `7bb351d0` v1 (hors série) garde son avertissement.
- 2026-12-15 : #4106 mergée. Worktree de rangement ; simulations rejouées (17 à créer, 14 cibles). David crée les 17
  brouillons en prod (relu en prod : `draft`, niveau `2`, sans nœud). Migration de rangement fabriquée par
  `migration-rangement.ts` (17 rangés, aucun refus) ; test rouge sans elle (5 échecs), vert avec (728).
- 2026-12-15 : David lance `update-published-questions --lot series-2de-statistiques --publier` : 14 modifiés, relus
  conformes ; en prod, les 14 restent publiés et portent des `expectedErrors`.
- 2026-12-15 : #4107 (rangement) mergée ; la migration `20261215043623` était déjà appliquée par le `db:migrate`
  d'une autre session. Rangement relu en prod : 17 brouillons, nœud et point de la phase 0.
- 2026-12-15 : relecture des 17 brouillons validée par David (« je valide »). Simulation de `publier-lot` : 17
  passent le contrôle.
- 2026-12-15 : 17 modèles publiés par David (`publier-lot --publier`, 17/17). Fichier des séries
  (`docs/wip/questions/series-seconde-statistiques-fichier.py` → `scripts/series/chapitres/2-statistiques.json`) :
  22 séries, 126 questions. Simulation prod : 22 prêtes. Essai local (vrai modèle de chapitre, chapitre d'essai dans
  « Seconde Locale ») : 22 enregistrées, rattachées, publiées ; relance sans écriture ; page du prof : Préparation,
  deux parties, bilans en fin de partie, tableau du prof, 0 erreur de console. David lance `--publier` : 22
  enregistrées et rattachées, 0 chapitre lié. Relu en prod : 22 rattachements, aucune série typée sans notion ni
  partie. Préparations des niveaux suivants : aucune ligne « À revoir quand » n'attend ces modèles ; la Préparation
  « Droites et indicateurs » de Tle comp. (Ajustement) pourrait prendre la carte C1 (`aa37aa1c`), proposé à David.
