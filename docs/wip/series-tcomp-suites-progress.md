# Chantier `series-tcomp-suites` — séries « Je vérifie que j'ai compris », Suites (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, fichier des séries prêt._

- **État** : 18 modèles publiés par David ; fichier `scripts/series/chapitres/T_COMP-suites.json` (23 séries,
  170 questions) : simulation prod 23 prêtes, essai local vert · **Prochaine action** : après l'écriture en prod
  par David, vérifier (23 séries, 23 rattachements, 0 publication : aucun chapitre lié), commiter le fichier avec
  ses ids, PR, merge, puis journal d'année · **En attente de David** : `creer-series-chapitre.ts --publier` sur le
  fichier du worktree (chemins absolus) · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre lié ;
  V282 · **Worktree / branche** : `ubumaths-wt-series-tcomp-suites-fichier`, `data/series-tcomp-suites-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Suivre une évolution jusqu'à l'équilibre : les suites »**,
  `86b908f8-211e-4975-a4ed-423f13411646`, grades `T_COMP`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée. Nom court du niveau : « Term Comp ».
- 18 points reliés (ADR 0055) : contenus TCOMP-203, 204, 332, 205, 206, 207, 208 ; capacités 377, 209, 210, 211,
  212, 213, 214 ; démonstration 215 ; algorithmes 216, 217, 218. Aucun approfondissement. BO : limites en
  **approche intuitive** (pas de définition formelle), géométriques de raison positive seulement.
- Arbre : branche « Suites » → Limites de suites (définition, opérations, comparaison et encadrement, suites
  géométriques), Suites arithmético-géométriques (solution constante, suite auxiliaire, limite), Suites
  récurrentes (escalier), Modèles d'évolution (seuil), Généralités (explicite ou par récurrence).

## Inventaire (prod, publiés, 2026-12-12)

Chaque point a au moins un modèle publié. 59 modèles exportés (`export-question-templates.ts`) et lus variation
par variation : 27 portent `T_COMP`, les autres viennent de Tle spé et de 1re spé. Manquent : toutes les
Méthodes, les Cours des arithmético-géométriques et de l'escalier, des cartes de cours au périmètre de
complémentaires (celles de Tle spé parlent de comparaison et de q négatif), des problèmes du thème d'étude
« Modèles d'évolution ».

## Découpage et composition (validations 1 et 2, proposés le 2026-12-12)

Données : [`questions/series-tcomp-suites-composition.py`](questions/series-tcomp-suites-composition.py)
(22 séries + 1 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par modèle rangée
par série : https://claude.ai/artifact/5BxRAEiaQmVmzappzh8ac9 (capacité `db`, page brute de `page-a-cocher.ts`
regroupée par un script jetable).

| #   | Série                                                                            | Notion                          | Modèles                                                                                                                                                    | Q   | À écrire |
| --- | -------------------------------------------------------------------------------- | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | -------- |
| S1  | Limites de suites · Notion de limite · Cours                                     | définition                      | `ba77e306`, `43f277b2` ×3, `958f5f05` ×3                                                                                                                   | 7   | 0        |
| S2  | Limites de suites · Notion de limite · Applications                              | définition                      | `849aabbc` ×4, `494426b8` ×3                                                                                                                               | 7   | 0        |
| S3  | Limites de suites · Opérations sur les limites · Cours                           | opérations                      | `5359e896`, `07bce646` ×6                                                                                                                                  | 7   | 0        |
| S4  | Limites de suites · Opérations sur les limites · Applications                    | opérations                      | `94e4d691` ×5                                                                                                                                              | 5   | 0        |
| S5  | Limites de suites · Inégalités et gendarmes · Cours                              | comparaison et encadrement      | `f8b8ca36` ×3, `2b29942c` ×2                                                                                                                               | 5   | 1        |
| S6  | Limites de suites · Inégalités et gendarmes · Applications                       | comparaison et encadrement      | `98ba277c` ×4                                                                                                                                              | 4   | 0        |
| S7  | Limites de suites · Suites géométriques · Cours                                  | suites géométriques             | `22d00398` ×2, `9105f61f`                                                                                                                                  | 3   | 2        |
| S8  | Limites de suites · Suites géométriques · Applications                           | suites géométriques             | `1ebd1c86` ×4, `708f8a08` ×3                                                                                                                               | 7   | 0        |
| S9  | Limites de suites · Choisir une méthode · Méthodes                               | Limites de suites               | —                                                                                                                                                          | 0   | 2        |
| S10 | Limites de suites · Somme géométrique · Démonstrations                           | suites géométriques             | `bb6dedba` ×5                                                                                                                                              | 5   | 0        |
| S11 | Limites de suites · Bilan                                                        | Limites de suites               | `43f277b2`, `958f5f05`, `849aabbc`, `494426b8`, `07bce646`, `94e4d691`, `f8b8ca36`, `2b29942c`, `98ba277c`, `22d00398`, `9105f61f`, `1ebd1c86`, `708f8a08` | 16  | —        |
| S12 | Suites arithmético-géométriques · Suites arithmético-géométriques · Cours        | Suites arithmético-géométriques | —                                                                                                                                                          | 0   | 2        |
| S13 | Suites arithmético-géométriques · Suites arithmético-géométriques · Méthodes     | Suites arithmético-géométriques | —                                                                                                                                                          | 0   | 3        |
| S14 | Suites arithmético-géométriques · Suites arithmético-géométriques · Applications | Suites arithmético-géométriques | `ba3ddc52` ×3, `81ff485d` ×4, `9f14d672` ×3                                                                                                                | 10  | 0        |
| S15 | Suites arithmético-géométriques · Modéliser une évolution · Méthodes             | Suites                          | `37c78d5e` ×3, `54a012bf` ×2                                                                                                                               | 5   | 0        |
| S16 | Suites arithmético-géométriques · Modéliser une évolution · Problèmes            | Suites                          | `45da9678` ×4, `651907b3` ×3, `2be2fa38` ×2, `71cf9063`, `77a5b60b`                                                                                        | 11  | 3        |
| S17 | Suites arithmético-géométriques · Bilan                                          | Suites                          | `ba3ddc52`, `81ff485d`, `9f14d672`, `37c78d5e`, `54a012bf`, `45da9678`, `651907b3`, `2be2fa38`, `71cf9063`, `77a5b60b`                                     | 17  | —        |
| S18 | Suites récurrentes · Représenter et conjecturer · Cours                          | escalier                        | —                                                                                                                                                          | 0   | 2        |
| S19 | Suites récurrentes · Représenter et conjecturer · Méthodes                       | escalier                        | —                                                                                                                                                          | 0   | 2        |
| S20 | Suites récurrentes · Représenter et conjecturer · Applications                   | escalier                        | `37192c60` ×3, `667a3618` ×4, `146a7c79` ×2                                                                                                                | 9   | 0        |
| S21 | Suites récurrentes · Seuils, termes et constantes · Algorithmes                  | Suites                          | `19961e67` ×2, `92120570`, `aa3cb8e7` ×2, `44196bc2`, `4981126a`, `bd1cb5fb` ×2, `3fc4d098`, `4c1a5c19` ×2                                                 | 12  | 0        |
| S22 | Suites récurrentes · Bilan                                                       | Suites                          | `37192c60`, `667a3618`, `146a7c79`                                                                                                                         | 6   | —        |
| S23 | Préparation · Suites géométriques (rappels de 1re)                               | —                               | `5394f049`, `e67b1cbd` ×2, `aeb1389d` ×2, `53facec2`, `b72fae4a` ×2, `e7cfe442`, `0b686e01`                                                                | 10  | 0        |

23 séries, ~146 questions (bilans compris), **17 modèles à écrire** : 3 cartes, Cours (S7, S12, S18), toutes
les Méthodes (S9, S13, S19), 3 Problèmes du thème « Modèles d'évolution » (refroidissement de Newton, dette,
Verhulst).

### Questions posées à David

1. `niveauxAcceptes: ["1_SPE", "T_SPE"]` (5 modèles de 1re spé, 5 de Tle spé) ? Recommandation : oui.
2. Préparation « Suites géométriques (rappels de 1re) », 10 questions, `niveauxPreparation: ["1_SPE"]` ?
   Recommandation : oui.
3. S16 Problèmes (~14) : `45da9678` ×2 au lieu de ×4 ? Recommandation : oui.

### Réponse de David (2026-12-12)

« oui », en réponse au message qui reprenait les trois recommandations : **1. oui**
(`niveauxAcceptes: ["1_SPE", "T_SPE"]`) ; **2. oui** (Préparation « Suites géométriques (rappels de 1re) »,
`niveauxPreparation: ["1_SPE"]`) ; **3. oui** (`45da9678` ×2 en S16, ~12 questions). En phase 0, le vrai/faux
de S7 est coupé en deux modèles (un point chacun : qⁿ, somme) : 18 modèles à écrire au lieu de 17.

### Écartés

Voir `ECARTES` dans le fichier de composition : 15 modèles (Tle spé hors périmètre : comparaison, convergence
monotone, q négatif, ℓ = f(ℓ), e par les factorielles ; 1re spé déjà vus ; `8222c89c` formulé « en 1re »).
`f1963ef2` (seuil par ln) va au ch. 4.

## Lot des modèles : phase 0 (proposée le 2026-12-12)

18 modèles neufs, en brouillon, `grades: T_COMP`, **un point par modèle**. Formes : **Cours** = choix, vrai/faux,
et 4 cartes à retourner, chacune un modèle à part (`courseCard`, non évaluable) ; **Méthodes** = choix
**simple** de la démarche, sans calcul, ou étapes à ranger ; **Problèmes** = cases (et un choix pour
interpréter). Limites en mots, sans définition formelle (approche intuitive du BO) ; raisons positives
seulement. Chaque variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs prévues.
Titres distincts des modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles
des seuls admin et prof).

**A. Inégalités et gendarmes · Cours** (S5, + `f8b8ca36` ×3, `2b29942c` ×2 → 6)

1. Carte « si uₙ ⩽ M pour tout n et (uₙ) converge vers ℓ, alors ℓ ⩽ M (une inégalité stricte devient large) ;
   si vₙ ⩽ uₙ ⩽ wₙ et (vₙ), (wₙ) ont la même limite ℓ, alors (uₙ) tend vers ℓ » — TCOMP-205

**B. Suites géométriques · Cours** (S7, + `22d00398` ×2, `9105f61f` → 6)

1. Carte « limite de qⁿ selon q ⩾ 0 (q > 1 : +∞ ; q = 1 : 1 ; 0 ⩽ q < 1 : 0) ; si 0 ⩽ q < 1,
   1 + q + … + qⁿ tend vers 1/(1 − q) » — TCOMP-206
2. Vrai ou faux sur qⁿ : « 0,99ⁿ tend vers 0 » (vrai, même si q est proche de 1), « 1,01ⁿ reste proche de 1 »
   (faux, +∞), « 1ⁿ tend vers +∞ » (faux) (3 var.) — TCOMP-206
3. Vrai ou faux sur la somme : « une somme de termes positifs qui augmente tend forcément vers +∞ » (faux),
   « 1 + 0,5 + 0,25 + … finit par dépasser 2 » (faux) (2 var.) — TCOMP-207

**C. Choisir une méthode · Méthodes** (S9, → 4)

1. Quelle démarche pour la limite de cette suite ? opérations sur les limites (2 + 3/n) ; encadrement et
   gendarmes (5 + (−1)ⁿ/n) ; limite de qⁿ (4 × 0,7ⁿ + 1) ; formule de la somme (1 + 0,5 + … + 0,5ⁿ) ; forme
   indéterminée → on ne conclut pas directement, on conjecture avec des valeurs (n − √n, forme « ∞ − ∞ »)
   (choix simple, 5 var.) ×3 — TCOMP-204
2. Limite d'une somme géométrique : ranger les étapes (repérer le premier terme et la raison, vérifier
   0 ⩽ q < 1, écrire la somme avec la formule, limite de qⁿ⁺¹, conclure) — TCOMP-210

**D. Suites arithmético-géométriques · Cours** (S12, → 4)

1. Carte « uₙ₊₁ = a·uₙ + b ; la solution constante ℓ vérifie ℓ = aℓ + b ; vₙ = uₙ − ℓ est géométrique de
   raison a ; uₙ = (u₀ − ℓ)aⁿ + ℓ ; si 0 < a < 1, (uₙ) tend vers ℓ » — TCOMP-208
2. Vrai ou faux : « si 0 < a < 1, la limite dépend de u₀ » (faux), « si u₀ = ℓ, la suite est constante »
   (vrai), « vₙ = uₙ − ℓ est arithmétique » (faux) (3 var.) ×3 — TCOMP-208

**E. Suites arithmético-géométriques · Méthodes** (S13, → 5)

1. Exprimer uₙ en fonction de n : ranger les étapes (résoudre ℓ = aℓ + b, poser vₙ = uₙ − ℓ, montrer
   vₙ₊₁ = a·vₙ, écrire vₙ = v₀aⁿ, revenir à uₙ = vₙ + ℓ) (2 var. : a décimal, a fraction) — TCOMP-214
2. La solution constante : pourquoi chercher ℓ tel que ℓ = aℓ + b (la suite constante vérifie la même
   relation, donc uₙ − ℓ est géométrique) ; quelle suite auxiliaire poser (vₙ = uₙ − ℓ ; pièges uₙ + ℓ,
   uₙ₊₁ − uₙ, uₙ/ℓ) (choix simple, 2 var.) ×2 — TCOMP-213
3. uₙ₊₁ = a·uₙ + b : arithmétique (a = 1), géométrique (b = 0) ou arithmético-géométrique, et donc quelle
   formule ou quelle méthode (choix simple, 3 var.) ×2 — TCOMP-208

**F. Modéliser une évolution · Problèmes** (S16, + `45da9678` ×2, `651907b3` ×3, `2be2fa38` ×2, `71cf9063`,
`77a5b60b` → 12)

1. Refroidissement de Newton (modèle discret) : un café à T₀ °C dans une pièce à 20 °C ; chaque minute, l'écart
   à 20 °C est multiplié par k (0,8 ; 0,9 ; 0,75). Relation Tₙ₊₁ = a·Tₙ + b (deux cases), température
   d'équilibre (case), interprétation (choix) (3 var.) — TCOMP-377
2. Remboursement d'un emprunt : dette D₀, intérêts de t % par mois, mensualité m ; relation Dₙ₊₁ = a·Dₙ + b
   (deux cases), solution constante (case), et que devient la dette si la mensualité est trop petite (D₀ au-dessus
   de la solution constante : elle augmente) (choix) (3 var.) — TCOMP-377
3. Modèle de Verhulst discret Nₙ₊₁ = Nₙ + r·Nₙ(K − Nₙ), r·K < 1 (2 var. : N₀ < K, N₀ > K) : calculer N₁ et N₂
   (cases), conjecturer la limite (case : K, effectif d'équilibre) — TCOMP-212

**G. Représenter et conjecturer · Cours** (S18, → 3)

1. Carte « construire l'escalier de uₙ₊₁ = f(uₙ) : de uₙ sur l'axe des abscisses, monter à 𝒞f (ordonnée uₙ₊₁),
   rejoindre y = x horizontalement, redescendre ; la limite conjecturée est l'abscisse d'un point d'intersection
   de 𝒞f et de y = x » — TCOMP-211
2. Escalier : à quoi sert la droite y = x (reporter uₙ₊₁ sur l'axe des abscisses) ; où lit-on u₂ ; où chercher
   la limite conjecturée (choix, 3 var.) ×2 — TCOMP-211

**H. Représenter et conjecturer · Méthodes** (S19, → 2)

1. Construire l'escalier : ranger les étapes (placer u₀, monter à 𝒞f pour lire u₁, aller horizontalement
   jusqu'à y = x, redescendre sur l'axe, recommencer) — TCOMP-211
2. Conjecturer le comportement de (uₙ) : tracer l'escalier, ou calculer des termes au tableur ou en Python ? et
   que lire (sens de variation, limite) (choix simple, 2 var.) — TCOMP-212

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → B2, B3, C1, C2 ; partie 2 → D2,
E1, E2, E3, F1, F2, F3 ; partie 3 → G2, H1, H2.

## Lot des modèles : écriture (2026-12-13)

- Phase 0 validée par David (« oui »).
- Générateur `docs/wip/questions/series-tcomp-suites.py` → `scripts/questions/tcomp-series-suites/` : **18**
  modèles, tous `T_COMP`, brouillons. Titres vérifiés absents de la prod.
- Écarts à la phase 0 : F3 a 3 variations (deux tableaux, départ sous et au-dessus de 500, plus le calcul de N₁) ;
  C1 est rangé sous « opérations » (nœud de TCOMP-204), pas sur la notion.
- Rangement : B1, B2, B3, C2 sous « suites géométriques » ; A1 sous « comparaison et encadrement » ; D1, D2, E3
  sous « Suites arithmético-géométriques » ; E1 « suite auxiliaire », E2 « solution constante » ; F1, F2 sous
  « explicite ou par récurrence » (TCOMP-377) ; F3, H2 sous « Suites récurrentes » ; G1, G2, H1 sous « escalier ».
- Vérifié : `question:specs` 18/18 importables ; `create-questions` en simulation : 18 à créer ; créés en base
  locale (copie, scratchpad) ; 7 fiches regardées dans `/dev/modeles` (script Playwright jetable, la fiche ne se
  déplie pas avec `pnpm voir`) : 0 erreur de console ; vus : cartes, choix, étapes à ranger, tableau vertical,
  virgule décimale.
- Pièges : une chaîne brute Python `r'…d\'un…'` garde la barre oblique, que l'élève **voit** (« l\'écart ») :
  le générateur la retire à l'écriture. **32 modèles publiés en prod l'affichent** (dont `71cf9063`, `2be2fa38`,
  `5359e896` de nos séries) : écart à inscrire au registre. Un `{{eval:…;d}}` dans un message d'erreur prévue sort
  « 0.8 » (point) : messages écrits sans calcul.

## Brouillons en prod et migration de rangement (2026-12-13)

- PR #3921 (lot) mergée. David a créé les 18 brouillons en prod (`create-questions --publier`, chemin absolu du
  worktree de rangement) : 18 créés, 0 mis à jour ; dépôt principal resté propre.
- `migration-rangement.ts` : 18 modèles « rangé », aucun refus. Test `migrations-rangement-tags.test.ts` vert.
- `security-auditor` : aucun finding bloquant (additive, même structure que la migration de l'exponentielle déjà
  jouée, gardes tout ou rien, rollback écrit) ; 2 faibles : le SQL ne vérifie pas `status = draft` (18 brouillons
  en prod aujourd'hui), bref verrou du `disable trigger`. Question d'accès : personne ne gagne ni ne perd d'accès
  (brouillons, visibles des seuls admin et prof).

## Publication et fichier des séries (2026-12-13)

- David a publié les 18 modèles (`publier-lot --publier`) : 18/18, statut relu en base.
- Générateur `docs/wip/questions/series-tcomp-suites-fichier.py` → `scripts/series/chapitres/T_COMP-suites.json` :
  23 séries, 170 questions ; `niveauxAcceptes: ["1_SPE","T_SPE"]`, `niveauxPreparation: ["1_SPE"]`. Bilans
  calculés : un exemplaire de chaque modèle évaluable de la partie (ni carte, ni algorithme, ni démonstration)
  - les neufs de la phase 0 → 17, 17 et 6 questions.
- Simulation contre la prod : 23 séries prêtes, 0 refus, 0 chapitre lié.
- Essai local (copie sans ids, modèle « … (essai) » `c0c0c0c0…c0c1` lié à un chapitre de la classe locale de
  Tle spé ; 18 brouillons locaux publiés ; 9 modèles absents en local ou d'un autre niveau en local retirés de
  la copie, donc la série Démonstrations aussi) : 22 enregistrées, rattachées, publiées ; relance = 0 écriture ;
  vu côté prof (`pnpm voir --compte prof --chrome`) : Préparation, bloc, parties, groupes, formes, bilans en fin
  de partie, 0 erreur de console. La double section « Préparation » de la capture vient du chapitre d'essai
  créé à la main (sections semées par trigger), pas du fichier.

## Journal

- 2026-12-12 : chapitre retrouvé, 18 points, 59 modèles exportés et lus ; découpage et composition publiés sur
  une seule page.
- 2026-12-12 : découpage et composition validés (« oui ») ; phase 0 du lot des 18 modèles proposée.
- 2026-12-13 : phase 0 validée ; 18 modèles écrits, vérifiés, essayés en local ; PR du lot.
- 2026-12-13 : #3921 mergée ; 18 brouillons créés en prod par David ; migration de rangement écrite.
- 2026-12-13 : `security-auditor` sans finding bloquant ; #3925 mergée ; `db:migrate` demandé à David.
- 2026-12-13 : `db:migrate` par David ; 18/18 rangés et tagués (relu en prod) ; relecture demandée.
- 2026-12-13 : relecture validée par David ; `publier-lot` simulé (18/18), publication demandée.
- 2026-12-13 : 18 modèles publiés par David ; fichier des séries généré, simulé, essayé en local.
