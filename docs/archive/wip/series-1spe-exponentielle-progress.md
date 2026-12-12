# Chantier `series-1spe-exponentielle` — séries « Je vérifie que j'ai compris », Fonction exponentielle (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-12, après #3900 et `db:migrate` : chantier clos, journal versé aux archives._

- **État** : clos. 23 séries en prod, rattachées au modèle « Modéliser un phénomène explosif : la fonction
  exponentielle » (`e1405a47`, `draft`) ; 10 modèles déplacés de la Dérivation sous la Fonction exponentielle
  (migration `20261212144314`, jouée). Rien de neuf pour `docs/systeme/` ; règle « notion = rangement du groupe »
  et piège « modèles rangés sous un chapitre antérieur » ajoutés au skill `series-chapitre`.
- **En attente de David** : lier un chapitre de classe au modèle (aucun aujourd'hui) pour que les séries s'y diffusent.

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Modéliser un phénomène explosif : la fonction exponentielle »**,
  `e1405a47-2aeb-46a5-891f-9cdf6a6a209c`, grades `1_SPE`, statut `draft`, créé le 2026-12-12.
- Chapitres de classe liés (non détachés) : **0**. Aucune série rattachée.
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan.
- Nom court du niveau : « 1ère Spé ». Chapitres déjà faits en 1re spé : probabilités, suites, dérivation.
- La Dérivation a laissé ici 10 modèles d'exponentielle (`2f0add65`, `496f958d`, `4c5c5839`, `cffdd283`,
  `9765d776`, `15d3aaa0`, `a86fc757`, `9a04eb9f`, `c7b5130d`, `f61ddbbb`) ; les Suites ont gardé
  « croissance linéaire ou exponentielle » (1SPE-379) dans leur partie Modéliser.

## BO (transcription `1_SPE.md` et PDF `static/programmes/1re-specialite.pdf`, identiques)

- Contenus : définition (unique fonction dérivable, f′ = f, f(0) = 1, admise ; exp(x)) ; exp(x + y) = exp(x)exp(y),
  exp(x)exp(−x) = 1, nombre e, notation eˣ ; signe, sens de variation, courbe ; lien avec les suites géométriques.
- Capacités : transformer une expression (propriétés algébriques) ; dérivée de t ↦ e^{at} ; représenter
  t ↦ e^{−kt} et t ↦ e^{kt} (k > 0) ; modéliser une croissance / décroissance exponentielle (capital à taux fixe,
  radioactivité ; l'introduction de l'Analyse cite aussi la dilution).
- Algorithmes : méthode d'Euler ; valeur approchée de e par ((1 + 1/n)ⁿ).
- **Démonstrations : aucune.** Le BO n'a qu'une rubrique « Approfondissements possibles » : unicité (300),
  exp(x + y) = exp(x)exp(y) (301), exp strictement positive et croissante (302).

## Points du programme (prod)

Notion **Fonction exponentielle** (branche Fonctions).

| Rangement                                   | Points de 1re spé                                                                           |
| ------------------------------------------- | ------------------------------------------------------------------------------------------- |
| notion Fonction exponentielle               | 289 définition · 292 signe · 298 [algo] Euler · 299 [algo] e · 300 [approf.] unicité        |
| sous-notion propriétés algébriques          | 290 exp(x + y) · 404 exp(x)exp(−x) = 1 · 291 nombre e, eˣ · 294 transformer · 301 [approf.] |
| sous-notion variations                      | 405 sens de variation · 302 [approf.] positive et croissante                                |
| sous-notion courbe                          | 406 courbe · 296 e^{−kt} · 407 e^{kt}                                                       |
| sous-notion dérivée                         | 295 dérivée de t ↦ e^{at}                                                                   |
| sous-notion croissance et décroissance exp. | 293 et 374 lien avec les suites géométriques · 297 modéliser                                |

