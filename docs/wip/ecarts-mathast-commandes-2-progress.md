# Chantier `ecarts-mathast-commandes-2`

## Reprendre ici

_Mis à jour le 2026-12-08, avant l'ouverture de la PR._

- **État** : V247 corrigé sur la branche (dix commandes tapées seules : phrase validée, code `INPUT_REFUSED`).
- **Prochaine action** : PR, CI, `pnpm pr:merger`, puis clore le lot.
- **En attente de David** : rien (phrases validées le 2026-12-08).
- **Pièges en cours** : sans argument, une commande reprend la dernière expression de la session (`executeReadCommand`) : `.simplifier` et `.évaluer` ne disent la phrase que si rien n'est tapé ET qu'il n'y a pas d'expression à reprendre.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-commandes-2` · `fix/ecarts-mathast-commandes-2`.

## Journal

### 2026-12-08

- Demandé par David après #3758 (« corrige les cas voisins »). Sonde : 37 commandes tapées seules, dix répondaient « Je n’ai pas su lire cette expression ». V247 inscrit, lot pris.
- Phase 0 : dix phrases sur le modèle de V217, validées par David (« je valide »).
- Cause : les branches « entrée vide » rendaient `PARSE_ERROR` ou `NO_AST` (message anglais), que la conduite remplace par la phrase générique. Correctif : `INPUT_REFUSED` + phrase, dans chaque commande ; traductions anglaises mortes retirées de `french-errors.ts` (`differentiate`, `integrate`, `solve`).
- Test : `src/lib/math-terminal/__tests__/commandes-tapees-seules.test.ts`, rouge 10/10 avant, vert après ; sept attendus d'anciens tests (code d'erreur) mis à jour.
