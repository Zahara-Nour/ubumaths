# Relevé — automatismes du lycée, bloc « fonctions et représentations »

> Chantier `automatismes-lycee-fonctions` ([journal](automatismes-lycee-fonctions-progress.md)). Relevé du
> 2026-12-01 : prod en lecture seule (MCP) et exercices `1A-F01` à `1A-F08` de l'autre plateforme (les 58,
> copie locale, lus par 5 agents ; verdicts décisifs relus en prod variation par variation ; idées seulement).

## Les lignes du BO

| Ligne | Texte                                                                                    | BO           |
| ----- | ---------------------------------------------------------------------------------------- | ------------ |
| L1    | Déterminer graphiquement des images et des antécédents                                   | 2            |
| L2    | Exploiter une équation de courbe (appartenance d'un point, calcul de coordonnées)        | 2            |
| L3    | Reconnaître l'expression d'une fonction linéaire, affine ; leur courbe est une droite    | 2            |
| L4    | Résoudre graphiquement une équation, une inéquation du type f(x) = k, f(x) < k, etc.     | 1_SPE, 1_GEN |
| L5    | Déterminer graphiquement le signe d'une fonction ou son tableau de variations            | 1_SPE, 1_GEN |
| L6    | Tracer une droite donnée par son équation réduite ou par un point et son coef. directeur | 1_SPE, 1_GEN |
| L7    | Lire graphiquement l'équation réduite d'une droite                                       | 1_SPE, 1_GEN |
| L8    | Déterminer le coefficient directeur d'une droite à partir de deux de ses points          | 1_SPE, 1_GEN |

## Renvois en prod (MCP, 2026-12-01)

- Liste 2 : 2-491, 2-492, 3-040, 2-331, 2-447, 3-041, 3-044, 5-096, 5-143 (et 5-047, 5-128 de repérage).
- Listes 1_SPE, 1_GEN, T_SPE, T_COMP : en plus 2-336, 2-448, 1SPE-432 (1GEN-062), 2-328, 2-329, 2-330, 2-349,
  2-316, 1SPE-433 (1GEN-063), 2-314, 2-315, 3-045, 3-067, 1SPE-434 (1GEN-064). 1_GEN seule : 2-347, 2-348, 2-352.
- Dans aucune liste, mais dans le bloc : 2-338 (f(x) = g(x) graphiquement, 406fd9a8), 2-453 (f(x) < g(x),
  7efd2e76), 2-350 (extremums lus, 39154ac5), 2-473 (lire un tableau de variations), 2-439 (équation réduite),
  2-441 (point et pente), 2-442 (pente lue sur l'équation), 2-313 (pente).

Verdicts proposés (à trancher en phase 0) : ✅ couvert · 🔗 **renvoi à ajouter** vers un point existant ·
🟡 variations d'un modèle publié · ❌ modèle neuf · ⚙ point neuf · 🚀 hors programme.

## Constat d'ensemble

1. **Les huit lignes ont déjà des modèles publiés**, presque tous de 2de (et de 3e pour L1 et L3).
2. **Huit points de 2de du bloc ne sont dans aucune liste** (MCP, 2026-12-01) : 2-338 (f(x) = g(x)
   graphiquement, `406fd9a8`), 2-453 (f(x) < g(x) graphiquement, `7efd2e76`), 2-350 (extremums lus,
   `39154ac5`), 2-473 (tableau de variations, `9e35f8ba`, `852e04db`), 2-439 (équation réduite, `7f308eb4`),
   2-441 (droite par un point et sa pente, `e6552232`), 2-442 (pente lue sur l'équation, `49df6491`), 2-313
   (pente, `7d6cf480`, `1354f768`) ; et 2-319 (intersection de deux droites, `718b7183`, `b04072b2`), qu'aucune
   ligne ne vise mot pour mot.
3. Les idées venues d'ailleurs sont surtout **des pièges et des cas limites** (droite horizontale, k à un
   extremum, courbe quelconque plutôt que parabole) ; quatre seulement demandent un modèle neuf.
4. Vérifications du 2026-12-01 (modèles lus en prod, variation par variation) : deux neufs pressentis tombent.
   « Point sur y = k/x » est couvert (`bcfbf5f8` v3, `ddc60d24` v3 : abscisse fractionnaire), et « position de
   deux droites par leurs équations » aussi (`2a98fb0b`, 2-280, dans les sept listes).

## Ligne par ligne

### L1 — images et antécédents graphiquement (2de)

- **Nos modèles** : `cc88ebd3` (2-491, 2 var.), `17809937` (2-492, 5 var. : 2 ou 3 antécédents, un seul ou
  aucun, nombre de solutions, ∅), `d820232a`, `6897aa8b`, `7c7b7593` (3-040), `42c19a19` (2-327), `6f3c6c5f`
  (5-096), `832df844` (5-143).
- **Ailleurs** :
  - F01-1 (image lue sur une courbe quelconque) : ✅ `cc88ebd3` (parabole) ; 🟡 courbe quelconque, abscisse à
    0,5 près.
  - F01-2 (antécédents : aucun, un, plusieurs) : ✅ `17809937`, vérifié (les cinq variations).
  - F01-3 (QCM : la phrase juste, image ou antécédent, **sur un graphique**) : `6897aa8b` fait la même chose à
    partir de « f(a) = b » écrit (3e) ; 🟡 variation graphique de `cc88ebd3`.
  - F01-4 (f(a) + f(b), f(a) × f(b) lus sur la courbe, QCM) et F02-6 (même chose avec une formule affine) :
    ❌ **N1 « combiner deux images »**.
- **Proposé** : 🟡 `cc88ebd3` (courbe quelconque, phrase juste) · ❌ N1.

### L2 — équation de courbe : appartenance, coordonnées (2de)

- **Nos modèles** : `bcfbf5f8` (2-331, 4 var. : second degré, factorisée, k/(x − c), a/x + c),
  `ddc60d24` (2-447, 5 var. : ordonnée sur ax² + bx + c, abscisse sur une droite, x² + c = y, a/x + b en
  abscisse fractionnaire, antécédent par a/x + b), `7c07749c`, `15ddcc75` (3-066), `81dda1bd` (3-064),
  `1b1a6d7b`.
- **Ailleurs** :
  - F02-1 à F02-5 (images par une formule : second degré, affine à coefficient fractionnaire, image d'une
    fraction) : ✅ `15ddcc75`, `ddc60d24` ; 🟡 piège (−x)², forme canonique ; F02-5 (image de −5/4 par un
    trinôme) 🚀 pour les meilleurs.
  - F02-9 (point où une droite coupe l'axe des abscisses) : 🟡 variation de `ddc60d24` v1 (ordonnée 0, réponse
    en coordonnées).
  - F02-10, F02-11 (b inconnu, un point connu → ordonnée d'un autre point) : 🟡 `15ddcc75`.
  - F02-15 (intersection de deux droites) : ✅ `718b7183` (2-319), vérifié ; le produit des coordonnées n'est
    qu'une forme de réponse.
  - F02-17 (point au-dessus, sur ou en dessous d'une droite tracée, x hors cadre) et F02-18 (même question,
    courbe donnée par son expression) : ❌ **N2 « au-dessus ou en dessous »** ; `bcfbf5f8` ne dit que « sur ou
    pas sur ».
  - F02-19 (antécédent de 0 par un trinôme à racines entières) : ✅ `1b1a6d7b`.
  - F02-20 (quel point n'est pas sur y = k/x, abscisses fractionnaires) : ✅ `bcfbf5f8` v3, `ddc60d24` v3,
    vérifié ; 🟡 forme QCM, si on la veut.
  - F02-21 (ordonnée du point d'abscisse négative sur un trinôme) : ✅ `ddc60d24` v0 (abscisses de −3 à 3),
    vérifié.
  - F02-12 à F02-14 (lire l'expression d'une parabole) : second degré de 1re spé, hors des lignes. Rien.
  - F02-16 (ordonnée en x = ±50 sur une droite tracée) : 🟡 `f5585668` (voir L7).
- **Proposé** : 🟡 `ddc60d24` (axe des abscisses), `15ddcc75` (b inconnu) · ❌ N2 · question : 🔗 2-319 ?

### L3 — reconnaître linéaire, affine ; leur courbe est une droite (2de)

- **Nos modèles** : `0612be84` (3-041), `2d29792b`, `0d43f797`, `1c5bce2c`, `9414e0a3` (3-044), `45247528`
  (3-043), `6e074f0e` (2-314, 4 var. : réduite, cartésienne, verticale, horizontale), `8d4bd94d` (2-316).
- **Ailleurs** :
  - F03-1, F03-2, F03-9 (laquelle est affine : x² qui s'annule en développant, (ax + b)/x, √a·x + b) :
    🟡 `0d43f797`, « développer puis reconnaître ».
  - F03-3, F03-4, F03-10 (expression → la droite parmi 4 ; pièges −a, 1/a, ±b) et F03-7 (4 courbes : laquelle
    est affine, linéaire, constante) : 🟡 `0612be84`.
  - F03-5 (courbe tracée → son expression : droite, parabole, hyperbole, cubique) : ❌ **N3 « famille d'une
    courbe »**.
  - F03-6 (expression de f affine passant par A et B) : ✅ `6e074f0e`, vérifié ; 🟡 énoncé « fonction affine,
    f(x) = ? » (avec F08-3).
  - F03-8 (tracer f(x) = ax + b) : ✅ `8d4bd94d`.
- **Proposé** : 🟡 `0d43f797`, `0612be84`, `6e074f0e` · ❌ N3.

### L4 — résoudre graphiquement f(x) = k, f(x) < k (1re)

- **Nos modèles** : `2a249385` (2-336), `d86c9577`, `95ee57c8` (2-448), `75fe996a` (2-339), `9c4f6b4f`
  (2-341), `a55ad3b4` (2-456), `08c059b8` (2-462), `eb04ebf7` (3-042), `77500c81` (3-065), `17809937` (2-492),
  `406fd9a8` (2-338), `7efd2e76` (2-453, 3 var. : parabole et droite dans les deux sens, deux droites),
  `2a98fb0b`, `bb5fa6ef` (2-280).
- **Ailleurs** :
  - F04-1, F04-2 (nombre de solutions de f(x) = k) : ✅ `17809937` v3, v4, vérifié ; 🟡 k à un extremum (une
    solution « en touchant »), somme ou produit des solutions.
  - F04-3 (QCM mêlé : f(x) = 0, maximum, signe sur un intervalle) : 🟡 ; le piège « le maximum est une
    ordonnée » est déjà travaillé par `39154ac5` (M et x demandés à part).
  - F04-4 (nombre et signe des solutions de f(x) = 0) : ✅ `17809937`.
  - F04-5, F04-6 (f(x) ⋚ g(x)) : ✅ `7efd2e76`, vérifié ; 🟡 cubique contre droite (3 intersections, réunion de
    deux intervalles).
  - F02-7 (position de deux droites données par leurs équations) : ✅ `2a98fb0b` (2-280), vérifié.
- **Proposé** : 🟡 `17809937` (k à un extremum), `7efd2e76` (cubique) · question : 🔗 2-338, 2-453 ?

### L5 — signe ou tableau de variations graphiquement (1re)

- **Nos modèles** : `33dffa7a`, `5397c20f` (1SPE-432), `7f82d15a`, `3810a06c` (2-349), `bba95c2d`,
  `0f673c27` (2-328), `0cecc7f2` (2-329), `f0163416` (2-330), `93bc8b5e` (2-345), `39154ac5` (2-350),
  `9e35f8ba`, `852e04db` (2-473), `7c0ee046` (2-348), `6670b161` (2-352).
- **Ailleurs** :
  - F02-8 (x·f(x) > 0 lu sur la courbe) et F05-1 (tableau de signes de g × h, deux droites tracées) :
    🟡 `f0163416` (tableau de signes d'un produit), facteurs lus sur un graphique.
  - F05-2, F05-3 (tableau de signes ou de variations à compléter) : ✅ `5397c20f`, `7f82d15a` (QCM) ;
    🟡 `7f82d15a` en tableau à compléter.
  - F05-4 (tableau donné → la courbe) : ✅ `3810a06c` (parabole) ; 🟡 cubique.
  - F05-5, F05-6 (signe d'une droite, d'une parabole lue) : 🟡 `5397c20f` (droite, parabole à 2 racines).
- **Proposé** : 🟡 `f0163416`, `7f82d15a`, `3810a06c`, `5397c20f` · question : 🔗 2-350, 2-473 ?

### L6 — tracer une droite (équation réduite ; point et coefficient directeur) (1re)

- **Nos modèles** : `8d4bd94d` (2-316), `dc5d7cb6` (1SPE-433), `1354f768` (2-313).
- **Ailleurs** : F06-1 ✅ `8d4bd94d` ; 🟡 y = mx et y = p. F06-2 ✅ `dc5d7cb6`, `1354f768`.
- **Proposé** : 🟡 `8d4bd94d` (y = mx, droite horizontale).

### L7 — lire graphiquement l'équation réduite (1re)

- **Nos modèles** : `f5585668` (2-314), `f381c646` (2-315), `c64028b0` (3-045), `0d0e88f5`, `b9771108`,
  `51a8db37` (3-067), `7f308eb4` (2-439), `49df6491` (2-442), `9414e0a3` (3-044, 8 var. : écriture
  désordonnée, ax, constante, x/c + b, c(ax + b), termes à regrouper, (ax + b)/c).
- **Ailleurs** :
  - F07-1 (m lu sur l'équation, toutes écritures) : ✅ `9414e0a3`, vérifié (de 3e ; `49df6491` en 2de, 2
    var.).
  - F07-2, F07-6 (signes de m et p ↔ droite sans graduation, QCM à 4 graphiques) : ❌ **N4 « signes de m et
    p »**.
  - F07-3, F07-4, F07-5 (m, puis y = mx + p, lus sur un graphique) : ✅ `f381c646`, `f5585668` ;
    🟡 droite horizontale (m = 0), point lu hors cadre (F02-16).
- **Proposé** : 🟡 `f381c646`, `f5585668` · ❌ N4 · question : 🔗 2-439, 2-442 ?

### L8 — coefficient directeur par deux points (1re)

- **Nos modèles** : `7d6cf480` (1SPE-434 et 2-313), `6e074f0e` (2-314), `e6552232` (2-441), `09f0c9ec`
  (2-347), `ae0ad163` (2-474), `8725107f` (2-322).
- **Ailleurs** : F08-2 ✅ `7d6cf480` ; 🟡 m = 0, coordonnées jusqu'à ±10, fraction à simplifier. F08-3
  (« f(2) = 5 et f(6) = −3 ») : 🟡 `7d6cf480`, énoncé par les images. F08-1 : rien (`15ddcc75`).
- **Proposé** : 🟡 `7d6cf480` · question : 🔗 2-313, 2-441 ?

## Bilan à proposer à David

- ❌ **4 modèles neufs** : N1 combiner deux images (L1) · N2 au-dessus ou en dessous d'une droite, d'une
  courbe (L2) · N3 famille d'une courbe (L3) · N4 signes de m et p ↔ droite (L7).
- 🟡 **variations** d'environ 15 modèles publiés (listés ligne par ligne ci-dessus).
- 🔗 **renvois en question** : 2-338, 2-453 (L4) · 2-350, 2-473 (L5) · 2-439, 2-442 (L7) · 2-313, 2-441 (L8)
  · 2-319 (L2).
- ⚙ aucun point neuf ; 🚀 F02-5.

## Annexe — rapports bruts des agents

A (F01, F02-1..9) :
F01-1 image lue (spline) ✅ cc88ebd3 vérifié (parabole) ; 🟡 courbe libre, x à 0,5 près.
F01-2 antécédents 0/1/2+ ✅ 17809937 (titre) ; 🟡 cas sans antécédent / plusieurs, à vérifier.
F01-3 QCM phrase juste image/antécédent sur graphique ; 🟡 6897aa8b (non vérifié).
F01-4 f(x1)±f(x2) lus sur la courbe, QCM ; ❌ neuf.
F02-1 image par second degré (canonique, factorisée, ax²+b) ; 🟡 piège (-x)².
F02-2 image affine, coef fractionnaire ✅ 15ddcc75 vérifié ; 🟡 (m/n)x+y.
F02-3 image d'une fraction par affine ; 🟡 15ddcc75.
F02-4 image forme canonique a-(p/q)(x-b)² QCM ; 🟡.
F02-5 image de -5/4 par 2x²+5x+8 ; 🚀/meilleurs.
F02-6 f(x1)±×f(x2) affine, saisie ; ❌ neuf (même famille que F01-4).
F02-7 position relative de deux droites (équations), intervalle ; 7efd2e76 à vérifier (graphique ?).
F02-8 x·f(x)>0 lu sur la courbe, QCM ; ❌ neuf ou 🟡 33dffa7a.
F02-9 intersection droite / axe des abscisses (x;0) ; 718b7183/b04072b2 à vérifier.

B (F02-10..21) — lus en prod : 7efa9e79 (parabole ax² seule, 4 courbes), 7c07749c (A sur la droite de ax+b, Oui/Non).
F02-10 affine, b inconnu, A connu → ordonnée d'un autre point (QCM) ; 🟡 7c07749c / 15ddcc75.
F02-11 pente décimale, A(0;a) → ordonnée de B ; 🟡 idem.
F02-12 lire a de ax²+b sur la grille (piège f(1)=a+b) ; 🟡 129067e4 / 80489c90 ou ❌ — 1re spé second degré, hors lignes.
F02-13 parabole tracée → expression ax²+b, a(x-α)²+β (QCM) ; 🟡 7efa9e79 — second degré.
F02-14 idem forme factorisée ; 🟡 7efa9e79 — second degré.
F02-15 intersection de deux droites (produit des coordonnées) ✅ 718b7183 (titre).
F02-16 droite tracée → ordonnée en x = ±50..±100 (hors cadre) ; 🟡 f5585668.
F02-17 point au-dessus / sur / en dessous d'une droite tracée, x hors cadre ; ❌ neuf.
F02-18 point au-dessus/sur/en dessous d'une courbe donnée par expression ; 🟡 bcfbf5f8.
F02-19 antécédent de 0 par un trinôme (racines entières) ; 🟡 7c7b7593 / ✅ 1b1a6d7b.
F02-20 point sur l'hyperbole y=k/x, x fractionnaire ; ❌ neuf ou 🟡 bcfbf5f8.
F02-21 ordonnée du point d'abscisse négative sur y=ax²+bx+c ✅ ddc60d24 (titre ; à vérifier).

C (F03) — lus en prod : 0d43f797 (oui/non affine : ax, constante, x³, a/x, ax+b sous plusieurs écritures), 0612be84 (tracé « laquelle est linéaire »), 1c5bce2c (courbe affine ? oui/non, images fixes).
F03-1 QCM sur trois fonctions : x² qui s'annule après développement, (ax+b)/x, √x ; 🟡 0d43f797 « développer puis reconnaître ».
F03-2 une seule des 4 expressions est affine : a(x+b), (ax+b)/c, √a·x+b ; 🟡 0d43f797.
F03-3/4 f(x)=ax+b → choisir la droite parmi 4 (pente entière / fractionnaire ; pièges −a, 1/a, ±b) ; 🟡 f5585668 / 51a8db37 / 8d4bd94d.
F03-5 courbe tracée (droite, parabole, hyperbole, cubique) → choisir l'expression ; ❌ neuf (droite ou parabole).
F03-6 expression affine par deux points ✅ 6e074f0e (titre).
F03-7 4 courbes : laquelle est affine / linéaire / constante ; 🟡 0612be84.
F03-8 tracer f(x)=ax+b ✅ 8d4bd94d (titre).
F03-9 cases à cocher affine / linéaire / constante / pas affine ; 🟡 0d43f797 / 2d29792b.
F03-10 expression → courbe parmi 4 (affine, linéaire, constante, autre) ; 🟡 0612be84.

D (F04, F05) — modèles lus : 95ee57c8 (cubique translatée, f(x)<k 4 symboles, réunion d'intervalles), 7efd2e76 (parabole vs droite, 4 cas), 406fd9a8 (f=g parabole/droite {p;q}), 33dffa7a/5397c20f (signe cubique 3 racines, QCM puis tableau), 7f82d15a/3810a06c (variations cubique ou parabole, QCM).
F04-1 f(x)=k : nombre de solutions selon k (k à un extremum), somme/produit des solutions ; 🟡 nb de solutions selon k.
F04-2 nombre de solutions de f(x)=k sur courbe, saisie d'un entier ; ❌/🟡 à vérifier.
F04-3 QCM mixte (f(x)=0, maximum = ordonnée, signe sur intervalle) ; 🟡 piège max = ordonnée (39154ac5).
F04-4 nombre et signe des solutions de f(x)=0 ; ✅, 🟡 optionnel.
F04-5/6 f(x)⋚g(x) ✅ 7efd2e76 vérifié ; 🟡 cubique vs droite, 3 intersections, 2 intervalles.
F05-1 tableau de signes de g×h à partir de deux droites ; ❌ / prolongement.
F05-2/3 tableau signes/variations à compléter ✅ 5397c20f, 7f82d15a (QCM) ; 🟡 7f82d15a en tableau à compléter.
F05-4 tableau donné → choisir la courbe ✅ 3810a06c (parabole) ; 🟡 cubique.
F05-5 signe affine lu sur droite, tableau ✅ ; 🟡 5397c20f droite.
F05-6 signe parabole lue, tableau ; 🟡 5397c20f parabole 2 racines.

E (F06, F07, F08) — lus en prod (début des variations) : 8d4bd94d, dc5d7cb6, 1354f768, f381c646, f5585668, 7d6cf480.
F06-1 tracer y=mx+p (m entier −4..4 ou p/d) ✅ 8d4bd94d ; 🟡 y=mx (p=0) et y=p (horizontale).
F06-2 tracer par A et m entier ou fractionnaire ✅ dc5d7cb6, 1354f768 ; rien.
F07-1 m lu sur l'équation (y=b, y=x/a+b, (ax+b)/c, forme désordonnée) ; 🟡 9414e0a3 à vérifier.
F07-2 signes de m et p ↔ droite sans graduation (QCM à 4 graphiques) ; ❌ neuf.
F07-3 lire m sur un graphique ✅ f381c646 ; 🟡 droite horizontale m=0.
F07-4 lire y=mx+p sur un graphique ✅ f5585668 (requiredForm réduite) ; 🟡 horizontale.
F07-5 équation avec triangle de pente ✅ f5585668 ; forme cartésienne hors bloc.
F07-6 droite schématique → équation parmi 4 (signes de m et p, p=0 compris) ; ❌ même neuf que F07-2.
F08-1 image de x1+x2 par f affine connue par deux images ; rien (15ddcc75).
F08-2 m par deux points ✅ 7d6cf480 (coordonnées −5..5) ; 🟡 m=0, plage ±10, fraction à simplifier.
F08-3 m avec « f(2)=5 et f(6)=−3 » ; 🟡 7d6cf480 énoncé fonctionnel.
