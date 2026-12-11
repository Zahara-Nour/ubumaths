# Chantier `series-1spe-derivation` — séries « Je vérifie que j'ai compris », La dérivation (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-11, 41 modèles publiés, fichier des séries prêt._

- **État** : 41 modèles publiés par David. Fichier `scripts/series/chapitres/1_SPE-derivation.json` (34 séries,
  302 questions) généré par `docs/wip/questions/series-1spe-derivation-fichier.py` ; simulation prod : 34 prêtes,
  0 refus ; essai local fait.
- **Prochaine action** : merge de la PR du fichier, puis versement du journal (archive) : chantier fini.
- **En attente de David** : lier un chapitre de classe au modèle « La dérivation » quand il le voudra (les séries s'y diffuseront).
- **Pièges en cours** : aucun chapitre de classe lié au modèle « La dérivation » : les séries ne seront publiées
  dans aucune classe tant qu'un chapitre n'y est pas lié.
- **Worktree / branche** : `../ubumaths-wt-series-1spe-derivation`, `feat/series-1spe-derivation-fichier`.

## Chapitre (prod, lecture seule, 2026-12-11)

- Modèle de chapitre **« La dérivation »**, `ce84363c-18c1-43ac-a4da-fca91a9326c8`, grades `1_SPE`, créé le
  2026-12-11.
- Chapitres de classe liés (non détachés) : **0**.
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan. Aucune série rattachée.
- Nom court du niveau : « 1ère Spé ».
- Chapitres déjà faits en 1re spé : probabilités, suites. Pas de modèle de chapitre « Variations » à part.

## Points du programme (prod)

Tous sous la notion **Dérivation** (branche Fonctions), sauf mention.

| Sous-notion                       | Points                                                                                                                                            |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| taux de variation                 | 259 taux, 388 sécantes, 268 calculer un taux, 397 pente d'une sécante, 279 [algo] liste des pentes                                                |
| nombre dérivé                     | 260 nombre dérivé f′(a), 269 interpréter en contexte, 270 lire graphiquement                                                                      |
| tangente                          | 261 tangente, pente · 389 équation · 271 construire · 272 déterminer l'équation · 275 [D] · 288 [algo] Newton                                     |
| approximation affine              | 262 fonction affine tangente, 390 f(a + h) ≈ f(a) + f′(a)h, 273 valeur approchée                                                                  |
| dérivabilité en un point          | 267 valeur absolue en 0, 276 [D] √x non dérivable en 0                                                                                            |
| fonctions dérivées                | 263 dérivable, dérivée · 264 carré · 391 cube · 392 inverse · 393 racine · 266 xⁿ · 277, 398 [D] carré, inverse                                   |
| opérations sur les dérivées       | 265 somme, 394 produit, 395 inverse, 396 quotient, 274 calculer, 278 [D] produit                                                                  |
| variations et extremums           | 281 signe de f′ et variations, 400 fonctions constantes, 282 extrémum et tangente, 283 variations, 401 extrémums, 284 optimisation, 285 inégalité |
| position relative de deux courbes | 286                                                                                                                                               |
| notion Second degré               | 287, 402, 403 (parabole) : variations, extrémum, allure par la dérivation                                                                         |
| hors chapitre                     | 280, 399 parité (notion Généralités sur les fonctions) ; 295, 302, 405 (exponentielle)                                                            |

Démonstrations [D] du BO : équation de la tangente ; √x non dérivable en 0 ; dérivées du carré et de
l'inverse ; dérivée d'un produit. Algorithmes : liste des pentes des sécantes ; méthode de Newton.

## Découpage proposé (validation 1)

| Partie                  | Groupe                                         | Rangement                               | Types                                                                |
| ----------------------- | ---------------------------------------------- | --------------------------------------- | -------------------------------------------------------------------- |
| Nombre dérivé           | Taux de variation (sécantes)                   | sous-notion taux de variation           | Cours · Applications · Algorithmes (liste des pentes)                |
| Nombre dérivé           | Nombre dérivé                                  | sous-notion nombre dérivé               | Cours · Méthodes · Applications · Problèmes (vitesse, coût marginal) |
| Nombre dérivé           | Dérivabilité en un point (valeur absolue, √x)  | sous-notion dérivabilité en un point    | Cours · Démonstrations                                               |
| Nombre dérivé           | Tangente                                       | sous-notion tangente                    | Cours · Méthodes · Applications · Démonstrations                     |
| Nombre dérivé           | Approximation affine                           | sous-notion approximation affine        | Cours · Applications                                                 |
| Nombre dérivé           | Bilan                                          | —                                       | Bilan                                                                |
| Fonction dérivée        | Dérivées des fonctions usuelles                | sous-notion fonctions dérivées          | Cours · Applications · Démonstrations (carré, inverse)               |
| Fonction dérivée        | Opérations sur les dérivées                    | sous-notion opérations sur les dérivées | Cours · Méthodes · Applications · Démonstrations (produit)           |
| Fonction dérivée        | Bilan                                          | —                                       | Bilan                                                                |
| Variations et extremums | Variations et extremums                        | sous-notion variations et extremums     | Cours · Méthodes · Applications                                      |
| Variations et extremums | Optimisation (groupe nommé)                    | sous-notion variations et extremums     | Problèmes                                                            |
| Variations et extremums | Inégalités et position de deux courbes (nommé) | notion Dérivation                       | Méthodes · Applications                                              |
| Variations et extremums | Second degré et dérivation (nommé)             | notion Second degré                     | Applications                                                         |
| Variations et extremums | Méthode de Newton (nommé)                      | sous-notion tangente                    | Algorithmes                                                          |
| Variations et extremums | Bilan                                          | —                                       | Bilan                                                                |

33 séries. Les Démonstrations n'ont que 1 ou 2 questions (une par [D]). Pas de Méthodes là où il n'y a
qu'une démarche (taux, approximation, fonctions usuelles, second degré). Parité (280, 399) laissée : elle est
rangée sous « Généralités sur les fonctions ».

## Réponses de David (2026-12-11)

- **Un seul chapitre** : la partie Variations et extremums y est.
- « je valide tout » : découpage validé, avec : **Newton** dans la partie
  Variations, comme le BO (il demande f′ calculée par les formules de la partie 2) ; **dérivabilité en un
  point** dans la partie Nombre dérivé, juste après le groupe Nombre dérivé (taux de variation, aucune formule).

## Inventaire des modèles existants (prod, publiés, 2026-12-11)

89 modèles publiés touchent la notion Dérivation ou les points 287, 402, 403 ; aucun brouillon. Hors 1re spé /
1re techno (Tle spé, Tle comp, Tle techno : composées, ln, n-ième, coût moyen) : laissés. Les 77 de 1re spé et
1re techno ont été exportés et lus variation par variation. Le détail par série est dans la composition.

## Composition (validation 2)

Page à cocher par série : https://claude.ai/artifact/TQZtrHRUFNnfyzr63jp6vY (export de la prod en lecture seule,
`page-a-cocher.ts`, puis rangement par série ; capacité `db` pour les verdicts). `×n` = `quantity`. **33 séries,
193 questions tirées de l'existant, 41 modèles à écrire.**