Autres niveaux sous la même notion (pour l'inventaire) : 1re gén. (fonctions aˣ, croissance exponentielle),
Tle techno (aˣ, propriétés), Tle spé / Tle comp. (équations et inéquations, transformer une écriture).

## Découpage proposé (validation 1)

| Partie                   | Groupe                                    | Rangement                              | Types                                       |
| ------------------------ | ----------------------------------------- | -------------------------------------- | ------------------------------------------- |
| Définition et propriétés | Définition et nombre e (nommé)            | notion Fonction exponentielle          | Cours                                       |
| Définition et propriétés | Propriétés algébriques                    | sous-notion propriétés algébriques     | Cours · Méthodes · Applications             |
| Définition et propriétés | Valeur approchée de e (nommé)             | notion Fonction exponentielle          | Algorithmes                                 |
| Définition et propriétés | Bilan                                     | —                                      | Bilan                                       |
| Étude et modélisation    | Signe et variations (nommé)               | notion Fonction exponentielle          | Cours · Applications                        |
| Étude et modélisation    | Courbe                                    | sous-notion courbe                     | Cours · Applications                        |
| Étude et modélisation    | Dérivée                                   | sous-notion dérivée                    | Cours · Méthodes · Applications             |
| Étude et modélisation    | Méthode d'Euler (nommé)                   | notion Fonction exponentielle          | Algorithmes                                 |
| Étude et modélisation    | Croissance et décroissance exponentielles | sous-notion croissance et décroissance | Cours · Méthodes · Applications · Problèmes |
| Étude et modélisation    | Bilan (sans doute Bilan 1 / Bilan 2)      | —                                      | Bilan                                       |

19 séries. Choix faits :

- **Pas de Démonstrations** : le BO n'en liste aucune (question 1).
- Pas d'Applications pour la définition : la vérifier (f′ = f, f(0) = 1) tient en deux questions de Cours.
- Pas de Méthodes pour le signe, les variations, la courbe : une seule démarche à chaque fois.
- Méthodes de la Dérivée : reconnaître la forme (k·e^{at}, produit u·e^{at}, quotient) et choisir la formule ;
  étudier les variations de x ↦ (ax + b)eˣ (le signe de f′ = signe du facteur affine, car eˣ > 0).
- Méthodes de la croissance exponentielle : temps discret (suite géométrique) ou continu (e^{kt}) ; croissance ou
  décroissance selon le signe de k.
- Deux parties et non trois : une partie « Modéliser » d'un seul groupe aurait un bilan presque identique à ses
  Applications et Problèmes.

## Questions posées à David (validation 1)

1. Démonstrations : aucune (le BO n'en liste pas), ou une série tirée des approfondissements (302 « positive et
   croissante », 301) ?
2. Équations et inéquations eᵃ = eᵇ, eᵃ < eᵇ ⟺ a < b : le BO de 1re spé ne les nomme pas (points de Tle), mais la
   stricte croissance les donne. Dans la série « Signe et variations · Applications », ou laissées à la Terminale ?
3. Deux parties (proposé) ou trois (avec « Modéliser une croissance exponentielle » à part) ?

## Réponses de David (2026-12-12)

Recommandations demandées, puis :

1. **Démonstrations : on les fait, « non tagués (hors programme) »**. Ajoutées au découpage : une série
   Démonstrations par groupe concerné (Définition et nombre e : unicité ; Propriétés algébriques : exp(x + y) ;
   Signe et variations : positive et croissante). Les 3 modèles existent déjà, publiés et **tagués** sur les points
   d'approfondissement 300, 301, 302 : le sens de « non tagués » est reposé à David (retirer ces tags ?).
2. **Équations et inéquations eᵃ = eᵇ, eᵃ < eᵇ : oui**, forme directe seulement (pas de ln, pas de changement de
   variable), dans « Signe et variations · Applications ».
3. **Deux parties.**

## Inventaire des modèles existants (prod, publiés, 2026-12-12)

Tous les modèles publiés rangés sous la notion Fonction exponentielle ou tagués d'un de ses points, plus les 10
laissés par la Dérivation : 66 modèles. Aucun brouillon. Les 48 utiles ont été exportés
(`export-question-templates.ts`, scratchpad) et lus variation par variation. Laissés sans export : fonctions aˣ de
1re gén. et de Tle techno (hors 1re spé), `8a28feb1` (Tle spé). Il manque les **Cours** (seulement 6 petits
choix existants) et **toutes les Méthodes** ; les Problèmes n'ont aucun modèle de 1re spé.

## Composition (validation 2)

Page à cocher par série : https://claude.ai/artifact/XogUT4NmYPaXkhReaZF77o (export de la prod en lecture seule,
`page-a-cocher.ts`, fiches rangées par série, capacité `db`). `×n` = `quantity`. **23 séries, 124 questions
tirées de l'existant, 30 modèles à écrire.**

