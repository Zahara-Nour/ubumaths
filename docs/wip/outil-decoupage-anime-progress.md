---
title: Outil 70 — corrigé animé d'un découpage-recollement
date: 2026-11-30
status: phase 0 posée le 2026-11-30, en attente de David
---

# Chantier `outil-decoupage-anime`

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : lot `decoupage-anime` réservé (outil 70 seul) ; phase 0 posée à David, rien codé.
- **Prochaine action** : lire la réponse de David aux questions Q1 à Q3 ci-dessous, puis tests rouges.
- **En attente de David** : la phase 0 (syntaxe `deplacer(…)`, sens de l'animation, lecture).
- **Pièges en cours** : même module que `figure-rendu` (rendu de ` ```figure `) : `merge origin/main` avant la PR.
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

- 2026-11-30 : lot réservé par `pnpm outils lancer` ; worktree ouvert ; phase 0 posée.
