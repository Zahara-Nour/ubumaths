# Chantier `series-3e-calcul-litteral` — séries « Je vérifie que j'ai compris », Développer et factoriser (3e)

## Reprendre ici

_Mis à jour le 2026-12-13 : chantier clos._

- **État** : clos. 21 modèles neufs publiés, 10 publiés complétés (erreurs prévues) ; 21 séries (18 du bloc + 3 de
  Préparation) enregistrées et rattachées au modèle de chapitre en prod (0 chapitre de classe lié aujourd'hui) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Choisir la bonne écriture : développer et factoriser »**,
  `c2d943de-210c-49bc-9565-bb0b4ef21d4c`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 7 points reliés : **3-011** (opposé d'une expression, automatisme ; « opposé d'une expression »), **3-012**
  (simplifier produits et rapports ; « écriture simplifiée »), **3-013** (double distributivité ; « développement »),
  **3-054** (factoriser, facteur apparent ; « factorisation »), **3-016** et **3-058** (identités remarquables, développer
  et factoriser ; « identités remarquables »), **3-047** (variables, pensée informatique ; « variables et affectation »,
  branche Algorithmique). Les six premiers sous la notion « Calcul littéral » (`ce9818ba`), branche « Algèbre ».
- Automatismes du BO de 3e (pas des points) : nature d'une expression (somme / produit), développer et factoriser une
  expression simple, simplifier des expressions littérales. Prolongement : identité de Sophie Germain (question 1).

## Inventaire (prod, publiés, 2026-12-13)

21 modèles de 3e sur les 7 points, plus `77b82211` (réduire une somme, 3e sans point). Voisins lus variation par
variation : 4e (développer, factoriser, plus grand facteur commun, démontrer, pairs et impairs), 5e (somme ou produit,
réduire), 2de (opposé, forme adaptée, factoriser le second degré). Aucun modèle de cours, aucune Méthode, aucun modèle
des « rapports » de 3-012, aucun problème en contexte. Aucun modèle du chapitre rangé ailleurs.

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`) : `c32ebff9`, `843c3186`, `1703620c`,
`dcaabf69`, `18e2afca`, `32cf5766`, `a6a6c491`, `ff9bb2fb`, `bfbd40fc` (v1, case 2), `962da675` (v0, v1) → complétés
dans le lot. `93a5f7a9` et `77b82211` : seules les variations qui en ont sont retenues.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-calcul-litteral-composition.py`](../../wip/questions/series-3e-calcul-litteral-composition.py).
Page unique : https://claude.ai/artifact/KS8nocPp7hxsvZjiphDLzq (page de `page-a-cocher.ts` sur les 25 modèles
retenus, découpage et composition en tête).

| Partie                     | Groupe                                     | Notion                   | Types                           |
| -------------------------- | ------------------------------------------ | ------------------------ | ------------------------------- |
| Développer et factoriser   | Réduire une expression                     | Calcul littéral          | Cours · Applications            |
| Développer et factoriser   | Double distributivité                      | développement            | Cours · Méthodes · Applications |
| Développer et factoriser   | Factoriser                                 | factorisation            | Cours · Méthodes · Applications |
| Développer et factoriser   | —                                          | Calcul littéral          | Bilan                           |
| Identités remarquables     | Développer avec les identités remarquables | identités remarquables   | Cours · Méthodes · Applications |
| Identités remarquables     | Factoriser avec les identités remarquables | identités remarquables   | Méthodes · Applications         |
| Identités remarquables     | Calculer astucieusement                    | identités remarquables   | Problèmes                       |
| Identités remarquables     | —                                          | identités remarquables   | Bilan                           |
| Variables en programmation | —                                          | variables et affectation | Algorithmes                     |

