# Chantier `series-seconde-calcul` — séries « Je vérifie que j'ai compris », Calcul algébrique (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, après #4014 : chantier clos._

- **État** : clos. 27 séries en prod (25 + 2 de Préparation), rattachées au modèle de chapitre, ids dans
  `scripts/series/chapitres/2-calcul-algebrique.json` ; ch. 4 coché dans `docs/wip/seconde-progress.md` · **Prochaine
  action** : aucune · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune
  classe · **Worktree / branche** : aucun (retirés par `pr:merger`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Choisir la bonne écriture : le calcul algébrique »**, `b84ee4d9-a6f8-4549-992a-9708bfeb47f4`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 23 points reliés (ADR 0055) : puissances 2-260, 270 (« Puissances : calculs »), 283 (« boucle non bornée ») ; racines
  carrées 2-261, 423, 282 (« propriétés »), 271 (« techniques de calcul ») ; calcul littéral 2-262, 275, 489
  (« Calcul littéral »), 272 (« expressions fractionnaires »), 273, 274 (« isoler une variable »), 496
  (« substitution »), 284, 285 (« identités remarquables ») ; variables 2-218, 223 (« types »), 219, 224, 225
  (« variables et affectation »), 220, 414 (« Variables et instructions »).

## Inventaire (prod, publiés, 2026-12-13)

~90 modèles lus variation par variation (export dans le scratchpad) : 2de, 3e, 4e, 1re spé. **Chaque point a au moins
un modèle publié de 2de.** Cours et Méthodes de **puissances** : ceux de 3e suffisent (carte, vrai/faux, quelle règle,
étapes à ranger). **Aucun Cours** de 2de sur les racines carrées, les identités (a + b + c)² et (a + b)³, les
quotients ; **aucune Méthode** hors puissances. Modèle sans point : `304f7238` (somme d'inverses).

Publiés retenus **sans erreur prévue** sur une case d'écriture (16, relevé sur l'export ; `question:specs` le
confirmera en phase 0) : `1bb39e2d`, `33d8874a`, `37ef27bc`, `3cacefc5` (v1), `610a25fb`, `b1e27739`, `bcc687bb`,
`bfbd40fc` (v0 c2), `bfdb42c0`, `c1c9cfc3` (v0 à v4), `d7aa3f33`, `ec690625` (v0 à v4), `efd6bdb4` (v0), `f44a9209`
(v0, v1), `f57c0a5a`, `f5cc8558` (v0, v1). Écartés pour la même raison quand un autre modèle les couvre : v0, v1 de
`777c5d31`, `d1648508`, `34e569e7` ; les « Développer (a ± b)² » de 2de (`1338da34`, `6909bfde`, `85f6e96e`,
`288c2bf0`, couverts par `a1f649aa`).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-calcul-composition.py`](../../wip/questions/series-seconde-calcul-composition.py)
(25 séries + 2 de Préparation, modèles × quantité, variations, à écrire, notes, questions). Page à cocher, une fiche
par série : https://claude.ai/artifact/9ZCEfZBH1ynqq7FVQz8izo (capacité `db`, page brute de `page-a-cocher.ts` sur 68
modèles, regroupée par série par un script jetable du scratchpad).

| Partie                        | Groupe                                    | Notion                     | Types                                       |
| ----------------------------- | ----------------------------------------- | -------------------------- | ------------------------------------------- |
| Puissances et racines carrées | Règles de calcul sur les puissances       | Puissances : calculs       | Cours · Méthodes · Applications             |
| Puissances et racines carrées | Puissances de 10 et écriture scientifique | Puissances : calculs       | Applications                                |
| Puissances et racines carrées | Première puissance qui dépasse un seuil   | boucle non bornée          | Algorithmes                                 |
| Puissances et racines carrées | Racines carrées                           | Racines carrées : calculs  | Cours · Méthodes · Applications · Démonstr. |
| Puissances et racines carrées | —                                         | Nombres et calculs         | Bilan (~20)                                 |
| Calcul littéral               | Développer et réduire                     | Calcul littéral            | Cours · Applications                        |
| Calcul littéral               | Factoriser                                | Calcul littéral            | Méthodes · Applications                     |
| Calcul littéral               | Expressions fractionnaires                | expressions fractionnaires | Cours · Méthodes · Applications · Problèmes |
| Calcul littéral               | Formules : isoler une variable            | Calcul littéral            | Méthodes · Applications                     |
| Calcul littéral               | Choisir la forme adaptée                  | Calcul littéral            | Méthodes · Applications · Problèmes         |
| Calcul littéral               | Variables et affectations en Python       | Variables et instructions  | Algorithmes                                 |
| Calcul littéral               | —                                         | Calcul littéral            | Bilan (~25)                                 |

**11 modèles à écrire** : 3 cartes (racines carrées ; identités remarquables avec (a + b + c)² et (a + b)³ ; calculer
avec des quotients), 2 vrai/faux (développer ; quotients), 6 Méthodes (bases cachées des puissances ; racines ;
factoriser ; un seul quotient ; isoler une variable ; choisir la forme). Préparation : « Puissances (3e) » (5
questions) et « Développer et réduire (3e) » (6 questions).

### Questions posées à David

1. Emprunter des modèles de 3e (Cours et Méthodes de puissances : `3ec2075b`, `50c3bc2f`, `31f959ed`, `97ca2ef8`,
   `78029184`, `69b33e85`, `58e55361` ; Problèmes : `bfbd40fc`), `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Bilan de la partie 1 sous « Nombres et calculs » (nœud commun à « Puissances : calculs » et « Racines carrées :
   calculs ») ? Recommandation : oui.
3. Série Python « Variables et affectations » dans la partie Calcul littéral (aucun bilan ne la reprend) ?
   Recommandation : oui.
4. Préparation : deux séries de 3e, `niveauxPreparation: ["3"]` ? Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide », en réponse au message qui reprenait le découpage, la composition et les quatre recommandations :
**1. oui** (`niveauxAcceptes: ["3"]`) ; **2. oui** (bilan de la partie 1 sous « Nombres et calculs ») ; **3. oui** (série
Python dans la partie Calcul littéral) ; **4. oui** (`niveauxPreparation: ["3"]`). Aucun verdict dans la page à
cocher : la validation porte sur toute la composition.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**11 modèles neufs**, en brouillon, `grades: ['2']`, un point de 2de par modèle. Formes : **Cours** = 3 cartes à
retourner (`courseCard`, chacune un modèle à part, non évaluable) et 2 vrai/faux ; **Méthodes** = choix **simple** de
la démarche, sans calcul. Aucun neuf n'a de case d'écriture : les erreurs prévues sont les **pièges** des choix (dits
ci-dessous), pas des messages de case. Chaque variation a un coup de pouce et une correction. Titres distincts des
modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).
Rangement = nœud du point.

