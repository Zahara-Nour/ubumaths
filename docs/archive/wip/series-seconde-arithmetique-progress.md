# Chantier `series-seconde-arithmetique` — séries « Je vérifie que j'ai compris », Multiples et diviseurs (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, après #3994. Chantier clos._

- **État** : 21 séries écrites en prod et rattachées au modèle de chapitre (ids dans
  `scripts/series/chapitres/2-multiples-et-diviseurs.json`) · **Prochaine action** : aucune (chapitre suivant :
  journal `seconde-progress.md`) · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en
  `draft`, lié à aucune classe ; bilan 1 sous « Arithmétique », validé par David · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Raisonner sur les entiers : multiples et diviseurs »**, `f7cfea35-469c-49f7-b233-4d374430abf6`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 21 points reliés (ADR 0055) : Arithmétique 2-235, 236, 418, 419, 237, 238 ; démonstrations 2-239, 240 ; exemples
  d'algorithme 2-241, 242 ; logique 2-208, 209, 211, 212, 214, 411, 215, 412, 216 ; instruction conditionnelle 2-221, 415.
- Arbre : Arithmétique › Divisibilité (multiples et diviseurs, pair ou impair, critères, division euclidienne) ;
  Fractions › simplification ; branche Logique (Proposition mathématique, Quantificateurs et négation, Implication et
  équivalence, Raisonnements) ; Variables et instructions › instructions conditionnelles.

## Inventaire (prod, publiés, 2026-12-13)

~50 modèles lus variation par variation (export dans le scratchpad) : 2de, 1re spé, collège. Chaque point du chapitre a
au moins un modèle publié. **Aucun modèle de Cours de 2de** sur les multiples, la parité, les propositions, les
quantificateurs, la réciproque et la contraposée ; **aucune Méthode**. Les fractions irréductibles n'ont de Cours et de
Méthodes qu'en 3e. `73bceb97` (nombre premier, décomposition) et `0bd51758` (PGCD, PPCM) n'ont pas de point.

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`), à compléter dans le lot :
`83082954`, `ae8fc470` (démonstrations), `76ada660`, `2806f748`, `5bd3323d` (Python), `53c55b4a` (problèmes),
`b0c57a57` (fraction irréductible), `6cd78094` (disjonction des cas).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-arithmetique-composition.py`](../../wip/questions/series-seconde-arithmetique-composition.py)
(20 séries + 1 de Préparation, modèles × quantité, à écrire, notes, écartés, questions). Page à cocher, une fiche par
série : https://claude.ai/artifact/5KRtAuX17a3JMh1KFVR1uq (capacité `db`, page brute de `page-a-cocher.ts` sur 34
modèles, regroupée par série par un script jetable du scratchpad).

| Partie                          | Groupe                              | Notion                      | Types                           |
| ------------------------------- | ----------------------------------- | --------------------------- | ------------------------------- |
| Multiples, diviseurs, fractions | Multiples et diviseurs              | multiples et diviseurs      | Cours · Méthodes · Applications |
| Multiples, diviseurs, fractions | Pair, impair                        | pair ou impair              | Cours · Applications            |
| Multiples, diviseurs, fractions | Fractions irréductibles             | simplification              | Cours · Méthodes · Applications |
| Multiples, diviseurs, fractions | Multiples et parité                 | Divisibilité                | Démonstrations                  |
| Multiples, diviseurs, fractions | Multiples en Python                 | multiples et diviseurs      | Algorithmes                     |
| Multiples, diviseurs, fractions | Problèmes sur les entiers           | Divisibilité                | Problèmes                       |
| Multiples, diviseurs, fractions | —                                   | Arithmétique                | Bilan (Q2)                      |
| Propositions et raisonnements   | Propositions                        | Proposition mathématique    | Cours                           |
| Propositions et raisonnements   | Pour tout, il existe, négation      | Quantificateurs et négation | Cours · Applications            |
| Propositions et raisonnements   | Réciproque et contraposée           | Implication et équivalence  | Cours · Applications            |
| Propositions et raisonnements   | Contre-exemple, disjonction des cas | Raisonnements               | Méthodes · Applications         |
| Propositions et raisonnements   | —                                   | Logique                     | Bilan                           |

20 séries, ~97 questions de l'existant (bilans compris) + les neufs, **11 modèles à écrire** : Cours (9 : 5 cartes —
multiples, parité, propositions, quantificateurs et négation, réciproque et contraposée — et 4 vrai/faux — multiples,
parité, quantificateurs, réciproque et contraposée), Méthodes (2 : prouver qu'un nombre est ou n'est pas un multiple ;
contre-exemple, exemple, disjonction des cas ou démonstration générale).
Préparation : « Multiples, diviseurs, critères de divisibilité » (5e, 3e), 5 questions.

