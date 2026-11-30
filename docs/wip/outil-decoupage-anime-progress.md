---
title: Outil 70 — corrigé animé d'un découpage-recollement
date: 2026-11-30
status: phase 0 validée le 2026-11-30, code, doc et vérifications faits, PR à ouvrir
---

# Chantier `outil-decoupage-anime`

## Reprendre ici

_Mis à jour le 2026-11-30, revue faite et corrigée, PR en cours d'ouverture._

- **État** : `deplacer(…)` codé, branche à jour d'`origin/main` (conflits `labelFontPx` / outil 37 résolus, `line` des expressions DSL ajouté) ; check:incremental 0, 359 tests figure/construction verts (les timeouts venaient de la charge), cliquet tenu ; rendu vu en WebKit (glissement, « Rejouer », réduire les animations = image finale) ; exemple ajouté à la fiche du catalogue `figure.ts` ; doc `ubumark.md`, `geometrie/README.md`, `utilitaires-et-demos.md` à jour, garde verte. Revue `code-reviewer` : 8 findings corrigés (attachment relancé à chaque largeur → booléen `hasMoves` + pièce à l'arrivée si lecture interrompue ; bouton « Jouer » ; pièce plate ; miroir par le plus grand triangle ; tolérance par distance ; pièce retrouvée par nom réservé ; `prefersReducedMotion`), 5 tests prouvés rouges sans le correctif.
- **Prochaine action** : PR, `pnpm pr:merger <n>`, puis versement du journal (outil 70 livré) et ligne de `docs/wip/outils-lots.md` / `outils-manquants.md`.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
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
