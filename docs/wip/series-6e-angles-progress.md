# Chantier `series-6e-angles` — séries « Je vérifie que j'ai compris », les angles (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, composition proposée._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : phases 0 du lot
  (14 modèles neufs) et des erreurs prévues (2 cases), après la réponse de David · **En attente de David** :
  validation de la composition et des 3 questions ci-dessous · **Pièges en cours** : 0 chapitre de classe lié
  (séries publiées nulle part tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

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

Données : [`questions/series-6e-angles-composition.py`](questions/series-6e-angles-composition.py) (séries,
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

## Journal

- 2026-12-14 : chapitre retrouvé, 6 points, 9 modèles de 6e et 4 de CM exportés et lus ; composition et page publiées.