| #   | Série                                                                           | Modèles (× quantité) (questions)                                                                                                                                                                                                        | À écrire                                                                                                                                                                                                                                                                   |
| --- | ------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Nombre dérivé · Taux de variation · Cours                                       | — (0)                                                                                                                                                                                                                                   | 3 définition du taux de variation entre a et b (choix) ; taux de variation = coefficient directeur de la sécante (choix) ; carte : taux de variation entre a et a + h                                                                                                      |
| 2   | Nombre dérivé · Taux de variation · Applications                                | `286a68a8` ×3, `9f072622` ×2, `8a384698` ×2, `de73e71d` ×2 (9)                                                                                                                                                                          | 0 —                                                                                                                                                                                                                                                                        |
| 3   | Nombre dérivé · Taux de variation · Algorithmes                                 | `3020b065` ×3, `4803228a` ×2 (5)                                                                                                                                                                                                        | 0 —                                                                                                                                                                                                                                                                        |
| 4   | Nombre dérivé · Nombre dérivé · Cours                                           | — (0)                                                                                                                                                                                                                                   | 4 f′(a) = limite du taux de variation quand h tend vers 0 (choix) ; carte : définition du nombre dérivé ; f′(a) = pente de la tangente au point d'abscisse a (choix) ; vitesse moyenne ↔ taux de variation, vitesse instantanée ↔ nombre dérivé ; notation dy/dx (choix)   |
| 5   | Nombre dérivé · Nombre dérivé · Méthodes                                        | — (0)                                                                                                                                                                                                                                   | 3 calculer f′(a) par la définition : étapes à ranger (taux, simplifier, h → 0) ; lire f′(a) sur un graphique : quoi lire (pente de la tangente, pas de la courbe) (choix) ; en contexte : vitesse moyenne ou instantanée → taux ou nombre dérivé ? (choix)                 |
| 6   | Nombre dérivé · Nombre dérivé · Applications                                    | `46913a48` ×3, `904fb546` ×3, `d58208eb` ×3 (9)                                                                                                                                                                                         | 0 —                                                                                                                                                                                                                                                                        |
| 7   | Nombre dérivé · Nombre dérivé · Problèmes                                       | `e9fe1a28` ×3 (3)                                                                                                                                                                                                                       | 2 coût marginal : interpréter C′(n) (choix) ; vitesse instantanée lue sur la courbe distance-temps (tangente tracée)                                                                                                                                                       |
| 8   | Nombre dérivé · Dérivabilité en un point · Cours                                | `b359cd25` ×2 (2)                                                                                                                                                                                                                       | 1 vrai ou faux : une fonction définie en a y est dérivable (                                                                                                                                                                                                               | x   | , √x en 0) |
| 9   | Nombre dérivé · Dérivabilité en un point · Démonstrations                       | `f7938cd3` ×4 (4)                                                                                                                                                                                                                       | 0 —                                                                                                                                                                                                                                                                        |
| 10  | Nombre dérivé · Tangente · Cours                                                | `5643abd0` ×4, `382171b6` ×2 (6)                                                                                                                                                                                                        | 1 carte : équation de la tangente y = f(a) + f′(a)(x − a)                                                                                                                                                                                                                  |
| 11  | Nombre dérivé · Tangente · Méthodes                                             | — (0)                                                                                                                                                                                                                                   | 4 équation de la tangente en a : ce qu'il faut calculer (f(a), f′(a)) (choix) ; équation de la tangente : étapes à ranger ; tracer la tangente connaissant f′(a) : quel déplacement depuis A (choix) ; tangente parallèle à une droite donnée : résoudre f′(x) = m (choix) |
| 12  | Nombre dérivé · Tangente · Applications                                         | `f52395d1` ×2, `05387201` ×2, `d1cf9d7c` ×2, `ed8444bb` ×2, `edb094bd` ×2 (10)                                                                                                                                                          | 0 —                                                                                                                                                                                                                                                                        |
| 13  | Nombre dérivé · Tangente · Démonstrations                                       | `9e377c97` ×4 (4)                                                                                                                                                                                                                       | 0 —                                                                                                                                                                                                                                                                        |
| 14  | Nombre dérivé · Approximation affine · Cours                                    | — (0)                                                                                                                                                                                                                                   | 2 f(a + h) ≈ f(a) + f′(a)h (choix) ; carte : fonction affine tangente et approximation de f(a + h)                                                                                                                                                                         |
| 15  | Nombre dérivé · Approximation affine · Applications                             | `be57bd36` ×3, `5be4ac71` ×3, `2067f7a4` ×3 (9)                                                                                                                                                                                         | 0 —                                                                                                                                                                                                                                                                        |
| 16  | Nombre dérivé · Bilan                                                           | `286a68a8`, `9f072622`, `8a384698`, `de73e71d`, `46913a48`, `904fb546`, `d58208eb`, `e9fe1a28`, `b359cd25`, `5643abd0`, `382171b6`, `f52395d1`, `05387201`, `d1cf9d7c`, `ed8444bb`, `edb094bd`, `be57bd36`, `5be4ac71`, `2067f7a4` (19) | + 1 question de chaque modèle neuf évaluable de la partie                                                                                                                                                                                                                  |
| 17  | Fonction dérivée · Dérivées des fonctions usuelles · Cours                      | `a181f10b` ×2, `a16a9bba` ×2, `7201f3b2` ×2, `ff36ebdf`, `d2bca2d8` ×3, `9b89e676` ×3 (13)                                                                                                                                              | 2 dérivée de xⁿ, n entier relatif (choix) ; carte : tableau des dérivées usuelles                                                                                                                                                                                          |
| 18  | Fonction dérivée · Dérivées des fonctions usuelles · Applications               | `a86442c1` ×3 (3)                                                                                                                                                                                                                       | 1 dériver 1/xⁿ en l’écrivant x⁻ⁿ (case)                                                                                                                                                                                                                                    |
| 19  | Fonction dérivée · Dérivées des fonctions usuelles · Démonstrations             | `b05ec37a` ×4, `e2908d60` ×4 (8)                                                                                                                                                                                                        | 0 —                                                                                                                                                                                                                                                                        |
| 20  | Fonction dérivée · Opérations sur les dérivées · Cours                          | — (0)                                                                                                                                                                                                                                   | 5 dérivée d'un produit (choix) ; dérivée d'un quotient (choix) ; dérivée de 1/v (choix) ; vrai ou faux : (u + v)′, (ku)′, (uv)′ = u′v′ ; carte : formules des opérations                                                                                                   |
| 21  | Fonction dérivée · Opérations sur les dérivées · Méthodes                       | — (0)                                                                                                                                                                                                                                   | 3 reconnaître la forme (somme, ku, produit, inverse, quotient) → quelle formule (choix) ; (2x + 1)/3 : quotient ou ku ? (choix) ; dériver un produit ou un quotient : étapes à ranger (u, v, u′, v′, formule, réduire)                                                     |
| 22  | Fonction dérivée · Opérations sur les dérivées · Applications                   | `1666b8e9` ×2, `74d77343` ×2, `9755a856`, `8997f7c6` ×2, `0140fdfa`, `f1440b52` ×2, `cda8e0d2` (11)                                                                                                                                     | 0 —                                                                                                                                                                                                                                                                        |
| 23  | Fonction dérivée · Opérations sur les dérivées · Démonstrations                 | `16ee6f33` ×4 (4)                                                                                                                                                                                                                       | 0 —                                                                                                                                                                                                                                                                        |
| 24  | Fonction dérivée · Bilan                                                        | `a181f10b`, `a16a9bba`, `7201f3b2`, `ff36ebdf`, `d2bca2d8`, `9b89e676`, `a86442c1`, `1666b8e9`, `74d77343`, `9755a856`, `8997f7c6`, `0140fdfa`, `f1440b52`, `cda8e0d2` (14)                                                             | + 1 question de chaque modèle neuf évaluable de la partie                                                                                                                                                                                                                  |
| 25  | Variations et extremums · Variations et extremums · Cours                       | `17f64f63` ×3, `bb554c62`, `318ea542`, `03b3d9b3` (6)                                                                                                                                                                                   | 3 f′ ≥ 0 sur I ⟹ f croissante sur I ; f′ = 0 ⟹ f constante (choix) ; vrai ou faux : f′(a) = 0 ⟹ f a un extremum en a (contre-exemple x³) ; extremum en a (f dérivable) ⟹ f′(a) = 0, tangente horizontale (choix)                                                           |
| 26  | Variations et extremums · Variations et extremums · Méthodes                    | — (0)                                                                                                                                                                                                                                   | 3 étudier les variations : étapes à ranger (f′, signe de f′, tableau) ; étudier le signe de f′ : affine, trinôme, quotient à dénominateur carré → que faire (choix) ; maximum sur [a ; b] : comparer l'extremum local et les valeurs aux bornes (choix)                    |
| 27  | Variations et extremums · Variations et extremums · Applications                | `782bf7f8` ×2, `2b382069` ×2, `80c43412` ×2, `8f08fca1` ×2, `83b1f614`, `61c4a8ed`, `47843e39` ×2, `75b2aa08` ×2 (14)                                                                                                                   | 0 —                                                                                                                                                                                                                                                                        |
| 28  | Variations et extremums · Optimisation · Problèmes                              | `b7b0c27b` ×4 (4)                                                                                                                                                                                                                       | 2 bénéfice maximal B(q) = R(q) − C(q) ; aire maximale d'un rectangle inscrit sous une parabole                                                                                                                                                                             |
| 29  | Variations et extremums · Inégalités et position de deux courbes · Méthodes     | — (0)                                                                                                                                                                                                                                   | 2 établir f(x) ≥ g(x) : étudier les variations de f − g (étapes à ranger) ; position relative : signe de f − g → au-dessus / au-dessous (choix)                                                                                                                            |
| 30  | Variations et extremums · Inégalités et position de deux courbes · Applications | `3fa3af6c` ×2, `1e097d3d` ×3 (5)                                                                                                                                                                                                        | 0 —                                                                                                                                                                                                                                                                        |
| 31  | Variations et extremums · Second degré et dérivation · Applications             | `0113c53d` ×2, `f900ea05` ×2, `8a7e39b7` ×3, `1acb6d47` ×2 (9)                                                                                                                                                                          | 0 —                                                                                                                                                                                                                                                                        |
| 32  | Variations et extremums · Méthode de Newton · Algorithmes                       | `2286c302` ×3, `49060516` ×3 (6)                                                                                                                                                                                                        | 0 —                                                                                                                                                                                                                                                                        |
| 33  | Variations et extremums · Bilan                                                 | `17f64f63`, `782bf7f8`, `2b382069`, `80c43412`, `8f08fca1`, `83b1f614`, `61c4a8ed`, `47843e39`, `75b2aa08`, `b7b0c27b`, `3fa3af6c`, `1e097d3d`, `0113c53d`, `f900ea05`, `8a7e39b7`, `1acb6d47` (16)                                     | + 1 question de chaque modèle neuf évaluable de la partie                                                                                                                                                                                                                  |

