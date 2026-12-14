# Chantier `series-tspe-equa-diff` — séries « Je vérifie que j'ai compris », Équations différentielles (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-15, après #4100, fichier des séries prêt._

- **État** : lot mergé (#4100) ; `db:migrate` passé, 7 brouillons rangés (vérifié en prod) ; erreurs des 5 publiés
  écrites en prod (David) ; fichier des séries généré dans le worktree `series-tspe-equa-diff-fichier` (non commité),
  simulation prod : seuls les 7 brouillons refusés ; essai local vert (26 séries, relance sans écriture, page du prof
  vue) · **Prochaine action** : après publication des 7, simulation prod sans refus, puis `--publier` par David (chemins
  absolus du worktree), vérification en prod, PR du fichier · **En attente de David** : relecture des 7 brouillons
  (`/dev/modeles?noeud=T_SPE&statut=draft`), puis `publier-lot.ts --dir /Users/david/Coding/js/ubumaths/scripts/questions/tspe-series-equa-diff
--publier` · **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0 publication) · **Worktree /
  branche** : `../ubumaths-wt-series-tspe-equa-diff-fichier`, `feat/series-tspe-equa-diff-fichier`.

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver une fonction à partir de sa vitesse de variation : les équations différentielles »**,
  `31099b4b-89cc-4bb6-af7d-657a3c614333`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 20 points reliés : TSPE-461, 462, 602 (y′ = f, primitive, deux primitives) ; 463, 603, 604, 605, 606 (primitives de
  référence : xⁿ n ∈ ℤ, 1/√x, exp, sin, cos) ; 464, 465, 466 (y′ = ay, allure, y′ = ay + b) ; 467, 468 (calculer une
  primitive, (v′∘u)×u′) ; 469, 607 (solution constante, toutes les solutions) ; 470 (y′ = ay + f avec solution
  particulière) ; 471, 472 (démonstrations) ; 473 (approfondissement : autres équations, logistique) ; 474 (Euler).
- Le même chapitre est fait en Tle comp. (`T_COMP-equa-diff.json`, journal archivé `series-tcomp-equa-diff-progress.md`)
  : point de départ. La Tle spé ajoute sinus et cosinus, les formes (v′∘u)×u′ générales, l'existence des primitives
  (admise), y′ = ay + f et l'approfondissement.
- Arbre : sous « Équations différentielles » `aa4502ec`, comme en Tle comp., plus le nœud « y′ = ay + f » (`ae53fc6c`).

## Inventaire (prod, publiés, 2026-12-14)

