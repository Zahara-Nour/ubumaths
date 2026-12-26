# Chantier `series-tcomp-densite` — séries « Je vérifie que j'ai compris », Lois à densité (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-15, chantier clos (#4108, #4111)._

- **État** : fini. 13 modèles neufs publiés, erreurs prévues de 12 publiés, rangement en prod ; 20 séries (129
  questions) écrites en prod et rattachées au modèle de chapitre, `scripts/series/chapitres/T_COMP-densite.json` ·
  **Prochaine action** : aucune · **En attente de David** : lier un chapitre de classe au modèle pour publier les séries
  (aucun lié en prod) · **Pièges** : voir le journal · **Worktree** : retiré au merge.

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Modéliser une durée aléatoire : les lois à densité »**,
  `f8f6c2af-766d-4805-ac63-9feb46d737a5`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 18 points reliés : TCOMP-308 (notion de densité), 370 (probabilité = aire), 309 (fonction de répartition), 310, 371
  (espérance, variance en intégrales), 311, 372, 373, 374 (loi uniforme : densité, répartition, espérance, variance),
  312, 375, 376 (loi exponentielle : densité, répartition, espérance), 313 (absence de mémoire), 314 (est-ce une
  densité ?), 315 (calculer des probabilités), 316 (calculer l'espérance), 317, 318 (exemples d'algorithme :
  Bernoulli ou dé à partir de U[0 ; 1], somme de n variables).
- BO : ni démonstration, ni approfondissement. Thème d'étude « Temps d'attente » : désintégration radioactive (demi-vie),
  durée de vie d'un composant, durée entre deux appels, bus et paradoxe de l'inspection ; exemple d'algorithme
  « simulation d'une loi exponentielle à partir d'une loi uniforme ».
- Arbre (sous « Probabilités › Autres lois » `5c6cb025`) : densité et aire (`dffd548b`), fonction de répartition
  (`c9e0c49a`), espérance et variance (`d3759728`), loi uniforme continue (`81dc08e8`), loi exponentielle (`a91e2bf0`),
  absence de mémoire (`e50f72be`, partagé avec la géométrique).

## Inventaire (prod, publiés, 2026-12-15)

20 modèles publiés `T_COMP` (dont 3 aussi T_SPE ou 1re), exportés et lus variation par variation ; tous retenus :

| Nœud                     | Modèles                                                                                                                                |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| densité et aire          | `d0082259` Cours (4 var.), `3cfcc718` constante k (2), `6b26aba3` aire (1), `c6b5894c` expo (3), `89e16891` uniforme (3)               |
| espérance et variance    | `00363538` Cours E (4), `85cdeead` Cours V (4), `df88eea9` E par une intégrale (3)                                                     |
| fonction de répartition  | `402235c3` (5 : 2 choix, 3 calculs)                                                                                                    |
| loi uniforme continue    | `dcb2ce9c` densité (4), `7e7533e9` variance (4), `d9ac0141` répartition (1), `441d7ed2` attente moyenne (1)                            |
| loi exponentielle        | `ee932813` densité (5), `970c2469` répartition (5), `63ee5d66` durée moyenne (1)                                                       |
| absence de mémoire       | `88202a40` (1)                                                                                                                         |
| simulation, échantillons | `2bf630e5` Bernoulli par random() (3, 1re spé + Tle comp.), `b107cbf1`, `c1e35c06` moyenne d'un échantillon (3 + 3, T_SPE + Tle comp.) |

Aucune carte de cours, aucune Méthode, aucun problème de demi-vie ni de bus en dehors de `441d7ed2`, rien sur la
simulation d'un dé à partir de random() ni d'une loi exponentielle : à écrire (W1 à W13).