Recommandations, **validées par David le 2026-12-11 (« je valide »)** :

1. **Exponentielle écartée** : `2f0add65`, `496f958d`, `4c5c5839`, `cffdd283`, `9765d776`, `15d3aaa0`, `a86fc757`,
   `9a04eb9f`, `c7b5130d`, `f61ddbbb` → chapitre « Fonction exponentielle ».
2. **`niveauxAcceptes: 1_TECHNO`** pour 3 modèles de cours : `5643abd0`, `382171b6`, `9b89e676`. Doublons de 1re
   techno écartés : `06bee149`, `14b60caa`, `77a599ef`, `8efb084c`, `531a7080`.
3. `3fa3af6c` gardé ×2, sa variation eˣ ≥ 1 + x comprise.
4. `6ea9ece7` écarté (forme canonique, sans dérivation).
5. Séries longues gardées : Usuelles · Cours (13, 6 petits choix), Variations · Applications (14, 8 démarches) ;
   Opérations · Applications ramenée à 11.
6. Bilans : un exemplaire de chaque modèle évaluable de la partie (ni algorithme, ni démonstration, ni carte) + les
   neufs évaluables. Partie 1 : 19 + 17 neufs = 36 → **Bilan 1 / Bilan 2** ; partie 2 : 14 + 9 = 23 ; partie 3 :
   16 + 10 = 26.

