# Chantier `series-tspe-integrales` — séries « Je vérifie que j'ai compris », Calcul intégral (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-15, séries créées en prod, PR du fichier._

- **État** : 4 modèles neufs publiés (David) ; erreurs prévues des 7 publiés en prod ; 36 séries (217 questions)
  enregistrées et rattachées au modèle de chapitre `4ecf0a50` (vérifié en prod : 36 rattachements, 2 en
  Préparation) ; fichier `scripts/series/chapitres/T_SPE-integrales.json` avec ses ids, PR à merger ·
  **Prochaine action** : merger la PR du fichier, puis finir le chantier (journal archivé, versement) ·
  **En attente de David** : rien · **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0
  publication : les séries arriveront dans une classe quand un chapitre sera créé depuis ce modèle) ·
  **Worktree / branche** : `../ubumaths-wt-series-tspe-integrales-fichier`, `feat/series-tspe-integrales-fichier`.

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

### Réponse de David (2026-12-15)

« oui » : composition et six recommandations validées telles quelles (validations 1 et 2).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

Titres greppés en prod : aucun n'existe. Tous `grades: ['T_SPE']`, un point chacun. Cartes = `courseCard` (modèle à
part, non évaluable). Une case à choix n'a pas d'erreur prévue (outil n° 124) : le piège de chaque option va dans la
correction.

