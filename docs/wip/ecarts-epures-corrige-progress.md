# Lot d'écarts `epures-corrige` — journal

## Reprendre ici

_Mis à jour le 2026-12-24, ouverture du lot._

- **État** : V366 vérifié dans le code, toujours vrai ; rien de codé. Question P0 posée.
- **Prochaine action** : à la réponse de David, écrire les tests rouges puis coder (écran et PDF).
- **En attente de David** : P0 (§ Phase 0).
- **Pièges** : le nom donné par l'auteur tombe parfois sur un point de départ (§ Relevé) ; `epures-achras`
  travaille en parallèle sur l'épure du jour : ne pas toucher à ses fichiers de jeu.
- **Worktree** : `ubumaths-wt-ecarts-epures-corrige`, branche `fix/ecarts-epures-corrige`.

## Relevé (2026-12-24)

- L'écran (`FigureACompleterView.svelte`) et le PDF (`figure-correction-typst.ts`) dessinent les traits de
  `step.epure`, jamais ses points. Leurs positions sont déjà calculées : `ResolvedEpure.crossings`.
- 17 des 26 variations des lots 1 et 2 citent un croisement nommé que rien ne montre (hors I et C,
  qui sont la réponse) : bissectrice, perpendiculaire, hauteur, parallèle, centre, tangentes. Celles du lot 2
  citent aussi des points cachés de la figure (A et B du cercle nu, P, O).
- Tout montrer mettrait des noms que le texte ne cite pas (P et Q de la médiatrice, S, T).
- **Piège mesuré** : dans 7 variations du lot 1, le point nommé dans `tracer:` tombe sur un point de
  départ, l'autre croisement étant celui du texte : bissectrice (R = O ou A, 3 variations), perpendiculaire
  (P = A, variation 1), hauteur (P = A, 3 variations). À corriger dans les modèles (en base) ou par le code.

## Phase 0

- **P0** : montrer sur la figure du corrigé les points que le texte cite, ou réécrire les textes sans noms ?
  Recommandé : les montrer. → en attente