**A. Règles de calcul sur les puissances · Méthodes** (2-270 → « Puissances : calculs »)

1. M1 « Quelle démarche ? » choix simple, 4 var. : 8ⁿ × 4ⁿ⁺¹ en puissance de 2 → écrire 8 = 2³ et 4 = 2², puis les
   règles ; comparer 2³⁰ et 3²⁰ → même exposant 10 (8¹⁰ et 9¹⁰) ; 3ⁿ⁺² − 3ⁿ → factoriser par 3ⁿ ; 2ᵖ + 2ᵖ → 2 × 2ᵖ =
   2ᵖ⁺¹. Pièges : ajouter les exposants d'une somme, multiplier les bases (8 × 4 = 32), calculer à la calculatrice. ×2

**B. Racines carrées · Cours et Méthodes**

1. C1 Carte « Racines carrées : règles de calcul » : √a pour a ⩾ 0, positif ; (√a)² = a ; √(a²) = |a| ; √(ab) = √a ×
   √b, √(a/b) = √a / √b pour a, b positifs ; √(a + b) ≠ √a + √b (√(9 + 16) = 5, √9 + √16 = 7). — 2-261 → « propriétés »
2. M2 « Quelle démarche ? » choix simple, 4 var. : réduire √72 → le plus grand carré parfait qui divise 72 (36) ; 5/√3
   sans racine au dénominateur → multiplier numérateur et dénominateur par √3 ; 1/(√5 − 2) → multiplier par √5 + 2 ;
   √((x − 3)²) avec x < 3 → |x − 3| = 3 − x. Pièges : √72 = √70 + √2 ; multiplier seulement le dénominateur ; multiplier
   par √5 − 2 ; √((x − 3)²) = x − 3 toujours. ×3 — 2-271 → « techniques de calcul »

