# Chantier `series-seconde-signe` — séries « Je vérifie que j'ai compris », Tableaux de signes (2de)

## Reprendre ici

_Mis à jour le 2026-12-16, chantier clos._

- **État** : clos. 13 modèles neufs publiés, 8 publiés complétés, 20 séries enregistrées et rattachées au modèle de
  chapitre (0 chapitre de classe lié : rien publié dans une classe) · **Prochaine action** : aucune ; ch. 13 par
  `/series-chapitre 2` · **En attente de David** : décider s'il ouvre la Préparation « Signe d'un produit » du Second
  degré de 1re spé par C1 et C2 · **Pièges** : aucun · **Worktree** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Résoudre en étudiant le signe : les tableaux de signes »**,
  `c68283e0-744f-4f6a-8db3-6f38ce7b080f`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 10 points reliés (ADR 0055) :
  - « tableau de signes » (`38aa84a9`, Algèbre › Inéquations : produit et quotient) : 2-268, 2-426 (signe de A·B,
    A/B), 2-330, 2-446 (tableau d'un produit, d'un quotient), 2-337, 2-449 (f(x) = 0), 2-450, 2-451 (f(x) > 0) ;
  - « équation quotient » (`401e157f`, Algèbre › Équations : produit et quotient) : 2-269 ;
  - « variations et signe » (`8e239f0a`, Fonctions › Fonctions affines) : 2-328 (signe d'une fonction affine).
- Ni démonstration ni algorithme dans ces points. Nœuds communs lus en base : « tableau de signes » + « équation
  quotient » → « Algèbre » (`600d983b`) ; avec « variations et signe » : **aucun** (Algèbre et Fonctions sont deux
  racines).

## Inventaire (prod, publiés, 2026-12-15)

Modèles des nœuds du chapitre et de leurs voisins (produit nul, inéquation produit / quotient : vides), titres
« signe » et « quotient », tous niveaux ; 27 exportés et lus variation par variation (scratchpad). **Aucun Cours ni
aucune Méthode** de tableau de signes ou d'équation quotient en 2de ; **aucun problème** en contexte. Les
Applications couvrent tous les points : 8 modèles « tableau de signes » de 2de (aucun encore dans une série de 2de),
9ed8c72e (équation quotient), 0f673c27 et bba95c2d (signe affine, laissés au ch. 12 par le ch. 8).

Écartés : 4cc21ccd, c7cdca01 « Signe d'une expression » (anciens, sans point) ; 0cecc7f2, 71c7933f, 23908ef7 (ch. 10) ; 9723b1e4 (ch. 2) ; 5397c20f, 33dffa7a, afe51ac4, 82e40d16 (1re). Modèles de 4e de la règle des signes →
Préparation.

Publiés retenus **sans erreur prévue** (`question:specs`, variations depuis 0) : `0f673c27` (v0, v1), `f0163416` (v0,
v1, v3 à v6), `9c7ab1c7` (v0, v1), `d80a7d42` (v0 à v2), `71174c9c` (v0 à v6), `284bc012` (v0, v1), `118c4696` (v0 à
v9), `9ed8c72e` (v0 à v5) : **8 à compléter**.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-signe-composition.py`](../../wip/questions/series-seconde-signe-composition.py)
(19 séries + 1 de Préparation, 88 + 4 items comptés par script, cartes comprises). Page à cocher :
https://claude.ai/artifact/VwAx9JkxeqRkUiVa452L34

| Partie                        | Groupe                           | Notion              | Types                               |
| ----------------------------- | -------------------------------- | ------------------- | ----------------------------------- |
| Étudier un signe              | Signe de mx + p                  | variations et signe | Cours · Applications                |
| Étudier un signe              | Signe d'un produit               | tableau de signes   | Cours · Méthodes · Applications     |
| Étudier un signe              | Signe d'un quotient              | tableau de signes   | Cours · Méthodes · Applications     |
| Étudier un signe              | —                                | (question 1)        | Bilan (13)                          |
| Résoudre en étudiant le signe | Équations et inéquations produit | tableau de signes   | Méthodes · Applications · Problèmes |
| Résoudre en étudiant le signe | Inéquations quotient             | tableau de signes   | Méthodes · Applications · Problèmes |
| Résoudre en étudiant le signe | Équation quotient                | équation quotient   | Cours · Méthodes · Applications     |
| Résoudre en étudiant le signe | —                                | Algèbre             | Bilan (14)                          |

**13 modèles à écrire** : 2 cartes (tableau de signes d'un produit, d'un quotient), 3 vrai/faux (produit, quotient,
équation quotient), 6 Méthodes (comment étudier un signe ; étapes du tableau d'un produit ; quotient : 0 ou double
barre ; lire les solutions ; étapes d'une inéquation quotient ; démarche d'une équation quotient), P1 (produit en
contexte), P2 (quotient en contexte). Préparation : « Règle des signes (4e) » (4 questions).

### Questions posées à David

1. Bilan de la partie 1 rangé sous « tableau de signes » (aucun nœud commun avec « variations et signe ») ?
   Recommandation : oui. Autre voie : une partie « Signe de mx + p » à part, avec un bilan de 4 questions.
2. Préparation « Règle des signes (4e) » (4bee24f9, 74a31e06, 4d13f5d6, ace89247), `niveauxPreparation: ["4"]` ?
   Recommandation : oui.
3. Groupe « Signe de mx + p » qui reprend du ch. 8 la carte a29a6928 et eacf071e v1, v4 ? Recommandation : oui.

**Réponse de David (2026-12-15)** : « oui » à la composition et aux trois recommandations : bilan 1 rangé sous
« tableau de signes » ; Préparation « Règle des signes (4e) », `niveauxPreparation: ["4"]` ; groupe « Signe de mx + p »
avec la carte a29a6928 et eacf071e v1, v4. Pas de `niveauxAcceptes` : 0f673c27 a le niveau `2`.

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

Tous `grades: ['2']`, un point chacun, **sur le nœud du modèle** (`node_id` des points lu en prod : 2-268, 426, 330,
446, 450, 451 sur « tableau de signes » ; 2-269 sur « équation quotient »). Titres vérifiés absents de la prod le
2026-12-15 (voisin : « Résoudre une équation quotient », publié). Consignes et énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou plutôt que question, consigne courte de la
liste fermée en `exerciseInstruction` ; ensembles de solutions en une case `S = ?` (`answerKind: 'intervalles'`).
Cartes, vrai/faux, choix simples et étapes à ranger : pas d'erreur prévue (cases écrites par l'auteur, outil n° 124),
le piège de chaque option dans la correction. P1 et P2 : trois erreurs prévues par case d'écriture, parcourues sur
tous les tirages (aucune ne vaut la réponse, deux erreurs d'une case jamais égales). Contenu : celui de la
composition validée.

| N   | Série                                        | Titre proposé                                                     | Forme                | Point | Nœud              |
| --- | -------------------------------------------- | ----------------------------------------------------------------- | -------------------- | ----- | ----------------- |
| C1  | Signe d'un produit · Cours                   | Cours : tableau de signes d'un produit                            | carte                | 2-330 | tableau de signes |
| C2  | Signe d'un produit · Cours                   | Cours : signe d'un produit, vrai ou faux                          | vrai/faux, 5 var.    | 2-268 | tableau de signes |
| M1  | Signe d'un produit · Méthodes                | Méthode : étudier le signe d'une expression, par quoi commencer ? | choix simple, 5 var. | 2-268 | tableau de signes |
| M2  | Signe d'un produit · Méthodes                | Méthode : tableau de signes d'un produit, les étapes              | ranger, 2 var.       | 2-330 | tableau de signes |
| C3  | Signe d'un quotient · Cours                  | Cours : tableau de signes d'un quotient                           | carte                | 2-446 | tableau de signes |
| C4  | Signe d'un quotient · Cours                  | Cours : signe d'un quotient, vrai ou faux                         | vrai/faux, 5 var.    | 2-426 | tableau de signes |
| M3  | Signe d'un quotient · Méthodes               | Méthode : tableau de signes d'un quotient, 0 ou double barre ?    | choix simple, 5 var. | 2-446 | tableau de signes |
| M4  | Équations et inéquations produit · Méthodes  | Méthode : lire les solutions dans un tableau de signes            | choix simple, 5 var. | 2-450 | tableau de signes |
| P1  | Équations et inéquations produit · Problèmes | Problème : quand un produit est-il positif ?                      | saisie, 3 var.       | 2-450 | tableau de signes |
| M5  | Inéquations quotient · Méthodes              | Méthode : inéquation quotient, les étapes                         | ranger, 2 var.       | 2-451 | tableau de signes |
| P2  | Inéquations quotient · Problèmes             | Problème : un quotient en situation                               | saisie, 3 var.       | 2-451 | tableau de signes |
| C5  | Équation quotient · Cours                    | Cours : équation quotient, vrai ou faux                           | vrai/faux, 5 var.    | 2-269 | équation quotient |
| M6  | Équation quotient · Méthodes                 | Méthode : équation quotient, quelle démarche ?                    | choix simple, 5 var. | 2-269 | équation quotient |

Erreurs prévues de P1 et P2 (case `S = ?` et cases de valeurs) : intervalle complémentaire (signe lu à l'envers) ;
bornes incluses au lieu d'exclues (ou l'inverse) ; un seul des deux intervalles ; valeur interdite incluse (P2).

**Erreurs prévues de 8 modèles publiés** (`export-question-templates.ts`, puis `update-published-questions.ts
--publier` lancé par David), confirmées par `question:specs` le 2026-12-15 (variations depuis 0). Trois par case
d'écriture, parcourues sur les tirages ; un avertissement gardé seulement avec sa raison écrite ici. Pistes :

| Modèle   | Variations      | Pistes d'erreurs                                                                                                              |
| -------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 0f673c27 | v0, v1          | valeur qui annule : b/a (signe) ; −a/b ; a/b                                                                                  |
| f0163416 | v0, v1, v3 à v6 | valeurs qui annulent les facteurs : signe opposé ; −a/b ; b/a (v6, lues sur les droites : l'ordonnée à l'origine)             |
| 9c7ab1c7 | v0, v1          | idem, numérateur et dénominateur                                                                                              |
| d80a7d42 | v0 à v2         | une seule des deux valeurs ; valeurs de signe opposé ; ℝ ou ∅ (ligne lue)                                                     |
| 71174c9c | v0 à v6         | intervalle complémentaire ; crochets inversés (stricte ↔ large) ; un seul intervalle ; v6 : point isolé oublié                |
| 284bc012 | v0, v1          | { valeur interdite } ; les deux valeurs ; ∅                                                                                   |
| 118c4696 | v0 à v9         | complémentaire ; valeur interdite fermée avec ⩾ / ⩽ ; un seul intervalle ; v9 : valeur interdite gardée                       |
| 9ed8c72e | v0 à v5         | valeur interdite de signe opposé ; solution qui égale la valeur interdite gardée ; a·b au lieu de a/b ; produit en croix faux |

Lot neuf dans `scripts/questions/2-series-signe/`, erreurs des publiés dans `scripts/questions/2-series-signe-publies/`
(générateurs Python sous `docs/wip/questions/`), dans le worktree `ubumaths-wt-series-seconde-signe`. Puis :
simulation, essai en base locale, brouillons créés en prod par David, migration de rangement, relecture dans
`/dev/modeles`, publication par David.

## Journal

- 2026-12-15 : chapitre retrouvé, 10 points relevés, 27 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-15 : composition validée par David (« oui » aux trois recommandations) ; phase 0 du lot proposée (13 neufs,
  8 publiés à compléter).
- 2026-12-15 : phase 0 validée par David (« oui ») ; worktree `../ubumaths-wt-series-seconde-signe` (branche
  `feat/series-seconde-signe`).
- 2026-12-15 : **13 neufs** (agent `pedagogy-expert`, `docs/wip/questions/series-seconde-signe.py` →
  `scripts/questions/2-series-signe/`) : 13 `question:specs` en code 0, aucun avertissement ; erreurs de P1, P2
  parcourues sur les 92 tirages (0 coïncidence avec la réponse ni entre erreurs) ; simulation prod : 13 à créer, 0
  refus. Écarts : pas d'`exerciseInstruction` (aucun énoncé n'est une formule seule) ; « valeur interdite incluse »
  seulement en P2 v2 (ailleurs hors du domaine), remplacée par « contexte oublié » ; M2 : l'élève qui place les 0
  avant les signes est jugé faux (à voir à la relecture). Essai local (copie) : 13 brouillons ; aperçus admin de C1,
  M4, P1 sur petit téléphone, 0 erreur de console ; verso de C1 : tableau dessiné, colonne +∞ en défilement sur
  iPhone SE.
- 2026-12-15 : **8 publiés** (agent `pedagogy-expert`, `docs/wip/questions/series-seconde-signe-publies.py` →
  `scripts/questions/2-series-signe-publies/`, lot `series-2de-signe`) : 148 erreurs prévues sur 50 cases, 176 specs,
  toutes vertes, plus aucun avertissement ; 456 000 tirages par le vrai juge, aucune erreur jugée juste ; doublons
  inertes (jamais la réponse) quand r = ±1 (16 à 18 %), 9ed8c72e v0 (18 %), f0163416 v6 (ordonnée à l'origine = ±r
  pour une pente ±1 : 58 %). Contrôle de diff : seuls `expectedErrors`, des `blanks` vides sur les 10 variations à
  tableau (sans eux, « Blank count mismatch ») et des specs ajoutées. Simulation : 8 cibles, aucun refus. Conflit
  avec `main` dans `update-published-questions.ts` résolu en gardant tous les lots, simulation rejouée.
- 2026-12-15 : #4173 mergée (CI verte). Worktree de rangement `ubumaths-wt-series-seconde-signe-rangement` ; simulation
  `create-questions` : 13 à créer. Commandes d'écriture en prod données à David.
- 2026-12-16 : David a lancé les deux écritures : 13 brouillons créés (draft, grades 2, ids écrits et commités) ; 8
  publiés modifiés (variations, testSpecs ; erreurs prévues relues en prod). Migration de rangement générée (13/13) :
  test d'intégration vert avec, 5 échecs sans.
- 2026-12-16 : `security-auditor` sans finding bloquant (identique à la migration des droites, aux données près).
  #4179 mergée (CI verte) ; `db push --dry-run` : seule cette migration part.
- 2026-12-16 : `db:migrate` lancé par David (seule cette migration) ; rangement vérifié en prod (13/13, bons points).
  Relecture demandée.
- 2026-12-16 : relecture validée par David (« je valide ») ; simulation `publier-lot` : 13 brouillons passent.
- 2026-12-16 : David publie les 13 neufs (`publier-lot --publier`, 13/13). Worktree
  `ubumaths-wt-series-seconde-signe-fichier`. Fichier des séries généré (`series-seconde-signe-fichier.py`) : 20 séries
  dont la Préparation, 92 items, comme la composition ; ids des 17 modèles existants (publiés) et des 4 nœuds lus en
  prod (« Algèbre » vérifié ancêtre commun du bilan 2). Simulation prod : 20 prêtes, 0 refus. Essai local sur une
  copie (a29a6928 et eacf071e absents en local, ôtés : 19 séries) : 13 neufs locaux publiés en SQL, chapitre
  « Tableaux de signes (essai) » dans « Seconde Locale », lié au vrai modèle, Préparation reliée par `source_id` ;
  19 enregistrées, rattachées, publiées ; relance : 0 écriture ; `pnpm voir` prof (ordi) : Préparation en section,
  deux parties, groupes, bilans en fin de partie, tableau du prof, 0 erreur de console.
- 2026-12-16 : David lance `creer-series-chapitre --publier` : 20 enregistrées, 20 rattachées, 0 publication (aucun
  chapitre lié). Relu en prod : 20 séries rattachées au modèle ; 19 typées avec notion et partie, la Préparation seule
  sans (voulu). Journal d'année : ch. 12 coché, ligne « Préparations à revoir » écrite. Ligne de 1re spé (ch. 1,
  Second degré, Préparation « Signe d'un produit », qui attend ses Cours de 2de) : C1 `cbee0276` et C2 `5c0ae49c` la
  comblent, signalée à David. Journal archivé.
