# Lot d'écarts `commentaires-2`

## Reprendre ici

_Mis à jour le 2026-12-19, avant l'ouverture de la PR._

- **État** : les 12 écarts du lot corrigés sur la branche (C45, C47, C51, C52, C58, C62, C63,
  C64, C65, C67, C68, V267) ; PR à ouvrir puis merger.
- **Prochaine action** : PR verte → `pnpm pr:merger`, puis barrer les 12 lignes au registre,
  `fait (#PR, date)` dans `ecarts-lots.md`, journal archivé.
- **En attente de David** : rien.
- **Pièges** : C52, fichier du tuteur suspendu : commentaires seulement, le transtypage
  `supabase.rpc as CallableFunction` reste (noté en commentaire).
- **Worktree** : `../ubumaths-wt-ecarts-commentaires-2`, branche `fix/ecarts-commentaires-2`.

## Ce qui a été fait

Lot sans décision : aucune question à David.

- **C45 / C64** (grapheur) : `COORDINATE_LIMIT` ne cite plus `loadFromStorage` (l'atelier relit
  objet par objet, `loadAtelier`) ; `blockly/generators/javascript.ts` ne parle plus du sandbox
  supprimé (ADR 0039) ; `plot-sync.ts` dit « en tirets » pour `dashed` ; les 8 composants du
  grapheur ne parlent plus d'une « instance par défaut » (aucun repli, `grapheur-context.ts`).
- **C47** : renvoi « écart L8 de serveur.md » retiré de `cliquet-console-serveur.ts` ;
  `rateLimiter.ts` décrit les policies `TO service_role` de 20260902095000.
- **C51 / C58** : tous les renvois vers les 7 journaux archivés cités
  (`outil-escalier-suite`, `outil-courbe-gestes`, `cercle-trotteuse`, `reponses-a-placer`,
  `outil-formule-tableur`, `outil-echiquier`, `outil-motif-suivant`) pointent sur
  `docs/archive/wip/` (56 fichiers, remplacement mécanique). Les autres journaux archivés cités
  ailleurs dans `src/` ne sont pas dans le lot (pas de chasse aux cas voisins).
- **C52** : `tutor-rate-limiter.ts` cite la migration qui définit `increment_rate_limit`
  (schéma de base).
- **C62** : `QuestionCalculator.svelte` ne dit plus « masqué en production » (vérifié : aucun
  masquage, ni dans le composant ni dans `QuestionCard` / `FlashCard`).
- **C63** : en-tête de la page analytics (onglets réels, D retiré), `class-knowledge.ts` (plus
  « 3 fonctions », aides exportées citées), renvois `§3/§4` → « § Les widgets ».
- **C65** : `update_student_point_state`, « Aucun modèle → null », modèles (plus de catégories)
  dans `collection.ts` et `ChatterieRaces.svelte`, lecture du prof sur `srs_card_stats`.
- **C67** : `kill-servers.sh`, commentaire et message final suivent la liste des ports.
- **C68** : messages du hook `garde-commandes.py` et 4 agents : `pnpm dev` dans un worktree,
  port à partir de 5176 (test du hook ajusté) ; `create-evaluation-fonctions-2nde.ts` dit
  qu'il n'est pas rejouable.
- **V267** : description `aria-label` du grapheur accentuée ; test
  `GraphSVGDescription.svelte.test.ts` (rendu de l'attribut).
