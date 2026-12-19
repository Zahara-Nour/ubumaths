# Chantier `series-4e-fractions` — séries « Je vérifie que j'ai compris », Multiplier des fractions (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : chapitre clos._

- **État** : chapitre clos ; 15 séries en prod (14 typées + 1 de Préparation), rattachées au modèle, fichier
  `scripts/series/chapitres/4-fractions.json` (#4271) · **Prochaine action** : aucune · **En attente de David** :
  rien · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Prendre une part d'une part : multiplier des fractions »**,
  `9a4fc290-6429-467e-ac4d-1baae392ac15`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 6 points reliés : **4-005** (simplifier, nœud « simplification » `3e2f28ab`), **4-006** (nombre rationnel) et
  **4-007** (opposé) (nœud « définition » `b8bf2b58`, sous « Fractions : sens et écritures »), **4-008** (produit,
  « multiplication » `ba8077bb`), **4-009** (fraction d'une fraction) et **4-074** (la représenter) (« fraction
  d'une quantité » `30897b1d`, sous « Fractions : calculs »). Nœud commun aux deux parties : « Nombres et calculs ».
- BO : ni démonstration, ni algorithme, ni approfondissement pour ces points. Automatismes : « 7 × 3/7 = 3 » ;
  « prendre la fraction d'un nombre revient à multiplier ».

## Inventaire (prod, publiés, 2026-12-18)

12 modèles de 4e : 4-005 → `d14fe0cf`, `4f4a5c94` (une variation chacun) ; 4-006 → `70c52ae9` ; 4-007 → `b2af6f39` ;
4-008 → `f4e3c18f`, `f705befd`, `25b78a6f`, `4bbe387a` ; sans point (nœud « multiplication ») → `23b29a15`
(relatifs), `e8de8b81` (positifs, doublon) ; 4-009 → `a635df43` ; 4-074 → `63a06b04`. **Aucun Cours, aucune
Méthode de 4e.** Erreurs prévues : aucune sur les 4e, sauf `70c52ae9` v0 et `63a06b04` v0 (coloriage).
Empruntables : 6e (Cours `6ee07e5a`, `b7b0cfb6`, `ece43e92`, cartes `87122074`, `9c28439b` ; `c415d81d`,
`c9c3a8a3`, `6fdcdda1`, `378aa770`, `9293eb9a`, `0be55013`, tous avec erreurs prévues) ; 3e (`47e9210d` Cours,
`90dca27a`, `eede19fb`, `1764d709`). 5e : aucun modèle d'égalité de fractions (chapitre « Fractions » de 5e à faire).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-4e-fractions-composition.py`](../../wip/questions/series-4e-fractions-composition.py).
Page unique : https://claude.ai/artifact/RvjAA9WdqZNBGBBAGbKk3A (découpage et composition en tête, puis les 26
modèles publiés retenus).

| Partie                            | Groupe                     | Notion                        | Types                                       |
| --------------------------------- | -------------------------- | ----------------------------- | ------------------------------------------- |
| Simplifier et écrire un rationnel | Simplifier une fraction    | simplification                | Cours · Méthodes · Applications             |
| Simplifier et écrire un rationnel | Nombre rationnel et opposé | définition                    | Cours · Applications                        |
| Simplifier et écrire un rationnel | —                          | Fractions : sens et écritures | Bilan                                       |
| Multiplier des fractions          | Multiplier des fractions   | multiplication                | Cours · Méthodes · Applications             |
| Multiplier des fractions          | Fraction d'une fraction    | fraction d'une quantité       | Cours · Méthodes · Applications · Problèmes |
| Multiplier des fractions          | —                          | Fractions : calculs           | Bilan                                       |

15 séries (14 du bloc, 1 de Préparation), 89 questions et 6 cartes (`--total` ; 4 cartes neuves + 2 de 6e en Préparation). **12 modèles à écrire**
(`grades: ['4']`) : 4 cartes (C1, C3, C6, C8), 5 Cours vrai/faux (C2, C4, C5, C7, C9), 3 Méthodes (M1, M2,
M3). Bilans : 11 et 12 questions. Pas de Démonstrations ni d'Algorithmes (le BO n'en liste pas).

