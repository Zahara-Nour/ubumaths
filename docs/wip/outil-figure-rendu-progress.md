---
title: Chantier outil-figure-rendu — noms lisibles (37), papier pointé (30)
date: 2026-11-30
status: 37 livré (#3468) ; graduations à faire, puis 30
---

# Chantier `outil-figure-rendu`

## Reprendre ici

_Mis à jour le 2026-11-30, après #3468._

- **État** : 37 livré (#3468, noms et textes à 13 px à l'écran). David : graduations agrandies aussi (« je te suis » à
  la reco du 2026-11-30) → petite PR « graduations » à faire, rien codé.
- **Prochaine action** : worktree `outil-figure-rendu` depuis `origin/main`, branche `feat/outil-figure-rendu-graduations` :
  graduations à ~10 px à l'écran, écarts à l'axe × échelle, marge des axes × échelle (échelle = largeur fenêtre /
  (largeur affichée − 2 × 26)), `labelScale` passé à `buildFigureScene` (un nombre sur deux quand ils se touchent) ;
  tests : fenêtre 0 ; 12 grande → tous les nombres à 1, un sur deux à 2,5 ; rendu 340 px. Puis phase 0 du 30.
- **En attente de David** : rien.
- **Pièges en cours** : la garde `block-css-vars.test.ts` refuse une variable CSS lue hors de son composant
  (`--figure-zoom` ajouté à `HOOKS_WITH_FALLBACK`) ; même module que `figure-controles` et `decoupage-anime` :
  `merge origin/main` avant chaque PR.
- **Worktree / branche** : retirés après #3468 ; à recréer.

## Lot

Outils 37 puis 30 d'[outils-manquants.md](outils-manquants.md) ; une PR par outil.

## 37. Noms des points lisibles sur téléphone

### Constat dans le code (2026-11-30)

- `figureToSvg` dessine la figure dans une boîte de 280 / 400 / 560 unités de large (`taille: petite / moyenne / grande`,
  `FIGURE_PIXEL_WIDTH`) ; les noms y font 13 unités (`FIGURE_LABEL_FONT_PX`, `.figure-etiquette`).
- Le SVG se réduit à la largeur de l'écran : sur un téléphone (~340 px utiles), une figure `grande` est réduite à
  ~0,6 → noms à ~8 px ; `moyenne` → ~11 px. Les nombres des graduations (10 unités) rapetissent de même.
- Aucune option d'auteur sur la taille des noms.

### Phase 0 proposée (2026-11-30)

- **A (recommandé)** : les noms et les textes gardent toujours la même taille à l'écran (≈ 13 px, celle du texte
  autour), quelle que soit la réduction de la figure ; leur placement est recalculé pour cette taille. Rien à écrire
  pour l'auteur ; papier (PDF) inchangé.
- **B** : une option d'auteur `noms: grands` dans l'en-tête de la figure.
- **C** : A + B.

Exemple : CM1-089, figure `grande` sur iPhone : aujourd'hui « A », « B », « O » font 8 px ; avec A, 13 px comme
l'énoncé. Limite : figure `petite` sur ordinateur (pas réduite) → rien ne change. Erreur : noms trop gros qui
se chevauchent sur une petite figure dense → le placement les écarte comme aujourd'hui ; s'il n'y arrive pas, ils
se chevauchent (même comportement qu'aujourd'hui à 13 px).

### Décision et code (2026-11-30)

- David : « je te suis » → **A**. La question des graduations (agrandies aussi ?) est restée sans réponse :
  reposée ; défaut de Claude, non tranché : **inchangées**.
- `figureLabelScale(largeur dessinée, largeur affichée)` (`figure-svg.ts`) : arrondi au vingtième, plafonné à 2,5,
  1 au rendu serveur. `figureToSvg(scene, size, labelScale)` place noms et textes à 13 × échelle
  (`labelFontPx`), flèches d'accent comprises (`accentTspans(runs, scale)`).
- `FigureBlockView` mesure sa largeur (`bind:clientWidth`) et pose `--figure-zoom` sur le SVG ; les noms posés par
  l'élève ou le corrigé (`.bon-point text` de `FigureACompleterView`, `.nom-pose` de `FigureCodesView`) le suivent.
- Graduations cachées par un nom : non touchées, elles se jugent aussi aux tailles du PDF, au moins aussi grandes.
- Preuves : `figure-noms-lisibles.test.ts` (6) ; `FigureBlockNomsLisibles.svelte.test.ts` rouge sur `main`
  (« expected 7.89 to be greater than 12 »), vert avec le code ; capture Chromium à 340 px : noms à la taille du texte.
- Revue `code-reviewer` (Sonnet) : rien de bloquant. Écarté : « placement de la scène non agrandi » (la scène
  ne s'en sert que pour cacher les graduations, `withLabelPositions` ne choisit qu'un côté). Gardé comme limite
  connue : un nom agrandi tout au bord de la fenêtre peut être coupé (`overflow: hidden`), comme à 13 px plus
  près du bord ; décalages fixes des noms posés par l'élève (+7 / +9) non agrandis.

### Livré (2026-11-30)

- #3468 mergée. 1re CI rouge : `block-css-vars.test.ts` (variable `--figure-zoom` lue par `FigureACompleterView` et
  `FigureCodesView`, posée par `FigureBlockView`) → ajoutée aux crochets avec repli ; CI verte.
- Graduations : reco de Claude (oui, ~10 px à l'écran, un nombre sur deux quand ils se touchent, marge agrandie),
  David : « je te suis » (2026-11-30).
