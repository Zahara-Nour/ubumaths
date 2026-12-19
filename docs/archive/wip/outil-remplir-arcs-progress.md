---
title: Lot d'outils remplir-arcs (n° 120) — journal
date: 2026-12-11
status: lot fait (#3868, 2026-12-11), journal archivé
---

# Lot `remplir-arcs` — remplir une zone bordée d'arcs

## Reprendre ici

_Mis à jour le 2026-12-11, après #3868._

- **État** : lot fait ; outil 120 livré (#3868, mergée le 2026-12-11), passé au § 4 d'`outils-manquants.md`.
- **Prochaine action** : aucune dans ce lot. Hors lot : remplir les 5 pages du lot 4 de `/constructions` (rosace, trilobe, Reuleaux, ogive, entrelacs) avec `zone`, PR de contenu à part.
- **En attente de David** : rien.
- **Pièges en cours** : `droite` est un mot réservé du DSL (§ 3).
- **Worktree / branche** : retirés par `pr:merger`.

## 1. Vérification : l'outil manque (2026-12-11)

Le moteur remplit `polygone`, `secteur`, `couronne`, cercle et zones d'intégrale (`remplissage=`,
`opacite_fond=`, `motif=` de `builtins.ts`). Aucun élément ne décrit un contour fait de morceaux
d'arcs : les pages du lot 4 (rosace I1, trilobe I3, Reuleaux I2, ogive I4, entrelacs I7) sont en
traits seuls (`classiques-lot4.ts`, en-tête).

## 2. Phase 0 — proposition (2026-12-11)

### Ce que l'auteur écrit

Un builtin neuf, `zone(...)` : on fait le tour de la zone en citant ses **coins** dans l'ordre ;
entre deux coins, on va **tout droit**, sauf si on cite un **arc** (ou un cercle) entre eux : on
suit alors cet arc d'un coin à l'autre. Le tour se referme seul sur le premier coin.

```
# Ogive : de A à B tout droit, de B à C sur l'arc centré en A, de C à A sur l'arc centré en B
gauche = arc(A, rayon=6, debut=0, fin=60)
droite = arc(B, rayon=6, debut=120, fin=180)
zone(A, B, gauche, C, droite, remplissage="bleu")

# Triangle de Reuleaux : trois coins, trois arcs
zone(A, arcA, B, arcB, C, arcC, remplissage="orange")

# Un pétale de rosace : de O à B sur l'arc de centre A, retour de B à O sur l'arc de centre C
zone(O, arcA, B, arcC, remplissage="rose")
```

Les réglages de style habituels marchent (`remplissage=`, `opacite_fond=`, `motif=`). La zone n'a
pas de bord : les arcs déjà tracés le dessinent.

### Comportements

- **Nominal** : la zone se colore sous les traits, à l'écran comme dans les fiches PDF ; elle suit
  la figure si on bouge un point.
- **Limite** : un cercle cité entre deux coins → on prend le **petit** arc entre eux ; deux coins
  seulement (pétale, lentille) → c'est permis, il faut au moins un arc.
- **Erreur** : un coin qui n'est pas sur l'arc cité à côté de lui → message en français à la ligne
  du script (« le point B n'est pas sur l'arc gauche ») ; moins de deux coins → message.
- **Accès** : aucun (moteur de dessin seul, pas de base).

### Questions

1. La syntaxe `zone(coin, [arc], coin, [arc], …)` vous va-t-elle ? (Autre nom : `region`, `remplir`.)
2. Dans les constructions animées, la zone apparaît d'un coup, comme le remplissage d'un polygone
   aujourd'hui (reco), ou se « colorie » progressivement ?
3. Couleur par défaut sans `remplissage=` : bleu clair à 30 % d'opacité, comme les aires (reco) ?
4. Remplir ensuite les 5 pages du lot 4 n'est pas dans le lot (règle 5) : d'accord pour le laisser
   à une PR de contenu à part ?

### Décisions (David, « oui », 2026-12-11)

1. Syntaxe `zone(coin, [arc], coin, [arc], …)`, nom `zone`.
2. Dans les constructions animées, la zone apparaît d'un coup (comme un polygone rempli).
3. Sans `remplissage=` : bleu clair à 30 % d'opacité, comme les aires.
4. Remplir les 5 pages du lot 4 : PR de contenu à part, hors du lot.

## 3. Code (2026-12-11)

Écrit par `geometry-expert`. Élément `GeoZone` (`cornerIds`, `edgeCurveIds`), contour calculé par
`graph/zone-contour.ts` (`computeZoneContour`, pure) ; rendus écran (SVG, commande `A`), croquis,
export SVG, TikZ (arcs natifs), Typst (arcs échantillonnés tous les 2°). 34 tests (dsl, rendu,
construction, canvas client).

- **Piège** : `droite` est un mot réservé du DSL (builtin) : l'exemple de la phase 0
  `droite = arc(…)` ne s'analyse pas ; prendre un autre nom.
- **Choix de l'agent** : `couleur=` colore aussi la zone (comme `integrale`) ; `remplissage=` seul
  garde 30 % (comme `secteur`) ; tolérance « coin sur l'arc » 10⁻³ × max(1, r) ; demi-cercle exact
  sur un cercle → sens trigo ; arc plein → cercle ; `zone` refusée dans le bloc ` ```figure `
  (`figure-svg.ts` ne la dessine pas) ; non sérialisée (comme secteur, couronne).
- **Vu à l'écran** (Chrome, `/constructions/essais`, port 5177) : ogive, Reuleaux, pétale justes,
  sous les traits ; « Jouer » jusqu'à l'étape 22/22 ; aucune erreur de console.
- `check:incremental` 0 erreur ; `types:cliquet` tenu ; `docs:check-a-jour` vert.
- **Revue `code-reviewer` (Opus)** : aucun bloquant ; corrigés : tests des arcs difficiles (0°,
  > 360°, par points, plein, drapeaux SVG large-arc), tolérance relative au rayon (10⁻³ × r,
  > plancher 10⁻⁹), erreur « deux coins confondus », indice de la demi-droite [OB).
- **David (2026-12-11, « je te suis »)** : `zone` acceptée dans le bloc ` ```figure ` (cours,
  fiches), dans cette PR : rendu écran ajouté à `figure-svg.ts`, refus retiré de `figure-scene.ts`.
- **Bloc figure** : `zone` dessinée par `figure-svg.ts` (passe 0, sous les traits) et
  `FigureBlockView.svelte` ; PDF déjà par `exportToTypst`. Couleur par défaut d'une zone = bleu
  même dans le bloc figure (noir par défaut) : `createZone` ne prend plus la couleur par défaut de
  la figure. **Vu à l'écran** : `/aide-ecriture/blocs/figure`, zone « Essayer », ogive bleue.
- Tests : 48 serveur + 4 client verts ; `check:incremental` 0 erreur ; `docs:check-a-jour` vert.
- **#3868 mergée le 2026-12-11** (CI verte, `pr:merger` relancé une fois : base modifiée pendant une mise en prod).