### Questions posées à David

1. Emprunter des modèles de 3e (fractions irréductibles : `2e1902bf`, `37ffa268`, `cd02a2c3`, `f15363a0`,
   `c8b439d7` ; problèmes : `f4a88e1a`), `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Bilan de la partie 1 rangé sous « Arithmétique » (nœud commun à Divisibilité et à « simplification ») ?
   Recommandation : oui.
3. Série Algorithmes rangée sous « multiples et diviseurs », deux de ses modèles étant rangés sous « instructions
   conditionnelles » ? Recommandation : oui.
4. Préparation : une série du collège, `niveauxPreparation: ["5", "3"]` ? Recommandation : oui.
5. Implication (2-213, 409, 410) au chapitre 7, réciproque et contraposée (2-214, 411) ici : la carte rappelle « si P,
   alors Q ». Garder la répartition ? Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide », en réponse au message qui reprenait la composition et les cinq recommandations : **1. oui**
(`niveauxAcceptes: ["3"]`) ; **2. oui** (bilan de la partie 1 sous « Arithmétique ») ; **3. oui** (série Python sous
« multiples et diviseurs ») ; **4. oui** (`niveauxPreparation: ["5", "3"]`) ; **5. oui** (répartition gardée). Aucun
verdict dans la page à cocher : la validation porte sur toute la composition.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**11 modèles neufs**, en brouillon, `grades: ['2']`, un point de 2de par modèle. Formes : **Cours** = 5 cartes à
retourner (`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux ; **Méthodes** = choix **simple** de
la démarche, sans calcul. Aucun neuf n'a de case d'écriture : les erreurs prévues sont les **pièges** des choix (vrai/faux
et Méthodes), pas des messages de case. Chaque variation a un coup de pouce. Titres distincts des modèles de la prod.
Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du
point : 2-236, 2-418 → « multiples et diviseurs » ; 2-419 → « pair ou impair » ; 2-208 → « Proposition mathématique » ;
2-215, 2-412 → « Quantificateurs et négation » ; 2-214, 2-411 → « Implication et équivalence » ; 2-212 →
« Raisonnements ».

**A. Multiples et diviseurs · Cours**

1. C1 Carte « Multiples et diviseurs » : a multiple de b s'il existe un entier k tel que a = kb ; b diviseur de a,
   b divise a ; reste nul dans la division euclidienne ; ℕ et ℤ ; 0 multiple de tout entier ; diviseurs par paires
   (36 = 4 × 9). — 2-236
2. C2 Vrai ou faux, 6 var. : « 0 est un multiple de 7 » (vrai) ; « 1 divise tout entier » (vrai) ; « −12 est un
   multiple de 4 » (vrai) ; « si a est un multiple de b, alors b est un multiple de a » (faux) ; « 7 est un diviseur
   de 7 » (vrai) ; « 2,5 × 4 = 10, donc 10 est un multiple de 2,5 » (faux : k et b entiers). ×2 — 2-418

**B. Multiples et diviseurs · Méthodes**

1. M1 « Quelle démarche ? » choix simple, 4 var. : 6n + 15 multiple de 3 → factoriser par 3 ; 1 001 multiple de 7 ?
   → division euclidienne, reste nul ; 100 n'est pas un multiple de 7 → un reste non nul ; tous les diviseurs de 84
   → tester de 1 à 9 (10² > 84), par paires. Pièges : vérifier sur quelques valeurs de n ; tester jusqu'à 84 / 2 ;
   oublier le diviseur associé. ×3 — 2-236

**C. Pair, impair · Cours** (2-419)

1. C3 Carte « Pair, impair » : n = 2k, n = 2k + 1 ; de deux entiers consécutifs, l'un est pair ; pair + pair,
   impair + impair, pair × entier sont pairs.
2. C4 Vrai ou faux, 5 var. : somme de deux impairs impaire (faux) ; pair × entier pair (vrai) ; n(n + 1) toujours pair
   (vrai) ; 2k + 1 impair pour tout entier k (vrai) ; 3n toujours impair (faux). ×2

**D. Propositions · Cours** (2-208)

1. C5 Carte « Proposition mathématique » : phrase vraie ou fausse ; « 3x + 1 », « résoudre … » n'en sont pas ;
   variable (« soit n un entier ») ; « n est pair » ↔ « il existe un entier k tel que n = 2k ».

**E. Pour tout, il existe, négation · Cours**

1. C6 Carte « Pour tout, il existe, négation » : « pour tout » vraie pour chaque x, fausse dès un contre-exemple ;
   « il existe » vraie dès qu'un x convient ; négation de x > a : x ⩽ a ; de « n est pair » : « n est impair » ; de
   « pour tout x, P » : « il existe x tel que non P ». — 2-215
