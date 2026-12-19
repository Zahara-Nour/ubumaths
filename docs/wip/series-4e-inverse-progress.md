# Chantier `series-4e-inverse` — séries « Je vérifie que j'ai compris », Diviser par une fraction (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : relecture validée, publication demandée, fichier des séries essayé en local._

- **État** : relecture validée (« je valide ») ; simulation de `publier-lot` : 12 passent ; fichier des séries
  `scripts/series/chapitres/4-inverse.json` écrit et essayé en local (worktree `series-4e-inverse-fichier`) ·
  **Prochaine action** : après la publication, simulation de `creer-series-chapitre` contre la prod (0 refus), puis
  `--publier` par David (chemins absolus du worktree), vérification en prod, commit des ids, PR, merge, clôture ·
  **En attente de David** : `publier-lot.ts --dir scripts/questions/4e-series-inverse --publier` (dépôt principal) ·
  **Pièges** : titres « Enchaîner des calculs » et « Diviser » déjà pris au chapitre 1 (groupes renommés) ·
  **Worktree / branche** : `ubumaths-wt-series-4e-inverse-fichier`, `feat/series-4e-inverse-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Diviser par une fraction : l'inverse »**, `b2e6aae7-5556-4825-bfb4-0649622e9d8b`, grades `4`,
  `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **4-010** (définir l'inverse, sa notation) et **4-011** (inverse d'une fraction), nœud « inverse »
  `c3aa972a` ; **4-012** (diviser des fractions), nœud « division » `90a65a19` ; **4-013** (expressions à plusieurs
  opérations) et **4-014** (problèmes avec toutes les opérations), nœud « Fractions : calculs » `20b2daba` (parent de
  « inverse » et « division »).
- BO : ni démonstration, ni algorithme, ni approfondissement pour ces points.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                  | Publiés de 4e                                                                     | Empruntables                                                                            | Manque                    |
| ---------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------- |
| Inverse d'un nombre          | `62eae788` (4-010, 3 var., v2 choix), `4115768c` (4-011, 3 var.)                  | `65110463` (3e, a^(−1) : écarté)                                                        | Cours, Méthodes, négatifs |
| Diviser des fractions        | `30a906e7`, `2cefbf89`, `3527eaae`, `9c8d35a9`, `a395f569` (4-012, 1 var. chacun) | `7b4a0268` (2de : écarté)                                                               | Cours, Méthodes, signes   |
| Calculs avec des fractions   | `a270c7aa` (4-013, 4 var., sans division)                                         | `c8b439d7` (3e, une opération : écarté)                                                 | Cours, Méthodes, division |
| Problèmes avec des fractions | `05818fa0` (4-014, 3 var.)                                                        | 3e : `13c81b90`, `845e4c44`, `92d75bb7` (Méthodes), `93998734`, `ac63bdae`              | —                         |
| Préparation                  | —                                                                                 | 6e : carte `eff1e5f7` ; 5e : `71ee6212`, `ae988cc8`, `e100ea6c`, `2af592ca`, `176e619d` | —                         |

