# Chantier `audit-consignes` — journal

Audit des consignes données à Claude (`CLAUDE.md`, agents, skills, mémoire) : textes périmés ou contradictoires.

## Reprendre ici

_Mis à jour le 2026-12-22, après `f8dfe21cd6`._

- **État** : audit fait le 2026-12-22 (`/doctor prompt-audit`, cible Opus 5.6), 25 constats corrigés et validés par David : 18 fichiers du dépôt (`f8dfe21cd6`), 9 fichiers de mémoire, 1 ligne de la skill globale `llm-council`.
- **Prochaine action** : poser à David la décision 6 ci-dessous (la dernière), **une par message**, avec une recommandation ; appliquer chaque réponse aux fichiers cités.
- **En attente de David** : la décision 6 ci-dessous.
- **Pièges** : les numéros de ligne sont ceux de `f8dfe21cd6`.
- **Worktree / branche** : aucun (100 % documentaire, commit direct sur `main`).

## Décisions à prendre

1. **Qui lance `db:migrate` ?** Autonome sous 4 conditions (`CLAUDE.md` § Migrations, `idees-rubrique` l. 163, mémoire `feedback_db-migrate-autorise-4-conditions`), ou réservé à David (`series-chapitre` l. 138 et 225, `MEMORY.md` « Écriture en prod = TOUJOURS David ») ?
   → **Tranché le 2026-12-22** : Claude, aux 4 conditions, et arrêt si la migration d'une autre session attend ; scripts de contenu en prod (`publier-lot --publier`…) : David seul. Appliqué.
2. **Simulation de `publier-lot` sans `--publier`** : refusée à Claude (`automatismes` l. 79-80) ou permise (`series-chapitre` l. 422-423) ?
   → **Tranché le 2026-12-22** : Claude la lance, une fois ; refusée par le mode auto → les deux commandes à David. `--publier` : David seul. Appliqué.
3. **`/reprendre` attend toujours le go** (l. 63), mais la mémoire `feedback_doc-en-clair-enchainer` en dispense `doc-en-clair` quand rien n'attend David : quelle règle garder ?
   → **Tranché le 2026-12-22** : enchaîner quand rien n'attend David et que le bloc dit vrai, sinon s'arrêter ; `model: sonnet` retiré de la skill. Appliqué.
4. **`automatismes` l. 67** lance `pedagogy-expert` en `sonnet`, alors que l'agent est réglé sur `opus` : voulu ?
   → **Tranché le 2026-12-22** : oui, exception limitée au gros lot d'`automatismes`, revue Opus obligatoire. Appliqué.
5. **Suite de tests complète avant le commit** (mémoire `feedback_tests-verts-trompeurs`) ou laissée à la CI (agent `test-automator` l. 24) ?
   → **Tranché le 2026-12-22** : tests ciblés en local (intégration concernée obligatoire pour RLS, trigger, migration), la CI fait le reste. Mémoire corrigée.
6. **Pièges de `series-chapitre`** (environ 365 lignes datées, chargées à chaque usage) : les sortir dans une doc de `docs/pratiques/`, classée par étape et lue au besoin ?

## Relevé sans suite proposée

- Agents `backend`, `frontend`, `svelte` et `fullstack` : périmètres qui se recouvrent.
- `fiches-exercices` l. 64 et 87 : scripts nommés `-1spe`, alors que la skill couvre tous les niveaux.
- `llm-council` (global) : « MANDATORY TRIGGERS » et limite de 30 secondes, invérifiable par le modèle.