| #   | Série                                          | Modèles (× quantité) (questions)                                                                                                  | À écrire                                                                                                                        |
| --- | ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Définition et nombre e · Cours                 | `ac3e6395`, `09432575` (2)                                                                                                        | 3 : définition f′ = f, f(0) = 1 (choix, 3 var.) ; notation eˣ, e = exp(1) (choix) ; carte                                       |
| 2   | Définition et nombre e · Démonstrations        | `57e21851` ×4 (4)                                                                                                                 | —                                                                                                                               |
| 3   | Propriétés algébriques · Cours                 | `c24d21e1` ×2, `56ec6a7c` ×2 (4)                                                                                                  | 3 : e^(a−b), (eᵃ)ⁿ (choix) ; vrai ou faux (e^(a+b) = eᵃ + eᵇ…) ; carte                                                          |
| 4   | Propriétés algébriques · Méthodes              | — (0)                                                                                                                             | 3 : quelle propriété pour écrire e^… (choix, 4 var.) ; simplifier : étapes à ranger ; développer (eˣ + a)² (choix)              |
| 5   | Propriétés algébriques · Applications          | `e6b429b4`, `6137a555`, `bd45ed7f`, `a4272b10`, `a540eb67`, chacun ×2 (10)                                                        | —                                                                                                                               |
| 6   | Propriétés algébriques · Démonstrations        | `98acee83` ×4 (4)                                                                                                                 | —                                                                                                                               |
| 7   | Valeur approchée de e · Algorithmes            | `3762e1e9` ×3, `39028797` ×3 (6)                                                                                                  | —                                                                                                                               |
| 8   | Définition et propriétés · Bilan               | les 9 évaluables de la partie ×1 (9)                                                                                              | + les neufs évaluables (≈ 6)                                                                                                    |
| 9   | Signe et variations · Cours                    | `68166a11` ×3 (3)                                                                                                                 | 3 : exp strictement croissante (choix) ; eᵃ < eᵇ ⟺ a < b (vrai ou faux) ; carte                                                 |
| 10  | Signe et variations · Applications             | `6fe11613`, `7179a3b5` ×2, `e572933c`, `6a5e58da` ×2, `d73d7929` ×2, `9a4592bf` ×2, `a90f018e`, `b72f757b` (12)                   | —                                                                                                                               |
| 11  | Signe et variations · Démonstrations           | `14e1838e` ×4 (4)                                                                                                                 | —                                                                                                                               |
| 12  | Courbe · Cours                                 | — (0)                                                                                                                             | 3 : courbe de exp, (0 ; 1), tangente y = x + 1 (choix) ; e^(kt) / e^(−kt) selon k (choix) ; carte                               |
| 13  | Courbe · Applications                          | `a2852ea5` ×3, `5a132ffc` ×3, `f40e8a4a` ×3, `9765d776` (10)                                                                      | —                                                                                                                               |
| 14  | Dérivée · Cours                                | — (0)                                                                                                                             | 3 : (e^(at))′ = a·e^(at) (choix) ; vrai ou faux ; carte                                                                         |
| 15  | Dérivée · Méthodes                             | — (0)                                                                                                                             | 3 : reconnaître la forme → formule (choix) ; variations de (ax + b)eˣ : étapes à ranger ; signe de (ax + b)e^(kx) (choix)       |
| 16  | Dérivée · Applications                         | `227f2c9c` ×2, `cffdd283`, `496f958d`, `2f0add65`, `4c5c5839` ×2, `15d3aaa0`, `9a04eb9f`, `c7b5130d`, `f61ddbbb`, `a86fc757` (12) | —                                                                                                                               |
| 17  | Méthode d'Euler · Algorithmes                  | `a6d5ec1e` ×3, `3907ac69` ×3 (6)                                                                                                  | —                                                                                                                               |
| 18  | Croissance et décroissance exp. · Cours        | — (0)                                                                                                                             | 3 : C·e^(kt) croissante / décroissante selon k (choix) ; (e^(kn)) géométrique de raison eᵏ (choix) ; carte discret ↔ continu    |
| 19  | Croissance et décroissance exp. · Méthodes     | — (0)                                                                                                                             | 3 : discret ou continu ? (choix) ; facteur sur une durée d : e^(kd) (choix) ; taux fixe → suite géométrique (étapes)            |
| 20  | Croissance et décroissance exp. · Applications | `ca8f40c2` ×2, `22141fa4` ×3, `245b4eb1` ×2, **1re gén.** `6c83bcee` ×2, `33098914` (10)                                          | —                                                                                                                               |
| 21  | Croissance et décroissance exp. · Problèmes    | — (0)                                                                                                                             | 3 : radioactivité m₀e^(−kt) ; capital (géométrique et continu, taux équivalent eᵏ − 1) ; dilution, seuil par tableau de valeurs |
| 22  | Étude et modélisation · Bilan 1                | signe, variations, courbe : 13 ×1 (13)                                                                                            | + neufs évaluables (≈ 4)                                                                                                        |
| 23  | Étude et modélisation · Bilan 2                | dérivée, croissance : 15 ×1 (15)                                                                                                  | + neufs évaluables (≈ 10)                                                                                                       |

