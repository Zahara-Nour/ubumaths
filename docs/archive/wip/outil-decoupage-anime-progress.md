---
title: Outil 70 — corrigé animé d'un découpage-recollement
date: 2026-11-30
status: livré (#3477, 2026-11-30), chantier clos
---

# Chantier `outil-decoupage-anime`

## Reprendre ici

_Mis à jour le 2026-11-30, après #3477._

- **État** : outil n° 70 livré par #3477 (mergé le 2026-11-30) : `deplacer(…)` du bloc ` ```figure ` (`figure-moves.ts`), lecture et « Rejouer » dans `FigureBlockView`, exemple dans la fiche du catalogue ; doc dans `docs/systeme/ubumark.md` (§ Pièce déplacée) et `geometrie/README.md`. Chantier clos, journal archivé.
- **Prochaine action** : aucune. Utiliser `deplacer` dans le corrigé de CM2-071 relève de la session des modèles.
- **En attente de David** : rien. Pas en prod tant qu'il n'a pas demandé de `deploy:prod`.
- **Pièges en cours** : aucun. Pour mémoire, la ligne « Vérifié contre le code » d'`ubumark.md` provoque un conflit à chaque PR d'outil : il vaut mieux dater son propre paragraphe.
- **Worktree / branche** : retirés par `pr:merger`.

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
