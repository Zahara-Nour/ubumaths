---
title: Chantier outil-triangle-losange — outils 96 puis 106
date: 2026-11-29
status: outil 96 livré (#3429) ; outil 106 ensuite
---

# Chantier `outil-triangle-losange`

## Reprendre ici

_Mis à jour le 2026-11-29, PR du message « compas piqué en A » ouverte (branche `fix/outil-triangle-losange-compas`)._

- **État** : outil 96 livré (#3429). Message « Ton compas est piqué en A : c'est [BC] qui mesure 5 cm, pique-le en B. » en PR (§ 1 bis). Outil 106 (losange à construire, `verifier: losange A ; B ; C ; D`) pas commencé.
- **Prochaine action** : PR du message mergée → vérifier que le 106 manque encore (`ruled-polygon.ts` : `carre` et `rectangle` seulement), écrire sa phase 0 (§ 2) et `pnpm prevenir question`.
- **En attente de David** : rien.
- **Pièges en cours** : même module que les autres lots de figure à compléter (`figure-composee-plus`, `construire-mesurer`, `codes-symetrique`) : `merge origin/main` avant la PR. Pour le 106 : worktree neuf sur `feat/outil-triangle-losange-106`.
- **Worktree / branche** : `ubumaths-wt-outil-triangle-losange` · `fix/outil-triangle-losange-compas` (retiré par `pr:merger` au merge).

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