Recommandations (à valider) :

1. **`niveauxAcceptes: 1_GEN`** pour `6c83bcee` (reconnaître une évolution exponentielle, discret / continu) et
   `33098914` (ordre de grandeur). `4de7638a` écarté : il modélise par aˣ (0,9ᵗ), que la 1re spé ne définit pas.
2. Écartés, Terminale : `560effd0`, `66f033c1`, `f0a6ec4e` (ces deux-là demandent ln).
3. Algorithmes : « faire tourner / compléter » puis « écrire » : une progression, les deux modèles gardés.
4. `15d3aaa0` (tangente en a) en Dérivée · Applications ; `9765d776` (tangente en 0) en Courbe.
5. Dérivée · Applications ramenée à 12 questions (8 dériver, 4 étudier) ; Signe et variations · Applications : 12
   questions, 8 démarches distinctes.
6. Bilans : un exemplaire de chaque modèle évaluable de la partie (ni algorithme, ni démonstration, ni carte) + les
   neufs évaluables ; partie 2 coupée en Bilan 1 / Bilan 2.

## Réponses de David sur la composition (2026-12-12)

1. Démonstrations : **on laisse les 3 modèles rattachés** aux points d'approfondissement (300, 301, 302).
2. **1re gén. accepté** : `niveauxAcceptes: ["1_GEN"]` (`6c83bcee`, `33098914`).
3. **Composition validée** telle quelle.

## Lot des modèles : phase 0 (validation 3)

**30 modèles neufs**, en brouillon, `grades: ['1_SPE']`, un point de 1re spé par modèle. Marqueur « question de
cours » sur les Cours et les Méthodes ; **6 cartes** (`courseCard`, modèles à part, jamais en bilan). Chaque
variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs prévues. Méthodes : choix simple ou
étapes à ranger, jamais de calcul. Pas de variable `e` (Euler). Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

**A. Définition et nombre e · Cours** (3)

1. Définition : exp est l'unique fonction dérivable sur ℝ telle que f′ = f et f(0) = 1 — choix, 3 var. (quelle
   condition définit exp ; exp′ = ? ; exp(0) = ?) — 1SPE-289
2. Notation : exp(x) = eˣ, e = exp(1) ≈ 2,718, e¹ et e⁰ — choix, 3 var. — 1SPE-291
3. Carte : définition de exp, nombre e, notation eˣ — 1SPE-289

**B. Propriétés algébriques · Cours** (3)

1. e^(a−b) = eᵃ / eᵇ, (eᵃ)ⁿ = e^(na), 1/eᵃ = e^(−a) — choix, 3 var. — 1SPE-290
2. Vrai ou faux : e^(a+b) = eᵃ + eᵇ (faux) ; e^(2x) = (eˣ)² (vrai) ; e^(−x) = −eˣ (faux) ; e^(x²) = (eˣ)² (faux) —
   4 var. — 1SPE-294
3. Carte : les propriétés algébriques (somme, opposé, différence, puissance) — 1SPE-290

**C. Propriétés algébriques · Méthodes** (3)

1. Pour écrire A sous la forme e^…, quelle propriété ? produit → somme des exposants ; quotient → différence ;
   puissance → produit ; inverse → opposé — choix, 4 var. — 1SPE-294
