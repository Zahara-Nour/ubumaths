---
title: Lot d'écarts python-2
date: 2026-12-20
status: en cours
---

# Lot d'écarts `python-2`

## Reprendre ici

- **État** : lot pris le 2026-12-20 (L209, L210, V316). Causes de V316 et L210 trouvées, rien codé.
- **Prochaine action** : L210 (latent, sans question) ; V316 après la réponse de David à sa phase 0.
- **En attente de David** : phase 0 de V316 (ci-dessous). L209 : phase 0 à écrire, puis PR à part.
- **Pièges** : L209 touche la sécurité (tests cachés des exercices) → revue `security-auditor`.
- **Worktree** : `../ubumaths-wt-ecarts-python-2`, branche `fix/ecarts-python-2`.

## Écarts

### V316 — « Non enregistré » dès l'ouverture d'un carnet

Cause : l'effet d'autosave de `NotebookView.svelte` part d'une empreinte vide
(`previousCellsHash = ''`). Au premier passage, les cellules du carnet chargé
diffèrent de cette empreinte vide : il appelle `markModified()` et programme une
sauvegarde. Le carnet s'affiche donc « Non enregistré », puis s'enregistre
5 secondes plus tard sans que personne n'ait rien changé (date de modification
avancée à chaque ouverture).

Phase 0 posée à David le 2026-12-20.

### L210 — clonage d'un modèle d'élève par l'API

Cause : `POST /api/python-notebooks/from-template/[templateId]` ne lit pas le rôle
de l'auteur. Correctif prévu : même règle que la galerie (`filterGalleryTemplates`),
un modèle refusé répond 404 comme un modèle introuvable.

### L209 — tests cachés non secrets

Pas commencé. Chantier à part (décision de David du 2026-12-18) : phase 0 à écrire.
