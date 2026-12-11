# T_COMP — « Suites et limites » + vocabulaire / statistique descriptive : existant et classement

Relevé du 2026-12-11, lecture seule (prod, MCP en SELECT ; tirages réels par variation avec `generateInstance`,
script de scratchpad qui lit la base en lecture seule). Bornes : `tcomp.json` / `tcomp.md` (ltc-1, ltc-5, ltc-9).
Périmètre : 33 points (201-221, 230, 330-338, 377, 378).

**Bilan chiffré** : 10 points ont déjà un modèle T_COMP publié (204, 205, 208, 209, 210, 212, 214, 219, 220, 230) ;
23 n'en ont pas. Taguables tels quels : **5 points de plus** (203, 216, 330, 333, 377) ; avec réserve : 213, 218.
Restent **16 points** sans modèle : 201, 202, 206, 207, 211, 215, 217, 221, 331, 332, 334, 335, 336, 337, 338, 378
(tous A ou B ; aucun C, aucun D).

## 1. Modèles déjà au niveau T_COMP (13 lus, toutes les variations tirées)

| Modèle   | Point TCOMP | Var. | Verdict                            | Détail                                                                                                                                                                                                                                                                   |
| -------- | ----------- | ---- | ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| a4d8dc52 | 219         | 7    | **OK**                             | Asymptotes horizontales et verticales seulement ; lecture d'une limite, de f(x) = b + k/(x − a), d'un tableau.                                                                                                                                                           |
| 10393ff9 | 220         | 4    | **OK**                             | Affines par morceaux ; le corrigé du point anguleux cite « dérivable ⇒ continue » (admis au BO).                                                                                                                                                                         |
| 04ec9518 | 230         | 6    | **OK**                             | Limites en un point de k/(x − a), (x + b)/(x − a), k/(x − a)², (cx + d)/(x² − a²). Écart de rendu v4 : `\dfrac{9}{-1x-2}` (« −1x » quand a = −1).                                                                                                                        |
| 806c10f4 | 230         | 7    | **OK**                             | Sans forme indéterminée ; xⁿ, √x, 1/x, eˣ, x⁵/eˣ = x⁵e^{−x} (composée e^{u} permise).                                                                                                                                                                                    |
| 94e4d691 | 204         | 5    | **OK**                             | Somme, produit, quotient de limites finies ou infinies, √n.                                                                                                                                                                                                              |
| 708f8a08 | 210         | 4    | **OK**                             | 0 < q < 1 partout (1/r, k/10, j/5).                                                                                                                                                                                                                                      |
| 1ebd1c86 | 209         | 4    | **OK**                             | a·qⁿ + b avec q ∈ {2..5}, 0,k, j/3, 1,01-1,2 : raison toujours positive.                                                                                                                                                                                                 |
| 81ff485d | 208         | 5    | **OK**                             | a ∈ {0,1..0,9 ; 3/5-4/5 ; 2..4} : toujours positif ; limites (v3, v4) seulement avec a ⩾ 0. Voir Q5 (tag 213).                                                                                                                                                           |
| 07bce646 | 204         | 42   | **Avec réserve**                   | Tableau des opérations ; 10 variations ont pour réponse « Forme indéterminée » (∞/∞, ∞ × 0, ∞ − ∞). Reconnaître une FI : Q3.                                                                                                                                             |
| 98ba277c | 205         | 4    | **Avec réserve**                   | v0-v2 conformes (encadrement donné ; (−1)ⁿ borné, pas étudié comme suite géométrique). v3 : le corrigé lève ∞/∞ en divisant par n ((−5n − 8)/(n + 1)) — Q3.                                                                                                              |
| 667a3618 | 212         | 5    | **Avec réserve**                   | v0-v3 conformes (√(x+2), (x² + 8)/6, 6/(x + 1), k√x). v4 : f affine de pente −1/4 ou −1/2, donc suite arithmético-géométrique de coefficient a < 0 (spirale) — conjecture seulement, mais borne 208/209 « a ⩾ 0 » : Q2.                                                  |
| 9f14d672 | 214         | 4    | **Avec réserve**                   | v0-v2 : a ∈ ]0 ; 1[, conformes. v3 : `a = 2                                                                                                                                                                                                                              | 3   | 4   | 5   | -2  | -3` → uₙ₊₁ = −3uₙ − 16, uₙ = −2(−3)ⁿ − 4 : suite auxiliaire de raison négative — Q2. |
| a6b6db45 | (aucun)     | 1    | **Contenu OK, pas de point légal** | Limite de b + a ln x en 0 = contenu de TCOMP-338. Mais rangé sur « Logarithmes › courbe » : seuls TCOMP-225 (représentation graphique de ln) et TCOMP-244 (Briggs) y sont ; 338 est sur « Limites de fonctions › opérations ». Tag 338 refusé par la règle du nœud — Q4. |

Remarque : 99326dee (T_SPE seul, « Limite d'une fonction avec ln, sans FI », même nœud « courbe ») est aussi conforme
aux bornes T_COMP (ln + xⁿ, x² ln x, ln x / x³ en 0, ln(4x² + 9), ln(3 + 4/x³) : composées ln u permises), avec le
même problème de nœud (Q4).

## 2. Points sans modèle T_COMP : candidats d'autres niveaux

Requête : modèles publiés dont le nœud = nœud du point, ou dont la notion (parent d'une sous-notion) = nœud du point ;
plus une recherche par titres (déciles, n-uplet, limite de…, seuil, Python, escalier, long terme). 48 candidats lus en
entier (toutes variations) ; ceux marqués « titre » ne sont jugés que par leur titre.

### Vocabulaire (201, 330 — même sous-notion « produit cartésien »)

- **db8b5dc8** (2/1_SPE, 2-205) « Un couple appartient-il à A × B ? » : **taguable tel quel TCOMP-330** (ltc-9 : notion,
  reconnaître un couple, pas de Card). Un seul point par programme : 201 reste sans modèle.

### Statistique (202, 331 — sous-notion « déciles et rapport interdécile »)

- Aucun modèle, à aucun niveau, ni publié ni brouillon (recherche « décile » dans titres et variations).

### Limites de suites (203, 206, 207, 215, 218, 332)

- 203 (sous-notion « définition ») :
  - **ba77e306** (1_SPE) « Cours : tend vers +∞, converge vers ℓ » : **taguable tel quel TCOMP-203** (phrases intuitives).
  - **43f277b2** (1_SPE) : **taguable** (v2 « alternativement 5 et −5 » : voir Q1).
  - **958f5f05** (1_SPE) : **avec réserve** (v1 : exemple (−1)ⁿ dans le corrigé — Q1).
  - **494426b8** (1_SPE) : **partiel** — v0, v1 OK ; v2 : u_{n+1} = −u_n (raison −1) tracée — Q1.
  - **146a7c79** (1_SPE, escalier) : **avec réserve** — v0-v3 OK (v2, v3 divergentes) ; v4 spirale de pente −0,5 — Q2.
  - **849aabbc** (1_SPE) : **partiel** — v1-v7, v9 OK ; v0 (−1)ⁿ et v8 (−1/5)ⁿ hors borne 206 (« pas de suite
    géométrique de raison négative ») si Q1 dit non.
  - **Hors borne** : c0f49b76, ddaa7529, edb636bf (« un rang à partir duquel » : formalisation, exclue ; c0f49b76 lu,
    les deux autres au titre) ; 5063e393 (théorème « croissante non majorée », absent du BO T_COMP).
- 206, 207, 215 (sous-notion « suites géométriques ») : les seuls modèles conformes sont déjà T_COMP et portent 209
  (1ebd1c86) et 210 (708f8a08). **Hors borne** : ea9d2de8 (raisons −2, −1, −0,4 ; seule v3 « −3ⁿ » tiendrait),
  df02afc2 (q ⩾ 2 ou q ⩽ −1 : ne correspond pas à 207, qui veut 0 ⩽ q < 1 ; v1 q = −4), 9ca26a84 (démonstration
  par l'inégalité de Bernoulli et la récurrence, Tle spé).
- 218 (notion « Limites de suites » : toute sous-notion convient) :
  - **96b59ee9** (T_SPE, Python) : **partiel / avec réserve** — v1 (nombre d'or, uₙ₊₁ = 1 + 1/uₙ) et v2 (ln 2,
    Σ(−1)^{k+1}/k, Σ pour écrire) OK ; v0 : e = Σ 1/k!, factorielle — Q6.
  - **b7fd4743** (T_SPE, Python) : **partiel / avec réserve** — v0 (Héron, √2) OK ; v1 (nombre d'or, passage à la
    limite ℓ = 1 + 1/ℓ, convergence admise) OK ; v2 : factorielle — Q6.
  - Ne correspondent pas (pas d'algorithme) : 3d7d1d25 (et v4 sin n hors borne), b408ace2, 2e10cd76, 7830c983,
    b59fe450, 2bf6edc7, 5dea92fa (titres), 0fb97bb9 et c611f92b (croissances comparées, FI : hors borne).
- 332 (sous-notion « comparaison et encadrement ») : **aucun candidat ne correspond** (passage à la limite dans une
  inégalité : uₙ ⩽ vₙ et convergences ⇒ ℓ ⩽ ℓ′). 2b29942c = gendarmes (c'est 205, déjà couvert) ; 7063979e et
  747d627a = théorèmes de comparaison (BO : « seulement en contexte » ; 7063979e v5 cos n hors borne) ; 0a9babf6
  hors borne (démonstration formelle avec A et N) ; ab0f98c4 hors borne (cos n, sin n).

### Suites récurrentes, arithmético-géométriques, seuils (211, 213, 216, 217, 377)

- 211 (sous-notion « escalier ») : seul 667a3618, déjà T_COMP et tagué 212 (il fait conjecturer, il ne fait pas
  représenter). Aucun modèle publié n'utilise le geste `construire N` (outil n° 48).
- 213 (sous-notion « solution constante ») : seul **81ff485d** (tagué 208, sur la notion). Ses v0-v2 sont exactement
  213 (« détermine ℓ tel que ℓ = aℓ + b »), v3-v4 sont 208/209 (limite) — Q5.
- 216 (sous-notion « seuil ») — modèles lus, tous dans les bornes (raisons positives, Python sans notion nouvelle) :
  - **Taguables tels quels** (algorithmes, comme TSPE-392) : **44196bc2** (écrire `seuil` en Python, case programme),
    **19961e67** (lire une fonction de seuil), **aa3cb8e7** (compléter la condition, arithmético-géométrique 1,1uₙ + 12),
    **92120570** (rang où une suite dépasse une autre), **4981126a** (seuil |uₙ − ℓ| < 10^{−p} : écrit en Python, pas
    une définition formelle).
  - **Avec réserve** (seuil sans algorithme ; 216 est de genre `algorithme`) : 0b686e01 (tableau de valeurs),
    7314d829 (calculatrice), eb9517ed (suite arithmétique) — Q7.
  - **Partiels** : 8222c89c — v0, v2 OK ; v1 dit « En 1re, on ne sait pas encore résoudre 1,3ⁿ > … » : faux en T_COMP
    (logarithme au programme). 1a82af47 — v2 (nuage d'une suite géométrique) OK ; v0, v1 : fonction x ↦ 2 × 1,4ˣ
    sur [0 ; 6], famille aˣ hors de la liste des fonctions de référence T_COMP — Q8.
- 217 (notion « Suites récurrentes ») : **aucun candidat ne correspond** (aucun algorithme de termes successifs sur ce
  nœud). Hors borne : 4cd360af, 77e32237, 57063ada, b0dea00d (théorème f(ℓ) = ℓ, absent du BO T_COMP qui ne demande
  qu'une conjecture), 5c0555c3, 3603141b (image d'une suite convergente par f continue ; 3603141b v3 cos), f8782027
  (intervalle stable, récurrence), 87044276, f64ab8f3, 261a1341 (titres : démonstration de Héron, Newton, ordre 2).
  Hors nœud (règle du tag violée) : 47213fe6, 31a77ba9 (1_SPE, « terme d'une suite en Python », rangés sur
  « Généralités sur les suites ») — non lus en détail.
- 377 (sous-notion « explicite ou par récurrence ») :
  - **Taguables tels quels TCOMP-377** : **37c78d5e** (« relation de récurrence ou formule explicite ? », tirelire,
    location, lac à 11 % + 200 poissons), **45da9678** (de l'énoncé à l'expression : arithmétique et
    arithmético-géométrique 0,8uₙ + 400, 1,03uₙ − 37 ; hors borne en 1GEN, dans la borne en T_COMP), **77a5b60b**
    (Tour de Hanoï : hₙ₊₁ = 2hₙ + 1, vₙ = hₙ + 1 géométrique de raison 2).
  - Les 14 autres modèles du nœud (cc4ceb8a, 9e029e35, 79d69593…) calculent des termes sans modéliser : non lus.

### Limites de fonctions (221, 333-338, 378)

- 221, 334, 335, 336, 337, 338 (sous-notion « opérations ») : légalement taguables seulement par 806c10f4 (déjà 230),
  f6415cb9 (**hors borne** : cours sur les formes indéterminées, Q3) et **a1e540c9** (T_SPE, composition) : **partiel**
  — v0 e^{−5x}, v1 e^{3x³+3} conformes (e^{u}) ; v2 √(3x² + 7), v4 √(e^{2x} + 4) hors borne (« √u, u non affine »
  exclu) ; v3 (−2x + 6)⁵ hors borne (« uⁿ, n ⩾ 3 » exclu).
  - **6d611634** (T_SPE, « Limites usuelles d'une fonction ») est exactement le contenu de 221/334-337 (xⁿ, 1/xⁿ,
    1/√x, eˣ), dans les bornes, mais rangé sur la sous-notion « limites usuelles » : 221/334-338 refusés par la règle
    du nœud (Q4). Il peut porter **TCOMP-230 ou 333** (notion) tel quel.
- 333 (notion « Limites de fonctions ») :
  - **6d611634** : taguable tel quel (voir ci-dessus).
  - **1b97da49**, **5ab2aee2** (conjecturer la limite en ±∞ sur la courbe) : **partiels** — v0 (exponentielle), v1
    (cube) OK ; v2 : f(x) = −1 + 2 sin(2x), hors borne (pas de sin). Ce sont les meilleurs candidats pour 333 sans v2.
  - **d6eaa761** (tableau de variations d'une homographique) : **partiel** — v0 (6/(x − 4)) OK ; v1 lève ∞/∞ en
    factorisant par x (Q3).
  - 5bf5b452 : **hors borne** (théorèmes de comparaison en cours ; BO : comparaison seulement en contexte) ;
    ae70373c : **partiel** (v0-v3 encadrements donnés, v4-v6 cos/sin hors borne) — et ne correspond pas à 333.
  - **Hors borne** (titres) : 7844be9a, ec040806 (FI), b97dabe1, 2cef3442 (croissances comparées non données, ltc-1),
    f68e6a98, c8571d78, 2a86b496 (démonstrations T_SPE), 6248e597, b4f3142b (asymptote oblique, branche parabolique).
- 378 : aucun candidat (aucun problème en contexte qui demande une limite).

## 3. Points qui restent sans modèle : classement

Outils vérifiés : catalogue (`couvrir-un-niveau.md` § 3 bis) et `docs/wip/outils-manquants.md` (escalier `construire N`
n° 48 livré #3315 ; case programme Python n° 49 livrée #3318 ; ` ```frequences-cumulees `, ` ```ranger `, case choix).

| Point                        | Contenu                                 | Classe                        | Outil / forme proposée                                                                                                                                                                                                                                   |
| ---------------------------- | --------------------------------------- | ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 201                          | n-uplets, triplets                      | **A**                         | case choix : « (2 ; 5 ; 1) est-il un triplet de A × B × C ? », compter les composantes, ordre qui compte. Pas de dénombrement (ltc-9).                                                                                                                   |
| 202                          | Déciles                                 | **B**                         | ` ```frequences-cumulees ` (lecture de D1 / D9 sur le polygone) et tableau d'effectifs cumulés en markdown ; convention ltc-5 (comme les quartiles). Vérifier le rendu de la lecture à 10 % / 90 %.                                                      |
| 331                          | Rapport interdécile D9/D1               | **A**                         | D1, D9 donnés (salaires) → quotient ; distracteur « écart D9 − D1 » (borne déduite).                                                                                                                                                                     |
| 206                          | Limite de qⁿ, q ⩾ 0                     | **A**                         | case choix ou case : q > 1, q = 1, 0 ⩽ q < 1 ; distinct de 1ebd1c86 (a·qⁿ + b).                                                                                                                                                                          |
| 207                          | Limite de 1 + q + … + qⁿ, 0 ⩽ q < 1     | **A**                         | cours : lim = 1/(1 − q) ; distinct de 708f8a08 (calcul).                                                                                                                                                                                                 |
| 215                          | Démonstration de 207                    | **A**                         | format Tle spé (`questions-tspe-demonstrations`, Q2) : 2-3 variations « démonstration à trous » (étape clé en case ou case choix) + une « remets les étapes dans l'ordre » (` ```ranger `). Le format convient : S = (1 − q^{n+1})/(1 − q), q^{n+1} → 0. |
| 211                          | Représenter uₙ₊₁ = f(uₙ)                | **B**                         | ` ```courbe ` `construire N` (outil 48, aucun modèle publié ne l'emploie encore) ; f de T_COMP (√(x + 2), affine a > 0, 6/(x + 1)).                                                                                                                      |
| 213                          | Solution constante                      | **A**                         | ou retag de 81ff485d (Q5).                                                                                                                                                                                                                               |
| 217                          | Algorithme des termes successifs        | **B**                         | case programme Python (outil 49) + modèle « lire » (que renvoie `u(3)` ?), format Tle spé (`questions-tspe-programmes` : lire / compléter, puis écrire). Le format convient.                                                                             |
| 218                          | Valeurs approchées (π, ln 2, √2)        | B (si Q6 refuse les partiels) | Python : Héron (√2), Σ(−1)^{k+1}/k (ln 2), dichotomie ; π par Monte-Carlo existe en 1_SPE (4b209669) mais sur un autre nœud.                                                                                                                             |
| 221, 334, 335, 336, 337, 338 | Limites des six fonctions de référence  | **A**                         | un modèle par point, une variation par borne (carré en ±∞ ; cube ; √ en +∞ ; inverse en ±∞, 0⁻, 0⁺ ; exp en ±∞ ; ln en 0⁺, +∞) ; ou tags si Q4 déplace les points.                                                                                       |
| 332                          | Passage à la limite dans les inégalités | **A**                         | case choix : « uₙ ⩽ 3 pour tout n et uₙ → ℓ : alors ℓ ⩽ 3 » ; piège « uₙ < 3 ⇒ ℓ < 3 » faux (uₙ = 3 − 1/n).                                                                                                                                              |
| 378                          | Limites dans un problème                | **A**                         | contexte : f(t) = 20 + 60e^{−0,1t} (température à long terme), N(t) = 5000/(1 + 4e^{−t}) en lecture (logistique sans exigence), coût moyen C(x)/x sans FI.                                                                                               |

Démonstrations et algorithmes : la Tle spé a fait (a) démonstrations : à trous + ` ```ranger `, (b) algorithmes : un
modèle « lire, compléter ou corriger » par point, puis un modèle « Programmer … en Python » (case programme). Les deux
formats conviennent ici (215 ; 216, 217, 218). Pour 216, les modèles existants des deux sortes suffisent (44196bc2
« écrire », 19961e67 « lire »).

## 4. Questions à David (mots simples, un exemple)

- **Q1 — Les suites qui « sautent » (−1)ⁿ dans les exercices de conjecture.** Le programme dit : limite d'une suite
  géométrique de raison positive seulement. Peut-on quand même montrer « 2, −2, 2, −2… : pas de limite » comme
  exemple, sans parler de raison ? Exemple : 849aabbc v0 « (−1)ⁿ → pas de limite » ; 494426b8 v2. Ma reco : oui pour
  l'exemple qui oscille (c'est de l'intuition), non pour (−1/5)ⁿ → 0 (849aabbc v8, qui est une vraie limite de qⁿ
  avec q < 0).
- **Q2 — Suite arithmético-géométrique avec a négatif.** La limite n'est permise que si a ⩾ 0 (lecture déduite).
  Exemple : 9f14d672 v3 demande d'écrire uₙ = −2 × (−3)ⁿ − 4 (pas de limite) ; 667a3618 v4 fait conjecturer la limite
  d'une spirale (f(x) = −0,25x + 3,75). Garder (la borne ne vise que le calcul de limite) ou retirer ces variations ?
  Ma reco : garder 667a3618 v4 (conjecture sur la figure) ; restreindre 9f14d672 v3 à a ∈ {2, 3, 4, 5}.
- **Q3 — « Forme indéterminée ».** Le programme dit « opérations sur les limites », sans parler de forme indéterminée.
  Exemple : 07bce646 demande « ∞ − ∞ = ? » avec la réponse « forme indéterminée » ; 98ba277c v3 et d6eaa761 v1
  divisent haut et bas par n (ou x) pour trouver la limite de (−5n − 8)/(n + 1). Reconnaître une forme indéterminée :
  oui ? La lever par factorisation : non ? Ma reco : reconnaître oui, lever non (retirer 98ba277c v3).
- **Q4 — Limites de ln et des fonctions de référence rangées ailleurs.** a6b6db45 (limite de 1 − 5 ln x en 0) et
  6d611634 (limites de −9x³, 5/x³…) ont le bon contenu, mais sont rangés sur « Logarithmes › courbe » et « limites
  usuelles », alors que les points 221, 334-338 sont sur « Limites de fonctions › opérations ». La règle du nœud
  refuse le tag. Que faire : (a) déplacer les six points sur « limites usuelles » (alors 6d611634 en porte un) ;
  (b) déplacer les modèles ; (c) écrire six modèles neufs sur « opérations ». Ma reco : (a) ; pour a6b6db45, le
  déplacer sur « limites usuelles » et le taguer 338.
- **Q5 — 81ff485d porte 208 mais fait surtout 213.** Ses variations 0 à 2 demandent seulement ℓ tel que ℓ = aℓ + b
  (c'est mot pour mot le point 213) ; 3 et 4 demandent la limite. Le retaguer 213, et faire un petit modèle neuf pour
  208 ? Ou le couper en deux modèles ? Ma reco : le retaguer 213 (il reste sur sa sous-notion « solution constante »).
- **Q6 — Le nombre e par 1 + 1/1! + 1/2! + …** Les factorielles ne sont pas au programme de T_COMP. Exemple : 96b59ee9
  v0 et b7fd4743 v2. Garder (Python fait le calcul, la factorielle est expliquée dans l'énoncé) ou retirer ? Ma reco :
  retirer ces deux variations et taguer les modèles 218.
- **Q7 — Un seuil sans algorithme vaut-il pour 216 ?** 216 est un point « algorithme » (recherche de seuils).
  0b686e01 trouve le seuil dans un tableau de valeurs, 7314d829 à la calculatrice. Ma reco : non, taguer 216 avec
  les modèles Python (44196bc2, 19961e67).
- **Q8 — Fonction x ↦ 1,4ˣ sur un intervalle.** 1a82af47 v0-v1 lisent un seuil sur la courbe de f(x) = 2 × 1,4ˣ. Les
  fonctions aˣ (x réel) ne sont pas dans la liste T_COMP (seulement e^{at} et ln). Hors borne ? Ma reco : hors borne,
  sans effet ici (le modèle n'est pas retenu, Q7).

Écarts relevés (code ↔ rendu) : 04ec9518 v4 affiche « −1x − 2 » quand a = −1 (coefficient 1 non nettoyé). Les
décimaux des énoncés sont écrits avec un point dans les formules (« 0.3 uₙ ») : à vérifier à l'écran (virgule
attendue), je ne l'ai pas vu rendu.