| N   | Titre                                                  | Série                                    | Forme, contenu                                                                                                                                                                                          | Point (nœud)                       | Erreurs prévues |
| --- | ------------------------------------------------------ | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- | --------------- |
| N1  | Cours : linéarité et positivité de l'intégrale (carte) | P2 Propriétés · Cours                    | carte, 2 var. : énoncé (∫(αf + βg) = α∫f + β∫g ; a ⩽ b, f ⩾ 0 → ∫ ⩾ 0 ; f ⩽ g → ∫f ⩽ ∫g ; réciproque fausse) ; exemple (∫f = 3, ∫g = −1 → ∫(2f − g) = 7 ; 0 ⩽ x² ⩽ x sur [0 ; 1] → 0 ⩽ ∫x² ⩽ ½)         | TSPE-480 (linéarité)               | — (carte)       |
| N2  | Cours : l'intégration par parties (carte)              | P3 IPP · Cours                           | carte, 2 var. : énoncé (u, v dérivables, u′, v′ continues : ∫ₐᵇ uv′ = [uv]ₐᵇ − ∫ₐᵇ u′v ; vient de (uv)′ = u′v + uv′) ; exemple ∫₀¹ x eˣ dx = 1                                                          | TSPE-484 (intégration par parties) | — (carte)       |
| N3  | Méthode : intégration par parties, que poser ?         | P3 IPP · Méthodes, Bilan                 | choix simple, 5 var. : x eˣ → u = x, v′ = eˣ ; ln x → u = ln x, v′ = 1 ; x ln x → u = ln x, v′ = x ; x cos x → u = x, v′ = cos x ; 2x e^(x²) → pas d'IPP, forme u′eᵘ                                    | TSPE-488 (intégration par parties) | — (choix)       |
| N4  | Méthode : étudier une suite d'intégrales               | P3 Suites d'intégrales · Méthodes, Bilan | choix simple, 3 var. : sens de variation → signe de Iₙ₊₁ − Iₙ, écrit comme une intégrale, par la positivité ; limite → encadrer Iₙ puis gendarmes ; relation entre Iₙ₊₁ et Iₙ → intégration par parties | TSPE-491 (suites d'intégrales)     | — (choix)       |

**Erreurs prévues des 7 publiés** (lot `update-published-questions`, un agent `pedagogy-expert` ; chaque erreur
parcourue sur les tirages, jamais une qui égale la bonne réponse, sinon gardée par un `{{if}}` ; seules les
`expectedErrors` et leurs specs changent, contrôlé par script). Pistes, trois par case :

| Modèle     | Cases      | Erreurs prévues (pistes)                                                                                                                                 |
| ---------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fc2ea212` | v0 à v3    | v0 : a eᵃ (− ∫ oublié), (a + 1)eᵃ − 1 (signe), (a − 1)eᵃ (F(0) oublié) ; v1 : e, 0, 2e − 1 ; v2 : e²/2, e²/4, (3e² − 1)/4 ; v3 : −2/e, 2/e − 1, −1/e     |
| `e68152f7` | v0 à v2    | v0 : kp + q (m oublié), p + mq (k oublié), k(p + q) ; v1 : t + p, p − t, t ; v2 : kp + c (c × (b − a) oublié), k(p + c), kp + cb                         |
| `fafe2d94` | v0 à v2    | v0 : e/n, e, 1/(n + 1) ; v1 : b², b, (b + 1)²/2 ; v2 : 1/3 (∫x² seule), 4/3 (signe), 0                                                                   |
| `6035aa61` | v0, v2, v3 | v0 : 1/k, 1, k ; v2 : signe de la relation, facteur (n + 1) oublié, indice décalé ; v3 : signe (ln 2 − 1), J₀ ajouté au lieu de retranché, indice décalé |
| `c9cd3e4e` | v0         | somme à gauche, somme à droite, s sans × h                                                                                                               |
| `22f0fe4b` | v1 à v3    | v1 : a²/n, a/n, a³ ; v2 : 10ᵖ, a² × 10ᵖ, a³ × 10ᵖ⁻¹ ; v3 : a³, a²/3, a³/2                                                                                |
| `a4fab858` | v1 à v3    | v1 : N, N − 1 ; v2 : 0, 1/N ; v3 : 0, +∞ (deux erreurs seulement : peu d'erreurs d'élèves vraisemblables sur ces cases)                                  |

### Réponse de David (2026-12-15)

« oui » : phase 0 validée (validation 3).

## Lot écrit (2026-12-15)

- **4 neufs** : `docs/wip/questions/series-tspe-integrales.py` → `scripts/questions/tspe-series-integrales/`.
  `question:specs --file` 4/4 (code 0) ; `create-questions` en simulation contre la prod : 4 à créer, 0 refus. Essai
  local : 4 brouillons créés sur une copie (ids locaux hors du dépôt) ; aperçus admin de N1, N3, N4 : rendu juste, 0
  erreur de console.
- **Erreurs des 7 publiés** (agent `pedagogy-expert`) : `…-erreurs.py` → `scripts/questions/tspe-series-integrales-erreurs/`,
  instantané `…-publies/`, lot `integrales-erreurs-tspe` dans `update-published-questions.ts`. Seuls `expectedErrors`
  et des specs ajoutées changent (contrôle par script) ; 7 `question:specs` en code 0 ; simulation : 7 cibles, preuves
  rouges sur la prod = exactement les specs ajoutées. Toutes les cases balayées sur tous les tirages, aucune erreur
  égale à la bonne réponse. Écarts avec la phase 0 : `e68152f7` v2, « kp + c » devient « k(p + c) » quand b − a = 1
  (`{{if}}` dans la réponse et le message) ; `6035aa61` v2 « indice décalé » = multiplier par n au lieu de n + 1 ;
  `fafe2d94` v1 « (b + 1)²/2 » gardée (b + b²/2 vaut b² si b = 2). Gardes `{{if}}` : 11, chacune repliée sur une
  erreur antérieure active. `a4fab858` : deux erreurs par case, comme validé.
- **Fichier des séries** : générateur `docs/wip/questions/series-tspe-integrales-fichier.py` (attend les ids de prod
  des neufs). Essai local (copie aux ids locaux, `--modeles-par-titre`, vrai modèle de chapitre `4ecf0a50` présent en
  local, chapitre d'essai `f06f4448` dans la classe locale de Tle spé) : 36 séries enregistrées, rattachées, publiées ;
  relance sans écriture ; page du prof (`--ordi`) : parties, groupes, bilans en fin de partie, Préparation, 0 erreur.
- Piège relevé : dans une erreur prévue, `2e-1` est lu `2 × 10⁻¹` ; écrire `-1+2e`.
- 2026-12-15 : PR #4112 ouverte ; `create-questions --publier` (David) : 4 brouillons créés en prod, ids écrits dans
  les fichiers et commités ; `migration-rangement.ts` : migration `20261215052034` (TSPE-480, 484, 488, 491),
  `migrations-rangement-tags.test.ts` vert.
- 2026-12-15 : #4112 mergée ; `migration list --linked` : seule `20261215052034` en attente ; `db:migrate` refusé
  à Claude (écriture en prod), demandé à David.
- 2026-12-15 : `db:migrate` (autorisé par David) : `20261215052034` appliquée ; vérifié en prod : 4 brouillons sur
  leur nœud, un point chacun (TSPE-480, 484, 488, 491).
- 2026-12-15 : `update-published-questions --lot integrales-erreurs-tspe --publier` (David) : 7 cibles, 7 modifiées,
  relues conformes. Brouillons T_SPE en prod : seulement les 4 du chantier.
- 2026-12-15 : relecture des 4 brouillons validée par David, aucun verdict « À revoir » ; `publier-lot --publier`
  (David) : 4/4 publiés. Fichier des séries généré avec les ids de prod, simulation : 36 prêtes ;
  `creer-series-chapitre --publier` (David) : 36 enregistrées, 36 rattachées, 0 publication (0 chapitre lié).