### Questions posées à David

1. Préparation : une série de 6e (« Fractions de 6e : quotient et fraction d'un nombre », 2 cartes + 6 questions),
   `niveauxPreparation: ["6"]` ? Recommandation : oui.
2. `niveauxAcceptes: ["3", "6"]` : 4 modèles de 3e (`47e9210d`, `90dca27a` v0–v1, `eede19fb`, `1764d709`) et 5 de 6e
   dans les séries du bloc ? Recommandation : oui.
3. Erreurs prévues des publiés repris qui n'en ont pas (10 de 4e, `90dca27a` v0, `63a06b04` v1 et v3), dans le même
   lot ? Recommandation : oui.
4. `23b29a15` (facteur manquant avec des relatifs) n'a pas de point : le laisser ainsi (déjà rangé sous
   « multiplication ») ? Recommandation : oui.

### Réponse de David (2026-12-18)

« oui », en réponse au message qui reprenait la page et les quatre recommandations : découpage et composition
validés ; **1. oui** (Préparation de 6e, `niveauxPreparation: ["6"]`) ; **2. oui** (`niveauxAcceptes: ["3", "6"]`) ;
**3. oui** (erreurs prévues des publiés repris, même lot) ; **4. oui** (`23b29a15` laissé sans point).

## Lot des modèles : phase 0 (proposée le 2026-12-18)

12 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (4-005
→ « simplification » ; 4-006 et 4-007 → « définition » ; 4-008 → « multiplication » ; 4-009 et 4-074 → « fraction
d'une quantité » ; chaque point est sur ce nœud, lu en base). Titres distincts de la prod (vérifié). Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 5 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"`. Chaque variation a un coup de
pouce et une correction (sans « 1. » en tête). Nombres tirés partout où la phrase le permet.

Énoncés ([enonces-redaction.md](../../pratiques/enonces-redaction.md)) : les vrai/faux énoncent une affirmation, les
choix gardent leur question ; formules `$$…$$` seulement en fin de phrase.

Erreurs prévues : aucun modèle neuf n'a de case à écriture mathématique (cartes, vrai/faux, choix : le générateur
refuse une erreur prévue sur un choix) ; le piège de chaque option va dans la correction. Les erreurs prévues du lot
portent sur les **publiés repris** (section N).

**A. Simplifier une fraction · Cours** (4-005)

1. C1 « Carte : simplifier une fraction » : diviser numérateur et dénominateur par un même nombre non nul ne change
   pas la valeur ; 12/18 = (12 ÷ 6)/(18 ÷ 6) = 2/3 ; en plusieurs fois : 24/36 = 12/18 = 2/3 ; irréductible = on ne
   peut plus simplifier ; diviseur commun : critères de divisibilité par 2, 3, 5, 9.
2. C2 « Cours : simplifier une fraction, vrai ou faux », 3 var. : ka/kb = a/b (vrai, k ∈ {3, 5, 7}) ; « simplifier,
   c'est soustraire le même nombre en haut et en bas » : (a + k)/(b + k) = a/b (faux) ; « 2a/2b, avec a et b qui ont
   3 en commun, est irréductible » après une première division (faux). ×3

**B. Simplifier une fraction · Méthodes** (4-005)

1. M1 « Méthode : simplifier une fraction, que faire ? », 3 var. : choisir un diviseur commun (42/56 → 7 ; pièges :
   6, qui ne divise pas 56 ; soustraire ; diviser le numérateur seul) ; le critère (« 3 divise 51 et 87 » → somme
   des chiffres ; pièges : impairs ; dernier chiffre ; leur somme est paire) ; savoir s'arrêter (24/36 = 12/18 :
   continuer, 12 et 18 ont 6 en commun ; pièges : fini après une simplification ; fini car pairs ; diviser le
   numérateur seul). ×3

**C. Nombre rationnel et opposé · Cours** (4-006, 4-007)

1. C3 « Carte : nombre rationnel et opposé » (4-006) : quotient de deux entiers relatifs a/b (b ≠ 0) ; b × a/b = a
   (7 × 3/7 = 3) ; −6 = −6/1 et 0,7 = 7/10 sont rationnels ; 1/3 n'est ni entier ni décimal ; −a/b = (−a)/b =
   a/(−b) ; (−a)/(−b) = a/b.
