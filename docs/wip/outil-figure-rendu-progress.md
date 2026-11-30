---
title: Chantier outil-figure-rendu — noms lisibles (37), papier pointé (30)
date: 2026-11-30
status: 37 livré (#3468) ; graduations en PR, puis 30
---

# Chantier `outil-figure-rendu`

## Reprendre ici

_Mis à jour le 2026-11-30, PR graduations ouverte._

- **État** : 37 livré (#3468) ; graduations lisibles sur téléphone (§ 37 bis) en PR, branche
  `feat/outil-figure-rendu-graduations`.
- **Prochaine action** : merger la PR graduations quand la CI est verte, puis phase 0 du 30 (papier pointé).
- **En attente de David** : rien.
- **Pièges en cours** : la garde `block-css-vars.test.ts` refuse une variable CSS lue hors de son composant
  (`--figure-zoom` est dans `HOOKS_WITH_FALLBACK`) ; même module que `figure-controles` et `decoupage-anime` :
  `merge origin/main` avant chaque PR. `RobotCode.svelte.test.ts` a dépassé une fois son délai sur un clic
  (vert seul).
- **Worktree / branche** : `ubumaths-wt-outil-figure-rendu` / `feat/outil-figure-rendu-graduations`.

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

## 37 bis. Graduations lisibles sur téléphone

### Code (2026-11-30)

- Une seule échelle pour noms, textes et graduations : `figureLabelScale(largeur fenêtre, largeur affichée, marge)`
  = fenêtre / (affichée − 2 × 26) ; la marge des axes (26 × échelle) garde 26 px à l'écran, seule la fenêtre est
  réduite. Graduations à `calc(10px * var(--figure-zoom))` → ~10 px à l'écran.
- `frameToSvg(…, scale)` : écarts des nombres à l'axe × échelle ; `figureToSvg` : marge × échelle.
- `buildFigureFrame(…, screenScale)` / option `labelScale` de `buildFigureScene` : métriques ÉCRAN agrandies (nombres
  et noms) → un nombre sur deux quand ils se toucheraient, noms agrandis pris en compte pour cacher une graduation ;
  métriques PDF inchangées. La vue ne réinterprète pas la figure : `withScreenScale` refait seulement le repère
  (budget du document non doublé sur téléphone).
- Laissés à l'échelle 1 : toile (`FigureFrameLayer`), PDF, cadre d'attente de `FigureBlock` (marge 26 fixe : léger
  saut de proportions au chargement sur téléphone).
- Preuves : `figure-graduations-lisibles.test.ts` (7) ; `FigureBlockNomsLisibles.svelte.test.ts` + 2 cas (repère dans
  340 px : graduations ~10 px, marge 26 px ; 800 px : 10 px), rouge avec la vue de `main` (« expected 5.20 to be
  greater than 9 »). Capture Chromium 340 px, fenêtre −2 ; 12 grande : abscisses paires seules, ordonnées toutes,
  lisibles.
- Revue `code-reviewer` (Sonnet), rien de bloquant. Corrigé : `max-width` du SVG gardé à fenêtre + 2 × 26 (il
  suivait l'échelle : boucle possible dans un parent à la largeur du contenu ; sans effet sinon, une figure agrandie
  étant plus étroite) ; repère toujours refait par `withScreenScale`, échelle 1 comprise (noms posés par
  `withLabelPositions` pris en compte sur grand écran aussi) ; JSDoc de `withLabelPositions` remis à sa place ;
  test `withScreenScale` = scène construite à la même échelle. Écarté : « `nameGap` non agrandi » (l'écart nom–point
  ne l'est pas non plus dans `figureToSvg`). Laissés : traits de graduation et flèches à leur taille.
- `FigureBlockRepere.svelte.test.ts` : la taille des graduations se mesure à l'écran (10 px), plus en unités.
