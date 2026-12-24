# Lot d'écarts `epures-corrige` — journal

## Reprendre ici

_Mis à jour le 2026-12-24, PR #4536 mergée._

- **État** : PR #4536 mergée (`c41c5a8eed`) : `nommer: P, R` (écran, PDF, gardes, masquage), JSON des lots 1 et 2
  régénérés. Pas encore en production ; les 5 modèles publiés du lot 1 ont toujours l'ancien contenu en base.
- **Prochaine action** : vérifier `git merge-base --is-ancestor c41c5a8eed origin/production`. Si oui, worktree neuf,
  migration de contenu du lot 1 (`pnpm tsx scripts/questions/migration-contenu.ts --dir scripts/questions/epures-lot1`),
  `security-auditor`, PR, `check:migrations`, merge, `migration list --linked`, `db:migrate`, vérification en prod.
  Puis barrer V366, clore le lot dans `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : un `pnpm deploy:prod` (en prod, l'ancien code refuserait la clé `nommer:`).
- **Pièges** : ne pas migrer avant ce déploiement ; les 3 modèles du lot 2 ne sont pas en base, ils relèvent du
  chantier `epures-achras` (leurs JSON portent déjà `nommer:`).
- **Worktree** : aucun (retiré au merge).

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
