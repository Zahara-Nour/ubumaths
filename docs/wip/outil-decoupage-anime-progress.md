---
title: Outil 70 — corrigé animé d'un découpage-recollement
date: 2026-11-30
status: phase 0 validée le 2026-11-30, code écrit, vérifications avant PR
---

# Chantier `outil-decoupage-anime`

## Reprendre ici

_Mis à jour le 2026-11-30, en cours de code (avant la 1re PR)._

- **État** : `deplacer(…)` codé et commité sur la branche : `src/lib/ubumark/utils/figure-moves.ts` (réécriture en 2 polygones, superposition, `moveTransform`), branché dans `figure-scene.ts` (`scene.moves`) et `figure-svg.ts` (`svg.moves`) ; animation + bouton « Rejouer » dans `FigureBlockView.svelte` (attachment `playWhenVisible`, autofixer propre). Tests `src/lib/ubumark/__tests__/figure/figure-deplacer.test.ts` : 14 verts.
- **Prochaine action** : (1) `pnpm check:incremental` (verrou pris par une autre session la dernière fois) ; (2) relancer au calme `construction-arc`, `construction-triangle-rectangle`, `figure-robustesse` (timeouts sous charge, comparer à `origin/main`) ; (3) voir le rendu à l'écran : serveur de dev du worktree (port 5176+), une figure avec `deplacer` dans une page qui rend du Markdown (`/demo/blocs` rend `SHOWCASE_ITEMS` de `#lib/block-catalog/showcase.ts` : ajouter un exemple ? ou l'Atelier), captures début/fin + bouton ; (4) doc : `docs/systeme/ubumark.md` ou la doc du bloc figure (`couvre:`), `pnpm docs:check-a-jour --depuis origin/main` ; aide d'écriture du bloc si elle liste les fonctions ; (5) revue `code-reviewer` (Sonnet), PR, `pnpm pr:merger`.
- **Push bloqué** : le pre-push exige la doc → mettre à jour `docs/systeme/geometrie/README.md` et `docs/systeme/ubumark.md` (skill `doc-a-jour`) AVANT de pousser ; branche commitée en local seulement (2 commits).
- **En attente de David** : rien.
- **Pièges en cours** : même module que `figure-rendu` : `merge origin/main` avant la PR. Tests de figures lents quand d'autres sessions tournent (timeouts 5 s, budget 1 000 ms) : pas un bug du lot a priori, à prouver.
- **Worktree / branche** : `../ubumaths-wt-outil-decoupage-anime`, `feat/outil-decoupage-anime`.

## Contexte

- Outil 70 d'`outils-manquants.md` ; modèle qui s'en servira (hors lot) : `9c9c7081` « Comparer des aires sans
  mesurer », CM2-071, variation 2 (triangle découpé en haut recollé en bas, ou à gauche recollé à droite).
  Aujourd'hui son corrigé est du texte seul.
- Ce qui existe : ` ```figure ` accepte `translation(…)` et `rotation(…)` (figure fixe) ; un corrigé peut porter
  une ` ```figure ` (17 corrigés le font déjà) ; l'animation n'existe que dans `constructions-v2` (instruments).

## Phase 0 (2026-11-30)

Proposition envoyée à David :

- **Syntaxe** : `deplacer(D1, D2, D3, vers=(A1, A2, A3), couleur=…, remplissage=…)` dans une ` ```figure ` du
  corrigé. Les deux triangles (ou polygones) sont superposables, le 1er sommet va sur le 1er, etc. La pièce glisse
  (translation) puis tourne si besoin jusqu'à sa place d'arrivée ; sa place de départ reste en pointillés.
- **Nominal** : élève qui a répondu « la figure colorée » ; le corrigé montre la figure, le triangle qui dépasse en
  bas remonte combler l'encoche du haut, la figure redevient le rectangle → « même aire ».
- **Limite** : pièce qui n'a pas besoin de tourner → glissement seul ; « réduire les animations » de l'appareil →
  image finale directe.
- **Erreur d'auteur** : polygones pas superposables (autre forme, autre nombre de sommets, ou pièce qu'il faudrait
  retourner) → message dans l'Atelier, figure fixe sans animation.
- Q1 lecture (auto au premier affichage + bouton « Rejouer »), Q2 retournement refusé pour l'instant, Q3 sens libre.

## Historique

- 2026-11-30 : `deplacer(…)` codé (tests rouges 12/12 puis 14 verts) ; animation dans `FigureBlockView`.
- 2026-11-30 : David : « je te suis » → Q1 lecture auto + « Rejouer », Q2 retournement refusé, Q3 sens libre
  (« bas → encoche » pour le modèle), syntaxe `deplacer(…, vers=(…))` retenue.
- 2026-11-30 : lot réservé par `pnpm outils lancer` ; worktree ouvert ; phase 0 posée.