**Sans erreur prévue** (`question:specs`) : `3cfcc718`, `6b26aba3`, `c6b5894c`, `89e16891`, `df88eea9`, `63ee5d66`,
`88202a40`, `d9ac0141`, `441d7ed2`, `2bf630e5` (v0) (10) ; Préparation : `2af6296f`, `bad86bec` (2).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-tcomp-densite-composition.py`](../../wip/questions/series-tcomp-densite-composition.py).
Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/JVZvJJXmn2W94wpbSij7NU (capacité `db`).

| Partie                   | Groupe (rangement)                                         | Types · questions                                      | À écrire                |
| ------------------------ | ---------------------------------------------------------- | ------------------------------------------------------ | ----------------------- |
| Lois à densité           | Densité et probabilité (densité et aire)                   | Cours 5 · Méthodes 4 · Applications 7                  | W1 · W2 · W3            |
| Lois à densité           | Fonction de répartition (fonction de répartition)          | Cours 3 · Applications 3                               | W4 · —                  |
| Lois à densité           | Espérance et variance (espérance et variance)              | Cours 9 · Applications 3                               | W5 · —                  |
| Lois à densité           | Bilan (Autres lois)                                        | 9                                                      | —                       |
| Loi uniforme sur [a ; b] | Loi uniforme sur [a ; b] (loi uniforme continue)           | Cours 6 · Applications 10 · Problèmes 5                | W6, W7 · — · W8         |
| Loi uniforme sur [a ; b] | Simuler une variable avec random() (loi uniforme continue) | Algorithmes 6                                          | W12                     |
| Loi uniforme sur [a ; b] | Simuler une somme de variables (Autres lois)               | Algorithmes 6                                          | —                       |
| Loi uniforme sur [a ; b] | Bilan (Autres lois)                                        | 8                                                      | —                       |
| Loi exponentielle        | Loi exponentielle (loi exponentielle)                      | Cours 8 · Applications 9 · Problèmes 7 · Algorithmes 3 | W9, W10 · — · W11 · W13 |
| Loi exponentielle        | Bilan (loi exponentielle)                                  | 8                                                      | —                       |
| Préparation              | « Loi, variance et écart type (rappels de 1re) »           | 10                                                     | —                       |

**20 séries (19 + Préparation), 129 questions** (119 au bloc, 10 en Préparation ; compte du script), **13 modèles à
écrire** et **10 publiés à compléter d'erreurs prévues** (+ 2 de la Préparation).

Bilans relus modèle par modèle : ni carte, ni programme (`2bf630e5`, W12, `b107cbf1`, `c1e35c06`, W13), aucune
démonstration dans le chapitre. Aucun titre de série déjà pris dans `scripts/series/chapitres/T_COMP-*.json`.

### Questions posées à David

1. Trois parties (Lois à densité · Loi uniforme sur [a ; b] · Loi exponentielle), les algorithmes du BO (Bernoulli,
   dé, somme de n variables) dans la partie 2, puisqu'ils partent de random(), loi uniforme sur [0 ; 1].
   Recommandation : oui.
2. Préparation « Loi, variance et écart type (rappels de 1re) » (`niveauxPreparation: ["1_SPE"]`, 10 questions) :
   somme des probabilités, complémentaire, variance et écart type d'une loi discrète, que la densité reprend par
   analogie. L'espérance discrète est déjà en Préparation du ch. 3 ; les intégrales (ch. 9) sont de la même année et
   restent dans les séries. Recommandation : oui.
3. Groupe « Simuler une somme de variables » rangé sous « Autres lois » : ses deux modèles sont rangés sous
   « échantillons » (« Sommes et concentration »), hors du chapitre ; le bilan de la partie 2 prend alors « Autres
   lois ». Recommandation : oui.
4. W13 « simuler une loi exponentielle par −ln(1 − random())/λ » : exemple d'algorithme du thème d'étude « Temps
   d'attente », pas de la rubrique ; série Algorithmes de 3 questions en partie 3, hors bilan. Recommandation : oui.
5. Variance d'une loi à densité : écrite (Cours), calculée seulement pour la loi uniforme (le BO ne demande de calculer
   que l'espérance) ; pas de modèle neuf de calcul de variance. Recommandation : oui.
6. Erreurs prévues des 10 publiés du bloc et des 2 de la Préparation, écrites dans ce lot. Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » : composition et six recommandations validées telles quelles (validations 1 et 2).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

Titres greppés en prod : aucun n'existe. Tous `grades: ['T_COMP']`, un point chacun. Cartes = `courseCard` (modèle
à part, non évaluable). Une case à choix n'a pas d'erreur prévue (outil n° 124) : le piège de chaque option va dans la
correction. Courbes de densité : grille lisible sur petit téléphone (vérifiée par `pnpm voir --petit`).

| W   | Titre                                                     | Série                            | Forme, contenu                                                                                                                                                                                    | Point     | Erreurs prévues                                                                                                               |
| --- | --------------------------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------------------------------------------------------------------------------------------------------------------- |
| W1  | Cours : la loi à densité (carte)                          | P1 densité · Cours               | carte : f continue, positive, aire totale 1 ; P(a ⩽ X ⩽ b) = ∫ₐᵇ f, une aire (courbe avec l'aire coloriée) ; P(X = c) = 0, < ou ⩽ même probabilité                                                | TCOMP-308 | — (carte)                                                                                                                     |
| W2  | Méthode : loi à densité, quelle démarche ?                | P1 densité · Méthodes, Bilan     | choix simple, 4 var. : vérifier une densité (continue, positive, ∫ = 1) ; trouver k (résoudre ∫ = 1) ; P(X ⩾ c) (∫ de c à b ou 1 − P(X < c)) ; P(X = c) (0, sans calcul)                          | TCOMP-314 | — (choix)                                                                                                                     |
| W3  | Loi à densité : une probabilité par une intégrale         | P1 densité · Applications, Bilan | saisie, 4 var. : 2x sur [0 ; 1], P(X ⩽ t) ; 3x², P(a ⩽ X ⩽ b) ; 2/x² sur [1 ; 2], P(X ⩽ c) ; 6x(1 − x), P(X ⩽ 1/3) = 7/27                                                                         | TCOMP-315 | 3 par case : f(t) au lieu de l'intégrale, F(b) seul (borne a oubliée), complémentaire ; primitive fausse (x³/3 pour 3x²…)     |
| W4  | Cours : la fonction de répartition (carte)                | P1 répartition · Cours           | carte : F(x) = P(X ⩽ x) = ∫ₐˣ f(t) dt ; croissante de 0 à 1 ; P(c < X ⩽ d) = F(d) − F(c) ; P(X > c) = 1 − F(c)                                                                                    | TCOMP-309 | — (carte)                                                                                                                     |
| W5  | Cours : espérance et variance d'une loi à densité (carte) | P1 E et V · Cours                | carte : E = ∫ x f(x) dx, V = ∫ (x − E)² f(x) dx, σ = √V ; la somme Σ xᵢpᵢ devient une intégrale                                                                                                   | TCOMP-310 | — (carte)                                                                                                                     |
| W6  | Cours : la loi uniforme sur [a ; b] (carte)               | P2 uniforme · Cours              | carte : densité 1/(b − a) (rectangle d'aire 1) ; P(c ⩽ X ⩽ d) = (d − c)/(b − a) ; F(x) = (x − a)/(b − a) ; E = (a + b)/2 ; V = (b − a)²/12 ; cas [0 ; 1]                                          | TCOMP-311 | — (carte)                                                                                                                     |
| W7  | Cours : la loi uniforme sur [a ; b] (choix)               | P2 uniforme · Cours, Bilan       | choix simple, 3 var. : E(X) = (a + b)/2, le milieu ; P(c ⩽ X ⩽ d) = rapport des longueurs ; F(x) = (x − a)/(b − a)                                                                                | TCOMP-373 | — (choix)                                                                                                                     |
| W8  | Problème : temps d'attente et loi uniforme                | P2 uniforme · Problèmes, Bilan   | saisie, 4 var. : bus toutes les 15 min, P(attendre plus de 10 min) ; retard uniforme sur [0 ; 20], P(5 ⩽ X ⩽ 10) ; arrivée entre 8 h et 8 h 30, P(avant 8 h 10) ; P(attendre plus que la moyenne) | TCOMP-315 | 3 par case : complémentaire (P(X ⩽ 10)), d/b au lieu de (d − c)/(b − a), longueur sans division ; minutes et heures mélangées |
| W9  | Cours : la loi exponentielle (carte)                      | P3 expo · Cours                  | carte : densité λe^(−λx) sur [0 ; +∞[ (courbe) ; F(x) = 1 − e^(−λx) ; P(X > t) = e^(−λt) ; E = 1/λ ; absence de mémoire                                                                           | TCOMP-312 | — (carte)                                                                                                                     |
| W10 | Cours : la loi exponentielle (choix)                      | P3 expo · Cours, Bilan           | choix simple, 4 var. : E(X) = 1/λ (pas λ) ; énoncé de l'absence de mémoire ; λ plus grand → durées plus courtes ; P(X > t) = e^(−λt) (pas 1 − e^(−λt))                                            | TCOMP-376 | — (choix)                                                                                                                     |
| W11 | Problème : durée de vie et loi exponentielle              | P3 expo · Problèmes, Bilan       | saisie, 5 var. : λ d'après la durée moyenne ; demi-vie d'un atome, ln 2/λ ; λ d'après P(X > t) = p, −ln(p)/t ; durée médiane d'un composant ; P(X ⩽ 2) entre deux appels, arrondie                | TCOMP-315 | 3 par case : λ = E ; λ ln 2 ; ln(p)/t sans le signe ; 1 − e^(−λt) au lieu de e^(−λt) ; e^(−λt) au lieu de 1 − e^(−λt)         |
| W12 | Simuler un lancer de dé avec random()                     | P2 simuler · Algorithmes         | saisie et choix, 3 var. : `int(6*random()) + 1` pour u = 0,73 → 5 ; valeurs possibles (choix) ; compléter `int(? * random()) + 1` pour une variable uniforme sur {1, …, n}                        | TCOMP-317 | 3 par case (v0, v2) : oubli du + 1, 6u sans `int`, arrondi au lieu de partie entière ; n + 1, n − 1                           |
| W13 | Simuler une loi exponentielle avec random()               | P3 expo · Algorithmes            | saisie et choix, 3 var. : `-log(1 - random())/lam` pour u et λ donnés (arrondi) ; pourquoi 1 − random() (log de 0 impossible, choix) ; compléter la ligne                                         | TCOMP-312 | 3 par case (v0, v2) : log(u) sans le signe, oubli de /lam, × lam                                                              |

Rangement : W1, W2, W3 → densité et aire ; W4 → fonction de répartition ; W5 → espérance et variance ; W6, W7, W8, W12 →
loi uniforme continue ; W9, W10, W11, W13 → loi exponentielle. Erreurs prévues parcourues sur les tirages : jamais une
qui égale la bonne réponse (repli par `{{if}}`).

**Erreurs prévues des 12 publiés** (lot `update-published-questions`, deux agents `pedagogy-expert` : P1 + Préparation,
P2 + P3 ; ids disjoints ; seules les `expectedErrors` et leurs specs changent, contrôlé par script) :

| Modèle     | Cases à compléter         | Erreurs prévues (pistes)                                               |
| ---------- | ------------------------- | ---------------------------------------------------------------------- |
| `3cfcc718` | v0, v1                    | 1/b, b − a, 1/(a + b) ; 1/a², 2/a, 1/a                                 |
| `6b26aba3` | v0                        | f(t) au lieu de l'aire, t/a, aire du triangle sans le ½                |
| `c6b5894c` | v0 à v2                   | e^(−λt) et 1 − e^(−λt) inversés, λe^(−λt), bornes échangées, F(t) seul |
| `89e16891` | v0 à v2                   | (d − c)/b, d/(b − a), complémentaire, 1/(b − a) pour P(X = c)          |
| `df88eea9` | v0 à v2                   | ∫ f seule (1), milieu de l'intervalle, primitive sans le diviseur      |
| `63ee5d66` | v0                        | λ, ln 2/λ, 1/λ²                                                        |
| `88202a40` | v0                        | e^(−λ(s + t)), 1 − e^(−λt), e^(−λs)                                    |
| `d9ac0141` | v0                        | c, 1/b, 1 − c/b                                                        |
| `441d7ed2` | v0                        | (b − a)/2, b/2, a + b                                                  |
| `2bf630e5` | v0 (v1, v2 : choix, code) | ⩽ au lieu de <, nombre d'échecs, n − compte                            |
| `2af6296f` | v0 à v2 (Prép.)           | E(X²) sans − E(X)², E(X)², σ au lieu de V                              |
| `bad86bec` | v0 à v2 (Prép.)           | V au lieu de σ, √E(X), V/2                                             |

**Réponse de David (2026-12-15)** : « oui » à la phase 0 du lot.

## Lot écrit (2026-12-15)

- **13 neufs** : `docs/wip/questions/series-tcomp-densite-p1.py` (W1–W7) et `…-p23.py` (W8–W13) →
  `scripts/questions/tcomp-series-densite/`. `question:specs --file` 13/13 (code 0, aucun avertissement) ;
  `create-questions` en simulation contre la prod : 13 à créer, 0 refus. Essai local (copie) : 13 créés ; aperçus
  admin `--petit` de W1, W3, W6, W8, W9, W11, W12, W13 : 0 erreur de console, virgule décimale rendue.
- **Écarts avec la phase 0** : W8 v3 « P(attendre plus que la moyenne) » vaut toujours 1/2 → « attente moyenne m,
  loi sur [0 ; 2m], P(X > t) » (la correction garde la remarque) ; W12 v0 tire u tel que la partie décimale de 6u
  dépasse 0,5 (sinon « arrondi » = bonne réponse) ; W12 v2 exclut n = 5, 6, 7 (troisième erreur « 6 du dé
  recopié ») ; W13 v2 en choix (une ligne de code ne se saisit pas dans une case) ; W11 v1 demi-vie en valeur exacte
  n ln 2 ; W11 v4 donne la durée moyenne entre deux appels (rend réelle l'erreur « λ = E »).
- **Erreurs des 12 publiés** : `…-erreurs-p1.py` (5) et `…-erreurs-p23.py` (7) → `scripts/questions/tcomp-series-densite-erreurs/`,
  instantané `…-publies/`. Contrôle par script : seuls `expectedErrors` et les specs ajoutées changent. Simulation :
  12 cibles, toutes les specs vertes. Collisions sur les tirages évitées par `{{if}}`. Case à moins de trois
  erreurs : `6b26aba3` v0 (2 : t/a et le complémentaire ; sur a = 2t, toute autre erreur de la famille vaut t/a ou la
  bonne réponse). Pistes changées : `2bf630e5` « ⩽ au lieu de < » écartée (tirages jamais égaux à p) → 6p, et 0
  (décimaux comparés comme des entiers) sur un seul couple ; `2af6296f` σ et « carré oublié dans König » écartées
  (σ pas exact, König coïncide) → E(X)² − E(X²), E(X²) seul, Σ(xₖ − E)² sans les pₖ ; `bad86bec` √E(X) → √E(X²).
- Hors lot : au registre, **E108** (verso des cartes en miroir sous WebKit dans `pnpm voir`, carte publiée comprise ;
  `--chrome` montre le recto).

## Journal

- 2026-12-15 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
- 2026-12-15 : composition validée par David ; phase 0 du lot proposée (titres greppés en prod, aucun doublon).
- 2026-12-15 : phase 0 validée ; worktree, instantané des 12 publiés et lot `densite-erreurs-tcomp` ; lot écrit par quatre agents, specs et simulations vertes, essai local ; E108 au registre.
- 2026-12-15 : 13 brouillons créés en prod par David. Migration de rangement : trois points changés par rapport à la
  phase 0, refusés par `migration-rangement.ts` (point ni sur le nœud ni sur sa notion) : W8 → TCOMP-372 (répartition
  de la loi uniforme), W11 → TCOMP-375 (répartition de la loi exponentielle), W12 rangé sous Statistiques ›
  Échantillonnage › simulation (son point TCOMP-317 y est, comme `2bf630e5`). La notion de la série Algorithmes reste
  celle de son groupe.
- 2026-12-15 : erreurs prévues des 12 publiés écrites en prod par David (12 modifiés, relus conformes).
  `security-auditor` sur la migration : aucun finding bloquant (additive, 13 ids, gardes et rollback justes).
- 2026-12-15 : PR 4108 mergée (conflit sur la liste des lots résolu en gardant tous les lots) ; `db:migrate` par David
  (avec les rangements de 3e vecteurs et 2de statistiques) ; 13 rangés et tagués, vérifié en prod.
- 2026-12-15 : 13 modèles publiés par David ; fichier des séries généré (`series-tcomp-densite-fichier.py`),
  simulation verte (20 prêtes), essai local (20 enregistrées, rattachées, publiées ; relance sans écriture ; page du
  prof sans erreur de console) ; 20 séries écrites en prod par David, vérifiées (20 rattachements, aucune sans notion
  ni partie, 0 publication : aucun chapitre lié) ; PR #4111. Chantier clos.
