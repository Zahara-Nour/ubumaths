# Chantier `ecarts-series-plein-ecran`

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture du lot._

- **État** : lot pris (E102, E103), code lu, phase 0 posée à David.
- **Prochaine action** : selon ses réponses, tests rouges puis correctifs, dans
  `src/routes/(public)/automaths/test/+page.svelte` (calque `.series-fullscreen`).
- **En attente de David** : réponses de phase 0 (E102 clavier qui couvre « Valider », E103 bouton
  « Lecture facilitée » dans la série).
- **Pièges en cours** : MathLive allonge le `padding-bottom` du `body`, pas celui du calque ;
  l'Atelier règle le même souci dans `CalculView.svelte` (`keyboardLift`, écart E24).
- **Worktree / branche** : `../ubumaths-wt-ecarts-series-plein-ecran` · `fix/ecarts-series-plein-ecran`.

## Écarts du lot

- **E102** : au téléphone, le clavier de MathLive couvre « Valider » dans une série ; le calque
  plein écran ne défile plus (le `body` reçoit la place du clavier, pas le calque).
- **E103** : en plein écran, le bouton « Lecture facilitée » de l'en-tête est couvert ; la série
  n'en offre aucun.

## Phase 0 (posée le 2026-12-13)

**E102**, proposé : quand le clavier de maths s'ouvre, la série garde sous la case la place du
clavier et remonte d'elle-même pour que la case et « Valider » restent visibles au-dessus.
Exemple : périmètre du carré sur iPhone, l'élève touche la case, le clavier monte, il voit encore
la case et « Valider », il tape 12 et valide sans fermer le clavier.

**E103**, proposé : un bouton « Lecture facilitée » (la même icône de livre que dans l'en-tête),
en haut à droite de la série, sur la ligne de « Quitter », pour toutes les formes de série
(contrôle blanc, course, flash-cards, saisie, en classe) et l'écran de lancement.

## Historique

- 2026-12-13 : lot ouvert par `pnpm ecarts lancer`, journal créé.
