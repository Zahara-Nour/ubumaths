# Chantier `outil-line-zoom` : placer un point sur une droite avec zoom (outil n° 58)

Lot `line-zoom` de [outils-lots.md](outils-lots.md). Suite du chantier `droite-zoom`
([droite-zoom-progress.md](droite-zoom-progress.md), Q2 : « placer un point sur un zoom : refusé pour
l'instant »). Aucun point du programme ne le demande : lot pris en dernier (décision de David du
2026-11-30, tous les outils restants).

## Reprendre ici

_Mis à jour le 2026-12-01, outil codé, revue faite (Sonnet, aucun finding bloquant), PR ouverte._

- **État** : outil 58 codé, tests verts, rendu vu (catalogue, Playwright WebKit) · **Prochaine action** : `pnpm pr:merger`, puis ligne 58 au § 4 « Livré » et lot clos · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-outil-line-zoom`, `feat/outil-line-zoom`

## Phase 0 (2026-12-01, validée par David : « je te suis », Q1 à Q3 = recos)

Syntaxe : rien de neuf, `placer:` et `zoom:` dans le même bloc ` ```line ` :

```line
start: 12 ; end: 13 ; step: 0.1
zoom: 12.4 ; 12.5 ; step 0.01
zoom: 12.47 ; 12.48 ; step 0.001
placer: 12.473
```

- **Cas normal** : l'élève pose son point sur la **dernière droite** (le zoom le plus fin), avec le
  même geste qu'aujourd'hui (toucher, glisser, flèches). Les droites du dessus restent dessinées, sans
  point. Il pose sur 12,473 → juste ; sur 12,474 → faux, le corrigé montre 12,473.
- **Plusieurs points** (`placer: A=12.473 ; B=12.478`) : tous sur la dernière droite.
- **Limite** : un point qui tombe aussi sur une graduation du dessus (12,47) se place quand même sur
  la dernière droite, jugé pareil.
- **Erreur d'auteur** : `placer: 12.6` (hors du dernier zoom) → « placer : 12,6 — hors du dernier
  zoom (12,47 à 12,48) » ; entre deux graduations du dernier zoom → message d'aujourd'hui.
- `representer:`, `graduer:`, `segments:`, `scale: log` avec un zoom : **restent refusés** (l'outil ne
  parle que de placer).

Questions :

- **Q1** Le point se pose sur la dernière droite seulement (reco : oui, c'est elle qui a la bonne
  précision) ou sur n'importe laquelle ?
- **Q2** Au corrigé, le point juste apparaît sur toutes les droites où il tombe, comme pour un point
  écrit par l'auteur (reco : oui) ?
- **Q3** Les autres gestes (`representer:`, `graduer:`, `segments:`, `scale: log`) restent refusés
  avec un zoom (reco : oui, rien ne les demande) ?

## PR 1 : l'outil

- Tests d'abord, vus rouges : `number-line-zoom.test.ts` (6 cas « point à placer ») et
  `NumberLinePlacer-zoom.svelte.test.ts` (geste sur le dernier zoom, point sur lui seul, ▶, corrigé
  sur les trois droites).
- Parseur : `placer:` sorti des refus de `parseZooms` ; points vérifiés contre le dernier zoom
  (« hors du dernier zoom (de 12,47 à 12,48) »). `NumberLinePlacer` : la droite du geste est
  `node.zooms.at(-1)` ; `NumberLine` : `pointsOnLastRowOnly`. PDF inchangé (`placer:` → `points:`).
- Catalogue : exemple « Placer au millième grâce aux zooms (question) ».
- Vu à l'écran : `/aide-ecriture/blocs/droite-graduee`, toucher à 12,473 sur le dernier zoom → point
  bleu sur lui seul, `aria-valuetext` « point sur 12,473 ».
