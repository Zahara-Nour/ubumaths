# Chantier `series-seconde-equations` — séries « Je vérifie que j'ai compris », Équations et inéquations (2de)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4082. Chantier clos._

- **État** : clos ; 20 séries en prod (#4078) ; Préparation « produit nul et x² = a » du Second degré de 1re spé
  ouverte par C5 et C6 (#4082) · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** :
  modèle de chapitre en `draft`, lié à aucune classe · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver toutes les solutions : équations et inéquations »**,
  `4b91988c-8224-46e6-9072-4cc6b6d30bb3`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 17 points reliés (ADR 0055) : logique 2-213, 409, 410 ; inégalités 2-263, 424 ; ax + b = 0 2-265 ; ax + b > 0 2-266 ;
  produit nul 2-267 ; modéliser par une inéquation 2-278 ; équations 2-279, 429, 430 ; inéquations 2-280, 431, 432 ;
  x² = a 2-281 ; **approfondissement** 2-286 (moyennes géométrique et arithmétique).
- BO (Algèbre) : la démonstration (√(ab) = √a √b) et l'exemple d'algorithme (première puissance) sont au ch. 4 ;
  rien pour ce chapitre. L'équation quotient et le signe de A·B, A/B vont au ch. 12.

## Inventaire (prod, publiés, 2026-12-14)

40 modèles lus variation par variation (export dans le scratchpad) : 2de, collège (5e à 3e), 1re spé. **Chaque point a
au moins un modèle publié de 2de.** **Aucun Cours** d'équations ni d'inégalités (2de ni collège), **aucune Méthode**.
Laissés : 17ebe187 (systèmes → ch. 11), 9ed8c72e (équation quotient → ch. 12), e5205176 (1re spé), les Cours
réciproque / contraposée (9aec6ec0, 83bf3884, ch. 3), les modèles de 5e-4e à trou (« Compléter une multiplication… »),
1cd9dc60 et d4668b2d (5e), 5e2db3d1 (4e, sans erreurs prévues), 2ab49a6f (3e, sans erreurs prévues), 24aff7b0 et
06601c87 (3e, déjà en Préparation du ch. 1).

Deux modèles retenus **sans point** : 7560468d (« Ces nombres sont-ils solutions ? ») et 911fab6d (« Raisonner sans
tout résoudre ») ; la page le signale. Proposition : les relier à 2-265 et 2-279 avec la migration de rangement du lot.

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `58984eff`
(v0, v1), `4563f7c5` (v0 à v2), `e8ce1278` (v0, v1), `834c734f` (v0, v1, v2, v3, v5), `bb3b8e76` (v0 à v6),
`ac9579d6` (v0 à v6), `57585d68` (v0, v1, deux cases), `d15b096f` (v1, v2, deux cases), `29d74cf6` (v0, v1),
`cf796fab` (v0, v1), `75439740` (v0, v1), `bb5fa6ef` (v0 à v4), `ab668c94` (v0, v1, case 2), `ea999fe0` (v0, v2) :
**14 à compléter**. Préparation : variations choisies pour leurs erreurs prévues.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-seconde-equations-composition.py`](../../wip/questions/series-seconde-equations-composition.py)
(19 séries + 1 de Préparation, 113 questions comptées par script, modèles × quantité, variations, à écrire, notes,
questions). Page à cocher, composition en tête puis une fiche par modèle publié :
https://claude.ai/artifact/LdHFidJh1N5Kbnhb1tBPac (capacité `db`, page de `page-a-cocher.ts` sur 25 modèles, intro
écrite par un script jetable du scratchpad).

| Partie                    | Groupe                              | Notion                          | Types                                       |
| ------------------------- | ----------------------------------- | ------------------------------- | ------------------------------------------- |
| Équations                 | Équations du premier degré          | Équations : premier degré       | Cours · Méthodes · Applications · Problèmes |
| Équations                 | Implication et équivalence          | Implication et équivalence      | Cours · Applications                        |
| Équations                 | Produit nul et équation x² = a      | Équations : produit et quotient | Cours · Méthodes · Applications             |
| Équations                 | —                                   | Algèbre                         | Bilan (18)                                  |
| Inégalités et inéquations | Règles de calcul sur les inégalités | règles de calcul                | Cours · Méthodes · Applications             |
| Inégalités et inéquations | Inéquations du premier degré        | Inéquations : premier degré     | Cours · Méthodes · Applications · Problèmes |
| Inégalités et inéquations | —                                   | Algèbre                         | Bilan (13)                                  |
| Inégalités et inéquations | Pour aller plus loin                | Inégalités                      | Problèmes (hors bilan)                      |

Pas de Démonstrations ni d'Algorithmes : le BO n'en donne aucun pour ce chapitre.

**14 modèles à écrire** : 5 cartes (premier degré ; implication et équivalence ; produit nul et x² = a ; règles sur les
inégalités ; inéquations), 5 vrai/faux (un par groupe de Cours), 4 Méthodes (première étape d'une équation ; comment
résoudre selon la forme ; comment encadrer ; étape et sens d'une inéquation). Préparation : « Équations du premier
degré (4e, 3e) » (6 questions).

### Questions posées à David

Réponse de David (2026-12-14) : « je valide » : **1. oui** (`niveauxAcceptes: ["3"]`) ; **2. oui** (bilan de la
partie 1 sous « Algèbre ») ; **3. oui** (`niveauxPreparation: ["4", "3"]`).

1. Emprunter bf8a9d2d (« Résoudre un problème par une équation », 4e-3e) : v2, v3 en Problèmes du premier degré, v0, v1
   en Préparation ; `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Groupe « Implication et équivalence » dans la partie Équations, bilan de la partie sous « Algèbre » bien que ce groupe
   soit sous « Logique » (aucun ancêtre commun) ? Recommandation : oui (même choix qu'au ch. 1).
3. Préparation : une série, `niveauxPreparation: ["4", "3"]` ? Recommandation : oui.

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `grades: ['2']`, un point chacun (le point impose le niveau). Titres sur la règle des Cours de 2de
(« Cours : …, vrai ou faux », « Méthode : … »), aucun déjà en prod (vérifié le 2026-12-14). Cartes, vrai/faux et choix
simples : pas d'erreur prévue (cases écrites par l'auteur, outil n° 124) ; le piège de chaque option va dans la
correction. Le contenu de chaque modèle est celui de la composition validée
([fichier](../../wip/questions/series-seconde-equations-composition.py)).

| N   | Série                          | Titre proposé                                                      | Forme                | Point |
| --- | ------------------------------ | ------------------------------------------------------------------ | -------------------- | ----- |
| C1  | Premier degré · Cours          | Cours : équations du premier degré                                 | carte                | 2-265 |
| C2  | Premier degré · Cours          | Cours : équations du premier degré, vrai ou faux                   | vrai/faux, 5 var.    | 2-265 |
| M1  | Premier degré · Méthodes       | Méthode : équation du premier degré, quelle première étape ?       | choix simple, 5 var. | 2-279 |
| C3  | Implication · Cours            | Cours : implication et équivalence                                 | carte                | 2-409 |
| C4  | Implication · Cours            | Cours : implication et équivalence, vrai ou faux                   | vrai/faux, 5 var.    | 2-410 |
| C5  | Produit nul, x² = a · Cours    | Cours : équation produit nul et équation x² = a                    | carte                | 2-281 |
| C6  | Produit nul, x² = a · Cours    | Cours : équation produit nul et équation x² = a, vrai ou faux      | vrai/faux, 5 var.    | 2-267 |
| M2  | Produit nul, x² = a · Méthodes | Méthode : quelle équation, quelle démarche ?                       | choix simple, 6 var. | 2-267 |
| C7  | Règles inégalités · Cours      | Cours : règles de calcul sur les inégalités                        | carte                | 2-263 |
| C8  | Règles inégalités · Cours      | Cours : règles de calcul sur les inégalités, vrai ou faux          | vrai/faux, 5 var.    | 2-424 |
| M3  | Règles inégalités · Méthodes   | Méthode : comment encadrer une expression ?                        | choix simple, 5 var. | 2-424 |
| C9  | Inéquations · Cours            | Cours : inéquations du premier degré                               | carte                | 2-280 |
| C10 | Inéquations · Cours            | Cours : inéquations du premier degré, vrai ou faux                 | vrai/faux, 5 var.    | 2-266 |
| M4  | Inéquations · Méthodes         | Méthode : inéquation du premier degré, quelle étape et quel sens ? | choix simple, 5 var. | 2-280 |

Point unique des cartes qui couvrent deux points : C3 → 2-409 (2-213 a ses Applications), C5 → 2-281 (C6 et M2 sur
2-267), C7 → 2-263 (C8 et M3 sur 2-424), C9 → 2-280 (C10 sur 2-266).

**Erreurs prévues de 14 modèles publiés** (tous `['2']`) repris dans les séries (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David) : trois par case à écriture, vérifiées sur les tirages
(aucune qui coïncide avec la bonne réponse) ; un avertissement gardé seulement avec sa raison écrite ici. Pistes, à
fixer à la lecture des cases :

| Modèle   | Titre                                   | Variations      | Pistes d'erreurs                                                          |
| -------- | --------------------------------------- | --------------- | ------------------------------------------------------------------------- |
| 58984eff | Résoudre une équation a + x = b         | v0, v1          | $b + a$ ; $a - b$ ; $-b - a$                                              |
| 4563f7c5 | Résoudre une équation ax = b            | v0 à v2         | $b - a$ ; $a/b$ ; $-b/a$                                                  |
| e8ce1278 | Résoudre une équation ax + b = 0        | v0, v1          | $b/a$ ; $-a/b$ ; $-b - a$                                                 |
| 834c734f | Résoudre une équation ax + b = cx + d   | v0 à v3, v5     | $x$ regroupés avec le mauvais signe ; constantes idem ; quotient inversé  |
| bb3b8e76 | Résoudre une équation produit nul       | v0 à v6         | signes des racines inversés ; $b/a$ au lieu de $-b/a$ ; racine 0 oubliée  |
| ac9579d6 | Résoudre une équation x² = a            | v0 à v6         | $\sqrt{a}$ seul ; $a/2$ ; $-\sqrt{a}$ oubliée après déplacement           |
| 57585d68 | Ajouter des inégalités                  | v0, v1          | bornes de $a - b$ non croisées ; bornes soustraites ; sens inversé        |
| d15b096f | Multiplier une inégalité par un réel    | v1, v2          | sens gardé avec $k < 0$ ; bornes non échangées                            |
| 29d74cf6 | Résoudre une inéquation a + x ⩾ b       | v0, v1          | $x \geqslant b + a$ ; sens changé ; crochet ouvert                        |
| cf796fab | Résoudre une inéquation ax ⩾ b          | v0, v1          | sens gardé avec $a < 0$ ; $b - a$ ; $a/b$                                 |
| 75439740 | Résoudre une inéquation ax + b > 0      | v0, v1          | $b/a$ ; sens gardé avec $a < 0$ ; crochet fermé                           |
| bb5fa6ef | Résoudre une inéquation ax + b ⩾ cx + d | v0 à v4         | sens gardé ; regroupement de signe faux ; quotient inversé                |
| ab668c94 | Mettre un problème en inéquation        | v0, v1 (case 2) | sens gardé ; quotient inversé ; inégalité stricte au lieu de large        |
| ea999fe0 | Démontrer que √(ab) ⩽ (a + b)/2         | v0, v2          | $(\sqrt a - \sqrt b)^2 = a - b$ ; $a + b - \sqrt{ab}$ ; $a^2 - 2ab + b^2$ |

**Migration de rangement** (la même PR) : 7560468d (« Ces nombres sont-ils solutions ? ») → 2-265 ; 911fab6d
(« Raisonner sans tout résoudre ») → 2-279, avec les 14 neufs. Question d'accès : aucune (modèles publiés, visibles
de tous ; seul leur rangement change).

## Journal

- 2026-12-14 : chapitre retrouvé, 17 points relevés, 40 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-14 : découpage et composition validés par David (« je valide »), avec les trois recommandations.
- 2026-12-14 : phase 0 du lot proposée (14 neufs, 14 publiés à compléter, 2 modèles à ranger).
- 2026-12-14 : phase 0 du lot validée par David (« je valide ») ; worktree ouvert.
- 2026-12-14 : lot écrit. **14 neufs** (`docs/wip/questions/series-seconde-equations.py` →
  `scripts/questions/2-series-equations/`) : specs vertes (164), aucun avertissement ; simulation contre la prod : 14 à
  créer, aucun titre en base ; essai en base locale (copie) : 14 brouillons, aperçu admin de C9 et M3 vu sur iPhone
  (`pnpm voir`), 0 erreur de console. **14 publiés** (`docs/wip/questions/series-seconde-equations-publies.py` →
  `scripts/questions/2-series-equations-publies/`, lot `series-2de-equations`) : 124 erreurs prévues, specs vertes ;
  simulation : 14 cibles, 134 preuves rouges, aucun refus ; seuls `expectedErrors` et des specs changent. 26 erreurs
  retirées pour collision (mesurée sur 1 500 tirages par variation ; liste dans le générateur). Avertissement gardé :
  `834c734f` v4 (équation à quotients), hors des variations retenues dans les séries.
- 2026-12-14 : #4062 mergée (CI verte). Worktree de rangement ouvert
  (`ubumaths-wt-series-seconde-equations-rangement`, branche `feat/series-seconde-equations-rangement`), qui reçoit les
  ids. Écritures en prod, par David :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-equations-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-seconde-equations-rangement/scripts/questions/2-series-equations --publier
pnpm tsx scripts/update-published-questions.ts --lot series-2de-equations --publier
```

- 2026-12-14 : 14 brouillons créés en prod par David, ids commités. Erreurs prévues écrites par David
  (`update-published-questions`) : 14/14 modifiés, 130 erreurs en prod (124 du lot + 6 déjà sur `ab668c94` v2, v3).
- 2026-12-14 : **écart à la phase 0** : `migration-rangement.ts` ne pose sur un modèle déjà rangé qu'un point de son
  nœud ou de sa notion ; 911fab6d est sur « ax + b = c », 7560468d sur la notion « Équations : premier degré » (points
  2-429, 2-430 seulement). Décision de David (« je te suis », option 1) : 911fab6d → 2-265 (au lieu de 2-279), sans
  déplacement ; 7560468d déplacé sous « ax + b = c », 2-265, par migration écrite à la main.
  Migrations `20261214113816_questions_2de_series_equations_rangement_tags.sql` (outil : 14 neufs + tag de 911fab6d)
  et `20261214113828_questions_2de_equations_deplacer_ces_nombres_solutions.sql` (à la main, sur le modèle de
  l'Exponentielle) ; tests verts avec, 13 échecs sans ; `security-auditor` : aucun finding bloquant (non bloquants : garde de
  911fab6d sans statut ni nœud dans la migration générée, rollback de 113816 sans garde) ; gardes vérifiées contre
  l'état de la prod.
- 2026-12-14 : #4066 mergée (CI verte), worktree retiré. `migration list --linked` : seules
  `20261214113816` et `20261214113828` en attente. `db:migrate` demandé à David.
- 2026-12-14 : `db:migrate` par David : 113816 et 113828 appliquées (plus `20261214114035` de
  `series-6e-proportionnalite`, mergée entre-temps). Vérifié en prod : 14/14 rangés et tagués, 7560468d et 911fab6d sous
  « ax + b = c », 2-265. Relecture demandée à David.
- 2026-12-14 : relecture des 14 brouillons validée par David ; simulation `publier-lot` : 14 passent le contrôle.
- 2026-12-14 : 14 modèles publiés par David (`publier-lot --publier`, 14/14). Fichier des séries
  `scripts/series/chapitres/2-equations-inequations.json` écrit par `docs/wip/questions/series-seconde-equations-fichier.py`
  (20 séries dont 1 de Préparation, 113 questions). Simulation prod : 20 prêtes, 0 refus, 0 chapitre lié. Essai local
  (modèle de chapitre local, chapitre d'essai dans « Seconde Locale », 14 neufs publiés en local) : 20 enregistrées,
  rattachées, publiées ; relance : 0 écriture ; page prof (`pnpm voir --ordi`) : Préparation dans sa section, deux
  parties, groupes, bilans, rien en « Non classé », 0 erreur de console.
- 2026-12-14 : `creer-series-chapitre --publier` par David : 20 enregistrées, 20 rattachées, 0 publication (0 chapitre
  lié). Vérifié en prod : 20 rattachées au modèle, aucune sans notion ni partie, 1 en section Préparation. #4078 mergée
  (fichier avec ses ids, générateur ; un job de CI annulé, relancé). Préparations des niveaux suivants relues : la ligne
  « 1 · Second degré » de 1re spé (produit nul et x² = a, sans Cours de 2de) est comblée par C5 et C6 ; proposé à David.
- 2026-12-14 : David accepte l'ajout. `creer-series-chapitre --publier` sur `1_SPE-second-degre.json` par David :
  1 série complétée, rien d'autre écrit ; vérifié en prod (0d18da49 ×1, 3cf9da89 ×2 en tête). PR #4082. Ligne de 1re spé
  cochée. Rien à verser dans `docs/systeme/` ; aucun piège neuf pour le skill. Journal archivé.
