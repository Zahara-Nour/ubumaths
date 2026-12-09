# Chantier « python-soumissions » — les soumissions des exercices Python échouent

## Reprendre ici

_Mis à jour le 2026-12-09 : chantier pas encore ouvert._

- **État** : rien de fait, aucun worktree. Ordre décidé par David le 2026-12-09, à la clôture de `blockly-playground` : ce chantier d'abord, puis les suites de Blocs (voir le « Reprendre ici » de [blockly-playground](../archive/wip/blockly-playground-progress.md)).
- **Prochaine action** : constater le défaut (relevé en prod par le MCP en lecture seule : nombre de soumissions ; test d'intégration qui échoue aujourd'hui), puis phase 0 à David : comportements et **question d'accès** (« qui pourra lire ou écrire quoi, qu'il ne pouvait pas avant ? ») avant tout SQL.
- **En attente de David** : rien avant la phase 0.
- **Pièges en cours** : migration = question d'accès tranchée par David, tests d'intégration rouges sans la migration, `security-auditor` ; la RLS échoue en silence.
- **Worktree / branche** : à créer (`ubumaths-wt-python-soumissions`, branche `fix/python-soumissions`).

## Le défaut

`python_exercise_mastery` n'a **aucune policy INSERT**, et le trigger
`update_python_mastery_on_submission` qui l'alimente est **SECURITY INVOKER** : toute soumission
d'exercice Python échoue, pour tout élève. Signalé (abstention) dans la migration
`supabase/migrations/20260912170000_archived_members_lose_python_access.sql` ; la prod comptait
alors zéro soumission depuis l'origine. Aucune migration plus récente ne touche ce trigger
(vérifié le 2026-12-09). Contexte : [exercices Python](../systeme/python/README.md).
