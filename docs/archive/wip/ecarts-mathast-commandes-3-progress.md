# Chantier `ecarts-mathast-commandes-3`

## Reprendre ici

_Mis à jour le 2026-12-08, après #3765 (lot clos, journal archivé)._

- **État** : lot fini, V248 et V249 corrigés par #3765 et barrés.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : retirés par `pnpm pr:merger`.

## Journal

### 2026-12-08

- Demandé par David après #3761 (« corrige aussi ») : deux défauts vus à la revue de #3761, inscrits V248 et V249.
- Phase 0 (« ok ») : V248, `x^2` puis `.évaluer` → « Il manque la valeur : .évaluer x^2 en x=3, par exemple. » ; V249, `x+1` puis `.évaluer en x=2` → 3 (la dernière expression) ; sans expression avant → « Rien à évaluer : écris une expression avant « en », comme évaluer x^2 en x=3. ».
- Correctif : `variable-argument.ts` (cas `eval` : `en x=2` seul n'est plus pris pour une expression), `web-repl-engine.ts` (`executeReadCommand` passe la dernière expression), `eval.command.ts` (la dernière expression écrite par `readableText` de `variations/display.ts`, jamais `toCustom` et son `:/`).
- Test : `src/lib/math-terminal/__tests__/evaluer-apres-une-expression.test.ts`, rouge 5/8 avant (témoins verts), vert après.