17 séries du bloc ; **20 modèles à écrire** (`grades: ['3']`) : 3 cartes (développer, factoriser, identités), 5 Cours
(vrai/faux), 8 Méthodes, 1 Application (A1 : simplifier un quotient), 2 Problèmes (aire d'un carré agrandi, allée
autour d'une pelouse), 1 Algorithme (programme Scratch → expression). Préparation : « Somme ou produit ? » (3 q., 5e),
« Simple distributivité » (5 q., 4e), « Réduire une somme » (2 q., 5e).

### Questions posées à David

1. Une série « Pour aller plus loin » (Problèmes, partie 2, hors bilan) sur l'identité de Sophie Germain, 1 modèle
   guidé ? Recommandation : oui.
2. 3-047 dans une partie à part, « Variables en programmation », avec la seule série Algorithmes et sans bilan (un
   bilan ne contient pas d'algorithme) ? Recommandation : oui.
3. Préparation : trois séries, `niveauxPreparation: ["4", "5"]` ? Recommandation : oui.
4. « Calculer astucieusement · Problèmes » a 12 questions : la garder ainsi (ou la couper) ? Recommandation : la garder.

### Réponse de David (2026-12-13)

« Je valide », en réponse au message qui reprenait la page et les quatre recommandations : **1. oui** (série « Pour
aller plus loin », Sophie Germain, partie 2, hors bilan) ; **2. oui** (partie « Variables en programmation », seule
série Algorithmes, sans bilan) ; **3. oui** (Préparation en trois séries, `niveauxPreparation: ["4", "5"]`) ;
**4. oui** (« Calculer astucieusement · Problèmes » gardée à 12 questions).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

21 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle. Formes : cartes = modèles à part
(`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple** ou étapes à ranger, sans calcul ; cases =
expression ou nombre, **3 erreurs prévues par case** (vraies erreurs d'élèves, avec leur message), annoncées
ci-dessous. Chaque variation a un coup de pouce. Titres distincts des modèles de la prod. Question d'accès : personne
ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point : 3-011 → « opposé d'une
expression » ; 3-012 → « écriture simplifiée » ; 3-013 → « développement » ; 3-054 → « factorisation » ; 3-016, 3-058
→ « identités remarquables » ; 3-047 → « variables et affectation ».

**A. Réduire une expression**

1. C1 Vrai ou faux, 4 var. (3x × 2x = 6x faux ; 2x + 3x = 5x² faux ; x × x × x = x³ vrai ; 4x × (−2) = −8x vrai) — 3-012
2. C2 Vrai ou faux, 3 var. (−(5 − 4x) = −5 + 4x vrai ; −(x + 3) = −x + 3 faux ; l'opposé de 2x − 7 est −2x + 7 vrai) — 3-011
3. A1 Simplifier un quotient, case, 3 var. (12x²/(4x) → 3x ; 6ab/(9a) → 2b/3 ; 15x/(10x²) → 3/(2x)) ; erreurs : x
   gardé (3x²/x, 2ab/3a) ; coefficients soustraits (8x) ; quotient inversé (2x/3) — 3-012

**B. Double distributivité** (3-013)

1. C3 Carte « Développer » (produit → somme ; k(a + b) ; (a + b)(c + d) et ses quatre flèches ; un − devant un
   produit : garder des parenthèses).
2. C4 Vrai ou faux, 4 var. ((x + 2)(x + 3) = x² + 6 faux ; = x² + 5x + 6 vrai ; 4 produits vrai ;
   5 − (x + 1)(x + 2) = 5 − x² + 3x + 2 faux).
3. M1 Quels produits calculer pour (2x + 1)(x − 3) ? choix simple, 2 var.
4. M2 5 − (x + 2)(x − 1) : par quoi commencer ? choix simple.
5. M3 Développer et réduire 2x − (x + 3)(x − 1) : 4 étapes à ranger.

**C. Factoriser** (3-054)

1. C5 Carte « Factoriser » (somme → produit ; ka + kb = k(a + b) ; facteur parenthèse ; (x + 3)² = (x + 3)(x + 3) ;
   (x + 3) = (x + 3) × 1).
2. C6 Vrai ou faux, 3 var. (somme → produit vrai ; 3(x + 1) + x(x + 1) = (x + 1)(3 + x) vrai ; (x + 2)(x − 1) + 4 se
   factorise par (x + 2) faux).
3. M4 Quel est le facteur commun ? choix simple, 3 var. (pièges : x ; le facteur non commun ; le carré entier).
4. M5 Factoriser (x + 3)(2x − 1) − (x + 3)(x + 5) : 4 étapes à ranger.

**D. Identités remarquables, développer** (3-016)

1. C7 Carte « Les trois identités remarquables », dans les deux sens, figure du carré de côté a + b.
2. C8 Vrai ou faux, 4 var. ((a + b)² = a² + b² faux ; (x − 3)² = x² − 6x + 9 vrai ; (x + 5)(x − 5) = x² − 25 vrai ;
   (2x)² = 2x² faux).
3. M6 Quelle identité pour développer ? choix simple, 3 var. ((3x − 2)², (x + 7)(x − 7), (2x + 5)²).
4. P1 Aire d'un carré agrandi, case, 2 var. ((x + 3)² − x² = 6x + 9 ; x² − (x − 2)² = 4x − 4) ; erreurs : double
   produit oublié (9, ou 4) ; 3² non élevé (6x + 3) ; signe du dernier terme (4x + 4).

**E. Identités remarquables, factoriser** (3-058)

1. M7 Quelle identité pour factoriser ? choix simple, 3 var. (x² − 49 ; x² + 10x + 25 ; 9x² − 12x + 4).
2. M8 x² + 6x + 4 se factorise-t-il par une identité ? choix simple, 2 var. (réponse : non, le double produit ne
   convient pas).
3. P2 Allée autour d'une pelouse, 2 cases, 2 var. (aire (x + 4)² − x², forme factorisée 8(x + 2)) ; erreurs : 4x
   (une bande au lieu du tour) ; (x + 2)² − x² (largeur comptée une fois) ; x² + 16 ((a + b)² = a² + b²).
4. S1 Identité de Sophie Germain, guidée, 3 cases, 2 var. (x⁴ + 4, x⁴ + 64) : écrire (x² + 2)² − (2x)², puis
   factoriser ; erreurs : (x² + 2)² sans retrancher ; 4x² au lieu de (2x)² dans la forme ; facteurs mal ordonnés de
   signe. Série « Pour aller plus loin », Problèmes, hors bilan.

**F. Variables en programmation** (3-047)

1. G1 Programme Scratch → expression, 2 var. ((x + 3)² ; (x − 2)(x + 2)) : choix simple de l'expression (pièges :
   x² + 3 ; x + 3² ; x² + 9), puis case de la forme développée ; erreurs : x² + 9 ; x² + 3x + 9 ; x² − 4 pris pour
   x² + 4 (2e var.).

**G. Modèles publiés à compléter** (erreurs prévues, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David) : `c32ebff9` v0–v1 (signes non changés, un seul terme changé,
réduction oubliée) ; `843c3186` (seul le premier terme changé) ; `1703620c` v0–v3 (deux produits seulement, terme en x
non réduit, signe) ; `dcaabf69` v0–v4 (facteur commun répété, signe dans la différence, le « 1 » oublié) ;
`18e2afca` v0–v4 (double produit oublié, (ax)² = ax², signe du dernier terme) ; `32cf5766` et `a6a6c491` (a² + b²,
termes croisés laissés, ordre inversé) ; `ff9bb2fb` v0–v1 ((a − b)², signe des deux facteurs identique, b non
extrait de b²) ; `bfbd40fc` v1 case 2 ; `962da675` v0–v1 (valeurs lues dans l'ordre initial, frais oubliés).

## Lot écrit (2026-12-13)

- Générateurs : [`questions/series-3e-calcul-litteral.py`](../../wip/questions/series-3e-calcul-litteral.py) → 21 modèles dans
  `scripts/questions/3-series-calcul-litteral/` ; [`questions/series-3e-calcul-litteral-publies.py`](../../wip/questions/series-3e-calcul-litteral-publies.py)
  → les 10 publiés exportés de la prod dans `scripts/questions/3-series-calcul-litteral-publies/` (seuls
  `expectedErrors` et `testSpecs` changent, vérifié contre un nouvel export).
- `question:specs` : 31 importables, aucun avertissement « aucune erreur prévue ». Sonde des figures : 0 problème.
  Simulation contre la prod : 21 à créer, 0 homonyme ; `update-published-questions --lot calcul-litteral-erreurs-3` :
  10 cibles prêtes (preuves rouges sur le contenu actuel, attendues).
- Base locale : 21 brouillons ; aperçu admin (Chrome, 390 px) de A1, C7, G1, P2, S1, M3 : rendu correct, 0 erreur de
  console ; étiquettes de la figure de P2 déplacées (« x » sur le bord, « allée » hors du cadre).
- **Écarts à la phase 0** :
  - P1 : côté ajouté ou retiré tiré (2 à 6, 2 à 5) au lieu de 3 et 2 fixes ; erreurs : double produit oublié,
    nombre non élevé au carré (v0) ou signe du dernier terme (v1), facteur 2 oublié.
  - P2 : v1 = allée **intérieure** (x² − (x − 2w)², (a − b)²) ; largeur tirée ; erreurs de la 1re case : carré d'une
    somme (16), largeur comptée une fois, coins oubliés (8x, au lieu de « 4x ») ; 2e case (forme factorisée) : une
    seule erreur sûre, le second terme non divisé (8(x + 16)). `4(2x + 4)` est refusé en forme (« factorise le plus
    possible »).
  - S1 : la 2e case demande b = 2x dans (x² + 2)² − (b)², pas (2x)² ; erreurs : 4x², 4x, 2.
  - G1 : deux erreurs par case (x² + 9, x² + 3x + 9 ; x² + 4, x² − 4x + 4).
  - Publiés : « terme non réduit » et « termes croisés laissés » valent la bonne réponse (impossibles) → produit
    croisé oublié, « lettre × lettre = double » (1703620c), pris pour (a − b)² (32cf5766, a6a6c491) ; 1 ou 2 erreurs
    sûres seulement pour c32ebff9 v0, 843c3186, dcaabf69 v0, v2, v3, bfbd40fc, 962da675 (case a).
- **Commandes pour David, après le merge** (chemins absolus du worktree de rangement, ids écrits sur sa branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-3e-calcul-litteral-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-3e-calcul-litteral-rangement/scripts/questions/3-series-calcul-litteral --publier`
  puis, depuis le dépôt principal à jour : `pnpm tsx scripts/update-published-questions.ts --lot calcul-litteral-erreurs-3 --publier`.

## Journal

- 2026-12-13 : chapitre retrouvé, 7 points relevés, 37 modèles exportés et lus variation par variation (25 retenus,
  dont 6 de Préparation) ; découpage et composition publiés sur une seule page.
- 2026-12-13 : découpage, composition et les 4 recommandations validés (« je valide ») ; phase 0 du lot des 21
  modèles proposée.
- 2026-12-13 : phase 0 du lot validée (« je valide »), mise à jour des 10 modèles publiés comprise.
- 2026-12-13 : lot écrit (21 neufs, 10 publiés complétés), essai local, PR ouverte.
- 2026-12-13 : #4000 mergée. Worktree de rangement ouvert sur `origin/main`
  (`data/series-3e-calcul-litteral-rangement`). Création des brouillons et mise à jour des publiés demandées à David.
- 2026-12-13 : 21 brouillons créés en prod par David (A1 `9282919f` … S1 `59ab65d6`, ids dans les fichiers) ; 10 publiés
  mis à jour (`calcul-litteral-erreurs-3`, 10/10 relus conformes). Migration de rangement générée
  (`20261213140902_questions_3_series_calcul_litteral_rangement_tags.sql`) ; `migrations-rangement-tags.test.ts` vert
  avec (575 passés), rouge sans (5 échecs). `security-auditor` : aucun finding (corps identique à la migration de
  Thalès, prod lue : 21 brouillons sans nœud ni tag, nœuds et points résolus).
- 2026-12-13 : #4007 mergée ; `migration list --linked` : seule `20261213140902` en attente ; `db:migrate` demandé à
  David.
- 2026-12-13 : `db:migrate` passé par David. Vérifié en prod : 21 brouillons rangés et tagués (2 « écriture simplifiée »
  3-012, 1 « opposé » 3-011, 5 « développement » 3-013, 4 « factorisation » 3-054, 4 + 4 « identités remarquables »
  3-016 / 3-058, 1 « variables et affectation » 3-047). Relecture demandée.
- 2026-12-13 : relecture validée par David (« je valide »). `publier-lot` en simulation : 21 brouillons passent le
  contrôle ; `garde-niveaux-tags` : aucun niveau manquant. Publication demandée à David.
- 2026-12-13 : 21 modèles publiés par David (`publier-lot --publier`, 21/21 relus). Fichier des séries généré
  (`questions/series-3e-calcul-litteral-fichier.py`) : 18 séries du bloc + 3 de Préparation, 121 questions ; « Pour
  aller plus loin » (S1) en fin de partie 2, avant le bilan, hors bilan. Simulation en prod : 21 prêtes, 0 chapitre lié.
  Essai local (copie, modèle « Calcul littéral 3e (essai) » lié à un chapitre de « 3e (essai) », 21 brouillons locaux
  publiés, 6 modèles absents en local retirés de la copie) : 21 enregistrées, rattachées, publiées ; relance = 0
  écriture ; vu côté prof (`pnpm voir --compte prof`) : Préparation en tête, parties, groupes, bilans en fin de partie,
  0 erreur de console.
- 2026-12-13 : #4010 mergée (fichier des séries). Écriture en prod demandée à David.
- 2026-12-13 : écriture en prod par David : 21 séries enregistrées, 21 rattachées au modèle (vérifié en prod :
  21 séries liées, dont 2 bilans). Ids commités dans `scripts/series/chapitres/3-calcul-litteral.json`. Chantier clos,
  journal versé dans `docs/archive/wip/`.
