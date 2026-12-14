# Chantier `series-seconde-statistiques` — séries « Je vérifie que j'ai compris », Statistiques (2de)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2), en attente de David.
- **Prochaine action** : à la réponse de David, phase 0 du lot (17 neufs, 15 publiés à compléter).
- **En attente de David** : « oui » à la composition et aux trois questions (page à cocher ci-dessous).
- **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe ; quatre modèles de séries en classes
  n'ont qu'une variation (`quantity` 1 au plus).
- **Worktree / branche** : aucun (journal et composition sur `main`).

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
`03d8f171` (v0), `90e2e7d8` (v0), `8d94fd69` (v0) : **15 à compléter** (`c2497d96` v3 écarté par `variations`).

Alertes de la page à cocher : blocs `effectifs` et `ranger` non dessinés par la page (6 fiches) ; à voir dans
l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-statistiques-composition.py`](questions/series-seconde-statistiques-composition.py)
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

## Journal

- 2026-12-15 : chapitre retrouvé (9e de l'année), 16 points relevés, 48 modèles exportés et lus ; découpage et
  composition publiés sur une seule page.