2. C7 Vrai ou faux, 4 var. : un contre-exemple suffit à prouver fausse une « pour tout » (vrai) ; la vérifier sur
   cinq exemples suffit à la prouver vraie (faux) ; un exemple suffit pour une « il existe » (vrai) ; négation de
   x < 3 : x > 3 (faux). ×2 — 2-412

**F. Réciproque et contraposée · Cours**

1. C8 Carte « Réciproque et contraposée » : « si P, alors Q » ; réciproque « si Q, alors P » ; contraposée « si non Q,
   alors non P » ; implication et contraposée vraies ou fausses ensemble ; réciproque d'une vraie parfois fausse
   (multiple de 4 ⇒ pair). — 2-214
2. C9 Vrai ou faux, 4 var. : réciproque d'une implication vraie toujours vraie (faux) ; implication et contraposée
   ensemble (vrai) ; contraposée de « si P, alors Q » = « si Q, alors P » (faux) ; réciproque de « multiple de 4 ⇒
   pair » vraie (faux). ×2 — 2-411

**G. Contre-exemple, disjonction des cas · Méthodes** (2-212)

1. M2 « Quelle démarche ? » choix simple, 4 var. : « pour tout réel x, x² ⩾ x » → un contre-exemple ; « pour tout
   entier n, n² + n est pair » → disjonction des cas ; « il existe n tel que n² = 2n » → un exemple ; « pour tout
   entier n, 2n + 1 est impair » → démonstration générale. Pièges : vérifier sur quelques valeurs ; chercher un
   contre-exemple à une proposition vraie. ×3

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, C4, M1 ; partie 2 → C7, C9, M2.

**Publiés à compléter (8)** : erreurs prévues sur leurs cases d'écriture (export, puis `update-published-questions.ts`
lancé par David). Les cases à choix ou à ranger n'en demandent pas.

- `83082954` (somme de deux multiples) : v0 y = am → ak (même entier), m (oubli de a), a + m ; v1 k + m → km,
  ak + am (pas factorisé), k + am.
- `ae8fc470` (carré d'un impair) : v0 4k → 2k (oubli du 2 de 2ab), k, 4k² ; v1 2k² + 2k → 4k² + 4k (pas divisé),
  2k² + 4k (un seul terme divisé), k² + k (divisé par 4).
- `76ada660` (multiple en Python) : v1 valeur de m en sortie (plus petit multiple de b ⩾ a) → a lui-même, le multiple
  d'avant (m − b), le quotient.
- `2806f748` (plus grand multiple ⩽ b) : v0 → m + a (un tour de trop), b, le quotient b // a.
- `5bd3323d` (instruction conditionnelle) : v0 → résultat de l'autre branche ; v1 → tarif de la tranche voisine
  (« < » lu « ⩽ » à 12 et 18 ans), tarif de la branche `else`.
- `53c55b4a` (problèmes) : v0 → l'entier du milieu (somme / 3), le plus grand ; v1 → le plus petit des deux, somme / 2
  (impair) ; v2 → un multiple de 2 seul, de 3 seul, dans l'intervalle.
- `b0c57a57` (fraction irréductible) : v0 → simplifiée par 2^u seul, par 3^v seul, fraction renversée ; v1 → simplifiée
  par r seul, par s seul, renversée.
- `6cd78094` (disjonction des cas) : v1 (2k + 1)(k + 1) → (2k + 1)(2k + 2) (pas divisé), (k + 1)(2k + 2), (2k + 1)(k + 2).

**Écarts à la composition validée**, corrigés ici : M1 disait « tester jusqu'à 9 (9² > 84) » ; or 9² = 81 < 84, c'est
10² > 84 qui arrête. Le bilan de la partie 2 annonçait « trois vrai/faux » neufs : il n'y en a que deux (C7, C9), les
deux autres (C2, C4) sont en partie 1 → bilan 2 ≈ 12 questions.

## Journal

- 2026-12-13 : chapitre retrouvé, 21 points relevés, ~50 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-13 : découpage et composition validés par David (« je valide »).
- 2026-12-13 : 8 publiés à compléter réexportés et lus case par case ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 du lot validée (« oui »).
- 2026-12-13 : lot écrit. **11 neufs** ([`questions/series-seconde-arithmetique.py`](../../wip/questions/series-seconde-arithmetique.py)
  → `scripts/questions/2-series-arithmetique/`) : specs vertes (70 specs), simulation contre la prod : 11 à créer,
  0 homonyme ; essai en base locale : 11 brouillons, aperçu admin de C1 et M1 vu à 390 px (Chrome), 0 erreur de
  console ; ids locaux retirés des fichiers. `\dots` refusé par `question:specs` (MathLive) → `\ldots`.
  **8 publiés** ([`questions/series-seconde-arithmetique-publies.py`](../../wip/questions/series-seconde-arithmetique-publies.py)
  → `scripts/questions/2-series-arithmetique-publies/`, lot `series-2de-arithmetique` de
  `update-published-questions.ts`) : 31 erreurs prévues, specs vertes, simulation : 8 cibles. Écarts à la phase 0 :
  `b0c57a57` n'a que « fraction renversée » (une fraction simplifiée à moitié a la **même valeur**, le juge ne la
  voit pas comme une erreur prévue) ; `5bd3323d` v0 : la seule mauvaise branche ; v1 : « < lu ⩽ » et le bloc
  `else` (« premier bloc pris » tombait sur la même valeur que « < lu ⩽ ») ; `53c55b4a` et `6cd78094` : deux par
  case (pas de troisième erreur réelle) ; messages de `ae8fc470` et `6cd78094` écrits sous leur forme réécrite
  (`$2 k + 2$`).