## Lot des modèles : phase 0 (validation 3, validée par David le 2026-12-11, « je valide »)

**41 modèles neufs**, en brouillon, `grades: ['1_SPE']`, un point de 1re spé par modèle. Marqueur « question de
cours » sur les Cours et les Méthodes ; **6 cartes** (`courseCard`, modèles à part, jamais en bilan). Chaque
variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs prévues. Méthodes : choix simple
ou étapes à ranger, jamais de calcul. Aucune exponentielle. Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

**A. Taux de variation · Cours** (3)

1. Définition : taux de variation de f entre a et b = (f(b) − f(a))/(b − a) (choix) — 1SPE-259
2. Le taux de variation entre a et b est le coefficient directeur de la sécante (AB) (choix) — 1SPE-388
3. Carte « taux de variation entre a et a + h » — 1SPE-259

**B. Nombre dérivé · Cours** (4)

1. f′(a) = limite du taux de variation entre a et a + h quand h tend vers 0 (choix) — 1SPE-260
2. Carte « définition du nombre dérivé » — 1SPE-260
3. f′(a) = coefficient directeur de la tangente au point d'abscisse a (choix) — 1SPE-261
4. Vitesse moyenne ↔ taux de variation, vitesse instantanée ↔ nombre dérivé ; notation dy/dx (choix) — 1SPE-269

