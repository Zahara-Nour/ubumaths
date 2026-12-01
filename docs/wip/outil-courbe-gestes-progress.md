---
title: Chantier outil-courbe-gestes — outils 60 et 93 (` ```courbe `)
date: 2026-11-30
status: outil 60 codé, revue en cours
---

# Chantier `outil-courbe-gestes`

## Reprendre ici

_Mis à jour le 2026-12-01, revue de l'outil 60 corrigée, PR ouverte._

- **État** : outil 60 codé, revue corrigée (3 points + majuscule), tests verts, PR ouverte · **Prochaine action** : merge de la PR (`pnpm pr:merger`), puis phase 0 de l'outil 93 · **En attente de David** : rien · **Pièges en cours** : `x²` ne se lit pas dans la syntaxe maison (`curveExpressionText`) ; Chrome de David injoignable à distance → Playwright (`.captures/essai/tracee.ts`) · **Worktree / branche** : `../ubumaths-wt-outil-courbe-gestes`, `feat/outil-courbe-gestes`

## Outils du lot

1. **60** — tracer une courbe point par point (ligne brisée), 3-039. Source : `docs/archive/wip/idees-3e-fonctions/` (Q2, 2026-11-24 ; 3F10-7 de l'autre plateforme juge par l'aire entre courbes).
2. **93** — vecteur à représenter d'extrémité imposée, 2-298. Source : `docs/archive/wip/idees-2de-geometrie/` (O1).

## Outil 60 — phase 0 (2026-11-30)

Proposée à David, voir le message de la session. Syntaxe proposée :

```courbe
x: -3 ; 3
y: -2 ; 8
grille: 1
tracer: courbe y = x² - 1 sur [-3 ; 3]
```

Questions : Q1 une case pour toute la courbe ; Q2 points exactement sur la courbe (nœuds) plutôt qu'une aire ; Q3 nombre de points minimal (défaut : tous les nœuds entiers de l'intervalle, `points: N` pour moins).

Réponse de David (2026-11-30) : « je te suis » — Q1 une case, Q2 points exacts, Q3 N = nœuds d'abscisse entière, `avec N points` (au moins 3).

## Outil 60 — fait (2026-12-01)

- Syntaxe : `tracer: courbe y = x^2 - 1 sur [-3 ; 3]`, `tracer: courbe f(x) = … avec 5 points` (`points:` était pris : le nombre va sur la ligne). Sans `sur`, la fenêtre en x.
- Code : `utils/courbe-tracee.ts` (juge, phrases, refus), parseur, `CourbeTracee.svelte`, correction (`BuildAnswer`, `solvedOverlay` pour `solution: oui` et le PDF de série), masquage (rien à masquer).
- Doc : `docs/systeme/ubumark.md`, `questions.md`, `grapheur.md`, catalogue des blocs.

## Revue de l'outil 60 (code-reviewer Opus, 2026-12-01) — corrigée le 2026-12-01

1. **Juge : doublons d'abscisse comptés** (`courbe-tracee.ts`, `readCurveAnswer` / `points.length`) : `-3;8/-3;8/-3;8/-3;8/-3;8/-3;8/3;8` est jugée juste (réponse forgée par l'API). Corriger : réponse avec deux points de même x = fausse (ou dédoublonner), test rouge d'abord.
2. **Le bloc peut dessiner la réponse** (parseur) : `f(x) = x^2 - 1` + `tracer: courbe …` accepté, la courbe attendue est dessinée. Refuser une courbe à tracer avec des fonctions dessinées (comme l'escalier : « il dessinerait la réponse »), au moins même nom ou même expression ; collision de nom `f` dans la correction.
3. **Geste : glisser un point efface ses voisins** (`CourbeTracee.svelte`, `handlePointerMove`) : chaque nœud survolé remplace le point de cette abscisse. Ne remplacer qu'au relâcher (ou bloquer une abscisse occupée pendant le glisser).

- Mineurs : `tracer: Courbe …` (majuscule) → « illisible » (regex sans `i`) ; `avec N points` avant `sur` → message peu clair ; bornes non entières : la correction ne marque que les nœuds entiers, pas les bornes exigées.

Corrections (tests rouges d'abord) : 1. deux points de même abscisse → phrase « Un seul point par verticale », comptés une fois ; 2. nom déjà pris → « nom f déjà utilisé », fonction dessinée qui passe par tous les nœuds de la courbe → refus (`drawnCurveAnswer`) ; 3. le glisser saute la verticale d'un autre point ; `Courbe` (majuscule) lue. Mineurs laissés : `avec N points` avant `sur`, bornes non entières non marquées dans la correction.
