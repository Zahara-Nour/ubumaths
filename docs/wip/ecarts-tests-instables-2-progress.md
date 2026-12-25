---
title: Lot d'écarts tests-instables-2 (L266)
date: 2026-12-25
status: en cours
---

# Lot tests-instables-2

## Reprendre ici

- **État** : L266 corrigé (test seulement), PR à merger.
- **Prochaine action** : après le merge, barrer L266 au registre, clore le lot, archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : MathLive répond `hasFocus() = true` 60 ms avant d'avoir le vrai focus.
- **Worktree** : `../ubumaths-wt-ecarts-tests-instables-2`, branche `fix/ecarts-tests-instables-2`.

## Journal

### 2026-12-25

- **Cause de L266 : le test, pas la calculatrice.** À `focus()`, MathLive (`onFocus`) se dit
  aussitôt au focus, mais ne le pose vraiment que par un `setTimeout` de 60 ms. Un clic dans cet
  intervalle n'y change rien. K7 écrivait `a=5`, cliquait et tapait Entrée sans attendre : la
  touche partait dans `<body>`, et le bandeau « Mémoire » ne venait jamais (attendre plus
  longtemps, comme pour L206, n'y pouvait rien).
- **Reproduit en local** : une sonde qui rejoue K7 perdait Entrée 3 fois sur 12, processeur non
  ralenti ; à chaque perte, `document.activeElement` valait `<body>` au moment du clic.
- **Pas un défaut pour l'élève** : il faudrait taper moins de 60 ms après l'ouverture.
- **Correctif** : `readyField` attend aussi `document.activeElement === field`. Couvre tous les
  tests du fichier, dont K7-N3 (L206, même départ). Même sonde : 72 passages sur 72 (60 à
  vitesse normale, 12 au processeur ralenti 6 fois).
- Fichiers voisins (`affichage`, `clavier`, `question-calculatrice`, `resoudre`, `suites`) :
  ils attendent déjà le vrai focus, ou envoient la touche au champ lui-même.
