---
title: Chantier outil-nuage-log — log décimal et 1/√ dans ```nuage
date: 2026-11-30
status: outil 42 codé, PR à ouvrir
---

# Chantier outil-nuage-log

## Reprendre ici

_Mis à jour le 2026-11-30, outil 42 codé._

- **État** : outil 42 codé, tests verts, rendu vu (test navigateur de `StatChart`) · **Prochaine
  action** : PR #3497, `pnpm pr:merger 3497` (revue faite, rien à corriger) · **En attente de David** : rien · **Pièges en cours** :
  le bloc refuse « 1 600 » (espace des milliers) dans `y:`, défaut hors lot, noté ci-dessous ·
  **Worktree / branche** : `../ubumaths-wt-outil-nuage-log`, `feat/outil-nuage-log`

## Lot

Un seul outil : **42** (`docs/wip/outils-manquants.md`) — `ajustement:` du bloc ` ```nuage ` ne connaît
que ln, carré, √, inverse ; le BO de Tle techno (TTECHNO-050, 051, 052, 088) donne z = log(y) et
t = 1/√n. Vérifié le 2026-11-30 : toujours absent (`VARIABLE_CHANGES`,
`src/lib/statistics/variable-change.ts`).

## Phase 0 (2026-11-30)

**Ce qui change pour l'auteur** : deux fonctions de plus dans `ajustement:`, sur y comme sur x
(comme les quatre existantes) :

| Écrit                       | Variantes acceptées   | Domaine                     |
| --------------------------- | --------------------- | --------------------------- |
| `z = log(y)` / `t = log(x)` | —                     | valeur strictement positive |
| `z = 1/√y` / `t = 1/√x`     | `1/√(y)`, `1/sqrt(y)` | valeur strictement positive |

`log` = logarithme décimal (comme partout dans le moteur).

**Nominal** — tableau d'une population (x = rang de l'année, y = 120, 250, 510, 1 000…) avec
`ajustement: z = log(y)` et `nuage: z` : on voit le nuage (x ; z) presque aligné et sa droite
`z = 0,3x + 2,08`, puis la relation retrouvée `y = 10^(2,08) × 10^(0,3x) ≈ 120,2 × 10^(0,3x)`
(même forme que pour ln, avec 10 à la place de e). Avec `t = 1/√x` : `y = 4/√x + 1`, courbe tracée
pour x > 0.

**Limites** :

- `z = 1/√y` : relation `y = 1/(ax + b)²`, tracée seulement là où ax + b > 0 ; elle part à l'infini
  quand ax + b s'approche de 0 (comme la branche de `z = 1/y`).
- `t = 1/√x` : courbe coupée en x = 0 (rien à gauche).
- Prévisions (`prévoir:` / lecture de x pour un y) : mêmes règles qu'aujourd'hui, avec les
  coefficients exacts de l'ajustement, pas les arrondis.

**Erreur** — l'auteur met un y nul ou négatif : message à l'écriture, comme pour ln :
« log(y) : y = 0 au point 3 n'est pas strictement positif » ; « 1/√y : y = −2 au point 3 n'est pas
strictement positif ». Une forme inconnue (`z = log2(y)`) : le message liste les douze formes.

Rien d'autre ne change : moteur web `.ajustement` et atelier lisent la même liste, ils gagnent les
deux formes d'office.

**Questions à David** :

- **Q1** — Relation retrouvée pour `z = log(y)` : `y = 10^(2,08) × 10^(0,3x) ≈ 120,2 × 10^(0,3x)`
  (forme du BO, recommandé), ou aussi `≈ 120,2 × 1,995^x` (forme « suite géométrique », plus parlante
  en STMG) ?
- **Q2** — Pour 1/√ : seulement `t = 1/√x` (l'exemple du BO, 1/√n), ou aussi `z = 1/√y` par symétrie
  avec les autres (recommandé : les deux, même coût) ?
- **Q3** — Écriture dans le message et la légende : `1/√x` (recommandé) ou `1/√(x)` ?

**Réponse de David (2026-11-30)** : « je te suis » → les trois recommandations : Q1 forme du BO seule
(`10^(b) × 10^(ax)`), Q2 les deux (`z = 1/√y` et `t = 1/√x`), Q3 `1/√x`.

## Outil 42 codé (2026-11-30)

- `variable-change.ts` : fonctions `log` (Math.log10, inverse 10^w) et `invsqrt` (1/√v, inverse
  1/w², w > 0) ; douze formes ; domaine « strictement positif » ; pôle de `invsqrt` (0 sur x, −b/a
  sur y).
- `scatter-lines.ts` : `y = 10^(b) × 10^(ax) ≈ … × 10^(ax)`, `y = a log(x) + b`, `y = a/√x + b`,
  `y = 1/(ax + b)²`.
- `stat-chart-scene.ts` : `exponentParts` découpe tout `^(…)` (la base 10 reste dans le texte) :
  vrais exposants à l'écran et en Typst.
- Catalogue des blocs, `docs/systeme/statistiques.md` à jour ; moteur web `.ajustement` : liste
  des formes à jour (même code).
- Vu : capture du test navigateur (`StatChart.svelte.test.ts`, « outil 42 ») : courbe 100 × 2ˣ,
  exposants en `<sup>`, branche de 4/√x + 1 pour x > 0.
- Hors lot, vu en passant : `y: … ; 1 600` refusé (« n'est pas un nombre ») dans ` ```nuage ` ; à
  signaler, pas touché.