2. C4 « Cours : nombre rationnel, vrai ou faux » (4-006), 3 var. : −d (décimal tiré) est rationnel (vrai) ; 1/3 est
   décimal (faux, 0,333…) ; b × a/b = a (vrai). ×3
3. C5 « Cours : opposé d'un nombre rationnel, vrai ou faux » (4-007), 3 var. : (−a)/b = a/(−b) (vrai) ; (−a)/(−b)
   est négatif (faux) ; l'opposé de a/b est b/a (faux : c'est l'inverse ; l'opposé est −a/b). ×3

**D. Multiplier des fractions · Cours** (4-008)

1. C6 « Carte : multiplier des fractions » : a/b × c/d = (a × c)/(b × d) ; pas de dénominateur commun ; règle des
   signes ; simplifier avant de multiplier (6/35 × 14/9) ; n = n/1 ; 2/3 × 5/7 = 10/21 ; (−3/4) × 2/5 = −3/10.
2. C7 « Cours : produit de fractions, vrai ou faux », 4 var. : a/b × c/d = ac/bd (vrai) ; on met d'abord au même
   dénominateur (faux) ; a/b × c/d = ac/d (faux) ; (−a/b) × (−c/d) est négatif (faux). ×4

**E. Multiplier des fractions · Méthodes** (4-008)

1. M2 « Méthode : produit de fractions, par quoi commencer ? », 3 var. : 6/35 × 14/9 → simplifier avant de
   multiplier (pièges : même dénominateur ; produit en croix ; simplifier chaque fraction seule) ; (−3/4) × 5/(−2)
   → le signe du produit (pièges : même dénominateur ; additionner les signes ; ignorer les signes) ; 2/3 × 5 →
   5 = 5/1, on multiplie le numérateur (pièges : numérateur et dénominateur par 5 ; 2/15). ×3

**F. Fraction d'une fraction · Cours** (4-009)

1. C8 « Carte : fraction d'une fraction » : prendre a/b d'un nombre, c'est le multiplier par a/b ; 2/3 de 3/5 =
   6/15 = 2/5 ; le schéma (3 colonnes sur 5, puis 2 lignes sur 3 de ces colonnes : 6 cases sur 15, bloc
   `partage`) ; 3/4 de 20 € = 15 €.
2. C9 « Cours : fraction d'une fraction, vrai ou faux », 3 var. : 1/a de 1/b = 1/(ab) (vrai) ; a/b de c/d = a/b +
   c/d (faux) ; une fraction plus petite que 1 d'une quantité est plus petite que cette quantité (vrai). ×3

**G. Fraction d'une fraction · Méthodes** (4-074)

1. M3 « Méthode : fraction d'une fraction, quel calcul ? », 2 var. : les c/d des a/b des élèves → c/d × a/b
   (pièges : somme, différence, quotient) ; représenter a/b de c/d d'un rectangle → d colonnes, en prendre c, puis b
   lignes, en prendre a dans ces colonnes (pièges : colorier a/b puis c/d du rectangle entier ; a + c cases ; b + d
   parts). ×2

**N. Publiés repris, erreurs prévues ajoutées** (`export-question-templates.ts` puis `update-published-questions.ts`
lancé par David ; seuls `expectedErrors` et les specs changent ; 3 par case, vérifiées sur les tirages : aucune
n'égale la réponse, deux d'une même case ne coïncident pas) :

- `d14fe0cf`, `4f4a5c94` « Simplifier une fraction » : numérateur seul divisé ; dénominateur seul divisé ; fraction
  inversée.