2. Simplifier un quotient de produits d'exponentielles : étapes à ranger (puissances en produits d'exposants,
   produits du numérateur, quotient, réduire l'exposant) — 1SPE-294
3. Développer (eˣ + a)² : identité remarquable, puis eˣ × eˣ = e^(2x) ; quel résultat ? (choix, pièges e^(x²),
   2eˣ) — 1SPE-294

**D. Signe et variations · Cours** (3)

1. Sens de variation : exp strictement croissante sur ℝ ; tableau de variations — choix, 2 var. — 1SPE-405
2. Vrai ou faux : eᵃ < eᵇ ⟺ a < b ; eᵃ = eᵇ ⟺ a = b ; eᵃ < eᵇ ⟺ a > b (faux) — 3 var. — 1SPE-405
3. Carte : signe (eˣ > 0), variations, conséquences eᵃ = eᵇ ⟺ a = b et eᵃ < eᵇ ⟺ a < b — 1SPE-405

**E. Courbe · Cours** (3)

1. Courbe de exp : passe par (0 ; 1), au-dessus de l'axe des abscisses, tangente y = x + 1 en 0 — choix, 3 var. —
   1SPE-406
2. t ↦ e^(kt) croissante, t ↦ e^(−kt) décroissante (k > 0) ; plus k est grand, plus la variation est rapide —
   choix, 3 var. — 1SPE-407
3. Carte : allure des courbes de e^(kt) et e^(−kt) (deux courbes tracées) — 1SPE-406

**F. Dérivée · Cours** (3)

1. exp′ = exp ; (e^(at))′ = a·e^(at) — choix, 3 var. (e^(3t), e^(−t), e^(−kt)) — 1SPE-295
2. Vrai ou faux : (e^(2x))′ = e^(2x) (faux) ; (eˣ)′ = x·e^(x−1) (faux) ; (e^(−x))′ = −e^(−x) (vrai) — 3 var. —
   1SPE-295
3. Carte : dérivées de exp et de t ↦ e^(at) — 1SPE-295

**G. Dérivée · Méthodes** (3)

1. Reconnaître la forme : k·e^(at), somme, produit u·e^(at), quotient → quelle formule — choix, 4 var. — 1SPE-295
2. Variations de x ↦ (ax + b)eˣ : étapes à ranger (f′ par la dérivée d'un produit, factoriser par eˣ, eˣ > 0, signe
   du facteur affine, tableau) — 1SPE-295
3. f′(x) = (ax + b)e^(kx) : son signe est celui de… (ax + b) — choix, 2 var. — 1SPE-295

**H. Croissance et décroissance exponentielles · Cours** (3)

1. t ↦ C·e^(kt) (C > 0) : croissance si k > 0, décroissance si k < 0 — choix, 3 var. — 1SPE-297
2. La suite (e^(kn)) est géométrique de raison eᵏ — choix, 2 var. — 1SPE-293
3. Carte : temps discret (suite géométrique, raison q) ↔ temps continu (t ↦ C·e^(kt)) — 1SPE-293

**I. Croissance et décroissance exponentielles · Méthodes** (3)

1. Mesure à chaque année entière ou à tout instant : suite géométrique ou fonction e^(kt) ? — choix, 3 var. —
   1SPE-297
2. Sur une durée d, la quantité C·e^(kt) est multipliée par… e^(kd) — choix, 2 var. — 1SPE-293
3. Évolution à taux fixe de t % : coefficient multiplicateur 1 + t/100, suite géométrique, terme général — étapes à
   ranger — 1SPE-297

**J. Croissance et décroissance exponentielles · Problèmes** (3)

1. Radioactivité m(t) = m₀e^(−kt) : masse initiale, masse restante au bout de t ans (arrondi), durée où la masse
   passe sous la moitié, entre deux années entières (tableau de valeurs vertical) — 3 var. — 1SPE-297
2. Capital : intérêts composés à t % (suite géométrique), puis modèle continu C(t) = C₀e^(kt) ; capital au bout de n
   ans, taux annuel équivalent eᵏ − 1 (en %, arrondi) — 3 var. — 1SPE-297