**C. Nombre dérivé · Méthodes** (3)

1. Calculer f′(a) par la définition : étapes à ranger (taux, simplifier, h → 0) — 1SPE-260
2. Lire f′(a) sur un graphique : la pente de la tangente, pas l'ordonnée ni la pente d'une sécante (choix) — 1SPE-270
3. En contexte : vitesse moyenne ou instantanée → taux de variation ou nombre dérivé ? (choix) — 1SPE-269

**D. Nombre dérivé · Problèmes** (2)

1. Coût marginal : interpréter C′(n) = k (choix) — 1SPE-269
2. Courbe distance-temps et tangente tracée : vitesse instantanée à t₀ (case) — 1SPE-269

**E. Dérivabilité en un point · Cours** (1)

1. Vrai ou faux : une fonction définie en a y est dérivable (|x| en 0, √x en 0) — 1SPE-267

**F. Tangente · Cours** (1)

1. Carte « équation de la tangente y = f(a) + f′(a)(x − a) » — 1SPE-389

**G. Tangente · Méthodes** (4)

1. Équation de la tangente en a : que faut-il calculer ? (f(a) et f′(a)) (choix) — 1SPE-272
2. Équation de la tangente : étapes à ranger — 1SPE-272
3. Tracer la tangente en A connaissant f′(a) : quel déplacement depuis A ? (choix) — 1SPE-271
4. Tangente parallèle à une droite donnée : quelle équation résoudre ? (f′(x) = m) (choix) — 1SPE-272

