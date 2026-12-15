# Chantier `series-tspe-integrales` — séries « Je vérifie que j'ai compris », Calcul intégral (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page à cocher (validations 1 et 2 réunies) ; rien d'écrit
  hors `docs/` · **Prochaine action** : réponse de David aux six questions ci-dessous, puis phase 0 du lot (N1 à N4,
  erreurs prévues de 7 publiés) dans le worktree `../ubumaths-wt-series-tspe-integrales` · **En attente de David** :
  validations 1 et 2 · **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0 publication) ;
  `496f958d` (1re spé) a une spec rouge, écarté de la Préparation · **Worktree / branche** : aucun.

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Mesurer une aire, mesurer une variation : le calcul intégral »**,
  `4ecf0a50-e202-435a-8f9a-262997142fb0`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 30 points reliés : TSPE-475, 479 (intégrale = aire, signe quelconque) ; 476, 477, 478 (F_a, F(b) − F(a),
  existence des primitives) ; 480, 481, 482 (linéarité, positivité, Chasles) ; 483 (valeur moyenne) ; 484, 488
  (IPP) ; 485, 608, 486, 609 (estimer, encadrer une intégrale, une valeur moyenne) ; 487 (calculer) ; 489
  (majorer) ; 490 (aire entre deux courbes) ; 491 (suites d'intégrales) ; 492, 493 (contexte) ; 494, 495
  (démonstrations) ; 496, 497 (approfondissements : suites adjacentes, Hₙ) ; 498, 610, 611, 499, 500 (exemples
  d'algorithme : rectangles, milieux, trapèzes, Monte-Carlo, Brouncker).
- Le même chapitre est fait en Tle comp. (`T_COMP-integration.json`, journal archivé
  `series-tcomp-integration-progress.md`) : point de départ.
- Arbre : sous « Intégration » `e27a4755`, nœuds de la Tle comp. plus « intégration par parties » (`a6d00328`),
  « linéarité » (`51b02c02`), « suites d'intégrales » (`c1701651`).

## Inventaire (prod, publiés, 2026-12-15)

54 modèles publiés sous `e27a4755`, tous exportés et lus, plus `31defbfe` (existence de primitives, TSPE-478,
rangé sous « primitives : notion », déjà dans les séries du ch. 12). Tous retenus. Chaque point a au moins un modèle.

- **24 `T_COMP`** (chapitre d'intégration de Tle comp., erreurs prévues déjà faites) → `niveauxAcceptes: ["T_COMP"]`.
- **`T_SPE` seul** : IPP (`b4554528`, `fc2ea212`, `6e4e779c`), linéarité (`e68152f7`), positivité (`74da1cd6`,
  `fafe2d94`), cos et sin (`1093da29`), suites d'intégrales (`6035aa61`), approfondissements (`22f0fe4b`,
  `a4fab858`), algorithmes (`c9cd3e4e`, `49aaf323`, `dc5ae580`, `baf6dc34`, `4f95bcc7`).
- Manque : carte de linéarité et positivité, carte et Méthode de l'IPP, Méthode des suites d'intégrales (N1 à N4).

**Sans erreur prévue** (`question:specs`, variations depuis 0) : `fc2ea212` (v0–v3), `e68152f7` (v0–v2),
`fafe2d94` (v0–v2), `6035aa61` (v0, v2, v3), `c9cd3e4e` (v0), `22f0fe4b` (v1–v3), `a4fab858` (v1–v3) → à compléter
dans le lot. Préparation : `496f958d` sans erreur et une spec rouge, écarté.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-tspe-integrales-composition.py`](questions/series-tspe-integrales-composition.py) (le
total en vient). Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/N6QEekvE4NoZspBEAAPnyR (capacité `db`).

| Partie                  | Groupe (rangement)                                           | Types · questions                               | À écrire        |
| ----------------------- | ------------------------------------------------------------ | ----------------------------------------------- | --------------- |
| Intégrale et aire       | L'intégrale, une aire (aire algébrique)                      | Cours 5 · Applications 7                        | —               |
| Intégrale et aire       | Estimer et encadrer une intégrale (Intégration)              | Méthodes 4 · Applications 4                     | —               |
| Intégrale et aire       | Méthode des rectangles (méthode des rectangles)              | Cours 1 · Applications 3 · Algorithmes 9        | —               |
| Intégrale et aire       | Méthode des milieux (méthode des rectangles)                 | Algorithmes 6                                   | —               |
| Intégrale et aire       | Méthode de Monte-Carlo (aire algébrique)                     | Algorithmes 6                                   | —               |
| Intégrale et aire       | Algorithme de Brouncker (méthode des rectangles)             | Algorithmes 6                                   | —               |
| Intégrale et aire       | Pour aller plus loin (méthode des rectangles), hors bilan    | Problèmes 4                                     | —               |
| Intégrale et aire       | Bilan (Intégration)                                          | 7                                               | —               |
| Intégrale et primitives | Fonction intégrale (dérivée d'une fonction intégrale)        | Cours 6 · Applications 4 · Démonstrations 4     | —               |
| Intégrale et primitives | Calculer avec une primitive (par une primitive)              | Cours 3 · Applications 13                       | —               |
| Intégrale et primitives | Propriétés de l'intégrale (Calcul d'intégrales)              | Cours 6 · Applications 9                        | N1 · —          |
| Intégrale et primitives | Pour aller plus loin (positivité et inégalités), hors bilan  | Problèmes 5                                     | —               |
| Intégrale et primitives | Bilan (Intégration)                                          | 11                                              | —               |
| Calcul intégral         | Intégration par parties (intégration par parties)            | Cours 4 · Méthodes 5 · Applications 5 · Démo. 4 | N2 · N3 · — · — |
| Calcul intégral         | Aire sous une courbe, entre deux courbes (Intégrale et aire) | Méthodes 4 · Applications 8                     | —               |
| Calcul intégral         | Suites d'intégrales (suites d'intégrales)                    | Méthodes 3 · Applications 5                     | N4 · —          |
| Calcul intégral         | Bilan (Intégration)                                          | 8                                               | —               |
| Valeur moyenne          | Valeur moyenne (Valeur moyenne)                              | Cours 9 · Applications 6                        | —               |
| Valeur moyenne          | Interpréter en contexte (Intégration)                        | Problèmes 8                                     | —               |
| Valeur moyenne          | Bilan (Intégration)                                          | 8                                               | —               |
| Préparation             | « Aires des figures usuelles (rappels) » (5e, 1re spé)       | 10                                              | —               |
| Préparation             | « Dériver un produit (rappels de 1re) » (1re spé)            | 7                                               | —               |

**34 séries du bloc, 200 questions ; 2 Préparations, 17 questions** (compte du script) ; **4 modèles à écrire**
(N1 à N4, tous `T_SPE`, décrits dans le fichier de composition) ; **7 publiés à compléter d'erreurs prévues**.

Bilans relus modèle par modèle : ni carte, ni démonstration (`0b85dc50`, `6e4e779c`), ni programme ni modèle d'une
série Algorithmes (`894e6a02`, `4625cdec`, `6d82f15f`, `c9cd3e4e`, `49aaf323`, `4cf87b77`, `dc5ae580`,
`baf6dc34`, `4f95bcc7`), ni « Pour aller plus loin » (`22f0fe4b`, `a4fab858`). `822d0318` (rectangles à la main)
reste en Applications, pour aller au bilan.

Titres : « Pour aller plus loin » deux fois → partie dans le titre ; aucun titre de groupe pris par un autre
chapitre de Tle spé (greppé dans `scripts/series/chapitres/T_SPE-*.json`). Titres de N1 à N4 greppés en prod : libres.

### Questions posées à David

1. Emprunter les 24 modèles `T_COMP` (`niveauxAcceptes: ["T_COMP"]`). Recommandation : oui.
2. Quatre parties (Intégrale et aire · Intégrale et primitives · Calcul intégral · Valeur moyenne) ; les cinq
   algorithmes du BO en partie 1 ; deux « Pour aller plus loin » hors bilan (suites adjacentes en partie 1, Hₙ en
   partie 2). Recommandation : oui.
3. « Calculer avec une primitive · Applications » à 13 questions (une forme de primitive chacune, cos et sin
   compris) : d'un bloc (recommandé) ou cos et sin dans une série à part.
4. `fc2ea212` (IPP) sans v0 ni v3, cas particuliers de v4. Recommandation : oui.
5. Deux Préparations (`niveauxPreparation: ["5", "1_SPE"]`) : les aires de la Tle comp., et « Dériver un produit
   (rappels de 1re) » pour l'IPP. Recommandation : oui.
6. N1 à N4 et les erreurs prévues de 7 publiés dans un seul lot. Recommandation : oui.