3. Dilution : concentration C(t) = C₀e^(−kt) ; concentration au bout de t heures, seuil franchi entre deux heures
   entières (tableau de valeurs vertical) — 3 var. — 1SPE-297

Évaluables pour les bilans : tous sauf les 6 cartes (24) ; partie 1 : A1, A2, B1, B2, C1-C3 (7) ; Bilan 1 de la
partie 2 : D1, D2, E1, E2 (4) ; Bilan 2 : F1, F2, G1-G3, H1, H2, I1-I3, J1-J3 (13).

## Lot : essai (2026-12-12)

- Phase 0 validée par David (2026-12-12, « je valide. go »). Générateur
  `docs/wip/questions/series-1spe-exponentielle.py` → 30 fichiers. Écarts à la phase 0 : J2 et J3 ont **2 variations**
  (et non 3) ; la troisième aurait répété les deux autres. J1 garde ses 3 variations (masse initiale et masse
  restante ; masse restante et demi-vie ; pourcentage disparu et demi-vie). D1 : sens de variation et signe
  (eˣ > 0) ; G3 v2 : (5 − 2x)e^(−3x), exposant négatif.
- `question:specs` : 30 importables. Corrigé en route : `\dots` refusé (→ `\ldots`) ; `log` des `{{eval}}` est le
  logarithme **décimal**, `ln` le népérien (encadrement de la demi-vie faux avec `log`) ; `precision` ajoutée aux
  cases arrondies (`;aN`) ; messages d'erreur réécrits (`t = 0`, `1.03`, `0.03t`) recopiés dans les specs, et
  `m(0)` / `C(0)` remplacés par des mots. Tableaux de valeurs verticaux (5 lignes) : vérifié que la valeur arrondie
  encadre bien la moitié (ou le quart) pour tous les tirages.
- `sonde-courbes` : 0 problème (E3 : noms de courbes `C_f`, `C_g`, le LaTeX `t\mapsto…` y est refusé).
- Titres : aucun des 30 n'existe en prod (MCP, lecture seule).
- Base locale : 30 brouillons créés ; page à cocher tirée de la base locale, publiée
  (https://claude.ai/artifact/6wgU889s5zAwkzowAJLfqw, capacité `db`) ; ids locaux retirés des fichiers (diff = 30
  lignes `"id"`, puis `git restore`). `/dev/modeles` (serveur du worktree, admin) : 0 erreur de console ; les
  alertes « sans point · sans nœud » sont attendues, le rangement vient de la migration.
