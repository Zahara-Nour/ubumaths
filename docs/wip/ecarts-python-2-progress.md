---
title: Lot d'écarts python-2
date: 2026-12-20
status: en cours
---

# Lot d'écarts `python-2`

## Reprendre ici

- **État** : L210 corrigé et testé (commit sur la branche, pas de PR). V316 : cause trouvée.
- **Prochaine action** : V316 après la réponse de David ; L209 selon son choix (A/B/C).
- **En attente de David** : phase 0 de V316 et choix pour L209 (posés le 2026-12-20).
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

Corrigé : la route lit le rôle de l'auteur et applique `filterGalleryTemplates` ;
modèle d'élève ou auteur illisible → 404 comme un modèle introuvable. Test rouge
puis vert (`from-template/[templateId]/__tests__/server.test.ts`).

### L209 — tests cachés non secrets

Les tests cachés ne peuvent être secrets que si on les fait tourner hors du
navigateur de l'élève, donc Python côté serveur : déclaré NO-GO le 2026-08-27
(`docs/archive/wip/python-server-recheck-progress.md`). Question posée à David :
(A) Python côté serveur ; (B) boucher seulement la fuite par l'espace de noms
(test caché dans un espace de noms jetable) et suspendre le reste ; (C) tout suspendre.
