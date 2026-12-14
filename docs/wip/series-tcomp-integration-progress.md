# Chantier `series-tcomp-integration` — séries « Je vérifie que j'ai compris », Intégration (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, composition validée, phase 0 du lot proposée._

- **État** : relecture validée par David (« je valide ») ; fichier des 24 séries (134 questions) généré, commité et
  poussé sur `feat/series-tcomp-integration-fichier` ; simulation prod : seuls refus = les 11 brouillons ; essai local
  vert (24 enregistrées, relance sans écriture, page du prof vue) · **Prochaine action** : après publication des 11,
  resimuler, puis `--publier` du fichier (David), vérification en prod, PR · **En attente de David** :
  `publier-lot --publier` des 11 · **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0
  publication) · **Worktree / branche** : `../ubumaths-wt-series-tcomp-integration-fichier`,
  `feat/series-tcomp-integration-fichier`.

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Calculer une aire, une moyenne : l'intégration »**, `9fc8063d-db6f-413f-bbc0-84f34174d333`,
  grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 22 points reliés : TCOMP-266 (intégrale = aire), 267 (Chasles), 268, 269 (valeur moyenne, entre les bornes), 270
  (rectangles), 271 (signe quelconque), 272 (x ↦ ∫ₐˣ f), 273 (F(b) − F(a)), 274, 354 (estimer, encadrer une
  intégrale), 275, 355 (estimer, encadrer une valeur moyenne), 276, 277 (calculer), 278, 279 (aire sous une courbe,
  entre deux courbes), 280, 281 (interpréter en contexte), 282 (démonstration), 283, 356, 284 (rectangles, trapèzes,
  Monte-Carlo).
- BO : démonstration possible = dérivée de x ↦ ∫ₐˣ f pour f positive croissante ; exemples d'algorithme =
  rectangles, trapèzes, Monte-Carlo ; aucun approfondissement. Thèmes d'étude : « Calculs d'aires » (revoir les
  aires des figures usuelles), « Répartition des richesses » (Lorenz, Gini).
- Arbre (sous « Intégration » `e27a4755`) : Intégrale et aire (`7edbe90f`) › aire algébrique (`67c9888e`), aire
  entre deux courbes (`7e5dc2c7`), lecture graphique (`adf1a8de`) ; Calcul d'intégrales (`83a394d1`) › par une
  primitive (`607fd944`), relation de Chasles (`46768b38`), méthode des rectangles (`1df44081`), positivité et
  inégalités (`0cc8d703`), linéarité, IPP, suites d'intégrales (T_SPE) ; Fonction intégrale (`40a5df0a`) › dérivée
  d'une fonction intégrale (`05c3048e`) ; Valeur moyenne (`933094d2`).

## Inventaire (prod, publiés, 2026-12-14)

