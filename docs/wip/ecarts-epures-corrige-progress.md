# Lot d'écarts `epures-corrige` — journal

## Reprendre ici

_Mis à jour le 2026-12-24, ouverture du lot._

- **État** : `nommer: P, R` codé (écran, PDF, gardes, masquage), lots 1 et 2 régénérés ; PR à ouvrir.
- **Prochaine action** : merger la PR ; puis, quand elle est dans `origin/production`, migration de contenu des
  5 modèles publiés du lot 1 (`migration-contenu.ts --dir scripts/questions/epures-lot1`), PR, `db:migrate` ;
  barrer V366 seulement après.
- **En attente de David** : un `deploy:prod` avant la migration (en prod, l'ancien code refuserait la clé `nommer:`).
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
  Recommandé : les montrer. → **Les montrer (David, 2026-12-24)** : points cités par le texte marqués et nommés
  au corrigé (écran et PDF), points cachés de la figure compris ; points non cités sans nom ; la lettre tombe sur le
  point dont parle le texte (7 variations à redresser).

## Ce qui est fait (2026-12-24)

- **Clé `nommer:`** plutôt que lire les lettres dans le texte : le bloc de la figure ne connaît pas le texte de la
  correction. `EpureSpec.named`, `ResolvedEpure.named`, `assertNamedPoints` (refuse un nom posé sur un point visible),
  `correctionPoints` (commune à l'écran et au PDF). Le sommet C du triangle suit le côté où l'élève a tracé.
- **Modèles** : lot 1, triangle (C), bissectrice (P, R), perpendiculaire (P ; M), hauteur (P), parallèle (P) ; lot 2,
  centre (A, B, E ; E), tangentes (P, M, N ; P, B, C, O). Croisements échangés pour la bissectrice, la hauteur et la
  perpendiculaire (variation 1).
- **Preuves** : 1 560 tirages (60 par variation) : tout point cité est montré, dans la fenêtre, deux noms à au moins
  1,5 cm ; corrigé des 26 variations regardé à 390 px.