**Aucun Cours, aucune Méthode de 4e.** Erreurs prévues (`question:specs --template`) : aucune sur les 10 publiés de 4e
retenus ni sur `93998734` v0–v1 (3e) ; `ac63bdae` en a.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-inverse-composition.py`](questions/series-4e-inverse-composition.py).
Page unique : https://claude.ai/artifact/XHFffGesYJsrs4jteFKZbX (découpage et composition en tête, puis les 20
modèles publiés retenus).

| Partie                                  | Groupe                       | Notion              | Types                           |
| --------------------------------------- | ---------------------------- | ------------------- | ------------------------------- |
| L'inverse et la division                | Inverse d'un nombre          | inverse             | Cours · Méthodes · Applications |
| L'inverse et la division                | Diviser des fractions        | division            | Cours · Méthodes · Applications |
| L'inverse et la division                | —                            | Fractions : calculs | Bilan                           |
| Calculer et résoudre avec des fractions | Calculs avec des fractions   | Fractions : calculs | Cours · Méthodes · Applications |
| Calculer et résoudre avec des fractions | Problèmes avec des fractions | Fractions : calculs | Méthodes · Problèmes            |
| Calculer et résoudre avec des fractions | —                            | Fractions : calculs | Bilan                           |

14 séries (13 du bloc, 1 de Préparation), 85 questions et 4 cartes (`--total`). **12 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 3 Méthodes (M1, M2, M3), 3 Applications
(A1 inverse des négatifs, A2 division avec signes, A3 expressions avec une division). Bilans : 12 et 11 questions.

### Questions posées à David

1. Préparation « Additionner et soustraire des fractions » (carte de 6e + 5 questions de 5e),
   `niveauxPreparation: ["5", "6"]` ? Recommandation : oui.
2. `niveauxAcceptes: ["3"]` : 5 modèles de 3e (`13c81b90`, `845e4c44`, `92d75bb7`, `93998734`, `ac63bdae`) dans les
   séries Problèmes ? Recommandation : oui.
3. Erreurs prévues des publiés repris qui n'en ont pas (10 modèles), dans le même lot ? Recommandation : oui.
4. Trois Applications neuves (A1, A2, A3) pour les négatifs et la division dans les expressions, que l'existant ne
   tire jamais ? Recommandation : oui.

### Réponse de David (2026-12-19)

« oui » : découpage et composition validés ; **1. oui** (`niveauxPreparation: ["5", "6"]`) ; **2. oui**
(`niveauxAcceptes: ["3"]`) ; **3. oui** (erreurs prévues des 10 publiés, même lot) ; **4. oui** (A1, A2, A3).

## Lot des modèles : phase 0 (proposée et validée le 2026-12-19)

12 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point
(4-010, 4-011 → « inverse » ; 4-012 → « division » ; 4-013 → « Fractions : calculs » ; chaque point est sur ce nœud,
lu en base). Titres distincts de la prod (vérifié). Question d'accès : personne ne lit rien de neuf (brouillons,
visibles des seuls admin et prof).

Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; **Applications** = saisie.
Chaque variation a un coup de pouce et une correction (sans « 1. » en tête). Nombres tirés partout où la phrase le
permet.

Énoncés ([enonces-redaction.md](../pratiques/enonces-redaction.md)) : vrai/faux = une affirmation ; choix = leur
question ; Applications : consigne `Calcule.` en `exerciseInstruction`, l'énoncé ne garde que la formule ; `$$…$$`
seulement en fin de phrase ; résultat attendu en fraction irréductible.

Erreurs prévues : 3 par case des Applications neuves (cartes, vrai/faux et choix n'en prennent pas : le piège de
chaque option va dans la correction). Vérifiées sur les tirages par script : aucune n'égale la bonne réponse, deux
d'une même case ne coïncident pas (sinon garde `{{if}}`).

**A. Inverse d'un nombre · Cours** (4-010)

1. C1 « Carte : l'inverse d'un nombre » : deux nombres sont inverses quand leur produit vaut 1 ; l'inverse de a
   (a ≠ 0) se note 1/a ; l'inverse de a/b est b/a ; 0 n'a pas d'inverse ; inverse ≠ opposé (4 : opposé −4, inverse
   1/4 = 0,25) ; même signe (inverse de −2/3 : −3/2).
2. C2 « Cours : l'inverse d'un nombre, vrai ou faux », 4 var. : n et 1/n en décimal sont inverses (vrai, n ∈ {2, 4,
   5, 8}) ; l'inverse de n est −n (faux : l'opposé) ; l'inverse de −a/b est b/a (faux : −b/a) ; 0 a un inverse
   (faux). ×4

**B. Inverse d'un nombre · Méthodes** (4-011)

1. M1 « Méthode : trouver l'inverse d'un nombre, que faire ? », 3 var. : inverse d'un décimal (0,4 → écrire 4/10,
   puis renverser ; pièges : changer le signe ; écrire 4 ; écrire 0,04) ; inverse de −a/b (renverser, garder le
   signe ; pièges : enlever le signe ; changer le signe sans renverser ; renverser et changer le signe) ; « x et y
   sont-ils inverses ? » (calculer le produit, vaut-il 1 ? ; pièges : la somme vaut 0 ; comparer les chiffres ; la
   différence vaut 1). ×3

**C. Inverse d'un nombre · Applications** (4-011)

1. A1 « Inverse d'un nombre négatif », 3 var. :
   - v0 inverse de −n (n de 2 à 12) → −1/n ; erreurs : 1/n (signe oublié), n (l'opposé), −n (recopié) ;
   - v1 inverse de −a/b (a ≠ b, premiers entre eux) → −b/a ; erreurs : b/a (signe oublié), a/b (l'opposé), −a/b
     (recopié) ;
   - v2 inverse de −x, x ∈ {0,5 ; 0,25 ; 0,2 ; 0,4 ; 0,8 ; 1,25 ; 2,5} → −2, −4, −5, −5/2, −5/4, −4/5, −2/5 ;
     erreurs : la réponse sans le signe, x (l'opposé), −x (recopié). ×3

**D. Diviser des fractions · Cours** (4-012)

1. C3 « Carte : diviser par une fraction » : diviser par un nombre non nul, c'est multiplier par son inverse ;
   a/b ÷ c/d = a/b × d/c ; une fraction à étages se lit comme une division ; a/b ÷ n = a/(b × n) ; le signe par la
   règle des signes ; 2/3 ÷ 4/5 = 2/3 × 5/4 = 10/12 = 5/6.
2. C4 « Cours : diviser des fractions, vrai ou faux », 4 var. : a/b ÷ c/d = a/b × d/c (vrai) ; a/b ÷ c/d = b/a × c/d
   (faux) ; diviser par 1/n, c'est multiplier par n (vrai) ; (−a/b) ÷ (−c/d) est négatif (faux). ×4

**E. Diviser des fractions · Méthodes** (4-012)

1. M2 « Méthode : diviser par une fraction, que faire ? », 3 var. : a/b ÷ c/d → multiplier a/b par d/c (pièges :
   b/a × c/d ; a ÷ c sur b ÷ d ; même dénominateur) ; fraction à étages → la lire a/b ÷ c/d, puis multiplier par
   l'inverse (pièges : multiplier les quatre nombres ; a ÷ b et c ÷ d ; a/b × c/d) ; a/b ÷ n → multiplier par 1/n,
   donc le dénominateur par n (pièges : diviser a et b par n ; multiplier a par n ; a/b × n). ×3

**F. Diviser des fractions · Applications** (4-012)

1. A2 « Diviser des fractions avec des signes », 3 var., résultat irréductible :
   - v0 (−a/b) ÷ c/d et v1 a/b ÷ (−c/d) → −ad/bc ; erreurs : le résultat sans le signe, la première fraction
     renversée (−bc/ad), le produit sans renverser (−ac/bd) ;
   - v2 (−a/b) ÷ (−n) → a/(bn) ; erreurs : −a/(bn) (signe faux), an/b (numérateur multiplié), bn/a (résultat
     renversé). ×3

**G. Calculs avec des fractions · Cours** (4-013)

1. C5 « Carte : calculer une expression avec des fractions » : mêmes priorités qu'avec les entiers ; le même
   dénominateur ne sert qu'à + et − ; simplifier à chaque étape ; 1/2 + 3/4 × 2/3 = 1 ; (1/2 + 1/3) ÷ 5/6 = 1.
2. C6 « Cours : priorités avec des fractions, vrai ou faux », 3 var. : pour a/b + c/d × e/f, on commence par
   l'addition (faux) ; dans (a/b + c/b) × e/f, on calcule d'abord la parenthèse (vrai) ; pour a/b − c/d ÷ e/f, on
   met d'abord les trois au même dénominateur (faux). ×3

**H. Calculs avec des fractions · Méthodes** (4-013)

1. M3 « Méthode : expression avec des fractions, par où commencer ? », 3 var. : a/b − c/d × e/f → le produit
   (pièges : la soustraction ; les trois au même dénominateur ; de gauche à droite) ; (a/b + c/d) ÷ e/f → la somme,
   au même dénominateur (pièges : diviser chaque fraction ; renverser a/b ; multiplier par e/f) ; a/b ÷ c/d + e/f →
   la division, en multipliant par d/c (pièges : c/d + e/f d'abord ; les trois au même dénominateur ; renverser
   e/f). ×3

**I. Calculs avec des fractions · Applications** (4-013)

1. A3 « Expression avec une division de fractions », 3 var., résultat irréductible :
   - v0 a/b + c/d ÷ e/f ; erreurs : de gauche à droite ((a/b + c/d) ÷ e/f), division sans renverser
     (a/b + c/d × e/f), c/d renversée au lieu de e/f ;
   - v1 (a/b − c/d) ÷ e/f ; erreurs : parenthèse ignorée (a/b − c/d ÷ e/f), sans renverser (× e/f), quotient
     renversé (e/f ÷ (a/b − c/d)) ;
   - v2 a/b ÷ c/d − e/f ; erreurs : la soustraction d'abord (a/b ÷ (c/d − e/f)), sans renverser (a/b × c/d − e/f),
     la première renversée (b/a × d/c − e/f). ×3

**N. Publiés repris, erreurs prévues ajoutées** (`export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; seuls `expectedErrors` et les specs changent ; 3 par case,
vérifiées sur les tirages) :