**C. Développer et réduire · Cours** (« Calcul littéral »)

1. C2 Carte « Identités remarquables » : (a + b)², (a − b)², (a + b)(a − b) dans les deux sens ; (a + b + c)² = a² +
   b² + c² + 2ab + 2ac + 2bc ; (a + b)³ = a³ + 3a²b + 3ab² + b³ ; (−a − b)² = (a + b)². — 2-284 → « identités
   remarquables »
2. C3 Vrai ou faux, 5 var. : (a + b)² = a² + b² (faux) ; (a − b)² = (b − a)² (vrai) ; −(x + 2)² = −x² − 4x − 4 (vrai) ;
   (2x)³ = 6x³ (faux, 8x³) ; (a + b + c)² développé et réduit a six termes (vrai). ×2 — 2-262 → « Calcul littéral »

**D. Factoriser · Méthodes**

1. M3 « Quelle démarche pour factoriser ? » choix simple, 5 var. : x² − 49 → a² − b² ; (2x + 1)² − 9 → a² − b² avec a =
   2x + 1 ; 3x² + 6x → facteur commun 3x ; (x + 1)(x − 2) + 3x(x + 1) → facteur commun (x + 1) ; x² + 1 → pas
   factorisable avec ces outils. Pièges : facteur commun x seul ; développer d'abord ; (a − b)² pour une différence de
   carrés. ×3 — 2-262 → « Calcul littéral »

**E. Expressions fractionnaires · Cours et Méthodes** (2-272 → « expressions fractionnaires »)

1. C4 Carte « Calculer avec des quotients » : a/b + c/d = (ad + bc)/(bd) ; a/b × c/d = ac/(bd) ; diviser, c'est
   multiplier par l'inverse ; 1 + k/x = (x + k)/x ; on simplifie des facteurs, jamais des termes : (x + 3)/(x + 5) ≠ 3/5.
2. C5 Vrai ou faux, 5 var. : (x + 3)/(x + 5) = 3/5 (faux) ; 1/a + 1/b = 1/(a + b) (faux) ; 2x/(2y) = x/y (vrai) ;
   (a/b)/c = a/(bc) (vrai) ; a/b + c/b = (a + c)/b (vrai). ×2
3. M4 « Quelle démarche pour écrire en un seul quotient ? » choix simple, 4 var. : a/x + b/(2x) → même dénominateur 2x ;
   (a/x) ÷ (b/x²) → multiplier par l'inverse ; 1 + k/x → écrire 1 = x/x ; 2/(x − 1) − 1/x → dénominateur commun x(x − 1).
   Pièges : ajouter numérateurs et dénominateurs ; simplifier des termes ; dénominateur commun x². ×3

**F. Formules : isoler une variable · Méthodes** (2-273 → « isoler une variable »)

1. M5 « Quelle démarche ? » choix simple, 4 var. : I dans U = RI → diviser par R ; h dans V = πr²h → diviser par πr² ;
   C dans F = 1,8C + 32 → soustraire 32, puis diviser par 1,8 ; r dans S = πr² (r > 0) → diviser par π, puis la racine
   carrée. Pièges : diviser avant de soustraire ; soustraire πr² ; oublier la racine. ×3

**G. Choisir la forme adaptée · Méthodes** (2-275 → « Calcul littéral »)

1. M6 « Quelle forme choisir ? » choix simple, 4 var., f(x) = (x − 2)(x + 3) = x² + x − 6 : calculer f(0) → développée ;
   résoudre f(x) = 0 → factorisée ; résoudre f(x) = −6 → développée (x² + x = 0) ; calculer f(−3) → factorisée (un
   facteur nul). Pièges : toujours développer d'abord ; la forme factorisée pour f(0). ×3

Bilans : chaque neuf évaluable y entre une fois : partie 1 → M1, M2 ; partie 2 → C3, M3, C5, M4, M5, M6.

**Publiés à compléter (16)** : erreurs prévues sur leurs cases d'écriture (export, puis `update-published-questions.ts`
lancé par David). Numéros de variation depuis 0. Les cases à choix n'en demandent pas.

