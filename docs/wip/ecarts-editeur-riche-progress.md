# Lot d'écarts `editeur-riche` — journal

## Reprendre ici

- **État** : V323 corrigé sur la branche (infobulles accentuées, « Retour à l’éditeur »), preuve verte, pas encore de PR. V322 en phase 0.
- **Prochaine action** : selon la réponse de David sur V322, coder (tests d'abord) puis ouvrir une seule PR pour le lot.
- **En attente de David** : V322 — garder couleur / souligné / indice / exposant / alignement (nouvelle écriture) ou retirer ces boutons des éditeurs enregistrés en markdown.
- **Pièges** : ubumark n'a aucune écriture pour souligné, indice, exposant ni alignement ; la couleur a `[texte]{.nom}` (ADR 0042), et les 8 couleurs de la barre (`config.ts`) sont toutes dans les 12 noms de la palette. `MarkdownEditor.svelte` a aussi « Liste a puces » : hors lot, pas de chasse aux cas voisins.
- **Worktree** : `../ubumaths-wt-ecarts-editeur-riche`, branche `fix/ecarts-editeur-riche`.

## Écarts

- **V323** — corrigé : 9 infobulles accentuées dans `RichTextEditor.svelte`, « Plein écran » / « Quitter le plein écran », « Retour à l’éditeur ». Doc `docs/systeme/editeur-riche.md` : puce retirée de « Ce qu'on pourrait améliorer ».
- **V322** — phase 0 posée le 2026-12-21.