- `90dca27a` v0 (3e) : fraction inversée ; numérateur seul ; dénominateur seul.
- `70c52ae9` v1 (−x = ?/10) : signe oublié ; décimal recopié (−x) ; × 100 au lieu de × 10.
- `b2af6f39` v0, v1 (placer le « − ») : signe oublié ; fraction inversée (deux erreurs : une troisième ne serait pas
  une erreur d'élève).
- `f4e3c18f`, `f705befd`, `25b78a6f`, `4bbe387a` « Calculer un produit » : dénominateurs additionnés ; produit en
  croix ; dénominateur gardé (comme pour une somme) ; en `f705befd`, signe faux.
- `23b29a15` v0–v3 (facteur manquant, relatifs) : produit au lieu du quotient ; signe faux ; division à l'envers.
- `a635df43` v0–v2 (fraction d'une fraction) : somme ; produit en croix ; numérateurs et dénominateurs additionnés.
- `63a06b04` v1, v3 (lire la fraction coloriée) : somme a/b + c/d ; a/b seul (de la figure entière) ; c/d seul.

Bilans : chaque neuf évaluable y entre une fois au moins : partie 1 → C2, M1, C4, C5 ; partie 2 → C7, M2, C9, M3.

## Journal

- 2026-12-18 : chapitre retrouvé (6 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
- 2026-12-18 : découpage et composition validés (« oui », réponses 1 à 4 : oui) ; phase 0 du lot proposée.
- 2026-12-18 : phase 0 validée (« je valide »). Lot écrit
  ([`questions/series-4e-fractions.py`](../../wip/questions/series-4e-fractions.py), dossier
  `scripts/questions/4e-series-fractions/`) : 12 modèles, specs vertes ; simulation contre la prod : 12 à créer, 0
  homonyme ; essai local (copie) : 12 brouillons, aperçu admin de C8, M2, M3 vu à 390 px, 0 erreur de console.
  Erreurs prévues des 12 publiés ([`questions/series-4e-fractions-erreurs.py`](../../wip/questions/series-4e-fractions-erreurs.py),
  lot `fractions-erreurs-4`) : 66 509 tirages, gardes `{{if}}` (doublon inerte), 61 specs ajoutées, vertes ; seuls
  `expectedErrors` et les specs ajoutées changent ; simulation d'`update-published-questions` : 12 cibles. Écarts à la
  phase 0 : `23b29a15`, « division à l'envers » jamais entière, remplacée par « numérateur (dénominateur) du résultat
  recopié » ; `f705befd` : signe faux, produit en croix, dénominateurs additionnés. `b2af6f39` : deux erreurs. PR #4257.
- 2026-12-18 : #4257 mergée (un job de tests serveur relancé : `student-answer-safety.render.test.ts` arrêté à 300 s en
  CI, 43 s en local). Worktree de rangement ouvert ; simulations rejouées : 12 à créer, 12 cibles. Écritures demandées
  à David.
- 2026-12-19 : 12 brouillons créés par David (C1 `5084cdd6` … M3 `077c297a`) ; migration
  `20261218231551_questions_4_series_fractions_rangement_tags.sql` : test vert avec (873), 4 échecs sans.
- 2026-12-19 : `update-published-questions --lot fractions-erreurs-4 --publier` lancé par David (12
  modifiés, vérifié en prod). `security-auditor` : aucun finding bloquant. PR #4260 mergée ; `db:migrate` demandé.
- 2026-12-19 : `db:migrate` par David ; rangement vérifié en prod (12 nœuds, 12 points). Relecture : « je valide ».
  Simulation de `publier-lot` : 12 passent. Fichier des séries (`scripts/series/chapitres/4-fractions.json`, générateur
  [`questions/series-4e-fractions-fichier.py`](../../wip/questions/series-4e-fractions-fichier.py), sur la branche du fichier) :
  15 séries, 95 items (89 questions + 6 cartes) ; simulation contre la prod : 20 refus, tous des brouillons ; essai
  local (modèle « Multiplier des fractions 4e (essai) », chapitre dans « 6B West Bay ») : 15 enregistrées, rattachées,
  publiées, relance vide, page du prof vue (Préparation, 2 parties, bilans en fin de partie), 0 erreur de console.
- 2026-12-19 : 12/12 publiés par David (`publier-lot --publier`, statut relu). Simulation contre la prod : 15 prêtes,
  0 refus. `--publier` par David : 15 enregistrées, 15 rattachées, 0 chapitre lié. Vérifié en prod : 15 rattachements,
  14 typées avec notion et partie, 1 en Préparation. #4271 mergée. Chapitre clos.
