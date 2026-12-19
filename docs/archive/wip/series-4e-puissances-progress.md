# Chantier `series-4e-puissances` — séries « Je vérifie que j'ai compris », les puissances (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : chantier clos._

- **État** : clos. 9 modèles neufs publiés, 10 publiés complétés (erreurs prévues), 12 séries en prod
  (`scripts/series/chapitres/4-puissances.json`) · **Prochaine action** : aucune · **En attente de David** : rien ·
  **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Abréger un produit répété : les puissances »**, `d1d3ccc6-a4dd-4e31-81aa-7bdb47cef369`,
  grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-015** (définir les puissances d'exposant positif), nœud « définition » `9ab3a0d8` (sous
  « Puissances : sens et écritures » `81bb757f`) ; **4-016** (multiplier des puissances d'un même nombre) et
  **4-017** (même exposant), nœud « produit de puissances » `f713c47b` (sous « Puissances : calculs » `0440f40d`) ;
  **4-018** (problèmes), nœud « Puissances : calculs » `0440f40d`. Nœud « puissances de 10 » `ba16f838`, sous
  « Puissances : sens et écritures ».
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : 2² = 4, 2³ = 8, 3³ = 27 ;
  10² = 100, 10³ = 1 000.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                   | Publiés de 4e                                                                      | Empruntables                                                                       | Manque                                      |
| ----------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------- |
| Définition d'une puissance    | `3fe98dd9` (8 var.), `d9f2003b` (6), `9f660581` (2), `dfe8ca79` (2, trous : Cours) | 2de `8fb1a23a`, `f6d63dfa`, `fbb2d0da` (écartés)                                   | Cours, Méthodes, valeur et signe de aⁿ      |
| Puissances de 10              | `2d8e7948`, `ac0e5b62`, `ae8ad17a` (1 var. chacun)                                 | 5e `7b08589b` (Préparation)                                                        | Cours                                       |
| Produit de puissances         | `27d0361f`, `de2cd6a1` (1 var.), `2e9b26b0` (4, v3 choix : Cours)                  | 3e : `50c3bc2f` v0, v2 ; `31f959ed` v0, v1 ; `78029184` v2, v3 ; `58e55361` v0, v1 | carte de Cours, Méthode, a × aⁿ, 3 facteurs |
| Problèmes avec des puissances | `0fe6015f` (5 var.)                                                                | —                                                                                  | —                                           |
| Préparation                   | —                                                                                  | 5e : `3107454a`, `7b08589b`, `5edc1514`, `9d9b2301`                                | aucun Cours de 5e                           |

**Aucun Cours, aucune Méthode de 4e.** Erreurs prévues : aucune sur les 11 publiés de 4e, sauf `3fe98dd9` v6, v7.
Écartés : `bb9cff7b`, `5b627bb7` (3e, exposants négatifs) ; `3ec2075b` (carte de 3e avec le quotient) ; quotients et
exposants négatifs de 3e ; modèles de 2de.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-puissances-composition.py`](../../wip/questions/series-4e-puissances-composition.py).
Page unique : https://claude.ai/artifact/WVnrCHeNv5WAqEW2kJdkV7 (découpage et composition en tête, puis les 19
modèles publiés retenus).

| Partie                       | Groupe                        | Notion                         | Types                           |
| ---------------------------- | ----------------------------- | ------------------------------ | ------------------------------- |
| Écrire et lire une puissance | Définition d'une puissance    | définition                     | Cours · Méthodes · Applications |
| Écrire et lire une puissance | Puissances de 10              | puissances de 10               | Cours · Applications            |
| Écrire et lire une puissance | —                             | Puissances : sens et écritures | Bilan                           |
| Calculer avec des puissances | Produit de puissances         | produit de puissances          | Cours · Méthodes · Applications |
| Calculer avec des puissances | Problèmes avec des puissances | Puissances : calculs           | Problèmes                       |
| Calculer avec des puissances | —                             | Puissances : calculs           | Bilan                           |

12 séries (11 du bloc, 1 de Préparation), 81 questions et 3 cartes (`--total`). **9 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 2 Cours vrai/faux (C2, C4), 2 Méthodes (M1, M2), 2 Applications (A1
valeur et signe d'une puissance, A2 a × aⁿ et trois facteurs). Bilans : 11 et 11 questions.

### Questions posées à David

1. Préparation « Carrés et cubes de 5e » (6 questions de 5e, sans Cours), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
2. `niveauxAcceptes: ["3"]` : 4 modèles de 3e (`50c3bc2f`, `31f959ed`, `78029184`, `58e55361`), seulement leurs
   variations sans quotient ni exposant négatif, dans les Cours et Méthodes du produit ? Recommandation : oui.
3. Erreurs prévues des publiés de 4e repris qui n'en ont pas (10 modèles), dans le même lot ? Recommandation : oui.
4. Deux Applications neuves (A1 valeur et signe de aⁿ, A2 a × aⁿ et trois facteurs), que l'existant ne tire jamais ?
   Recommandation : oui.

### Réponse de David (2026-12-19)

« oui » : découpage et composition validés ; **1. oui** (`niveauxPreparation: ["5"]`) ; **2. oui**
(`niveauxAcceptes: ["3"]`) ; **3. oui** (erreurs prévues des 10 publiés, même lot) ; **4. oui** (A1, A2).

## Lot des modèles : phase 0 (proposée et validée le 2026-12-19)

9 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (4-015 →
« définition » ; 4-016 → « produit de puissances » ; chaque point est sur ce nœud, lu en base). C3 et C4 (puissances de 10) portent 4-015 : rangés sous « définition », la série gardant la notion « puissances de 10 ». Titres libres en prod
(vérifié). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 2 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; **Applications** = saisie.
Chaque variation a un coup de pouce et une correction (sans « 1. » en tête). Nombres tirés partout où la phrase le
permet. Énoncés ([enonces-redaction.md](../../pratiques/enonces-redaction.md)) : vrai/faux = une affirmation ; choix =
phrase à trou ; Applications : consigne commune en `exerciseInstruction` (`Calcule.`, `Écris sous la forme d'une
seule puissance.`), l'énoncé ne garde que la formule ; `$$…$$` seulement en fin de phrase.

Erreurs prévues : 3 par case des Applications neuves (cartes, vrai/faux et choix n'en prennent pas : le piège de
chaque option va dans la correction), vérifiées sur tous les tirages par script : aucune n'égale la bonne réponse,
deux d'une même case ne coïncident pas (sinon garde `{{if}}`).

**A. Définition d'une puissance · Cours** (4-015)

1. C1 « Carte : la définition d'une puissance » : aⁿ = a × … × a (n facteurs, n ≥ 1) ; base, exposant ; a¹ = a,
   a⁰ = 1 (a ≠ 0) ; « au carré », « au cube » ; aⁿ ≠ a × n (2⁵ = 32, 2 × 5 = 10) ; (−3)² = 9 mais −3² = −9 ;
   base négative : exposant pair → positif, impair → négatif.
2. C2 « Cours : la définition d'une puissance, vrai ou faux », 4 var. : aⁿ = a × n (faux) ; (−a)ⁿ, n pair, est
   positif (vrai) ; −a² = a² (faux) ; a⁰ = 0 (faux : 1). ×4

**B. Définition d'une puissance · Méthodes** (4-015)

1. M1 « Méthode : calculer une puissance, par où commencer ? », 3 var. : (−a)ⁿ → multiplier −a n fois par
   lui-même (pièges : aⁿ puis un signe moins ; −a × n ; n × n × … ) ; −aⁿ → aⁿ, puis l'opposé (pièges : (−a) × … ×
   (−a) ; −a × n ; a × n puis l'opposé) ; k × aⁿ → aⁿ d'abord, puis × k (pièges : (k × a)ⁿ ; k × a × n ; k × a + n). ×3

**C. Définition d'une puissance · Applications** (4-015) — A1 « Valeur et signe d'une puissance », `Calcule.`

- v0 aⁿ (a de 2 à 5, n de 2 à 5, aⁿ ≤ 625) ; erreurs : a × n, aⁿ⁻¹ (un facteur de moins), nᵃ (base et exposant
  échangés ; garde quand nᵃ = aⁿ, 2⁴ = 4² : aⁿ⁺¹) ;
- v1 (−a)ⁿ (a de 2 à 5, n de 3 à 5) ; erreurs : le résultat au signe contraire, −a × n, (−a)ⁿ⁻¹. ×2

**D. Puissances de 10 · Cours** (4-015)

1. C3 « Carte : les puissances de 10 » : 10ⁿ = 1 suivi de n zéros ; 10¹ = 10 ; 10⁰ = 1 ; k × 10ⁿ = k suivi de n
   zéros (7 × 10⁴ = 70 000) ; 10ⁿ ≠ 10 × n.
2. C4 « Cours : les puissances de 10, vrai ou faux », 3 var. : 10ⁿ = 10 × n (faux) ; 10⁶ = un million (vrai) ;
   10⁰ = 0 (faux). ×3

**E. Produit de puissances · Cours** (4-016)

1. C5 « Carte : multiplier des puissances » : aᵐ × aⁿ = aᵐ⁺ⁿ (2³ × 2² = 2⁵, on compte les facteurs) ;
   aⁿ × bⁿ = (a × b)ⁿ (2³ × 5³ = 10³) ; a × aⁿ = aⁿ⁺¹ ; aucune règle pour aᵐ + aⁿ, ni pour aᵐ × bⁿ (bases et exposants
   différents) : on calcule chaque puissance. Point 4-016 (le modèle n'en porte qu'un ; 4-017 est sur le même nœud).

**F. Produit de puissances · Méthodes** (4-016)

1. M2 « Méthode : multiplier des puissances, que faire ? », 3 var. : aᵐ × aⁿ → ajouter les exposants (pièges :
   les multiplier ; multiplier les bases et ajouter les exposants ; impossible, les exposants diffèrent) ; a × aⁿ →
   écrire a = a¹, puis ajouter (pièges : garder aⁿ ; écrire n × a ; multiplier 1 et n) ; (a × b)ⁿ → calculer a × b,
   puis la puissance (pièges : a × bⁿ ; aⁿ × b ; a × b × n). ×3

**G. Produit de puissances · Applications** (4-016) — A2 « Écrire un produit de puissances sous une seule
puissance », `Écris sous la forme d'une seule puissance.`, base nombre (2 à 9) ou lettre

- v0 a × aⁿ (ou aⁿ × a) ; erreurs : aⁿ (le facteur sans exposant oublié), (a²)ⁿ (bases multipliées : 9ⁿ pour 3 ;
  a²ⁿ pour une lettre) ; 2 erreurs seulement : aucune troisième erreur d'élève réelle (raison gardée ici) ;
- v1 aᵐ × aⁿ × aᵖ (exposants de 2 à 5) ; erreurs : aᵐⁿᵖ (exposants multipliés), aᵐ⁺ⁿ (un facteur oublié), bases
  multipliées (27ᵐ⁺ⁿ⁺ᵖ pour 3 ; a³⁽ᵐ⁺ⁿ⁺ᵖ⁾ pour une lettre). ×2

**N. Publiés repris, erreurs prévues ajoutées** (`export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; seuls `expectedErrors` et les specs changent ; 3 par case,
vérifiées sur les tirages, gardes `{{if}}` si une erreur égale la réponse) :

- `3fe98dd9` v0–v5 (aⁿ → produit) : a × n ; n − 1 facteurs ; n + 1 facteurs (v6, v7 en ont déjà).
- `d9f2003b` v0–v5 (produit → aⁿ) : n × a ; aⁿ⁻¹ ; aⁿ⁺¹.
- `9f660581` v0 ((−a)²) : −a² (résultat négatif), 2 × (−a), 2a ; v1 (−a²) : a², −2a, 2a.
- `2d8e7948` (10ᵃ en décimal, a de 0 à 5) : 10 × a, un zéro de trop, un zéro de moins (gardes pour a = 0).
- `ac0e5b62` (b × 10ᵃ en entier) : un zéro de trop, un zéro de moins, b × 10 × a (gardes pour a = 0, 1).
- `ae8ad17a` (entier → b × 10ᵃ) : b × 10ᵃ⁺¹ (exposant = nombre de chiffres), b × 10ᵃ⁻¹, 10ᵃ (b oublié).
- `27d0361f` (aᵇ × aᶜ) : aᵇᶜ (exposants multipliés), (a²)ᵇ⁺ᶜ (bases multipliées), a^max(b, c).
- `de2cd6a1` (10ᵇ × 10ᶜ) : 10ᵇᶜ, 100ᵇ⁺ᶜ (bases multipliées), 20ᵇ⁺ᶜ (bases ajoutées).
- `2e9b26b0` v0 ((a × b)ⁿ = a^? × b^?, chaque case) : 1, 2n, n² (garde n = 2 : n + 1) ; v1 (aⁿ × bⁿ) : (ab)²ⁿ,
  (a + b)ⁿ — 2 seulement, pas de troisième erreur réelle ; v2 (2ⁿ × 5ⁿ) : la valeur de 10²ⁿ, 7ⁿ, 10 × n ; v3 : choix.
- `0fe6015f` v0 (bactéries : exposant | valeur) : n + 1, n − 1, 2 | 2 × n, n², 2ⁿ⁺¹ ; v1 (message) : n + 1, n − 1, 3 |
  3 × n, n³, 3ⁿ⁺¹ ; v2 (cadenas) : 10, k + 1, k − 1 | 10 × k, 9ᵏ, 10ᵏ⁻¹ ; v3 (volume) : k + 3, k, k³ (garde k = 1) ;
  v4 : choix.

Bilans : chaque neuf évaluable y entre une fois au moins : partie 1 → C2, M1, A1, C4 ; partie 2 → M2, A2.

## Journal

- 2026-12-19 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
- 2026-12-19 : découpage et composition validés (« oui », réponses 1 à 4 : oui) ; phase 0 du lot proposée. Titres
  neufs libres en prod ; aucun autre chantier ne modifie les 10 publiés à compléter.
- 2026-12-19 : phase 0 validée (« oui »).
- 2026-12-19 : lot écrit. 9 modèles neufs ([`questions/series-4e-puissances.py`](../../wip/questions/series-4e-puissances.py),
  dossier `scripts/questions/4e-series-puissances/`) : specs vertes ; erreurs prévues de A1, A2 vérifiées sur 56
  tirages (gardes « doublon inerte » : A1 v0 quand a × n = aⁿ⁻¹, 2 × 4 et 3 × 3 ; A1 v1 pour (−2)⁴ ; A2 v1 sans le
  tirage 3, 3, 3) ; M1 v0, v1 à exposant pair seulement (avec un impair, un piège donnerait le bon résultat) ; M2 v2
  sur les couples 4 × 25, 5 × 20, 20 × 5, 25 × 4 ; simulation contre la prod : 9 à créer, 0 homonyme ; essai local
  (copie) : 9 brouillons, aperçu admin de A1, A2, M1, C1 sur petit téléphone, 0 erreur de console. Erreurs prévues des
  10 publiés ([`questions/series-4e-puissances-erreurs.py`](../../wip/questions/series-4e-puissances-erreurs.py), lot
  `puissances-erreurs-4`, par un agent `pedagogy-expert`) : 89 erreurs, 729 tirages, 17 gardes, specs vertes ; seuls
  `expectedErrors` et les specs ajoutées changent ; simulation d'`update-published-questions` : 10 cibles. Écart à la
  phase 0 : `27d0361f` et `de2cd6a1`, la 3e erreur « bases multipliées » ne s'écrit pas dans une case d'exposant :
  remplacée par « exposants soustraits » (|b − c|, confusion avec le quotient). Fichier des séries
  ([`questions/series-4e-puissances-fichier.py`](../../wip/questions/series-4e-puissances-fichier.py)) : 12 séries, 84 items
  (81 questions + 3 cartes) ; essai local (modèle « Puissances 4e (essai) », chapitre dans « 6B West Bay ») : 12
  enregistrées, rattachées, publiées, relance vide, page du prof vue (Préparation, 2 parties, bilans en fin de
  partie), 0 erreur de console.
- 2026-12-19 : #4321 mergée. Worktree de rangement ouvert ; simulations rejouées : 9 à créer, 10 cibles. 9 brouillons
  créés par David (C1 `7f0b4870` … A2 `138995d7`) ; `update-published-questions --lot puissances-erreurs-4 --publier`
  par David : 10 modifiés, vérifié en prod (32 cases avec erreurs prévues, toujours publiés). Migration
  `20261219191146_questions_4_series_puissances_rangement_tags.sql` : test vert avec (914), 5 échecs sans.
  `security-auditor` : aucun finding ; en attente en prod avec elle : `20261219183851_polonais_duel_pack_fractions`
  (#4320, élargit une contrainte CHECK, additive).
- 2026-12-19 : #4323 mergée ; `db push --dry-run` : seule notre migration (celle du duel polonais déjà poussée).
  `db:migrate` de David ; rangement vérifié en prod (9 nœuds, 9 points, toujours en brouillon). Relecture demandée
  (les 9 sont les seuls brouillons de 4e).
- 2026-12-19 : relecture : « je valide ». Simulation de `publier-lot` : 9 passent ; 9/9 publiés par David (statut relu).
  Fichier des séries généré (12 séries, 84 items) ; simulation contre la prod : 12 prêtes, 0 refus. `--publier` par
  David : 12 enregistrées, 12 rattachées, 0 chapitre lié. Vérifié en prod : 12 rattachements, 11 typées avec notion et
  partie, 1 en Préparation. Préparations des autres années : la ligne « Puissances » du journal de 3e ne demande rien
  (« rien ne manque ») ; aucune autre ne l'attendait. Chapitre clos.
