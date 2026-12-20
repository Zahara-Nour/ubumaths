# Lot d'écarts `jetons-adresses` — journal

## Reprendre ici

- **État** : L214 et L215 corrigés sur `fix/ecarts-jetons-adresses` ; tests verts (rouges avant la correction) ; `check:incremental` 0 erreur.
- **Prochaine action** : revue `code-reviewer` + `security-auditor` (données d'élèves), `types:cliquet`, PR, merge, clore le lot.
- **En attente de David** : rien.
- **Pièges** : les jetons `/cours` et `/cahier` sont alphanumériques (16 à 64) ; un UUID du tableau de bord (`/dashboard/student/cours/<uuid>`) ne doit pas être masqué.
- **Worktree** : `../ubumaths-wt-ecarts-jetons-adresses`, branche `fix/ecarts-jetons-adresses`.

## Écarts

- **L214** : `logError` masque maintenant le jeton dans `stack_trace` et `file_path` (`src/lib/server/errorMonitoring.ts`). Test : `errorMonitoring-journal.test.ts`.
- **L215** : `redactSecretUrl` masque `/cours/<jeton>` et `/cahier/<jeton>`, sous-pages comprises (`src/lib/utils/analytics-redact.ts`). Garde-fou : chaque route de `TOKEN_ROUTE_IDS` est masquée (`analytics-redact.test.ts`), une route à jeton ajoutée sans son masque fait rougir le test.