**H. Approximation affine · Cours** (2)

1. Pour h proche de 0, f(a + h) ≈ f(a) + f′(a)h (choix) — 1SPE-390
2. Carte « fonction affine tangente et approximation de f(a + h) » — 1SPE-262

**I. Dérivées des fonctions usuelles · Cours** (2)

1. Dérivée de xⁿ, n entier relatif (choix ; n négatif compris) — 1SPE-266
2. Carte « tableau des dérivées usuelles » (constante, x, x², x³, xⁿ, 1/x, √x, ensembles de dérivabilité) — 1SPE-263

**J. Dérivées des fonctions usuelles · Applications** (1)

1. Dériver 1/xⁿ en l'écrivant x⁻ⁿ (case) — 1SPE-266

**K. Opérations sur les dérivées · Cours** (5)

1. Dérivée d'un produit uv (choix) — 1SPE-394
2. Dérivée d'un quotient u/v (choix) — 1SPE-396
3. Dérivée de 1/v (choix) — 1SPE-395
4. Vrai ou faux : (u + v)′ = u′ + v′, (ku)′ = ku′, (uv)′ = u′v′ — 1SPE-265
5. Carte « formules des opérations » — 1SPE-265

**L. Opérations sur les dérivées · Méthodes** (3)

1. Reconnaître la forme d'une expression (somme, ku, produit, inverse, quotient) → quelle formule ? (choix) — 1SPE-274
2. (2x + 1)/3, 3/(2x + 1) : quotient, inverse ou ku ? (choix) — 1SPE-274
3. Dériver un produit ou un quotient : étapes à ranger (u, v, u′, v′, formule, réduire) — 1SPE-274

**M. Variations et extremums · Cours** (3)

1. f′ ≥ 0 sur I ⟹ f croissante sur I ; f′ = 0 sur I ⟹ f constante (choix) — 1SPE-281
2. Vrai ou faux : f′(a) = 0 ⟹ f admet un extremum en a (contre-exemple x³) — 1SPE-282
3. Extremum en a, f dérivable ⟹ f′(a) = 0 et tangente horizontale (choix) — 1SPE-282

**N. Variations et extremums · Méthodes** (3)

1. Étudier les variations : étapes à ranger (f′, signe de f′, tableau, extremums) — 1SPE-283
2. Signe de f′ selon sa forme (affine, trinôme, quotient à dénominateur carré) : que faire ? (choix) — 1SPE-283
3. Maximum sur [a ; b] : comparer l'extremum local et les valeurs aux bornes (choix) — 1SPE-401

**O. Optimisation · Problèmes** (2)

1. Bénéfice B(q) = R(q) − C(q) : quantité qui le rend maximal, bénéfice maximal (cases) — 1SPE-284
2. Rectangle inscrit sous une parabole : aire maximale (cases) — 1SPE-284

**P. Inégalités et position de deux courbes · Méthodes** (2)

1. Établir f(x) ≥ g(x) : étudier les variations de f − g, étapes à ranger — 1SPE-285
2. Position relative de deux courbes : signe de f − g → au-dessus / au-dessous (choix) — 1SPE-286

## Lot : essai (2026-12-11)