- **Commande pour David** (brouillons en prod, ids écrits sur ma branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-exponentielle/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-1spe-exponentielle/scripts/questions/1spe-series-exponentielle --publier`

## Brouillons en prod et rangement (2026-12-12)

- David a lancé `create-questions --publier` (chemin absolu du worktree) : 30 créés en brouillon, ids écrits sur la
  branche ; dépôt principal propre.
- `migration-rangement.ts` : 30 « rangé » (nœud + tag, un point de 1re spé chacun),
  `20261212081116_questions_1spe_series_exponentielle_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts`
  vert (pile de test). Question d'accès : personne ne lit rien de neuf.
- `security-auditor` (2026-12-12) : aucun finding bloquant (additive, 30 ids seulement, gardes tout-ou-rien, rollback
  écrit, personne ne gagne d'accès). Copie en double non suivie (`…081123…`, second passage du générateur) supprimée
  avec l'accord de David.
- PR #3884 mergée (CI verte, `pr:merger`), worktree et branche retirés.
- `db:migrate` lancé par David (2026-12-12) : a appliqué la nôtre et `20261212081152_questions_tcomp_5_integration_rangement_tags`
  (chantier `questions-tcomp`, mergée entre ma vérification et le lancement). Vérifié en prod : 30 modèles, 30 rangés,
  30 tagués, 30 en brouillon.
- Relecture validée par David (2026-12-12, « je valide la relecture »). `publier-lot` en simulation contre la prod :
  30 brouillons passent le contrôle, aucune alerte de niveau.
- 2026-12-12 : David a lancé `publier-lot --publier` : 30/30 publiés (statut relu en base).

## Fichier des séries (2026-12-12)

- Générateur `docs/wip/questions/series-1spe-exponentielle-fichier.py` (ids et titres des 44 publiés relevés en
  prod, tous `published` ; neufs lus dans leurs fichiers) → 23 séries, 202 questions. Neufs : `quantity` = 2
  (1 pour une carte). Bilans : un exemplaire de chaque modèle évaluable de la tranche → partie 1 : 16 q. ;
  Bilan 1 (signe, variations, courbe) : 17 q. ; Bilan 2 (dérivée, croissance) : 28 q. (la composition disait
  ≈ 25 : 16 publiés et non 15, `6c83bcee` et `33098914` compris).
- Notion = plus petit nœud commun aux modèles (règle du skill, comme la Dérivation). **4 écarts au rangement
  du découpage** : « Définition et nombre e · Démonstrations » → **dérivée** (`57e21851` y est rangé) ;
  « Signe et variations · Démonstrations » → variations ; **aucune notion** pour « Courbe · Applications »
  (`9765d776` est sous Dérivation > tangente), « Dérivée · Applications » (8 modèles sous Dérivation),
  « Étude et modélisation · Bilan 1 » et « Bilan 2 ».
- Simulation prod : 23 prêtes, 0 refus, 0 chapitre lié. Essai local (copie sans les 2 modèles Python absents en
  local, 36 brouillons locaux publiés, modèle d'essai `923f827b` lié à « Fonction exponentielle (essai) » de
  1SPE 1) : 23 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu (`pnpm voir --ordi --chrome`,
  prof) : 2 parties, groupes, bilans en fin de partie, tableau du bloc, 0 erreur de console.
- **Commande pour David** :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-exponentielle/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-exponentielle/scripts/series/chapitres/1_SPE-fonction-exponentielle.json --publier`
- **Décision de David (2026-12-12)** : « l'exponentielle est vue après la dérivation, il faudrait que ces questions
  apparaissent dans ce chapitre » → notion de chaque série = **rangement de son groupe** dans le découpage (bilan :
  nœud commun aux groupes) ; plus aucune série sans notion. Fichier régénéré, simulation prod : 23 prêtes.

## Dix modèles déplacés vers la Fonction exponentielle (2026-12-12)

- David : « l'exponentielle est vue après la dérivation, il faudrait que ces questions apparaissent dans ce
  chapitre sur l'exponentielle » → les 10 modèles d'exponentielle rangés sous Dérivation (laissés par la
  Dérivation, absents de ses séries) passent sous Fonction exponentielle : 8 → dérivée (1SPE-295), 2 tangentes →
  courbe (1SPE-406) ; **ancien point de la Dérivation retiré** (recommandations suivies, « je suis tes recos »).
  Chaque point retiré garde ≥ 2 modèles.
- Question d'accès tranchée par David (2026-12-12, « je suis d'accord ») : personne ne gagne ni ne perd de lecture.
- Migration écrite à la main (l'outil `migration-rangement` refuse un modèle déjà rangé), sur le modèle de
  `questions_tcomp_0b`. **Pas de « tout ou rien »** : la base locale porte 7 des 10 modèles ; chaque modèle présent
  doit être dans l'état relevé. Ordre imposé par les triggers : tag retiré → nœud → tag posé.
- Test `questions-1spe-exponentielle-deplacer-dix-modeles.test.ts` : rouge sans la migration (5 échecs + suite
  principale cassée), 11/11 avec. `db:a-jour` : base locale à jour, 7 modèles déplacés.- `security-auditor` (2026-12-12) : aucun finding bloquant ; vérifié en prod : 0 donnée d'élève sur ces 10
  modèles, gardes passantes ; mineurs sans correction (verrou bref de la table pendant `disable trigger`).
- 2026-12-12 : David a lancé `creer-series-chapitre --publier` : 23 séries enregistrées et rattachées, ids et
  `base` écrits dans le fichier de la branche (dépôt principal propre). Vérifié en prod (MCP) : 23 rattachements
  actifs au modèle `e1405a47`, 0 série sans notion ni partie, 0 publication (0 chapitre lié).
- #3900 mergée (CI verte, `pr:merger`), worktree et branche retirés.
- 2026-12-12 : `db:migrate` lancé (autorisé par David) : seule `20261212144314` jouée. Vérifié en prod (MCP) :
  8 modèles sous Fonction exponentielle > dérivée (1SPE-295), 2 sous courbe (1SPE-406), tous publiés.
