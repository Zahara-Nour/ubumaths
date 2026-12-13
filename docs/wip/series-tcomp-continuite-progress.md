# Chantier `series-tcomp-continuite` — séries « Je vérifie que j'ai compris », Continuité et variations (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, après l'écriture des 38 séries en prod._

- **État** : 38 séries écrites en prod par David, rattachées au modèle de chapitre (0 chapitre de classe lié) ;
  ids commités dans `scripts/series/chapitres/T_COMP-continuite.json` · **Prochaine action** : merge de la PR du
  fichier, puis fin du chapitre (§ 6 du skill : journal d'année coché, versement du journal) · **En attente de
  David** : rien · **Pièges en cours** : modèle de chapitre encore `draft` · **Worktree / branche** :
  `ubumaths-wt-series-tcomp-continuite`, `data/series-tcomp-continuite-fichier`.

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Résoudre f(x) = k sans formule : continuité et variations »**,
  `d6391a1e-2620-49c9-8f44-c81f635d71cd`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée. Nom court du niveau : « Term Comp ».
- 30 points reliés : connaissances TCOMP-333, 219, 220, 221, 334, 335, 336, 337, 222, 339, 223, 340, 341, 228,
  343 ; capacités 229, 230, 231, 378, 232, 233, 234, 235, 379, 237, 344 ; démonstration 347 ; algorithmes 243,
  348, 349. BO : continuité et limites en **approche intuitive**, opérations admises, comparaison et composition
  « en contexte » seulement ; réciproque illustrée par carré, racine, exp, ln. **ln est au ch. 4** (répartition
  du journal d'année) : tout modèle qui le demande est écarté ici.
- Arbre : Limites de fonctions (limites usuelles, asymptotes, opérations, limite en un point) ; Continuité
  (continuité en un point, valeurs intermédiaires, encadrement d'une solution, fonction réciproque) ; Dérivation
  (fonctions composées, opérations, variations et extremums) ; Fonction exponentielle (propriétés algébriques,
  équations et inéquations) ; Généralités (variations, TCOMP-232).

## Inventaire (prod, publiés, 2026-12-13)

Chaque point a au moins un modèle publié (43 modèles tagués, 82 candidats lus variation par variation, Tle comp.,
Tle spé et 1re spé). Manquent : cours des asymptotes et des dérivées de composées, presque toutes les Méthodes
propres au chapitre, un tableau de variation complet sans ln ni croissances comparées, des équations et
inéquations exponentielles qui passent par l'équation fonctionnelle (celles de Tle demandent ln).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-continuite-composition.py`](questions/series-tcomp-continuite-composition.py)
(37 séries + 1 de Préparation, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher,
une fiche par modèle rangée par série : https://claude.ai/artifact/2weK5MGxUT5N9oejBmaEAd (capacité `db`).

| Partie                                  | Groupes (rangement)                                                                                                                                                                                                                        | Séries | À écrire |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. Limites de fonctions                 | Limites des fonctions de référence (limites usuelles) C A · Limites et asymptotes (Limites de fonctions) C A · Calculer des limites (Limites de fonctions) C M A P · Bilan (16)                                                            | 9      | 3        |
| 2. Continuité et valeurs intermédiaires | Continuité (continuité en un point) C A · Théorème des valeurs intermédiaires C M A P · Exploiter le tableau de variation (Fonctions) M A · Encadrer une solution M A Algo · Fonction réciproque C A · Bilan (29, notion Fonctions)        | 15     | 3        |
| 3. Dérivées et exponentielle            | Dériver une composée C M A Démo · Étudier une fonction (variations et extremums) C M A · Équation fonctionnelle de l'exponentielle (propriétés algébriques) C M A · Équations et inéquations avec exp C M A · Bilan (27, notion Fonctions) | 14     | 7        |
| Préparation                             | Dérivées et variations (rappels de 1re) : `74d77343` ×3, `8997f7c6` ×2, `17f64f63` ×2, `2b382069` ×2, `83b1f614`                                                                                                                           | 1      | 0        |

38 séries, **13 modèles à écrire** : cours des asymptotes (carte + vrai/faux), méthode « calculer une limite »,
méthodes f(x) ⩽ k et « balayage, dichotomie ou Newton », carte de la réciproque, cours des composées (carte +
vrai/faux), méthode « quelle formule », tableau de variation complet, méthode et deux applications des
équations et inéquations exponentielles par l'équation fonctionnelle.

### Questions posées à David

1. **Variations retenues** dans une ligne de série : le schéma de l'appli les accepte (`variations`), mais
   `versLigneSerie` (`scripts/lib/serie-fichier.ts`) ne les transmet pas. Une petite PR d'outil (la ligne et son
   test) permet d'écarter x − cos x (`bb7dc033`), eˣ − x en +∞ (`b838be78`) et (ln x + a)² (`9eec2c3e`).
   Recommandation : oui. Sinon : retirer ces trois modèles et écrire un « dériver u² » sans ln (14 à écrire).
2. `niveauxAcceptes: ["1_SPE", "T_SPE"]` ? Recommandation : oui.
3. Préparation « Dérivées et variations (rappels de 1re) », 10 questions, `niveauxPreparation: ["1_SPE"]` ?
   Recommandation : oui.

### Réponse de David (2026-12-13)

« oui » au message qui reprenait la composition et les trois recommandations : composition validée ;
**1. oui** (outil « variations retenues », petite PR avant le fichier des séries) ; **2. oui**
(`niveauxAcceptes: ["1_SPE", "T_SPE"]`) ; **3. oui** (Préparation « Dérivées et variations (rappels de 1re) »,
`niveauxPreparation: ["1_SPE"]`).

## Outil : variations retenues dans le fichier des séries

`versLigneSerie` (`scripts/lib/serie-fichier.ts`) transmet `variations` quand la ligne du fichier en porte.
Lignes concernées : `bb7dc033` [0, 1, 3], `b838be78` [0], `9eec2c3e` [0, 1, 2] (numéros depuis 0).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

13 modèles neufs, en brouillon, `grades: ['T_COMP']`, **un point par modèle** (tous des points de Tle comp.).
Formes : **Cours** = cartes (`courseCard`, chacune un modèle à part, non évaluable) et vrai/faux ; **Méthodes** =
choix **simple** de la démarche, sans calcul, ou étapes à ranger ; **Applications** = cases. Aucune limite
formelle, aucun ln, aucune forme indéterminée à lever, raisons et paramètres tirés pour éviter ±1 dans les
écritures. Chaque variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs prévues. Titres
distincts des modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls
admin et prof).

**A. Limites et asymptotes · Cours** (S3, → 4)

1. Carte « limite finie ℓ en +∞ ou −∞ → asymptote horizontale y = ℓ ; limite infinie (+∞ ou −∞) quand x tend
   vers a → asymptote verticale x = a ; exemple lu sur la courbe de 2 + 1/(x − 1) » — TCOMP-219
2. Vrai ou faux : « lim f = 3 en +∞, donc la droite x = 3 est asymptote » (faux, y = 3) ; « lim f = +∞ quand x
   tend vers 2, donc la droite x = 2 est asymptote » (vrai) ; « une courbe ne coupe jamais son asymptote
   horizontale » (faux, contre-exemple dessiné) (3 var.) ×3 — TCOMP-219

**B. Calculer des limites · Méthodes** (S6, → 3)

1. Quelle démarche pour cette limite ? limite d'une fonction de référence (eˣ en −∞) ; somme ou produit, par
   les opérations (3 + 2/x², x³ + √x) ; quotient dont le dénominateur tend vers 0 → étudier le signe du
   dénominateur (5/(x − 2) en 2 à droite) ; modèle en contexte a + b·e^(−kt) → e^(−kt) tend vers 0 (choix simple,
   4 var.) ×3 — TCOMP-230

**C. Exploiter le tableau de variation · Méthodes** (S15, + `8f1bf0e5` ×2, `1cebdc08` ×2 → 6)

1. Résoudre f(x) ⩽ k (puis f(x) ⩾ k) avec le tableau : repérer dans le tableau les solutions de f(x) = k,
   lire sur quels intervalles f est sous k (au-dessus), écrire la réunion d'intervalles, vérifier les crochets
   (étapes à ranger, 2 var.) ×2 — TCOMP-234

**D. Encadrer une solution · Méthodes** (S17, → 2)

1. Balayage, dichotomie ou Newton : « on calcule f au pas 0,1 puis 0,01 et on repère le changement de signe »
   (balayage) ; « on coupe l'intervalle en deux et on garde la moitié où f change de signe » (dichotomie) ; « on
   suit la tangente jusqu'à l'axe des abscisses » (Newton) (choix simple, 3 var.) ×2 — TCOMP-235

**E. Fonction réciproque · Cours** (S20, + `b52763c5` ×4 → 5)

1. Carte « f continue et strictement monotone sur I → fonction réciproque g : g(y) = x ⟺ f(x) = y ; les courbes
   de f et de g sont symétriques par rapport à la droite y = x ; carré sur [0 ; +∞[ et racine carrée, exp et
   ln » — TCOMP-223

**F. Dériver une composée · Cours et Méthodes** (S22, S23, → 4 et 3)

1. Carte « (f(ax + b))′ = a·f′(ax + b) ; (e^u)′ = u′·e^u ; (u²)′ = 2u′·u ; exemples (3x − 1)⁴, e^(x²), (x² + 1)² »
   — TCOMP-229
2. Vrai ou faux : « (e^(3x))′ = e^(3x) » (faux, 3e^(3x)) ; « ((2x + 1)²)′ = 2(2x + 1) » (faux, 4(2x + 1)) ;
   « (e^(x²))′ = 2x·e^(x²) » (vrai) (3 var.) ×3 — TCOMP-229
3. Quelle formule pour dériver cette fonction ? f(ax + b) ((2x − 5)³, √(3x + 1)) ; e^u (e^(x² − x)) ; u²
   ((x² + 3)²) ; produit (x·eˣ) ; quotient (eˣ/(x + 1)) (choix simple, 5 var.) ×3 — TCOMP-229

**G. Étudier une fonction · Applications** (S27, + `f61ddbbb` ×3 → 6)

1. Dresser le tableau de variation complet, limites comprises (cases du tableau : abscisse de l'extremum,
   signe de f′, extremum, limites) : f(x) = e^(x − a) + e^(a − x) (minimum 2 en a, +∞ aux deux bornes) ;
   f(x) = c + k·e^(−(x − a)²), k > 0 (maximum c + k en a, limite c aux deux bornes, coup de pouce « e^(−X) tend
   vers 0 quand X tend vers +∞ ») ; f(x) = c + k/(x² + 1) (maximum c + k en 0, limite c) (3 var.) ×3 — TCOMP-231

**H. Équations et inéquations avec exp** (S33 Méthodes → 2 ; S34 Applications, + `7179a3b5` ×2, `d73d7929` ×2,
`6a5e58da` ×2 → 10)

1. Résoudre e^u × e^v = e^w (ou ⩽) : regrouper avec l'équation fonctionnelle (e^(u + v)), écrire e^A = e^B
   (e^A ⩽ e^B), conclure A = B (A ⩽ B, exp est croissante), résoudre (étapes à ranger, 2 var. : équation,
   inéquation) ×2 — TCOMP-237
2. Résoudre après transformation : e^(2x) × e^a = e^(x + b) ; eˣ / e^(c − x) = e^d ; (eˣ)² = e^(x + b) (case,
   solution entière ou fraction, 3 var.) ×2 — TCOMP-237
3. Résoudre après transformation : e^(3x) × e^(−a) ⩾ e^(x + b) ; eˣ / e^(c − x) < 1 (intervalle, 2 var.) ×2 —
   TCOMP-344

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → A2, B1 ; partie 2 → C1, D1 ;
partie 3 → F2, F3, G1, H1, H2, H3.

## Outil « variations retenues » (2026-12-13)

PR #3934 mergée : `versLigneSerie` transmet `variations` et `choiceVariations`, `ecartsSerie` les compare ; skill
`series-chapitre` § 5 à jour. `code-reviewer` sans finding.

## Lot des modèles : écriture (2026-12-13)

- Phase 0 validée par David (« je valide »).
- Générateur `docs/wip/questions/series-tcomp-continuite.py` → `scripts/questions/tcomp-series-continuite/` :
  **13** modèles, tous `T_COMP`, brouillons. Titres vérifiés absents de la prod.
- Écart à la phase 0 : F1 et F2 portent TCOMP-228 (pas 229) et sont rangés sous « fonctions composées » :
  `migration-rangement.ts` veut le point sur le nœud ou sur sa notion, et TCOMP-229 est sous « opérations sur
  les dérivées » (F3, qui mêle produit et quotient, y reste avec TCOMP-229).
- Rangement : A1, A2 « asymptotes » ; B1 « Limites de fonctions » ; C1 « Généralités > variations » ; D1
  « encadrement d'une solution » ; E1 « fonction réciproque » ; F1, F2 « fonctions composées » ; F3 « opérations
  sur les dérivées » ; G1 « variations et extremums » ; H1, H2, H3 « Fonction exponentielle > équations et
  inéquations ».
- Vérifié : `question:specs` 13/13 importables, sans avertissement ; `create-questions` en simulation : 13 à
  créer ; créés en base locale (copie, scratchpad) ; aperçus admin vus (`pnpm voir`, serveur du worktree) : A1
  (carte), C1 (étapes à ranger sous un tableau), G1 (tableau à 8 cases), H3, F3 : 0 erreur de console.
- Pièges : une case d'intervalle demande `shared.blankDefaults.answerKind: 'intervalles'` (sinon `bad_form` sur
  la bonne réponse) ; messages d'erreurs prévues recopiés tels que `question:specs` les « obtient ».

## Brouillons en prod et rangement (2026-12-13)

- #3937 mergée (lot). David a créé les 13 brouillons en prod (`create-questions --publier`) : ids écrits dans
  les fichiers, sur la branche `data/series-tcomp-continuite-rangement`.
- Migration `20261213005432_questions_tcomp_continuite_rangement_tags.sql` (générée par
  `migration-rangement.ts`) : 13 modèles rangés et tagués. Question d'accès : tranchée en phase 0 (personne ne
  lit rien de neuf). `migrations-rangement-tags.test.ts` : **rouge sans** la migration (4 échecs, corps remplacé
  par `select 1`), **vert avec** (525 réussis).

## Fichier des séries (2026-12-13)

- Générateur `docs/wip/questions/series-tcomp-continuite-fichier.py` (ids lus en prod, MCP lecture seule) →
  `scripts/series/chapitres/T_COMP-continuite.json` : 38 séries, 284 questions ; bilans 16, 29 et 27 questions
  comme la composition ; variations retenues sur `bb7dc033` [0, 1, 3], `b838be78` [0], `9eec2c3e` [0, 1, 2]
  (bilans compris).
- Simulation contre la prod : 38 séries prêtes, 0 refus, 0 chapitre lié (modèle de chapitre `draft`).
- Essai local (copie dans le scratchpad, `--modeles-par-titre`) : base locale en retard sur la prod (27 modèles
  en brouillon publiés en local par SQL, 2 absents ôtés de la copie : `a48f550e`, `bb7dc033`) ; modèle de
  chapitre « (essai) » `c0c0…c0d1` lié au chapitre `c0c0…c0d2` de la classe locale de Tle spé, « Préparation »
  avec `source_id`. 38 enregistrées, rattachées, publiées ; relance : 0 écriture ; variations retenues relues
  dans `series.items`. `pnpm voir` côté prof : Préparation dans sa section, trois parties, groupes, bilan en fin
  de partie, 0 erreur de console.
- Écriture en prod par David (`--publier`) : 38 enregistrées, 38 rattachées, 0 publication (aucun chapitre lié).
  Vérifié en prod : 38 séries, 1 en Préparation, aucune sans notion ni partie, 163 lignes (comme le fichier),
  variations retenues sur 4 séries.

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
- 2026-12-13 : composition et questions 1 à 3 validées (« oui ») ; phase 0 du lot proposée ; PR d'outil « variations retenues ».
- 2026-12-13 : #3934 mergée ; phase 0 validée ; 13 modèles écrits, vérifiés, essayés en local ; PR du lot.
- 2026-12-13 : #3937 mergée ; 13 brouillons créés en prod par David ; migration de rangement, test rouge puis vert.
- 2026-12-13 : #3943 mergée (rangement) ; `security-auditor` sans finding bloquant ; seule migration en attente en prod = la nôtre ; `db:migrate` à lancer par David.
- 2026-12-13 : `db:migrate` joué par David ; vérifié en prod : 13 brouillons rangés, un point chacun, trigger `updated_at` réactivé (`O`).
- 2026-12-13 : relecture validée par David (« je valide ») ; `publier-lot` en simulation : 13 brouillons passent le contrôle. Publication à lancer par David.
- 2026-12-13 : David a lancé `publier-lot --publier` : 13/13 publiés (statut relu en base).
- 2026-12-13 : fichier des séries généré, simulé contre la prod (38 prêtes), essayé en local ; `--publier` à lancer par David.
- 2026-12-13 : `--publier` lancé par David ; 38 séries vérifiées en prod ; ids commités, PR du fichier.
