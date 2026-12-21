# Lot d'écarts `divers-5`

## Reprendre ici

- **État** : les quatre écarts corrigés sur la branche ; PR à ouvrir puis merger.
- **Prochaine action** : PR, `pnpm pr:merger`, puis barrer V344, V349, V351, M81 et clore le lot.
- **En attente de David** : rien.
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
- **V349** (révision, « Voici votre résumé ») : tutoiement validé par David le 2026-12-21 :
  « Voici ton résumé » et « Retourne la carte pour voir la correction, puis dis si tu avais
  réussi. » Pas vu à l'écran (la série de la base locale n'est pas à l'élève fictif) : deux
  chaînes seulement. La page de démonstration `SpacedReviewDemo.svelte` garde son vouvoiement
  (hors lot). Même fichier, ligne
  586 : « Retournez la carte pour révéler la correction, puis dites si vous aviez réussi », même
  vouvoiement.
