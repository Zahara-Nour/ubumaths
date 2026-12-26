# Chantier `series-seconde-variations` — séries « Je vérifie que j'ai compris », Variations et extrémums (2de)

## Reprendre ici

_Mis à jour le 2026-12-15, chantier clos._

- **État** : chantier clos ; 20 séries rattachées au modèle de chapitre (#4098) · **Prochaine action** : aucune ·
  **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe ;
  `e372112e` v2 (erreurs publiées qui valent parfois la réponse) · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Repérer un maximum : variations et extrémums »**, `c7424f00-a538-4254-a08b-74c2fdd5f73d`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 20 points reliés (ADR 0055) : variations 2-345, 473, 349, 351 ; extrémums 2-346, 350, 353 ; algorithmes 2-361
  (balayage, dichotomie), 2-362 (longueur d'une courbe), boucle `while` 2-413, 227 ; affines : m et p 2-347, 474 ;
  variations et signe 2-348, 352, **démonstration** 2-357 ; f(x) = k et f(x) < k 2-339, 455, 456, 457.
- BO : démonstrations du chapitre = variations des fonctions affines (les autres, carré, inverse, y = x et y = x², vont
  au ch. 10 avec l'approfondissement racine / carré).
- Rangement : « variations » et « extremums » sous « Généralités sur les fonctions » ; « coefficient directeur et
  ordonnée à l'origine », « variations et signe », « équations » sous « Fonctions affines » ; `while` sous
  « Algorithmique ».

## Inventaire (prod, publiés, 2026-12-14)

~110 modèles lus (nœuds du chapitre, fonctions affines du collège, généralités), 43 exportés et lus variation par
variation (scratchpad). **Aucun Cours ni aucune Méthode** de variations, d'extrémums ou de fonctions affines en 2de ;
au collège, des Cours de fonctions linéaires seulement. **Aucun problème d'optimisation** (2-353). Aucun modèle pour
2-351 (décrire les variations avec un outil numérique).

Écartés : 09f0c9ec et ae0ad163 (m et p sur 30 images fixes, remplacés par les droites tracées de 3e) ; 275cb665 et
4f887f53 sauf v6 (fonctions de référence, ch. 10) ; 936b7e76 (1re techno) ; ca26b9b6, 7defafb9 (Tle comp.) ;
bba95c2d, 0f673c27 (tableaux de signes, ch. 12) ; 1354f768 (droites, ch. 11).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `9e35f8ba`
(v0, v1), `7f82d15a` (v1), `39154ac5` (v0, v1), `e372112e` (v0, v1), `0d0e88f5` (v0, v1), `b9771108` (v0, v1),
`c64028b0` (v0 à v2), `6670b161` (v0, v1, case 2), `6fc38e87` (v0), `75fe996a` (v0 à v2), `d49de3f3` (v0 à v2),
`a55ad3b4` (v0, v1), `aeaff491` (v0, v1), `d01cf16b` (v0), `f34d0f5f` (v0), `3cacefc5` (v0) : **16 à compléter**
(`15ddcc75` v0 et `7d6cf480` v1 écartés par `variations`).

Alerte de la page à cocher : `b213f446` (3e, Préparation) dessine un point hors de la fenêtre sur un tirage (« B(2 ;
−6) ») ; à voir dans l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-seconde-variations-composition.py`](../../wip/questions/series-seconde-variations-composition.py)
(19 séries + 1 de Préparation, 110 + 6 questions comptées par script). Page à cocher, composition en tête puis une
fiche par modèle publié retenu (31) : https://claude.ai/artifact/G6sv8gnkGFMyrwYvrBN8C4

| Partie                  | Groupe                                           | Notion                                        | Types                                            |
| ----------------------- | ------------------------------------------------ | --------------------------------------------- | ------------------------------------------------ |
| Variations et extrémums | Sens de variation et tableau de variations       | variations                                    | Cours · Méthodes · Applications                  |
| Variations et extrémums | Extrémums                                        | extremums                                     | Cours · Méthodes · Applications · Problèmes      |
| Variations et extrémums | Approcher un maximum ou une longueur             | Généralités sur les fonctions                 | Algorithmes                                      |
| Variations et extrémums | —                                                | Généralités sur les fonctions                 | Bilan (14)                                       |
| Fonctions affines       | Coefficient directeur et ordonnée à l'origine    | coefficient directeur et ordonnée à l'origine | Cours · Méthodes · Applications                  |
| Fonctions affines       | Sens de variation et signe d'une fonction affine | variations et signe                           | Cours · Méthodes · Démonstrations · Applications |
| Fonctions affines       | Équations et inéquations f(x) = k                | équations                                     | Applications · Problèmes                         |
| Fonctions affines       | —                                                | Fonctions affines                             | Bilan (15)                                       |

**16 modèles à écrire** : 4 cartes (sens de variation ; maximum, minimum ; f(x) = mx + p ; variations et signe de
mx + p), 4 vrai/faux, 5 Méthodes (décrire les variations ; ranger les étapes du tableau de variations ; où chercher le
maximum ; trouver m ou p ; que regarder pour le sens et le signe), A1 (conjecturer les variations avec la
calculatrice, 2-351), A2 (m comme taux d'accroissement), P1 (problèmes d'optimisation, 2-353). Préparation :
« Fonctions affines (3e) » (6 questions).

### Questions posées à David

1. Emprunter cinq modèles de 3e (droites tracées : c64028b0, 0d0e88f5, b9771108, 51a8db37 ; expression : 9414e0a3)
   plutôt que les deux modèles de 2de à images fixes ; `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Préparation : une série « Fonctions affines (3e) », `niveauxPreparation: ["3"]` ? Recommandation : oui.
3. Dichotomie (« balayage, dichotomie » au BO) : écrire un modèle ? Recommandation : non (la dichotomie sert à
   approcher une solution de f(x) = 0 ; pour un maximum elle forcerait un procédé hors du cours).

**Réponse de David (2026-12-14)** : « oui » à la composition et aux trois recommandations : `niveauxAcceptes: ["3"]`,
Préparation « Fonctions affines (3e) » avec `niveauxPreparation: ["3"]`, pas de modèle de dichotomie.

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `grades: ['2']`, un point chacun (le point impose le niveau). Titres sur la règle des Cours de 2de
(« Cours : … », « Cours : …, vrai ou faux », « Méthode : … »), aucun déjà en prod (vérifié le 2026-12-14 ; voisins
seulement en 1re spé, Tle et cycle 3). Cartes, vrai/faux, choix simples et étapes à ranger : pas d'erreur prévue
(cases écrites par l'auteur, outil n° 124) ; le piège de chaque option va dans la correction. A1, A2 et P1 : trois
erreurs prévues par case d'écriture, vérifiées sur les tirages. Le contenu de chaque modèle est celui de la
composition validée ([fichier](../../wip/questions/series-seconde-variations-composition.py)).

| N   | Série                                | Titre proposé                                                          | Forme                | Point |
| --- | ------------------------------------ | ---------------------------------------------------------------------- | -------------------- | ----- |
| C1  | Sens de variation · Cours            | Cours : sens de variation d'une fonction                               | carte                | 2-345 |
| C2  | Sens de variation · Cours            | Cours : sens de variation, vrai ou faux                                | vrai/faux, 5 var.    | 2-473 |
| M1  | Sens de variation · Méthodes         | Méthode : comment décrire les variations ?                             | choix simple, 5 var. | 2-349 |
| M2  | Sens de variation · Méthodes         | Méthode : dresser un tableau de variations, ranger les étapes          | ranger, 2 var.       | 2-349 |
| A1  | Sens de variation · Applications     | Conjecturer les variations avec la calculatrice                        | saisie, 3 var.       | 2-351 |
| C3  | Extrémums · Cours                    | Cours : maximum et minimum d'une fonction                              | carte                | 2-346 |
| C4  | Extrémums · Cours                    | Cours : maximum et minimum, vrai ou faux                               | vrai/faux, 5 var.    | 2-346 |
| M3  | Extrémums · Méthodes                 | Méthode : où chercher le maximum ?                                     | choix simple, 5 var. | 2-350 |
| P1  | Extrémums · Problèmes                | Problème d'optimisation : lire un maximum                              | saisie, 4 var.       | 2-353 |
| C5  | Coefficient directeur · Cours        | Cours : fonction affine, coefficient directeur et ordonnée à l'origine | carte                | 2-347 |
| C6  | Coefficient directeur · Cours        | Cours : coefficient directeur et ordonnée à l'origine, vrai ou faux    | vrai/faux, 5 var.    | 2-474 |
| M4  | Coefficient directeur · Méthodes     | Méthode : comment trouver m ou p ?                                     | choix simple, 5 var. | 2-347 |
| A2  | Coefficient directeur · Applications | Coefficient directeur et taux d'accroissement                          | saisie, 3 var.       | 2-347 |
| C7  | Variations et signe · Cours          | Cours : variations et signe d'une fonction affine                      | carte                | 2-348 |
| C8  | Variations et signe · Cours          | Cours : variations et signe d'une fonction affine, vrai ou faux        | vrai/faux, 5 var.    | 2-352 |
| M5  | Variations et signe · Méthodes       | Méthode : fonction affine, que regarder pour le sens et le signe ?     | choix simple, 5 var. | 2-352 |

Point unique de la carte qui couvre deux points : C7 → 2-348 (C8 et M5 sur 2-352).

**Erreurs prévues de 16 modèles publiés** repris dans les séries (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David) : trois par case d'écriture, vérifiées sur les tirages par
script (aucune qui coïncide avec la bonne réponse) ; un avertissement gardé seulement avec sa raison écrite ici. Les
trois modèles de 3e (`c64028b0`, `0d0e88f5`, `b9771108`) gardent leurs niveaux : seules leurs erreurs prévues changent.
Pistes, à fixer à la lecture des cases :

| Modèle   | Titre                                                | Variations      | Pistes d'erreurs                                                                                                                              |
| -------- | ---------------------------------------------------- | --------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| 9e35f8ba | Lire un tableau de variations                        | v0, v1          | intervalle voisin ; intervalle écrit avec les images ; image lue à l'autre borne                                                              |
| 7f82d15a | Dresser le tableau de variations lu sur sa courbe    | v1              | flèches inversées ; images des sommets échangées ; si le tableau à compléter ne prend pas d'erreur prévue, avertissement gardé avec sa raison |
| 39154ac5 | Extremums lus sur une courbe                         | v0, v1          | abscisse donnée pour le maximum ; valeur donnée pour l'abscisse ; maximum et minimum échangés                                                 |
| e372112e | Maximum et minimum sur un intervalle                 | v0, v1          | maximum sur tout l'intervalle au lieu de la partie ; abscisse et valeur échangées ; sommet hors de l'intervalle                               |
| c64028b0 | Lire l'ordonnée à l'origine (3e)                     | v0 à v2         | abscisse à l'origine ; opposé ; coefficient directeur                                                                                         |
| 0d0e88f5 | Lire un coefficient directeur entier (3e)            | v0, v1          | opposé ; inverse ; ordonnée à l'origine                                                                                                       |
| b9771108 | Lire un coefficient directeur fractionnaire (3e)     | v0, v1          | quotient inversé ; opposé ; numérateur seul                                                                                                   |
| 6670b161 | Fonction affine : variations, signe et droite        | v0, v1 (case 2) | $p/m$ ; $-m/p$ ; $-p$                                                                                                                         |
| 6fc38e87 | Démontrer le sens de variation d'une fonction affine | v0              | $a - b$ ; $b + a$ ; $b - a + p$                                                                                                               |
| 75fe996a | Résoudre l'équation $f(x)=k$                         | v0 à v2         | image de $k$ au lieu de l'antécédent ; opposé ; lecture sur l'axe des abscisses                                                               |
| d49de3f3 | Résoudre f(x) = k (fonction affine)                  | v0 à v2         | $(k + p)/m$ ; $(k - p) \times m$ ; $k/m - p$                                                                                                  |
| a55ad3b4 | Résoudre graphiquement une inéquation f(x) < k       | v0, v1          | sens inversé ; crochet fermé au lieu d'ouvert (ou l'inverse) ; antécédent mal lu                                                              |
| aeaff491 | Résoudre f(x) < k (fonction affine)                  | v0, v1          | sens gardé avec $m < 0$ ; $(k + p)/m$ ; crochet                                                                                               |
| d01cf16b | Approcher un maximum par balayage, en Python         | v0              | valeur du maximum au lieu de l'abscisse ; un pas de trop ; un pas de moins                                                                    |
| f34d0f5f | Longueur approchée d'une portion de courbe           | v0              | $b - a$ (longueur horizontale) ; un seul segment ; somme sans la racine                                                                       |
| 3cacefc5 | Boucle non bornée (while)                            | v0              | $n$ décalé de 1 ; $s$ avec un terme de trop ; $s$ avec un terme de moins                                                                      |

**Pas de migration de déplacement** : aucun modèle du chapitre rangé sous un autre chapitre. La migration de
rangement de la PR du lot range les 16 neufs (question d'accès : aucune, seul le rangement de modèles change).

## Journal

- 2026-12-14 : chapitre retrouvé, 20 points relevés, 43 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-14 : composition et trois recommandations validées par David (« oui ») ; phase 0 du lot proposée (16 neufs,
  16 publiés à compléter).
- 2026-12-14 : phase 0 du lot validée par David (« oui ») ; worktree `../ubumaths-wt-series-seconde-variations`
  (branche `feat/series-seconde-variations`) ouvert ; lot en cours d'écriture.
- 2026-12-14 : lot écrit (deux agents `pedagogy-expert`, relus). **16 neufs**
  (`docs/wip/questions/series-seconde-variations.py` → `scripts/questions/2-series-variations/`) : specs vertes (A1 13,
  A2 18, P1 27, vrai/faux 10, choix 20, M2 6), aucun avertissement ; erreurs de A1, A2, P1 parcourues sur tous les
  tirages, aucune collision. Simulation prod : 16 à créer, aucun titre en base. Essai en base locale (copie) : 16
  brouillons ; aperçu admin de A1 et P1 sur petit téléphone (`pnpm voir --petit`) : décimaux à virgule, tableaux
  verticaux, 0 erreur de console. Corrigé à la relecture : P1 v3 (boîte) comptait faux l'encadrement juste
  1,5 ⩽ x ⩽ 2 ; consigne reformulée (« avec ce tableau seul, … entre lesquelles on est sûr que se trouve … »).
  **16 publiés** (`docs/wip/questions/series-seconde-variations-publies.py` →
  `scripts/questions/2-series-variations-publies/`, lot `series-2de-variations`) : 117 erreurs prévues, specs vertes ;
  simulation : 16 cibles, 117 preuves rouges, aucun refus ; seuls `expectedErrors`, des specs et 9 cases vides de
  `7f82d15a` v1 changent. 25 erreurs retirées pour collision (liste dans le générateur). **Écarts à la phase 0** :
  `7f82d15a` v1, les flèches d'un tableau n'acceptent pas d'erreur prévue (cases valeur seulement : 12 erreurs) ;
  `0d0e88f5` (1 par variation) et `c64028b0` v2 (1) sous trois, les autres erreurs y valent la réponse ; `6fc38e87`
  v0 : 4 erreurs. Hors périmètre, non touché : `e372112e` v2 a deux erreurs déjà publiées qui valent la réponse sur
  certains tirages. PR #4091.
- 2026-12-14 : #4091 mergée (conflit sur la liste des lots de `update-published-questions.ts` résolu en gardant tous les
  lots). Worktree de rangement `ubumaths-wt-series-seconde-variations-rangement`. Écritures en prod par David :
  `create-questions --publier` (16 brouillons créés, ids commités) ; `update-published-questions --lot
series-2de-variations --publier` (16/16 modifiés, relus conformes). Migration
  `20261214220930_questions_2de_series_variations_rangement_tags.sql` (outil) : test d'intégration vert avec, 5 échecs
  sans ; `security-auditor` : aucun finding bloquant (non bloquant : verrou bref du `DISABLE TRIGGER`, `lock_timeout`
  5 s). #4093 mergée. `migration list --linked` : seule 20261214220930 en attente ; `db:migrate` demandé à David.
- 2026-12-14 : `db:migrate` par David (20261214220930 seule). Vérifié en prod : 16/16 brouillons rangés et tagués sur
  leur point (phase 0). Aucun autre brouillon de 2de. Relecture demandée à David.
- 2026-12-14 : relecture des 16 brouillons validée par David (« je valide ») ; simulation `publier-lot` : 16 passent le
  contrôle ; 16/16 publiés par David (`publier-lot --publier`). Fichier des séries
  `scripts/series/chapitres/2-variations-extremums.json`, écrit par
  `docs/wip/questions/series-seconde-variations-fichier.py` (20 séries dont 1 de Préparation, 116 questions). Simulation
  prod : 20 prêtes, 0 refus, 0 chapitre lié. Essai local (vrai modèle de chapitre local, chapitre d'essai dans « Seconde
  Locale », 16 neufs publiés en local) : 20 enregistrées, rattachées, publiées ; relance : 0 écriture ; page prof
  (`pnpm voir --ordi`) : Préparation dans sa section, deux parties, groupes, bilans, « Non classé » vide, 0 erreur de
  console.
- 2026-12-14 : `creer-series-chapitre --publier` par David : 20 enregistrées, 20 rattachées, 0 publication (0 chapitre
  lié). Vérifié en prod : 20 rattachées au modèle, aucune sans notion ni partie, 1 en section Préparation. #4098 mergée.
  Préparations des niveaux suivants relues (1re spé, Tle spé, Tle comp.) : aucune ligne n'attend ces Cours. Rien à
  verser dans `docs/systeme/` ; aucun piège neuf pour le skill. Journal archivé.
- 2026-12-15 : `e372112e` v2 inscrit au registre des écarts (L195), à la demande de David.