- `4115768c` v0 (inverse de a) : −a (l'opposé), a (recopié), −1/a ; v1 (inverse de 1/a) : 1/a (recopié), −a, −1/a ;
  v2 (inverse de a/b) : −a/b (l'opposé), a/b (recopié), −b/a.
- `62eae788` v0 (a × ? = 1) : −a, a, 1 − a ; v1 (inverse d'un décimal x) : −x (l'opposé), x (recopié), le nombre
  sans la virgule (0,25 → 25), gardés quand ils égalent la réponse ; v2 : choix, rien.
- `30a906e7`, `2cefbf89` (a/c ÷ d/b) : première renversée (bc/ad), produit sans renverser (ad/bc), les deux
  renversées (cd/ab) ; `3527eaae`, `9c8d35a9` (a/c ÷ b) : ab/c (numérateur multiplié), bc/a (renversé), a/c
  (recopié) ; `a395f569` (a ÷ c/b) : ac/b (sans renverser), c/(ab) (renversé), a/(bc).
- `a270c7aa` v0 à v3 : de gauche à droite ; parenthèses ignorées ; même dénominateur gardé pour le produit ; en v3,
  le signe de −a/b oublié (trois de ces erreurs sont déjà dans ses specs, pas en erreurs prévues).
- `05818fa0` v0 (argent dépensé en tout) : 1/p + 1/q (le reste oublié), 1/p × 1/q, ce qui reste ; v1 (verres) :
  a/b × 1/c, le quotient renversé (1/c ÷ a/b), a × c ; v2 (ficelle) : n × a/b, n ÷ a, n × b.
- `93998734` v0 (3e, élèves de 3e) : la somme des fractions au lieu du reste, numérateurs et dénominateurs ajoutés,
  1 moins la première fraction seule ; v1 (argent de départ) : le reste lui-même, le reste ÷ la dernière fraction
  restante, le reste × la somme des fractions dépensées.

Bilans : chaque neuf évaluable y entre une fois au moins : partie 1 → C2, M1, A1, C4, M2, A2 ; partie 2 → C6, M3,
A3.

## Journal

- 2026-12-19 : chapitre retrouvé (5 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
- 2026-12-19 : découpage et composition validés (« oui », réponses 1 à 4 : oui) ; phase 0 du lot proposée. Titres
  neufs vérifiés libres en prod ; aucun autre chantier ne modifie les 10 publiés à compléter.
- 2026-12-19 : phase 0 validée (« oui »).
- 2026-12-19 : lot écrit. 12 modèles neufs ([`questions/series-4e-inverse.py`](questions/series-4e-inverse.py),
  dossier `scripts/questions/4e-series-inverse/`) : specs vertes ; erreurs prévues des Applications A1, A2, A3
  vérifiées sur 7 065 tirages (aucune n'égale la réponse ni une autre erreur ; collisions de A3 écartées par
  conditions) ; simulation contre la prod : 12 à créer, 0 homonyme ; essai local (copie) : 12 brouillons, aperçu admin
  de M1, C3, A2, A3 à 390 px, 0 erreur de console. Erreurs prévues des 10 publiés
  ([`questions/series-4e-inverse-erreurs.py`](questions/series-4e-inverse-erreurs.py), lot `inverse-erreurs-4`) :
  37 311 tirages, 5 gardes `{{if}}` (doublon inerte) et une garde de dénominateur nul, 57 specs ajoutées, vertes ;
  seuls `expectedErrors` et les specs ajoutées changent ; simulation d'`update-published-questions` : 10 cibles.
  Écarts à la phase 0 : `93998734` v1, « reste × somme des fractions dépensées » (aucun raisonnement d'élève)
  remplacé par « seconde fraction prise sur tout l'argent » (reste ÷ (1 − a/b − c/d), déjà dans ses specs) ;
  `a270c7aa` : 3e erreur ajoutée par variation (v0 dénominateur multiplié par c, v1 produit en croix, v2 premier
  terme seul), v3 « signe oublié » = résultat sans son signe (comme sa spec 8/21) ; options-pièges de choix qui
  coïncidaient remplacées : M1 v1 (« 1 − (−a/b) »), M2 v2 (« numérateur et dénominateur multipliés par n »), M3 v0
  (« renverser f/g »), M3 v1 (« diviser chaque fraction » est juste : remplacé par « renverser a/b » et « additionner
  numérateurs et dénominateurs »). `93998734` v2 (réservoir, hors séries) reste sans erreur prévue.
- 2026-12-19 : #4294 mergée. Worktree de rangement ouvert ; simulations rejouées : 12 à créer, 10 cibles. Écritures
  demandées à David.
- 2026-12-19 : 12 brouillons créés par David (C1 `cc4196f2` … A3 `fe9bd8f6`) ; `update-published-questions --lot
inverse-erreurs-4 --publier` par David : 10 modifiés, vérifié en prod (19 cases avec erreurs prévues, toujours
  publiés). Migration `20261219154814_questions_4_series_inverse_rangement_tags.sql` : test vert avec
  (893), 4 échecs sans.
- 2026-12-19 : `security-auditor` : aucun finding bloquant (12 ids seuls, aucun objet de sécurité, gardes mesurées en
  prod, seule migration en attente). PR de rangement ouverte.
- 2026-12-19 : #4296 mergée (garde des horodatages verte) ; `db push --dry-run` : seule notre migration. `db:migrate`
  demandé à David.
- 2026-12-19 : `db:migrate` de David : « up to date », la migration avait été poussée par le `db:migrate` d'une autre
  session ; lue dans `schema_migrations`, rangement vérifié en prod (12 nœuds, 12 points). Relecture demandée.

- 2026-12-19 : relecture : « je valide ». Simulation de `publier-lot` : 12 passent ; publication demandée à David.
  Fichier des séries (`scripts/series/chapitres/4-inverse.json`, générateur
  [`questions/series-4e-inverse-fichier.py`](questions/series-4e-inverse-fichier.py)) : 14 séries, 89 items (85
  questions + 4 cartes) ; essai local (modèle « Diviser par une fraction 4e (essai) », chapitre dans « 6B West Bay ») :
  14 enregistrées, rattachées, publiées, relance vide, page du prof vue (Préparation, 2 parties, bilans en fin de
  partie), 0 erreur de console.
- 2026-12-19 : 12/12 publiés par David (`publier-lot --publier`, statut relu). Simulation contre la prod : 14 prêtes,
  0 refus. `--publier` par David : 14 enregistrées, 14 rattachées, 0 chapitre lié. Vérifié en prod : 14
  rattachements, 13 typées avec notion et partie, 1 en Préparation.