39 modèles sous « Intégration », tous publiés, aucun rangé ailleurs avec un point du chapitre. **24 de Tle comp.**
exportés et lus variation par variation ; tous retenus (aucun niveau à accepter). Écartés : les 15 `T_SPE` seuls
(IPP, linéarité, positivité, suites d'intégrales, Brouncker, milieux, Hₙ, cos/sin, Monte-Carlo à écrire).

Aucun Cours d'intégrale (sauf deux de valeur moyenne), aucune Méthode, aucun problème Lorenz/Gini ni coût marginal :
à écrire (W1 à W11).

**Sans erreur prévue** (`question:specs`) : `822d0318`, `4625cdec`, `b52c53d8` (v0 à v4), `dd0ee69a`, `3b396d9c`,
`0b85dc50`, `95ee8348`, `5e702745`, `f26151ff`, `a32e6d38`, `6ed907d7`, `4cf87b77`, `164edf6b`, `7a0b795c`,
`298e2335`, `76843d15` (16) ; Préparation : `dc220b3b`, `e206964d`, `72ac333e`, `f3ae46e9`, `e05ecec7` (5).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tcomp-integration-composition.py`](questions/series-tcomp-integration-composition.py).
Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/Q8ALFUf4NWsdcEVwtMkJXr (capacité `db`).

| Partie            | Groupe (rangement)                                      | Types · questions                           | À écrire       |
| ----------------- | ------------------------------------------------------- | ------------------------------------------- | -------------- |
| Intégrale et aire | L'intégrale, une aire (aire algébrique)                 | Cours 5 · Applications 7                    | W1, W2 · —     |
| Intégrale et aire | Relation de Chasles (relation de Chasles)               | Cours 1 · Applications 3                    | W3 · —         |
| Intégrale et aire | Estimer et encadrer une intégrale (Intégration)         | Méthodes 4 · Applications 4                 | W4 · —         |
| Intégrale et aire | Méthode des rectangles (méthode des rectangles)         | Cours 1 · Applications 3 · Algorithmes 9    | W5 · — · —     |
| Intégrale et aire | Méthode de Monte-Carlo (Intégrale et aire)              | Algorithmes 3                               | —              |
| Intégrale et aire | Bilan (Intégration)                                     | 8                                           | —              |
| Calcul intégral   | Calculer avec une primitive (par une primitive)         | Cours 3 · Applications 10                   | W6 · —         |
| Calcul intégral   | Aire sous une courbe, entre deux courbes (Int. et aire) | Méthodes 4 · Applications 8                 | W7 · —         |
| Calcul intégral   | Fonction intégrale (dérivée d'une fonction intégrale)   | Cours 4 · Applications 4 · Démonstrations 4 | W8, W9 · — · — |
| Calcul intégral   | Bilan (Intégration)                                     | 8                                           | —              |
| Valeur moyenne    | Valeur moyenne (Valeur moyenne)                         | Cours 9 · Applications 6                    | W10 · —        |
| Valeur moyenne    | Interpréter en contexte (Intégration)                   | Problèmes 8                                 | W11            |
| Valeur moyenne    | Bilan (Intégration)                                     | 8                                           | —              |
| Préparation       | « Aires des figures usuelles (rappels) »                | 10                                          | —              |

**24 séries (23 + Préparation), 134 questions** (124 au bloc, 10 en Préparation ; compte du script), **11 modèles
à écrire** et **16 publiés à compléter d'erreurs prévues** (+ 5 de la Préparation).

Bilans relus modèle par modèle : ni carte, ni démonstration (`0b85dc50`), ni programme (`894e6a02`, `4625cdec`,
`6d82f15f`, `4cf87b77`). `822d0318` (rectangles à la main) est en Applications, pas en Algorithmes, pour aller au
bilan.

### Questions posées à David

1. Préparation « Aires des figures usuelles (rappels) » (`niveauxPreparation: ["5", "1_SPE"]`) : aires de
   triangles et de figures composées (5e), Monte-Carlo de l'aire sous la parabole (1re spé), 10 questions. Aucun
   modèle d'aire du trapèze au collège : noté dans « Préparations à revoir ». Les primitives (ch. 8, même année)
   ne vont pas en Préparation : elles sont reprises dans « Calculer avec une primitive ». Recommandation : oui.
2. Trois parties (Intégrale et aire · Calcul intégral · Valeur moyenne), et les problèmes en contexte (intégrale et
   valeur moyenne) dans la partie 3. Recommandation : oui.
3. `cbf68747` coupé par ses variations : choix (formule, autre primitive) en Cours, calculs en Applications.
   Recommandation : oui.
4. W11 : cinq contextes, dont l'indice de Gini (thème d'étude « Répartition des richesses »), sans série « Pour aller
   plus loin » (le BO n'a pas d'approfondissement ici). Recommandation : oui.
5. Erreurs prévues des 16 publiés du bloc et des 5 de la Préparation, écrites dans ce lot (un agent par partie).
   Recommandation : oui.
6. Les 15 modèles `T_SPE` seuls (linéarité, positivité, IPP…) laissés de côté. Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : composition et six recommandations validées telles quelles (validations 1 et 2).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Titres greppés en prod : aucun n'existe. Tous `grades: ['T_COMP']`, un point chacun. Cartes = `courseCard`
(modèle à part, non évaluable). Une case à choix n'a pas d'erreur prévue (outil n° 124) : le piège de chaque option
va dans la correction.

| W   | Titre                                                                  | Série                           | Forme, contenu                                                                                                                                                                                          | Point     | Erreurs prévues                                                                                                                                                                                                                                       |
| --- | ---------------------------------------------------------------------- | ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| W1  | Cours : l'intégrale, une aire (carte)                                  | P1 aire · Cours                 | carte : f positive → ∫ = aire sous la courbe en u.a. ; notation, variable muette ; f de signe quelconque, aires sous l'axe comptées négativement                                                        | TCOMP-266 | — (carte)                                                                                                                                                                                                                                             |
| W2  | Cours : intégrale et aire (choix)                                      | P1 aire · Cours, Bilan          | choix simple, 4 var. : ∫ d'une f positive = aire ; u.a. d'un repère 2 cm × 1 cm (2 cm²) ; f négative → intégrale négative ; ∫ f(x) dx = ∫ f(t) dt                                                       | TCOMP-271 | — (choix)                                                                                                                                                                                                                                             |
| W3  | Cours : la relation de Chasles pour les intégrales (carte)             | P1 Chasles · Cours              | carte : ∫ₐᶜ = ∫ₐᵇ + ∫ᵇᶜ, deux aires côte à côte ; ∫ₐᵃ = 0 ; ∫ᵇᵃ = −∫ₐᵇ                                                                                                                                  | TCOMP-267 | — (carte)                                                                                                                                                                                                                                             |
| W4  | Méthode : une intégrale, valeur exacte ou estimation ?                 | P1 estimer · Méthodes, Bilan    | choix simple, 4 var. : primitive connue → F(b) − F(a) ; e^(−x²) → rectangles ; courbe seule → carreaux ; f croissante, f(a), f(b) connus → encadrer                                                     | TCOMP-354 | — (choix)                                                                                                                                                                                                                                             |
| W5  | Cours : la méthode des rectangles (carte)                              | P1 rectangles · Cours           | carte : h = (b − a)/n, xₖ = a + kh ; somme à gauche, à droite ; f croissante : gauche ⩽ ∫ ⩽ droite ; trapèzes = moyenne des deux                                                                        | TCOMP-270 | — (carte)                                                                                                                                                                                                                                             |
| W6  | Cours : calculer une intégrale avec une primitive (carte)              | P2 primitive · Cours            | carte : ∫ₐᵇ f = [F(x)]ₐᵇ = F(b) − F(a), toute primitive convient                                                                                                                                        | TCOMP-273 | — (carte)                                                                                                                                                                                                                                             |
| W7  | Méthode : une aire, quelle intégrale écrire ?                          | P2 aire · Méthodes, Bilan       | choix simple, 4 var. : C_f au-dessus de C_g → ∫(f − g) ; f négative → −∫ f ; changement de signe en c → ∫ₐᶜ − ∫ᶜᵇ ; repère 2 cm × 1 cm → × 2 cm²                                                        | TCOMP-279 | — (choix)                                                                                                                                                                                                                                             |
| W8  | Cours : la fonction intégrale (carte)                                  | P2 fonction int. · Cours        | carte : F(x) = ∫ₐˣ f(t) dt, F′ = f, F(a) = 0, la primitive qui s'annule en a ; f positive → F croissante                                                                                                | TCOMP-272 | — (carte)                                                                                                                                                                                                                                             |
| W9  | Cours : la fonction intégrale (choix)                                  | P2 fonction int. · Cours, Bilan | choix simple, 3 var. : F′(x) = f(x) (pas f′(x) ni f(x) − f(a)) ; F(a) = 0 ; signe de f → sens de variation de F                                                                                         | TCOMP-272 | — (choix)                                                                                                                                                                                                                                             |
| W10 | Cours : la valeur moyenne, formule et sens (carte)                     | P3 valeur moy. · Cours          | carte : μ = 1/(b − a) ∫ₐᵇ f ; hauteur du rectangle de même aire ; m ⩽ f ⩽ M → m ⩽ μ ⩽ M                                                                                                                 | TCOMP-268 | — (carte)                                                                                                                                                                                                                                             |
| W11 | Problème : interpréter une intégrale en contexte (coût, énergie, Gini) | P3 contexte · Problèmes, Bilan  | saisie, une case, 5 var. : coût marginal → coût de q₁ à q₂ ; médicament → concentration moyenne sur [0 ; T] ; puissance (kW) → énergie (kWh) ; température → moyenne sur 24 h ; Lorenz L(x) = xⁿ → Gini | TCOMP-280 | 3 par case : C′(q₂) − C′(q₁), F(q₁) oublié, C′(q₂)(q₂ − q₁) ; oubli de 1/T, moyenne des valeurs extrêmes, F(0) oublié ; P(T) × T, F(0) oublié, divisé par T ; oubli de 1/24, moyenne de T(0) et T(24), T(12) ; sans le facteur 2, ∫L seule, n/(n + 1) |

Existe en prod : « Courbe de Lorenz et indice de Gini » (`fdbc6cb0`, `T_SPE` seul, rangé sous la convexité) ; la
variation Gini de W11 reste (validée), en contexte parmi les cinq.

**Erreurs prévues des 21 publiés** (lot `update-published-questions`, trois agents `pedagogy-expert` : P1 + Préparation,
P2, P3 ; ids disjoints ; chaque erreur parcourue sur les tirages, jamais une qui égale la bonne réponse ; seules les
`expectedErrors` et leurs specs changent, contrôlé par script). Cases à choix ou à rangement : aucune.

| Modèle     | Cases à compléter                                | Erreurs prévues (pistes)                                                          |
| ---------- | ------------------------------------------------ | --------------------------------------------------------------------------------- |
| `6ed907d7` | v0 à v3 (rectangle, triangle, trapèze, composée) | oubli du ½, c × b au lieu de c(b − a), p × L, h(L₁ + L₂)                          |
| `a32e6d38` | v0 à v2                                          | aire géométrique au lieu d'algébrique (et l'inverse), signe, h(b − a) positif     |
| `3b396d9c` | v0 à v2                                          | p − q, r + p, p au lieu de −p                                                     |
| `dd0ee69a` | v0, v1 (deux cases)                              | m et M sans (b − a), bornes échangées, f(0) × 3 et f(3) × 3 inversés              |
| `822d0318` | v0 à v2                                          | gauche ↔ droite, oubli de h, n + 1 rectangles                                     |
| `4625cdec` | v0 (les choix v1, v2 : aucune)                   | rectangles à gauche, oubli du /2, valeur de l'intégrale                           |
| `4cf87b77` | v0                                               | c/N sans × 16, 16c, N/c                                                           |
| `b52c53d8` | v0 à v4 (v5, v6 en ont déjà)                     | F(a) − F(b), ½ oublié, f(b) − f(a) ; e^a − 1 sans /a ; ln n sans a ; −ln m oublié |
| `164edf6b` | v0 à v2                                          | ∫(g − f) (signe), aire sous une seule courbe, bornes mal lues                     |
| `95ee8348` | v0, v1                                           | dérivée de l'intégrande, F′(1) au lieu de F′(2), f(a)                             |
| `5e702745` | v0, v1                                           | intervalle inversé, f(a) au lieu de F(a), primitive en a                          |
| `0b85dc50` | v1, v2 (v0, v3 : choix, rangement)               | f(x + h), f′(x), F(b)                                                             |
| `76843d15` | v0 à v3                                          | oubli de 1/(b − a), moyenne de f(a) et f(b) (sauf affine, où elle est juste), 1/e |
| `7a0b795c` | v0 (deux cases)                                  | bornes échangées, (p + q)/2, p(b − a)                                             |
| `f26151ff` | v0, v1                                           | v(T) × T, oubli du ½ ou du ⅓, v(T)                                                |
| `298e2335` | v0                                               | v(T), distance sans /T, b                                                         |
| `dc220b3b` | v0 à v2 (Prép.)                                  | oubli du ½, triangle (ou demi-disque) oublié, disque entier                       |
| `e206964d` | v0 à v2 (Prép.)                                  | ajouter au lieu de retrancher, oubli du ½, cadre = L × l − L × l intérieur mal lu |
| `72ac333e` | v0 à v6 (Prép.)                                  | c × d (oubli du ½), (c + d)/2, c + d                                              |
| `f3ae46e9` | v0 à v6 (Prép.)                                  | c × d, (c + d)/2, c + d                                                           |
| `e05ecec7` | v0 (v1, v2 : choix)                              | c sans /n, 1 − c/n, c/n × 4                                                       |

**Réponse de David (2026-12-14)** : « oui » à la phase 0 du lot.

Puis : simulation (`create-questions`, `update-published-questions`), essai local, brouillons créés en prod par David,
migration de rangement (11 modèles), relecture dans `/dev/modeles`, publication par David.

## Lot écrit (2026-12-14)

- **11 neufs** : `docs/wip/questions/series-tcomp-integration.py` → `scripts/questions/tcomp-series-integration/`.
  `question:specs --file` 11/11 (code 0, aucun avertissement) ; `create-questions` en simulation contre la prod : 11
  à créer, 0 refus. Essai local (copie) : 11 créés ; aperçus admin de W2, W5, W6, W7, W11 : 0 erreur de console.
- **Écarts avec la phase 0** : W11 à valeurs fixes (une question par contexte) ; médicament 12e^(−0,5t) et puissance
  10e^(−0,2t), réponses arrondies au centième (« F(0) oublié » n'est une erreur que si F(0) ≠ 0) ; Gini avec L(x) = x⁴
  (avec x³, « sans le facteur 2 » et « ∫L seule » valent toutes deux 1/4), 3/5 ou 0,6 ; W5 `\cdots` (MathLive refuse
  `\dots`) ; W1 ajoute l'u.a. d'un repère 2 cm × 1 cm et un exemple d'aire algébrique.
- **Erreurs des 21 publiés** : `…-erreurs-p1.py` (12) et `…-erreurs-p23.py` (9) → `scripts/questions/tcomp-series-integration-erreurs/`,
  instantané `…-publies/`, lot `integration-erreurs-tcomp`. Seuls `expectedErrors` et les specs ajoutées changent
  (contrôle par script). Simulation : 21 cibles, toutes les specs vertes. Collisions sur les tirages évitées par
  `{{if}}` (erreur de repli, avec son message). Cases à moins de trois erreurs (une de plus coïnciderait avec la
  bonne réponse) : `6ed907d7` v0, v1 (2) ; `3b396d9c` v2 (2) ; `dd0ee69a` v0 (1 et 2). Pistes changées : « c + d »
  → « × 2 au lieu de ÷ 2 » (triangles) ; « n + 1 rectangles » → « valeur exacte de l'intégrale » (`822d0318`) ;
  N/c → « × 8 » (`4cf87b77`) ; moyenne de f(a), f(b) écartée pour l'affine (`76843d15` v0, elle est juste).

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
- 2026-12-14 : composition validée par David ; phase 0 du lot proposée (titres greppés en prod, aucun doublon).
- 2026-12-14 : phase 0 du lot validée ; worktree, instantané des 21 publiés et lot `integration-erreurs-tcomp`
  commités sur la branche ; lot confié à trois agents.
- 2026-12-14 : lot écrit (3 agents), specs et simulations vertes, essai local ; brouillons et erreurs demandés à David.
- 2026-12-14 : brouillons créés en prod et erreurs des 21 publiés écrites (David) ; #4094 mergée ; `db:migrate` demandé.
- 2026-12-14 : `db:migrate` (David), 11 brouillons rangés vérifiés en prod ; relecture demandée.
- 2026-12-14 : relecture validée (David) ; fichier des séries généré, essai local vert ; publication des 11 demandée.