- `question:specs` : 41 modèles importables. Corrigé en route : messages d'erreur réécrits à la résolution
  (`d(4)` → en mots ; formes `2 x`, `q = 5` recopiées dans les specs) ; J1 demande « sous la forme d'un quotient »,
  `kx⁻ⁿ` refusé en `bad_form` (`constraintViolations: ['form']`).
- `create-questions` en simulation contre la prod : 41 « à créer ». Aucun des 41 titres n'existe en prod.
- `sonde-courbes` : 0 problème (D2, courbe distance-temps et tangente).
- Base locale : 41 brouillons créés ; page à cocher tirée de la base locale, publiée
  (https://claude.ai/artifact/SMHB5dKVvbdiVA4JoqrySC, capacité `db`) ; ids locaux retirés des fichiers
  (diff = 41 lignes `"id"`, puis `git restore`). `/dev/modeles` (serveur du worktree, admin) : 0 erreur de console.
- Les alertes « sans point · sans nœud » de la page sont attendues : le rangement vient de la migration.
- **Commande pour David** (brouillons en prod, ids écrits sur ma branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-derivation/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-1spe-derivation/scripts/questions/1spe-series-derivation --publier`

## Brouillons en prod et rangement (2026-12-11)

- David a lancé `create-questions --publier` (chemin absolu du worktree) : 41 créés en brouillon, ids écrits sur la
  branche ; dépôt principal propre.
- `migration-rangement.ts` : 41 « rangé » (nœud + tag, un point de 1re spé chacun). Test
  `migrations-rangement-tags.test.ts` vert (pile de test). Question d'accès : personne ne lit rien de neuf.
- `security-auditor` (2026-12-11) : aucun finding bloquant (additive, 41 ids seulement, gardes tout-ou-rien, rollback
  écrit). Non bloquant : le statut brouillon n'est pas gardé ; `migration list --linked` à relancer avant
  `db:migrate`.
- `db:migrate` lancé par David (2026-12-11), avec les deux autres migrations en attente (#3866, #3867). Vérifié en
  prod : 3 migrations appliquées, 41 modèles en brouillon, 41 rangés, 41 tagués.
- Relecture validée par David (2026-12-11). `publier-lot` en simulation : 41 brouillons passent le contrôle.

## Fichier des séries (2026-12-11)

- Publication des 41 par David (`publier-lot --publier`) : 41/41 publiés.
- Générateur `docs/wip/questions/series-1spe-derivation-fichier.py` (composition validée ; ids des publiés tirés de
  l'export prod, des neufs de leurs fichiers ; nœuds relevés en prod) → 34 séries : le Bilan de la partie 1 coupé
  en **Bilan 1** (taux, nombre dérivé, dérivabilité : 20 q.) et **Bilan 2** (tangente, approximation : 15 q.) ;
  Bilan 2 : 23 q. ; Bilan 3 : 26 q. Modèles neufs : `quantity` = 2 (1 pour une carte ou un modèle à une variation).
- Notion = plus petit nœud commun : « Nombre dérivé · Cours » → Dérivation (B3 est rangé sous tangente) ;
  « Inégalités… » → Dérivation ; « Second degré… » → Second degré ; Bilan de la partie 3 → aucune (Second degré
  et Dérivation n'ont que la branche en commun). Le P1 du journal comptait 17 neufs évaluables : il y en a 16.
- Simulation prod : 34 prêtes, 0 refus, 0 chapitre lié. Essai local (copie sans les 2 modèles Python absents en
  local, 46 brouillons locaux publiés, modèle d'essai « La dérivation (essai) » `d5acf5d8` lié à 1SPE 1) :
  34 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu (`pnpm voir --ordi --chrome`, prof) : 3 parties,
  groupes, bilans en fin de partie, tableau du bloc, 0 erreur de console.
- **Commande pour David** :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-derivation/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-derivation/scripts/series/chapitres/1_SPE-derivation.json --publier`
- 2026-12-11 : David a lancé `creer-series-chapitre --publier` ; ids et `base` écrits dans le fichier de la branche
  (dépôt principal propre). Vérifié en prod : 34 séries, 34 rattachements actifs au modèle `ce84363c`, 0 publication
  (0 chapitre lié), 0 série sans partie, 1 sans notion (Bilan de la partie 3, voulu).
