# Lot d'écarts `verifs-rouges` (E110, E111)

## Reprendre ici

_Mis à jour le 2026-12-19, après #4328 : lot fini, journal archivé._

- **État** : lot fini. E110 corrigé par #4328 (défaut du test), E111 déjà corrigé (53441af88f) ; les deux barrés au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : la série `/automaths/test` est un calque plein écran par-dessus l'en-tête : deux boutons « Lecture facilitée » visibles pour Playwright, celui de l'en-tête est recouvert.
- **Worktree / branche** : `../ubumaths-wt-ecarts-verifs-rouges`, `fix/ecarts-verifs-rouges`.

## Journal

### 2026-12-19

- **E110** rejoué seul en ordi-chrome : rouge, mais plus « jamais visible » : le clic est
  intercepté par `.series-fullscreen`. Sonde : deux boutons, l'un dans l'en-tête (1140, 14),
  recouvert par le calque de la série ; l'autre à côté de « Quitter » (275, 114), au premier plan.
  L'élève voit et clique le second : **défaut du test**, pas de la page. `easyControl` prend
  désormais le bouton au premier plan (`elementFromPoint`). Fichier entier : 11 verts, 2 sautés
  (téléphone seulement).
- **E111** rejoué seul : **vert**. Déjà corrigé par 53441af88f (nuit du 2026-12-16) : le modèle
  publié n'a plus de `feedback` depuis la migration de contenu de ff23901399 ; le test le pose
  sur sa copie. Le formulaire ne perdait rien. À clore sans code.

- #4328 mergée (un rouge de charge de la CI rejoué : `repondu-en-qcm.test.ts`, 5 s dépassées, vert en local). Lot clos.