- `1bb39e2d` v0 (a ← a₀, b ← a + p, a ← k × b, b ← a − b) : a → k × a₀ (ancienne valeur de a), a₀ + p, a₀ ; b → a₀ + p
  (dernière ligne oubliée), b − a (ordre inversé), k × a₀ − (a₀ + p).
- `bfdb42c0` v0 (même algorithme en Python) : mêmes erreurs. v1 (échange de a et b) : a → a₀ (inchangé) ; b → l'autre
  valeur (« les valeurs sont échangées » sans variable c ; « c garde a » oublié). Une erreur par case : pas d'autre
  erreur réelle.
- `33d8874a` v0 → multiplié par f/g au lieu de diviser, (a + c)/(b + d) puis ÷, résultat renversé ; v1 → (a + b)/(3L)
  (dénominateurs additionnés), (a + b)/(2L) (a pas multiplié par 2) ; v2 → b/(aL) (inverse de la 1re fraction),
  ab/L³ (multiplié) ; v3 → (1 + k)/L, (1 + k)/(1 + L).
- `37ef27bc` v0 → −k, k² ; v1 → le nombre négatif (1 − √2…), signe gardé ; v2 → l'opposé (x − k au lieu de k − x, et
  inversement). Une ou deux par case : pas de troisième erreur réelle.
- `3cacefc5` v1 → n : un tour de moins, un tour de plus ; c : capital avant le dernier tour (C/2), le seuil M.
- `610a25fb` case 2 de v0, v1, v2, v4, v5 → v0 : −(p + q) (coefficient de x), −pq (signe) ; v1, v4 : {−p ; −q}
  (signes), {p} seule ; v4 : a pris pour une solution ; v2, v5 : {p ; q} (solutions de f(x) = 0), {0 ; −(p + q)}.
