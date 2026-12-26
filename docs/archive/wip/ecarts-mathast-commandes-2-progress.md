# Chantier `ecarts-mathast-commandes-2`

## Reprendre ici

_Mis à jour le 2026-12-08, après #3761 (lot clos, journal archivé)._

- **État** : lot fini, V247 corrigé par #3761 et barré.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : retirés par `pnpm pr:merger`.

## Journal

### 2026-12-08

- Demandé par David après #3758 (« corrige les cas voisins »). Sonde : 37 commandes tapées seules, dix répondaient « Je n’ai pas su lire cette expression ». V247 inscrit, lot pris.
- Phase 0 : dix phrases sur le modèle de V217, validées par David (« je valide »).
- Cause : les branches « entrée vide » rendaient `PARSE_ERROR` ou `NO_AST` (message anglais), que la conduite remplace par la phrase générique. Correctif : `INPUT_REFUSED` + phrase, dans chaque commande ; traductions anglaises mortes retirées de `french-errors.ts` (`differentiate`, `integrate`, `solve`).
- Test : `src/lib/math-terminal/__tests__/commandes-tapees-seules.test.ts`, rouge 10/10 avant, vert après ; sept attendus d'anciens tests (code d'erreur) mis à jour.
