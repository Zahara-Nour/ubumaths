# Chantier `series-tcomp-integration` — séries « Je vérifie que j'ai compris », Intégration (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés (page à cocher) · **Prochaine action** : réponse de
  David aux questions ci-dessous, puis phase 0 du lot (W1 à W11 + erreurs prévues de 16 publiés) · **En attente de
  David** : validations 1 et 2 (composition + 6 questions) · **Pièges en cours** : modèle de chapitre sans chapitre
  de classe lié (0 publication) · **Worktree / branche** : aucun (journal sur `main`).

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

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
