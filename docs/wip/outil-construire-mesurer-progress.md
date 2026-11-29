---
title: Outil 97 — construire puis mesurer sa figure
date: 2026-11-29
status: outil 97 en PR
---

# Lot `construire-mesurer` (outil 97)

## Reprendre ici

_Mis à jour le 2026-11-29, PR de l'outil 97 ouverte._

- **État** : outil 97 codé, revu (`code-reviewer` Opus : rien de bloquant, mineur 1 corrigé), rendu vu à
  l'écran (`/dev/carte-question?question=figure_triangle_mesures`) ; PR ouverte.
- **Prochaine action** : CI verte → `pnpm pr:merger`, puis ligne 97 au § 4 « Livré » d'`outils-manquants.md`
  et clôture du lot (`fait (#PR, 2026-11-29)` dans `outils-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : même module que les autres lots de figure à compléter : `merge origin/main` avant la PR.
  Correction un peu chargée près de C sur une petite figure (« 83° » au-dessus de « 3,4 cm », sur la règle).
- **Worktree / branche** : `../ubumaths-wt-outil-construire-mesurer` · `feat/outil-construire-mesurer`.

## Phase 0 — outil 97

Source : `docs/archive/wip/idees-6e-triangles/` (O2), 6G6A-1 à -6 ; points 6-173, 6-169.

**Aujourd'hui** : `mesure AB` (règle graduée) et `mesure AOB` (rapporteur) demandent la mesure d'un
trait déjà tracé, et sont seuls dans la figure. On ne peut pas dire « construis le triangle, puis
mesure ».

**Proposé** : une ou plusieurs lignes `mesure …` après un `triangle ABC : …`, dans le même
`verifier:`. L'élève construit, puis tape chaque mesure dans une case sous la figure.

Syntaxe d'auteur :

```
verifier: triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC
verifier: triangle ABC : CAB = 40 ; ABC = 65 · mesure AC · mesure BC · mesure ACB
```

(M est un point de la figure donné par l'auteur, ici `M = milieu(A, B)` sur [AB] déjà tracé.)

Exemple d'élève (6-173) : [AB] = 6 cm est tracé avec son milieu M ; « Construis C avec AC = 4 cm et
BC = 5 cm, puis mesure [MC]. »

- **Nominal** : il construit C au compas, pose la règle de M à C et tape 3,4 cm (ou 34 mm). Juste.
- **Limite** : il tape 3,3 cm ou 3,5 cm (à 1 mm de 3,39) : juste. 3,2 cm : faux, « Le segment [MC]
  mesure 3,4 cm, pas 3,2 cm ».
- **Erreur de construction** : C mal placé → le message actuel du triangle ; les mesures ne sont pas
  jugées (sinon on lui dirait une longueur d'un triangle qui n'est pas le sien).
- **Erreur de mesure** : triangle juste, mesure fausse → message de la mesure seule, le triangle
  reste juste à l'écran.
- **Troisième angle** (6G6A-6) : angles en A et B donnés, il mesure l'angle en C au rapporteur et tape
  75 ; juste à 1° près.

La mesure attendue est **calculée sur la figure de l'élève** (son C, qui est exact quand la
construction est juste : intersection des cercles, repère du rapporteur), jamais écrite par l'auteur.

Questions à David :

- **Q1 — M** : l'auteur place M (milieu donné sur [AB]), ou l'élève le place lui-même (règle graduée,
  milieu marqué, outil 38) ? Recommandé : donné par l'auteur (le but est de vérifier sa
  construction, pas de refaire un milieu).
- **Q2 — précision** : la longueur se tape en cm avec une décimale ou en mm, juste **à 1 mm près** ;
  l'angle **à 1° près**. D'accord, ou à 2 mm / 2° ?
- **Q3 — tracer [MC]** : faut-il exiger que l'élève trace le segment [MC] avant de le mesurer, ou
  suffit-il de poser la règle de M à C ? Recommandé : la règle suffit.
- **Q4 — portée** : seulement après un `triangle ABC : …` (6-173, 6-169), ou aussi après les autres
  constructions (carré, rectangle, segment de longueur donnée) ? Recommandé : triangle seul pour
  cette PR.

## Journal

- 2026-11-29 : lot réservé (2add3f7b7d), worktree ouvert, phase 0 écrite.
- 2026-11-29 : David « je te suis » : Q1 M donné par l'auteur ; Q2 1 mm et 1° ; Q3 la règle posée
  suffit, [MC] pas exigé ; Q4 après un triangle seulement.
- 2026-11-29 : code par `pedagogy-expert` (preuve rouge puis verte), revue `code-reviewer` Opus (rien de
  bloquant ; mineurs : tableau à trous corrigé, doublons `labelOf` / virgule laissés). Corrigés par la session :
  virgule qui disparaissait de la case pendant la frappe (test rouge puis vert), [MC] en pointillés à la
  correction. Vu à l'écran dans Chromium (Playwright, compte admin local) : cases, virgule, message du triangle,
  correction 3,4 cm et 83°. Démo ajoutée à `/dev/carte-question`.
