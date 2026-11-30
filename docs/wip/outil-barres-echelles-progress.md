---
title: Lot d'outils barres-echelles (outil 36)
date: 2026-11-30
status: en cours, outil 36
---

# Lot `barres-echelles` : outil 36

## Reprendre ici

_Mis à jour le 2026-11-30, code commité et branche poussée, PR pas encore ouverte._

- **État** : outil 36 codé et commité sur la branche (`barres-placer.ts` : `scaleStepsFor`, `scaleSnap`, `barSnap` ;
  parseur : 1000 au plus, données multiples du pas ; `BarresPlacer.svelte` ; exemple du catalogue « Choisir une
  grande échelle » ; doc `ubumark.md`, `statistiques.md`, `utilitaires-et-demos.md`). Tests stat-chart 896/896, `BarresPlacer` client 20/20,
  `check:incremental` 0 erreur.
- **Prochaine action** : (1) relancer seuls les 3 tests de `src/lib/questions` en échec (2 dépassements de 600 s sous
  charge, 1 test « après inscription : positions des points nommés ») et vérifier qu'ils échouent aussi sur
  `origin/main` ou passent seuls ; (2) voir le rendu : exemple « Choisir une grande échelle » de
  `/aide-ecriture/blocs/statistiques` (prof), choisir 100, monter une barre (la page dépasse 6000 px : `pnpm voir`
  la coupe, petit script Playwright à écrire) ; (3) `types:cliquet`, `code-reviewer` (Sonnet), `merge origin/main`,
  PR, `pnpm pr:merger`.
- **En attente de David** : rien · **Pièges en cours** : `demi-circulaire` (44) touche aussi `STAT_CHART_LABELS` :
  `merge origin/main` avant la PR · **Worktree / branche** : `../ubumaths-wt-outil-barres-echelles`,
  `feat/outil-barres-echelles`

## Phase 0 (validée le 2026-11-30)

Outil 36 d'`outils-manquants.md` : échelles 20, 25, 50, 100 de ` ```barres ` `axe: à choisir` (CM1-135, CM2-121).

- Boutons selon les données : toutes ≤ 100 → **1 · 2 · 5 · 10** (inchangé, modèles CE2 en prod identiques) ; une
  donnée > 100 → **10 · 20 · 25 · 50 · 100**. Données jusqu'à 1 000.
- Pas de ▲ ▼ et de l'aimant selon l'échelle : 1, 2, 5, 10 → 1 ; 20 → 2 ; 25 → 5 ; 50 → 5 ; 100 → 10. Données
  multiples du pas de l'échelle juste, sinon erreur d'aperçu.
- Phrases de la correction inchangées ; syntaxe d'auteur inchangée ; axe écrit + `placer:` reste ≤ 100 ; PDF inchangé.
- Précision prise en codant : quand l'élève choisit une échelle plus grande que la juste (100 au lieu de 50), le pas
  reste celui de l'échelle juste s'il est plus fin (min des deux) : sinon une barre à 345 serait inatteignable et la
  barre compterait faux en plus de l'échelle.
