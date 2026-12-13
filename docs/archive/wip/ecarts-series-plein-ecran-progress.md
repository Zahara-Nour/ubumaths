# Chantier `ecarts-series-plein-ecran`

## Reprendre ici

_Mis à jour le 2026-12-13, après #3967 : lot fini, journal archivé._

- **État** : E102 et E103 corrigés sur la branche (tests verts, typecheck 0 erreur, rendu vérifié
  au format iPhone 15), doc système à jour.
- **Prochaine action** : PR, CI, merge ; puis barrer E102 et E103 au registre, lot `fait`, journal
  archivé.
- **En attente de David** : rien (phase 0 validée le 2026-12-13 : « je te suis »).
- **Pièges en cours** : tests client en échec sous forte charge (six sessions), verts relancés seuls.
- **Worktree / branche** : `../ubumaths-wt-ecarts-series-plein-ecran` · `fix/ecarts-series-plein-ecran`.

## Écarts du lot

- **E102** : au téléphone, le clavier de MathLive couvre « Valider » dans une série ; le calque
  plein écran ne défile plus (le `body` reçoit la place du clavier, pas le calque).
- **E103** : en plein écran, le bouton « Lecture facilitée » de l'en-tête est couvert ; la série
  n'en offre aucun.

## Phase 0 (posée et validée le 2026-12-13)

**E102**, proposé : quand le clavier de maths s'ouvre, la série garde sous la case la place du
clavier et remonte d'elle-même pour que la case et « Valider » restent visibles au-dessus.
Exemple : périmètre du carré sur iPhone, l'élève touche la case, le clavier monte, il voit encore
la case et « Valider », il tape 12 et valide sans fermer le clavier.

**E103**, proposé : un bouton « Lecture facilitée » (la même icône de livre que dans l'en-tête),
en haut à droite de la série, sur la ligne de « Quitter », pour toutes les formes de série
(contrôle blanc, course, flash-cards, saisie, en classe) et l'écran de lancement.

## Historique

- 2026-12-13 : lot ouvert par `pnpm ecarts lancer`, journal créé.
- 2026-12-13 : phase 0 validée (« je te suis »). Tests rouges puis correctifs :
  `src/lib/utils/series-keyboard.ts` (hauteur du clavier, défilement du calque), place réservée
  en bas de `.series-fullscreen`, marqueurs `data-keyboard-zone` / `data-keyboard-keep` dans
  `QuestionCard` et `FlashCard` ; `EasyReadingToggle` à côté de « Quitter » dans les six
  composants de série (posé juste après « Quitter », pas à droite : la droite porte le chrono ou
  « Terminer »). Mesure au format iPhone 15 (Chromium, tactile), périmètre du carré : bas de
  « Valider » à 381 px, haut du clavier à 441 px (avant : 453 contre 442).
