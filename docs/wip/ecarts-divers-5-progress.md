# Lot d'écarts `divers-5`

## Reprendre ici

- **État** : M81, V344, V351 corrigés et vérifiés à l'écran sur la branche (pas encore de PR).
  V349 attend la réponse de David (phase 0 ci-dessous).
- **Prochaine action** : V349 selon la réponse, puis `check:incremental`, `types:cliquet`, revue
  `code-reviewer` (Sonnet), PR unique.
- **En attente de David** : phase 0 de V349 (et validation du comportement de V344 et V351).
- **Pièges** : la page Organisation demande l'onglet « Périodes académiques » avant le bouton
  « Créer » ; script de vérification dans `.captures/v351/look.ts` (ignoré par git).
- **Worktree** : `../ubumaths-wt-ecarts-divers-5`, branche `fix/ecarts-divers-5`, serveur 5176.

## Écarts

- **M81** (code mort) : `WhiteboardToolbar.svelte` retiré, avec son export dans
  `src/lib/whiteboard/index.ts` et `__tests__/toolbar.test.ts`, qui n'importait rien et ne testait
  que des constantes recopiées dans le test.
- **V344** (2048, pouvoirs qui débordent) : la grille `lg:grid-cols-4` donnait à la colonne de
  droite un quart de 864 px, moins que la rangée de 5 pouvoirs (~276 px). Colonne de droite à la
  largeur de son contenu (`lg:grid-cols-[1fr_auto]`). Vu avant/après par `pnpm voir /games/2048
--ordi --chrome --compte eleve` (1440 px ; le conteneur plafonne à `max-w-4xl`, même rendu à
  1280 px).
- **V351** (Organisation, fenêtres en haut à gauche) : la remise à zéro de Tailwind retire la marge
  automatique des `<dialog>` ; `m-auto` sur les quatre. Mesure Playwright (Chromium, 1440 px) de
  la fenêtre « Créer une année » : `x = 0, y = 0` sans la correction, `x = 469` (centrée) avec.
- **V349** (révision, « Voici votre résumé ») : phase 0 posée le 2026-12-21. Même fichier, ligne
  586 : « Retournez la carte pour révéler la correction, puis dites si vous aviez réussi », même
  vouvoiement.