49 modèles publiés sous `aa4502ec`, exportés et lus. Retenus pour le bloc : **49** (tous ceux de l'arbre), plus 6 de
1re spé pour la Préparation.

- **15 `T_COMP` seul** (écrits au ch. 8 de Tle comp.) : `ef817d24`, `2a4f9a7d`, `1ba6d957`, `28a3d016`, `9a165e2a`,
  `7acb2bab`, `399689df`, `233f68c0`, `d8e0a5e0`, `25638771`, `08c6f887`, `91ec014d`, `325e984a`, `a422a3b9`,
  `2595443d` → `niveauxAcceptes: ["T_COMP"]` (question 1).
- **10 `T_SPE` seul**, laissés de côté en Tle comp. : `e332140f`, `264b9c11` (formes), `e002fdd3`, `31789847`,
  `23402520` (sinus, cosinus), `31defbfe` (existence), `e6f2aed3` (lien graphique f et F), `b822359e` (résoudre
  y′ = f), `e02fb162` (y′ = ay + f), `90ddb100` (autres équations, logistique).
- `9a165e2a` v3 écartée : « (x + 1)², aucune forme, on développe » est juste en Tle comp., mais c'est u′u² en Tle spé.
- Manque : cartes de sinus/cosinus et de la forme générale (v′∘u)×u′, Méthode des formes de Tle spé, tout le groupe
  y′ = ay + f sauf `e02fb162` (Cours, Méthodes, solution particulière de forme donnée).

**Sans erreur prévue** (`question:specs --template`) : `e332140f` (v1–v4), `264b9c11` (v1, v2), `23402520` (v1, v2),
`90ddb100` (v2, v3 ×2, v4 ×2), `e02fb162` (v1, v2) → à compléter dans le lot. Les 15 publiés de Tle comp. ont eu leurs
erreurs au ch. 8 de Tle comp.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tspe-equa-diff-composition.py`](questions/series-tspe-equa-diff-composition.py) (le total
en vient). Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/3wPKUALHDo3YJ5wDqHynbF (capacité `db`).

| Partie                    | Groupe (rangement)                                           | Types · questions                      | À écrire         |
| ------------------------- | ------------------------------------------------------------ | -------------------------------------- | ---------------- |
| Primitives                | Notion de primitive (primitives : notion)                    | Cours 7 · Applications 11 · Démo. 4    | —                |
| Primitives                | Primitives des fonctions de référence (idem)                 | Cours 11 · Applications 10             | N1 · —           |
| Primitives                | Forme (v′∘u)×u′ (forme (v′∘u)×u′)                            | Cours 2 · Méthodes 8 · Applications 12 | N2 · N3 · —      |
| Primitives                | Bilan (y′ = f)                                               | 24                                     | —                |
| Équations différentielles | Notion de solution (notion de solution)                      | Cours 6 · Applications 6               | —                |
| Équations différentielles | y′ = ay (y′ = ay)                                            | Cours 4 · Applications 4 · Démo. 4     | —                |
| Équations différentielles | y′ = ay + b (y′ = ay + b)                                    | Cours 4 · Méthodes 6 · Applications 7  | —                |
| Équations différentielles | y′ = ay + f (y′ = ay + f)                                    | Cours 4 · Méthodes 3 · Applications 5  | N4, N5 · N6 · N7 |
| Équations différentielles | Allure des courbes (allure des courbes)                      | Applications 4                         | —                |
| Équations différentielles | Méthode d'Euler (méthode d'Euler)                            | Algorithmes 8                          | —                |
| Équations différentielles | Modéliser une évolution (Équations différentielles)          | Problèmes 4                            | —                |
| Équations différentielles | Pour aller plus loin (Équations différentielles), hors bilan | Problèmes 4                            | —                |
| Équations différentielles | Bilan (Équations différentielles)                            | 17                                     | —                |
| Préparation               | « Dériver pour reconnaître une primitive (rappels de 1re) »  | 10                                     | —                |

**25 séries du bloc, 179 questions, plus une Préparation de 10 questions** (compte du script) ; **7 modèles à écrire**
(N1 à N7, tous `T_SPE`, décrits dans le fichier de composition) ; **5 publiés à compléter d'erreurs prévues**.

Bilans relus modèle par modèle : ni carte, ni démonstration (`eaf0f7f5`, `3885e298`), ni programme ni modèle de la
série Algorithmes (`a422a3b9`, `848e62ff`, `5dfda1d8`), ni « Pour aller plus loin » (`90ddb100`).

### Questions posées à David

1. Emprunter 15 modèles `T_COMP` seul (`niveauxAcceptes: ["T_COMP"]`, comme au Logarithme). Recommandation : oui.
2. `9a165e2a` sans sa v3. Recommandation : oui.
3. Applications « Forme (v′∘u)×u′ » à 12 questions : d'un bloc (recommandé) ou coupée en « Coefficient » et
   « Primitive ».
4. Groupe neuf « y′ = ay + f », 4 modèles à écrire (N4 à N7). Recommandation : oui.
5. « Pour aller plus loin » avec `90ddb100`, hors bilan. Recommandation : oui.
6. Erreurs prévues des 5 publiés écrites dans ce lot. Recommandation : oui.
7. Préparation : la même qu'en Tle comp. (dérivées de 1re spé). Recommandation : oui.

### Réponse de David (2026-12-14)

« je valide » au message qui reprenait la composition et les sept recommandations : composition validée ; **1. oui**
(`niveauxAcceptes: ["T_COMP"]`) ; **2. oui** (`9a165e2a` sans v3) ; **3. d'un bloc** (Applications des formes à 12
questions) ; **4. oui** (groupe y′ = ay + f) ; **5. oui** (« Pour aller plus loin », hors bilan) ; **6. oui** (erreurs
des 5 publiés dans ce lot) ; **7. oui** (Préparation de Tle comp.).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `T_SPE` seul, un point chacun. Titres vérifiés absents de la prod. Cartes, choix et étapes à ranger : pas
d'erreur prévue (le piège de chaque option va dans la correction). Cases à écriture : trois erreurs prévues,
vérifiées sur les tirages par script (aucune qui égale la bonne réponse).

| N   | Titre                                                         | Ce qu'il demande                                                                                                                                                                            | Forme                   | Point    | Erreurs prévues                                                                                                        |
| --- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------- |
| N1  | Carte : primitives de sinus et cosinus                        | sin → −cos, cos → sin ; cos(ax + b) → (1/a) sin(ax + b), sin(ax + b) → −(1/a) cos(ax + b)                                                                                                   | carte                   | TSPE-605 | —                                                                                                                      |
| N2  | Carte : primitives de la forme (v′∘u)×u′                      | (v′∘u)×u′ a pour primitive v∘u ; u′uⁿ → uⁿ⁺¹/(n + 1) (n ≠ −1), u′/u² → −1/u, u′/√u → 2√u, u′ cos u → sin u, u′ sin u → −cos u ; ajuster un facteur constant                                 | carte                   | TSPE-468 | —                                                                                                                      |
| N3  | Méthode : quelle forme (v′∘u)×u′ reconnaître ?                | x(x² + 1)³ → u′uⁿ à un facteur près ; 2x/(x² + 1)² → u′/u² ; x cos(x²) → u′ cos u à un facteur près ; cos(3x + 1) → u′ cos u, u′ = 3 (4 var., sans calculer)                                | choix simple            | TSPE-468 | —                                                                                                                      |
| N4  | Carte : solutions de y′ = ay + f                              | g solution particulière ⇒ solutions x ↦ C e^(ax) + g(x) ; h solution ⇔ h − g solution de y′ = ay ; une seule avec une condition initiale                                                    | carte                   | TSPE-470 | —                                                                                                                      |
| N5  | Cours : les solutions de y′ = ay + f                          | Forme des solutions connaissant g ; h − g est solution de quelle équation ; exemple y′ = 2y + x avec g donnée (3 var.)                                                                      | choix simple            | TSPE-470 | —                                                                                                                      |
| N6  | Méthode : résoudre y′ = ay + f avec une solution particulière | Étapes à ranger (×2 : vérifier que g est solution, h − g solution de y′ = ay, h = C e^(ax) + g, condition initiale, conclusion) ; choix : que faire d'une solution particulière donnée (×1) | étapes à ranger ; choix | TSPE-470 | —                                                                                                                      |
| N7  | Solution particulière de y′ = ay + f de forme donnée          | g(x) = px + q solution de y′ = ay + mx + n → p, q ; g(x) = A e^(kx) solution de y′ = ay + e^(kx) (k ≠ a, k ≠ −a) → A ; g(x) = αx e^(ax) solution de y′ = ay + c e^(ax) → α (3 var., a ≠ ±1) | saisie                  | TSPE-470 | p : m/a (signe), −a/m, m ; q : −n/a (p oublié), (p + n)/a, (n − p)/a ; A : 1/(k + a), 1/(a − k), 1/k ; α : c/a, −c, ac |

**Erreurs prévues des 5 publiés** (même démarche qu'en Tle comp. : export, générateur par agent, contrôle par script
que seuls `expectedErrors` et les specs ajoutées changent, puis `update-published-questions.ts` lancé par David) :

| Modèle                        | Cases sans erreur        | Erreurs visées, trois par case                                                                                   |
| ----------------------------- | ------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| `e332140f` (coefficient k)    | v0 à v3                  | 1/(n + 1) oublié ; facteur de u′ oublié ou multiplié au lieu de divisé ; signe (cos → sin, 1/u² → −1/u)          |
| `264b9c11` (cos ωx, sin ωx)   | v0, v1                   | ω multiplié au lieu de divisé ; ω oublié ; signe de la primitive de sin ; condition F(0) = 0 oubliée (cos 0 = 1) |
| `23402520` (a cos, a sin)     | v0, v1                   | signe (sin → cos) ; condition oubliée ; cos 0 = 1 oublié dans F(0)                                               |
| `90ddb100` (autres équations) | v1, v2 (2 cases), v3 (2) | ω au lieu de ω² ; −ω² ; signes de −r et r/K ; f(0) = K ou K/c ; limite 0 ou f(0)                                 |
| `e02fb162` (y′ = ay + f)      | v0, v1                   | C = y₀ sans retirer g(0) ; g oubliée (h = C e^(ax)) ; signe de C ; e^(−ax) au lieu de e^(ax)                     |

Une case où une erreur coïncide avec la bonne réponse sur certains tirages en garde moins de trois, et le journal dit
pourquoi.

## Lot écrit (2026-12-14)

- Worktree `../ubumaths-wt-series-tspe-equa-diff`, branche `feat/series-tspe-equa-diff` (commit `6abb41df91`).
- **7 neufs** : `docs/wip/questions/series-tspe-equa-diff.py` → `scripts/questions/tspe-series-equa-diff/`.
  `question:specs --file` 7/7 (code 0, aucun avertissement) ; `create-questions` en simulation contre la prod : 7 à
  créer, 0 refus. Essai local : 7 brouillons créés (ids locaux retirés des fichiers) ; aperçus admin de N1, N3, N6, N7
  (`pnpm voir --compte admin --chrome`) : rendu juste, 0 erreur de console.
- N7 : tirages parcourus en fractions exactes (164, 22, 32) ; tirages restreints pour qu'aucune erreur ne coïncide (p ≠
  ±1 ; `a*q != p`, `2*a*q != 3*p`, `2*a*q != p`, q ≠ 0 ; `k != ±a`, `a != 2*k`). Trois erreurs par case, celles de la
  phase 0. N3 v1 (2x/(x² + 1)²) sans l'option u′uⁿ, juste aussi (u′u⁻²) ; la correction le dit.
- **Erreurs des 5 publiés** : `…-erreurs.py` → `scripts/questions/tspe-series-equa-diff-erreurs/`, instantané
  `…-publies/`, lot `equa-diff-erreurs-tspe` dans `update-published-questions.ts`. Seuls `expectedErrors` et des
  specs ajoutées changent (contrôle par script) ; simulation : 5 cibles, specs vertes.
  Écarts avec la phase 0 : `e332140f` v0 « 1/a » et v1 « multiplié » coïncidaient sur un tirage → « divisé par l'ancien
  exposant » ; `90ddb100` v1 « 2ω » = ω² si ω = 2 → « 1 » (ω oublié) ; `90ddb100` v2 « −r/K » ajoutée ; `e02fb162` v1
  « C = y₀ sans retirer g(0) » sans objet (g(0) = 0). `264b9c11` v1 et `e02fb162` v0 : quatre erreurs. Quatre erreurs
  gardées par `{{if}}` (hors garde, doublon inerte d'une erreur précédente, comme `3dbc5a7b` en Tle comp.).
  **Case à moins de trois erreurs** : `90ddb100` v3, case de la limite (0 et f(0) ; « +∞ » n'est pas une réponse que la
  case reçoit).
- Piège relevé : une erreur prévue ne dépasse pas 500 caractères (`e02fb162` v0, exponentielle écrite sans `{{if}}`).

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
- 2026-12-14 : composition et questions 1 à 7 validées (« je valide ») ; phase 0 du lot proposée (N1 à N7, erreurs de 5 publiés).
- 2026-12-14 : phase 0 du lot validée (« oui ») ; lot écrit par deux agents, specs vertes, essai local ; brouillons demandés à David.
- 2026-12-14 : brouillons créés en prod (David), ids commités ; migration de rangement générée, test vert, `security-auditor` sans finding ; #4100 mergée.
- 2026-12-15 : `db:migrate` (David), rangement vérifié ; erreurs des 5 publiés écrites (David) ; fichier des séries généré, simulation prod (7 brouillons refusés seulement), essai local vert (chapitre d'essai `1264420b` dans la classe locale de Tle spé), page du prof vue.
