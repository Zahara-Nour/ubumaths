---
title: Chantier outil-triangle-losange — outils 96 puis 106
date: 2026-11-29
status: outil 96 livré (#3429) ; outil 106 ensuite
---

# Chantier `outil-triangle-losange`

## Reprendre ici

_Mis à jour le 2026-11-30, après #3436._

- **État** : outil 96 livré (#3429), message « compas piqué en A » livré (#3436). Outil 106 codé, revu (Opus) et corrigé sur la branche ; PR ouverte.
- **Prochaine action** : CI verte → merge ; puis clore le lot (`outils-lots.md`, `outils-manquants.md` n° 106 « fait »), versement du journal.
- **En attente de David** : rien (Q1 à Q5 tranchées le 2026-11-30).
- **Pièges en cours** : même module que les autres lots de figure à compléter (`figure-composee-plus`, `construire-mesurer`, `codes-symetrique`) : `merge origin/main` avant la PR.
- **Worktree / branche** : `ubumaths-wt-outil-triangle-losange` sur `feat/outil-triangle-losange-106`.

## 1. Outil 96 — triangle rectangle dont l'hypoténuse est donnée (phase 0)

Programme : 6-173. Source : `docs/archive/wip/idees-6e-triangles/` (O1).

Aujourd'hui l'auteur écrit `triangle ABC : CAB = 90` (C n'importe où sur la perpendiculaire) ou
`CAB = 90 ; AC = 4 cm` (le côté de l'angle droit). Il ne peut pas donner `BC`, le côté opposé à
l'angle droit (l'hypoténuse) : le parseur refuse.

**Syntaxe proposée** : `verifier: triangle ABC : CAB = 90 ; BC = 7 cm` (papier uni, [AB] tracé).

**Ce que fait l'élève** : il trace à l'équerre la perpendiculaire à (AB) en A, ouvre son compas
à 7 cm sur la règle graduée, le pique en B, trace l'arc qui coupe la perpendiculaire en C, puis
trace [AC] et [BC]. Palette : Segment · Équerre · Compas · Règle graduée.

- **Nominal** : [AB] = 5 cm. Léa trace la perpendiculaire en A, ouvre le compas sur 7 cm, le
  pique en B, prend le croisement, trace [AC] et [BC] → juste. Le C de l'autre côté de (AB)
  est juste aussi.
- **Limite** : Léa trace [BC] avec la règle graduée seule, en tournant la règle autour de B
  jusqu'à toucher la perpendiculaire à 7 cm → refusé, « Ton sommet C est placé à l'œil :
  construis-le avec ton compas. » (le compas est l'outil de ce point du programme).
- **Erreur** : Léa ouvre le compas sur 6,5 cm → « Ton côté [BC] mesure 6,5 cm au lieu de 7 cm. » ;
  perpendiculaire tracée à l'œil → « Ton côté [AC] est tracé à l'œil : utilise l'équerre. »
  (messages qui existent déjà).
- **Erreur de l'auteur** : `BC` plus court que [AB] (ou égal) → refus à l'écriture : « l'hypoténuse
  [BC] doit être plus longue que [AB] ».

Questions :

- **Q1** : le compas seul (comme ci-dessus), ou la règle tournée autour de B acceptée aussi ?
  Recommandation : le compas seul.
- **Q2** : aussi `BC = u` (longueur reportée d'un segment de la figure, compas « Report », sans
  règle) ? Recommandation : oui, c'est le même juge.
- **Q3** : pas de version sur quadrillage (C ne tombe pas sur un nœud en général). D'accord ?
- **Q4** : C des deux côtés de (AB) juste, comme les autres triangles. D'accord ?

**Réponse de David (2026-11-29)** : « je te suis », à la suite des quatre questions : Q1 le compas
seul, Q2 `BC = u` aussi, Q3 pas de quadrillage, Q4 C des deux côtés de (AB) — ses mots, appliqués aux
quatre recommandations.

**Fait** :

- `hypotenuseOf` (`types/construction.ts`) : la longueur donnée part de l'autre bout de [AB] ;
  palette en cm Segment · Équerre · Compas · Règle graduée (le Report sinon) ; le parseur accepte
  l'hypoténuse, la refuse sur quadrillage.
- `rightVertices` : C à √(h² − AB²) de V ; `assertRight` refuse une hypoténuse pas plus longue que
  [AB] ; `judgeHypotenuse` (côté à l'œil, angle, compas piqué en W, ouverture sur la règle, longueur,
  un seul C ; à reporter : croisement du Report centré en W) ; correction : arc du compas en W.
- Tests : `construction-triangle-hypotenuse.test.ts` (24) ; l'ancien test « refuse l'hypoténuse
  donnée » de `construction-triangle-rectangle.test.ts` remplacé (il assertait l'outil manquant).
- Catalogue : exemple « Construire un triangle rectangle dont l'hypoténuse est donnée » ; docs
  `systeme/questions.md`, `systeme/ubumark.md`.
- Vu à l'écran : `VERIFS_PORT=5184 pnpm test:verifs outil-hypotenuse --project ordi-chrome` — juste
  (équerre, règle en B, compas sur 5 cm) et « construis-le avec ton compas » (C sans compas), clair et
  sombre, captures `.captures/verifs/outil-hypotenuse/`.

**Revue** (`code-reviewer`, Opus) : rien de bloquant. Corrigés : `'points'` retiré du `Pick` de
`triangleTools` ; [VC] sous 5 mm refusé à la publication (`MIN_HYPOTENUSE_LEG`, « presque plat ») ;
tests au verdict avec [AB] oblique et l'angle droit en B, et au Report sans équerre ou avec deux C.
Question laissée à David : l'élève qui pique le compas en A (il confond [AC] et [BC]) lit « Ton
sommet C est placé à l'œil : construis-le avec ton compas », alors qu'il s'est servi du compas. Un
message dédié (« Pique le compas en B : c'est [BC] qui mesure 5 cm ») est possible.

**Décision de David (2026-11-29, « je te suis » à ma recommandation)** : message dédié, en petite PR
à part avant le 106. Seulement quand un compas (ou un Report) piqué en V (le sommet de l'angle droit)
passe par C : « Ton compas est piqué en A : c'est [BC] qui mesure 5 cm, pique-le en B. » (sommets et
longueur de l'énoncé) ; les autres cas gardent leur message. Dans `judgeHypotenuse` (cm et à
reporter), deux tests au moins (remplacer les attentes de « compas piqué en A » et « report piqué en
A » de `construction-triangle-hypotenuse.test.ts`), une ligne dans `docs/systeme/questions.md`
(§ Hypoténuse donnée) et dans l'exemple du catalogue.

## 1 bis. Message « compas piqué en A » (décision du 2026-11-29)

- `compassAtRightVertexFeedback` dans `judgeHypotenuse`, au rang 2 (à la place de « C placé à l'œil ») : en cm, un compas piqué en V dont le cercle passe par C ; à reporter, un Report construit centré en V qui croise la perpendiculaire en C. Longueur de l'énoncé (« 5 cm », « w », « EF »).
- Tests : cas réel (compas ouvert sur 5 cm piqué en A, C en haut), report de w et de EF piqués en A ; contre-exemples gardés (rayon qui ne passe pas par C, écartement pris hors de la figure).
- Vu à l'écran : `VERIFS_PORT=5176 pnpm test:verifs outil-hypotenuse --project ordi-chrome`, nouveau cas `compas-en-a` (clair et sombre).
- Revue `code-reviewer` (Opus) : rien de bloquant ; mineurs repris (boucle factorisée en `throughFrom`, test EF).

## 2. Outil 106 — losange à construire (phase 0, 2026-11-30)

Programme : CM2-094 (exemple du BO : « losange de côté 10 cm, diagonale 8 cm »), 6-170 (angle de
mesure donnée). Source : `docs/archive/wip/idees-6e-geometrie-base/` (O1, leur 6G0-10 : angle du
losange de 50° à 70°). Aujourd'hui le juge connaît `carre` et `rectangle`, pas `losange`.

Deux constructions, papier uni seulement, sur le modèle des deux juges qui existent :

**A. Par un côté et une diagonale (compas)**, comme le rectangle sans équerre :
`verifier: losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm`. La diagonale [AC] est tracée dans la
figure, B et D n'y sont pas. Palette : Segment · Compas · Règle graduée.

L'élève ouvre son compas à 5 cm sur la règle, le pique en A et trace un arc de chaque côté de [AC],
puis fait pareil en C. B et D sont aux croisements, et il trace les quatre côtés.

- **Nominal** : Léa trace les quatre arcs, prend les deux croisements et trace [AB], [BC], [CD], [DA]
  → juste. Le juge regarde le résultat, comme pour le rectangle sans équerre : B et D construits,
  quatre côtés à 5 cm. B au-dessus ou au-dessous de (AC), c'est juste dans les deux cas.
- **Limite** : Léa trace un premier arc, puis place B, puis trace l'arc en C. Seul le résultat
  compte, l'ordre des gestes non → juste.
- **Erreur** : B placé à la règle seule, à l'œil → « Ton sommet B est placé à l'œil : construis-le
  avec ton compas. » ; compas ouvert à 4,5 cm en C → « Ton côté [BC] mesure 4,5 cm au lieu de 5 cm. » ;
  B et D du même côté de (AC) → « Trace les côtés du losange ABCD. » (pas de quatrième côté
  possible) ; un côté manquant → « Il manque le côté [CD]. » (messages qui existent déjà).
- **Erreur de l'auteur** : côté trop court (AB ≤ AC / 2 : les arcs ne se coupent pas) → refus à
  l'écriture, « le côté [AB] doit être plus long que la moitié de [AC] » ; losange qui ne tient pas
  dans la fenêtre → refus. Le 10 cm / 8 cm du BO donne une autre diagonale de 18,3 cm, trop grande
  pour un téléphone : à l'auteur de réduire.

**B. Par un côté et un angle (rapporteur)**, comme le triangle par un angle :
`verifier: losange A ; B ; C ; D : DAB = 60`. Le côté [AB] est tracé dans la figure, et sa longueur
est celle du losange (en millimètres entiers). Palette : Segment · Rapporteur · Compas · Règle
graduée.

L'élève pose le rapporteur en A sur [AB] et trace la demi-droite à 60°. Il y reporte AB (à la règle
graduée ou au compas) pour placer D, puis il trouve C au croisement des arcs de rayon AB centrés en
B et en D. Il trace [BC], [CD] et [AD].

- **Nominal** : [AB] = 5 cm. Léa trace l'angle à 60°, place D à 5 cm sur la règle, trace les deux
  arcs, prend le croisement, trace les côtés → juste. D d'un côté ou de l'autre de (AB) → juste.
- **Limite** : C construit autrement, par exemple les deux arcs ouverts directement sur [AB] (le
  compas « Report ») → juste, seul le résultat compte.
- **Erreur** : angle à 120° (mauvaise graduation du rapporteur) → « Ton angle DAB mesure 120° au lieu
  de 60° : tu as lu la mauvaise graduation du rapporteur. » ; D à 4 cm → « Ton côté [AD] mesure 4 cm
  au lieu de 5 cm. » ; C placé à l'œil → « Ton sommet C est placé à l'œil : construis-le avec ton
  compas. » (messages qui existent déjà).
- **Erreur de l'auteur** : angle hors de 1° à 179°, [AB] pas tracé, ou longueur qui n'est pas un
  nombre entier de millimètres → refus à l'écriture.

Questions :

- **Q1** : les deux constructions (A et B) dans cette PR ? Recommandation : oui, elles réutilisent les
  juges du rectangle sans équerre et du triangle par un angle.
- **Q2** : en A, c'est la diagonale [AC] qui est tracée au départ (comme le rectangle sans équerre),
  et non un côté [AB] ? Recommandation : la diagonale. C'est la construction classique, et en
  partant de [AB] il faut deux compas de plus.
- **Q3** : en B, seulement l'angle en A (`DAB = 60`), sans l'angle obtus `ABC = 120` ?
  Recommandation : l'angle en A seulement. L'auteur choisit 60 ou 120 selon ce qu'il veut faire
  construire.
- **Q4** : le juge regarde le résultat (sommets construits, côtés justes), quelle que soit la méthode,
  comme pour le rectangle sans équerre ? Recommandation : oui.
- **Q5** : pas de quadrillage, et pas de codes à poser (pour ça, une figure composée existe déjà,
  `verifier:` en étapes avec `codes`). D'accord ? Recommandation : oui.

**Réponse de David (2026-11-30)** : « je te suis », à la suite des cinq questions : Q1 les deux
constructions dans cette PR, Q2 la diagonale [AC] tracée en A, Q3 l'angle en A seulement en B, Q4 le
juge regarde le résultat, Q5 ni quadrillage ni codes — ses mots, appliqués aux cinq recommandations.

**Fait** (2026-11-30) :

- Type `LosangeCheck` (`construction.by` : `diagonale` | `angle`), `losangeTools` ; parseur `readLosange`
  et `losangeError` (seul, papier uni, palette exacte) ; `isDiagonalRectangleCheck` regarde aussi le
  kind.
- Juge `construction/losange.ts` (`judgeLosange`, `assertLosange`, `losangeSolution`,
  `losangeCorrection`) : le résultat, « construit » = `builtPredicate` (exporté de
  `diagonal-rectangle.ts`) ; par un angle, D aussi sur un côté d'angle construit à une graduation d'une
  règle posée en A. Par la diagonale, B et D se valent : le message de l'attribution la plus avancée.
- En plus de la phase 0 (vu à l'écran) : un compas piqué au bon centre, qui passe par le sommet mais
  ouvert à l'œil (ni sur une graduation, ni par un point de la figure) → « Ton compas est ouvert à l'œil
  : ouvre-le sur une graduation de la règle. » (message du triangle coté), au lieu de « construis-le
  avec ton compas », faux pour un élève qui s'en est servi.
- Tests : `construction-losange.test.ts` (40) ; l'attente « vérification inconnue » de
  `construction-parser.test.ts` gagne `losange`. Rouges sans le juge : le parseur de `main` refuse
  « losange » (vérification inconnue), tous les tests échouent à `checksOf`.
- Catalogue : deux exemples « Construire un losange… » ; docs `systeme/questions.md`,
  `systeme/ubumark.md`, `systeme/utilitaires-et-demos.md`.
- Vu à l'écran : `VERIFS_PORT=5186 pnpm test:verifs outil-losange --project ordi-chrome` (3 cas : diagonale
  juste, B à l'œil, angle juste ; clair et sombre, `.captures/verifs/outil-losange/`). Limite vue, déjà
  vraie au rectangle sans équerre : les sommets que l'élève construit ne portent pas de lettre, « Ton
  sommet B » ne dit pas lequel est B.

**Revue** (`code-reviewer`, Opus) : rien de bloquant. Corrigés : « mauvaise graduation » seulement si
un repère centré en A porte [AD) (le rapporteur posé en B, 60° bien lus, donnait DAB = 120° et ce
message à tort) ; D sans côté d'angle → « Ton sommet D est placé à l'œil : trace [AD] avec le
rapporteur. » (au lieu de « trace ses côtés », faux : [DC] se fait au compas). Tests ajoutés (45) :
rapporteur en B, angle obtus, angle sous (AB), côté d'angle d'un seul segment, compas à 4,5 cm en A et
en C.