- 2026-12-13 : #3963 mergé (CI relancée une fois : conteneur Supabase du runner pas démarré, sans lien avec la PR) ;
  worktree de rangement ouvert.
- 2026-12-13 : 11 brouillons créés en prod par David (C1 `5e7c28a2` … M2 `8f161127`, ids dans les fichiers ; dépôt
  principal propre). Migration de rangement générée (`20261213095016_…_rangement_tags.sql`). Écart à la phase 0 : les
  points 2-215, 2-412 sont sur « Quantificateurs et négation > pour tout, il existe » et 2-212 sur « Raisonnements >
  contre-exemple », un cran plus bas que la notion de la série ; C6, C7 et M2 y sont rangés (refus de
  `migration-rangement.ts` sinon). `migrations-rangement-tags.test.ts` vert avec (555 passés), rouge sans (5 échecs).
- 2026-12-13 : `security-auditor` : rien de bloquant (corps identique à la sœur de Thalès de 3e hormis le compte de la
  garde, additive, aucun accès élargi, `updated_at` préservé, rollback en commentaire, 11 brouillons sans nœud ni tag
  en prod).
- 2026-12-13 : #3974 mergée (rangement) ; `db:migrate` demandé à David.
- 2026-12-13 : `update-published-questions --lot series-2de-arithmetique --publier` lancé par David : 8 publiés
  modifiés (variations, testSpecs), relus conformes.
- 2026-12-13 : `db:migrate` de David : « up to date » (migration déjà poussée par une autre session) ; prod lue :
  les 11 brouillons ont leur nœud et leur point. Relecture demandée à David.
- 2026-12-13 : relecture validée par David (« je valide ») ; `publier-lot` en simulation : 11 brouillons passent.
- 2026-12-13 : `publier-lot --publier` lancé par David : 11/11 publiés (statut relu en base).
- 2026-12-13 : fichier des séries (21) généré depuis la composition et les ids lus en prod (45 modèles, tous
  publiés) ; neufs en tête de leurs séries, dans les bilans à côté de leur groupe. Simulation prod : 21 prêtes, 0 refus,
  0 chapitre lié. Essai local (modèle « Multiples et diviseurs 2de (essai) » `2a417000…`, classe Seconde Locale ; 18
  modèles retrouvés par leur titre, 13 brouillons locaux publiés ; `source_id` de la section Préparation posé à la
  main) : 21 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof (ordi, Chrome) : Préparation,
  deux parties, groupes, bilans en fin de partie, 0 erreur de console. **Écart** : « simplification » est sous
  « Nombres et calculs › Fractions : sens et écritures », pas sous « Arithmétique » : le bilan 1 n'a pas de nœud
  commun ; gardé sous « Arithmétique » (validé, 13 questions sur 19 y sont) en attendant l'avis de David.
- 2026-12-13 : 21 séries écrites en prod par David (21 enregistrées, 21 rattachées, 0 publication) ; vérifié en prod
  (21 rattachements, seule la Préparation sans notion ni partie, 1 en section) ; bilan 1 laissé sous « Arithmétique »
  (pas d'autre choix de David) ; ids commités, #3994 mergée. Chantier clos, journal archivé.
- 2026-12-13 : David suit les recommandations : bilan 1 gardé sous « Arithmétique » (fractions irréductibles traitées
  par l'arithmétique ; aucun nœud plus large) ; « simplification » reste sous Fractions ; modèles de chapitre de 2de
  publiés et liés aux classes d'un coup, par David, quand il prépare ses classes.
