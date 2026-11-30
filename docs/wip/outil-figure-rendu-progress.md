---
title: Chantier outil-figure-rendu — noms lisibles (37), papier pointé (30)
date: 2026-11-30
status: phase 0 du 37 proposée, en attente de David
---

# Chantier `outil-figure-rendu`

## Reprendre ici

_Mis à jour le 2026-11-30, avant la première PR._

- **État** : lot réservé (`pnpm outils lancer`) ; phase 0 de l'outil 37 proposée à David (§ 37 ci-dessous), rien codé.
- **Prochaine action** : réponse de David sur le 37 → tests rouges → code → PR ; puis phase 0 du 30.
- **En attente de David** : choix A / B / C du 37.
- **Pièges en cours** : même module que `figure-controles` et `decoupage-anime` (en cours) : `merge origin/main` avant chaque PR.
- **Worktree / branche** : `../ubumaths-wt-outil-figure-rendu` · `feat/outil-figure-rendu`.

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
