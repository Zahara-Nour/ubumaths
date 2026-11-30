---
title: Chantier outil-figure-rendu — noms lisibles (37), papier pointé (30)
date: 2026-11-30
status: 37 livré (#3468, #3475) ; puis 30
---

# Chantier `outil-figure-rendu`

## Reprendre ici

_Mis à jour le 2026-11-30, après #3475._

- **État** : 37 livré (#3468, #3475). 30 (papier pointé carré) codé, testé, vu à l'écran et au PDF (§ 30).
- **Prochaine action** : revue `code-reviewer`, PR, CI, merge ; puis clore le lot (triangulaire/hexagonal = outil à part).
- **En attente de David** : rien.
- **Pièges en cours** : la garde `block-css-vars.test.ts` refuse une variable CSS lue hors de son composant
  (`--figure-zoom` est dans `HOOKS_WITH_FALLBACK`) ; même module que `figure-controles` et `decoupage-anime` :
  `merge origin/main` avant chaque PR. `RobotCode.svelte.test.ts` a dépassé une fois son délai sur un clic
  (vert seul).
- **Worktree / branche** : `ubumaths-wt-outil-figure-rendu` · `feat/outil-figure-rendu-papier-pointe`.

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

## 30. Papier pointé

### Constat dans le code (2026-11-30)

- `grille:` (`figure-parser.ts`) donne `header.grid` (pas en x et en y). Ce même champ sert à la fois au **dessin** et
  au **sens** : toucher aimanté au nœud le plus proche, jugement « sur les nœuds » (`questions/construction/*`, `shapes.grid`),
  refus de la publication de ce qui se fait sur papier uni seulement (angle, mesure…), longueurs « en carreaux ».
- Le dessin des lignes passe par trois endroits : `figure-svg.ts` (figure fixe à l'écran), `figure-typst.ts` (PDF) et
  `FigureFrameLayer.svelte` (figure qu'on déplace, figure à compléter), tous à partir de `frame.grid.xs / ys`.
- Rien n'existe pour un réseau triangulaire ou hexagonal : l'aimantation, le jugement « sur un nœud » et les longueurs en
  carreaux supposent tous des nœuds en carré.
- Points du BO : CP-060 (« construire … sur du papier quadrillé ou pointé »), CE2-073 (« compléter, sur une feuille
  quadrillée ou pointée, une figure … symétrique »), 6-180.

### Phase 0 proposée (2026-11-30)

- **Nominal** : `grille: 1` puis `papier: pointé` → au lieu des lignes, un petit point à chaque nœud ; tout le reste est
  celui du quadrillage (toucher aimanté au point le plus proche, jugement, messages). Pareil dans la figure fixe, la figure
  à compléter, la figure de travail et le PDF. `papier: quadrillé` = l'actuel (défaut).
- **Limite** : avec `axes: oui`, axes et graduations par-dessus les points ; vue trop dézoomée (> 200 points par axe) : les
  points disparaissent comme les lignes aujourd'hui.
- **Erreur** : `papier: pointé` sans `grille:` → refus à la publication (« papier pointé sans grille : ajouter grille: 1 ») ;
  valeur inconnue → la liste des valeurs.
- **Hors de cette PR** : papier pointé triangulaire et hexagonal (nouvelle aimantation, nouveau jugement des symétries).
- **Questions** : (1) l'écriture `papier: pointé` ; (2) messages « 5 carreaux au lieu de 4 » gardés sur papier pointé ;
  (3) triangulaire / hexagonal plus tard.

### Décision (2026-11-30)

David : « go » sur les trois recommandations — `papier: pointé` (accent facultatif, `quadrillé` par défaut) ; messages
gardés « en carreaux » (compter les points piège l'élève d'une unité) ; triangulaire et hexagonal plus tard, outil à part.

### Code (2026-11-30)

- `FigureHeader.paper` (`FIGURE_PAPERS`), clé `papier:` lue par `figure-parser.ts` ; `papier: pointé` sans `grille:` →
  « papier pointé sans grille : ajouter « grille: 1 » ».
- `FigureFrame.grid.dotted` ; `frameToSvg` rend `gridDots` (un point par nœud) au lieu de `gridLines` ;
  `FigureBlockView` et `FigureFrameLayer` les dessinent (`.figure-grille-point`, `--color-muted-foreground`), rayon
  × `labelScale` dans `FigureBlockView` (le point garde sa taille sur téléphone). PDF : `circle(…, radius: 0,025 cm,
fill: luma(150))`.
- Rien à changer à l'aimantation ni au jugement : ils lisent `header.grid`, inchangé.
- Catalogue : clé `papier` dans la fiche ```figure, exemple « Terminer un carré sur papier pointé » dans la figure à
  compléter. Le formulaire des figures enregistrées n'a pas de champ `papier` (il s'écrit dans le texte).
- Tests : `figure-papier-pointe.test.ts` (11, en-tête / scène / écran / PDF), `figure-a-completer-papier-pointe.svelte.test.ts`
  (3 : points rendus, carré juste, rectangle faux).
- Vu : iPhone/Safari (WebKit), exemple du catalogue, 117 points (13 × 9), aucune ligne ; PDF compilé par typst.ts +
  cetz 0.3.0 (essai hors dépôt, document cassé refusé), points discrets aux nœuds, axes par-dessus.
- Revue `code-reviewer` (Sonnet) : rien de bloquant ; jusqu'à 40 000 points possibles avec une grille fine (toile et
  PDF lents, points collés) → borne `FIGURE_LIMITS.gridDots` = 40 points par axe : refus à la publication sur la ligne
  `papier:`, et la toile dézoomée retire les points au-delà (comme les lignes au-delà de 200). Test PDF durci.
