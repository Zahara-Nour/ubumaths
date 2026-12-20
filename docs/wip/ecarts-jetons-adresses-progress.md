# Lot d'écarts `jetons-adresses` — journal

## Reprendre ici

- **État** : L214 et L215 corrigés sur `fix/ecarts-jetons-adresses` ; tests verts (rouges avant la correction) ; `check:incremental` 0 erreur.
- **Prochaine action** : PR, merge, clore le lot (revues faites, aucun bloquant ; `types:cliquet` tenu).
- **En attente de David** : rien.
- **Pièges** : les jetons `/cours` et `/cahier` sont alphanumériques (16 à 64) ; un UUID du tableau de bord (`/dashboard/student/cours/<uuid>`) ne doit pas être masqué.
- **Worktree** : `../ubumaths-wt-ecarts-jetons-adresses`, branche `fix/ecarts-jetons-adresses`.

## Écarts

- **L214** : `logError` masque maintenant le jeton dans `stack_trace` et `file_path` (`src/lib/server/errorMonitoring.ts`). Test : `errorMonitoring-journal.test.ts`.
- **L215** : `redactSecretUrl` masque `/cours/<jeton>` et `/cahier/<jeton>`, sous-pages comprises (`src/lib/utils/analytics-redact.ts`). Garde-fou : chaque route de `TOKEN_ROUTE_IDS` est masquée (`analytics-redact.test.ts`), une route à jeton ajoutée sans son masque fait rougir le test.

## Revues

- `code-reviewer` et `security-auditor` : aucun bloquant. Retenu : le masque ne refuse plus un jeton suivi de `-` ou `_` (il échouait « ouvert »), test ajouté.
- Non retenu (antérieur, commun aux cinq masques, aucun cas réel) : chemin encodé `%2Fcours%2F…` ou préfixe en majuscules non masqués.