- `b1e27739` → a²√b (racine du carré oubliée), b√a (inversés).
- `f57c0a5a` → √(a²c + b²c) (somme sous la racine), ab√c (coefficients multipliés), (a² + b²)√c.
- `bcc687bb` v0 → N − 1 (dernier n avec qⁿ ⩽ M), qᴺ (la puissance au lieu de l'exposant) ; v2 → N − 1, 0,5ᴺ.
- `bfbd40fc` v0 case 2 (programme B) → m(x + a²) développé (ajouter avant de multiplier). Une seule erreur réelle.
- `c1c9cfc3` v0 → 10rn (virgule de I oubliée), R + I ; v1 → v × (2j + 1) (durée lue sans la demi-heure), v + t ; v2 →
  230n, 230 + I ; v3 → V/m (quotient renversé), m × V ; v4 → mv² (½ oublié), mv/2 (carré oublié), (mv)²/2.
- `d7aa3f33` v0 → signe de x faux (a/b x + c/b), division par b oubliée (−ax + c), signe de c/b faux ; v1 : de même.
- `ec690625` v0 → R/U, UR, U − R (ou U/I renversé) ; v1 → t/d, dt, d − t ; v2 → ρ/V, V/ρ (m) ; ρ/m, mρ (V) ; v3 →
  V − πr², πr²/V, V/(2πr) ; v4 → S/π (racine oubliée), √S/π, √(S − π).
- `efd6bdb4` v0 → a²b², √(ab).
- `f44a9209` v0 → bc (double oublié), 2abc ; v1 → x² + y² + k² (doubles produits oubliés), sans 2xy, (x + y)² + k²
  développé.
- `f5cc8558` v0 → ab², 2ab² ; v1 → x³ + k³, 3k au lieu de 3k² devant x, coefficients 3 oubliés.

Préparation : ses modèles de 3e retenus ont déjà leurs erreurs prévues (variations choisies pour cela).

## Journal

- 2026-12-13 : chapitre retrouvé, 23 points relevés, ~90 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-13 : découpage et composition validés par David (« je valide »).
- 2026-12-13 : 16 publiés relus case par case (`question:specs`) ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 du lot validée (« je valide ») ; worktree ouvert.
- 2026-12-13 : lot écrit. **11 neufs** ([`questions/series-seconde-calcul.py`](../../wip/questions/series-seconde-calcul.py)
  → `scripts/questions/2-series-calcul/`) : specs vertes (126 specs), aucun avertissement ; simulation contre la prod :
  11 à créer, 0 homonyme ; essai en base locale (sur une copie) : 11 brouillons, aperçu admin de C1 et M3 vu sur iPhone
  (`pnpm voir`), 0 erreur de console (verso de la carte en miroir : artefact connu de la capture WebKit). **16 publiés**
  ([`questions/series-seconde-calcul-publies.py`](../../wip/questions/series-seconde-calcul-publies.py) →
  `scripts/questions/2-series-calcul-publies/`, lot `series-2de-calcul` de `update-published-questions.ts`) : 90 erreurs
  prévues, specs vertes (50 tirages par variation), simulation : 16 cibles, preuves rouges sur le contenu actuel.
  Écarts à la phase 0 : `b1e27739` n'a que « a²√b » (b√a vaut la réponse quand a = b) ; `3cacefc5` c : « un doublement
  de trop » au lieu du seuil M (M peut valoir la réponse, 500 → 2000) ; `f5cc8558` v1 : deux erreurs (« 3k devant x »
  vaut la réponse pour k = 1) ; `610a25fb` v4 sans « a pris pour une solution » (même ensemble quand a = p) ;
  `1bb39e2d`, `bfdb42c0` v0 case b : deux erreurs (« dernière ligne oubliée » vaut la réponse quand k = 2) ;
  `3cacefc5` v0 garde son avertissement (variation hors de la série).
- 2026-12-13 : #4001 mergée (deux conflits avec `main` sur la liste des lots, résolus) ; worktree de rangement ouvert.
- 2026-12-13 : 11 brouillons créés en prod par David (C1 `9408c663` … M6 `6f01d6c8`, ids dans les fichiers). Migration
  de rangement générée (`20261213144842_questions_2_series_calcul_rangement_tags.sql`), rangements conformes à la
  phase 0 ; `migrations-rangement-tags.test.ts` vert avec (585 passés), rouge sans (5 échecs).
- 2026-12-13 : 16 publiés mis à jour en prod par David (`series-2de-calcul`, 16/16 relus conformes).
- 2026-12-13 : `security-auditor` : aucun finding (corps identique à la sœur de 3e hormis les données et le compte de la
  garde ; additive, aucun accès élargi, `updated_at` préservé, rollback commenté ; prod lue : 11 brouillons sans nœud ni
  tag, nœuds et points résolus). PR de rangement ouverte.
- 2026-12-13 : #4009 mergée ; `migration list --linked` : seule `20261213144842` en attente ; `db:migrate` demandé à
  David.
- 2026-12-13 : `db:migrate` refusé (« inserted before » : `20261213135909` de `mon-travail` en attente aussi) ;
  David a lancé `supabase db push --include-all` après un essai à blanc (les deux seules). Vérifié en prod : 11 brouillons
  rangés et tagués comme prévu. Session `mon-travail` prévenue.
- 2026-12-13 : relecture des 11 brouillons validée par David (« je valide ») ; `publier-lot` simulé : 11 passent le
  contrôle ; publication demandée à David.
- 2026-12-13 : 11 neufs publiés par David (`publier-lot`, 11/11). Fichier des séries (27 : 25 + 2 de Préparation) généré
  par [`questions/series-seconde-calcul-fichier.py`](../../wip/questions/series-seconde-calcul-fichier.py) depuis la composition et
  les ids lus en prod (68 existants, tous publiés ; neufs en tête de leurs séries). Simulation prod : 27 prêtes, 0 refus,
  0 chapitre lié. Essai local (modèle « Calcul algébrique 2de (essai) » `c41c0000…`, classe Seconde Locale ; 11 neufs
  publiés en local ; 10 modèles absents de la base locale ôtés de la copie, d'où une série vide ôtée) : 26 enregistrées,
  rattachées, publiées ; relance = 0 écriture ; vu côté prof (iPhone, `pnpm voir`) : Préparation, deux parties, groupes,
  bilan en fin de partie, 0 erreur de console.
- 2026-12-13 : `creer-series-chapitre --publier` lancé par David : 27 enregistrées, 27 rattachées, 0 publication
  (0 chapitre lié). Vérifié en prod : 27 séries, 27 rattachements au modèle, 2 en section Préparation (sans type),
  0 série typée sans notion ni partie, 192 questions comme le fichier.
- 2026-12-13 : #4014 mergée (fichier des séries avec ids). Ch. 4 coché dans le journal d'année ; journal archivé.
