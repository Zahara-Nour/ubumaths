# ecarts-regles-stockage

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : phase 0. Prod relue en lecture seule (`pg_policies`), rien codé.
- **Prochaine action** : après la réponse de David sur L258, tests d'intégration rouges, puis une migration (12 règles), puis `security-auditor` et `code-reviewer`.
- **En attente de David** : L258, la question d'accès ci-dessous.
- **Pièges** : ne pas créer les buckets dans la migration (`supabase/seed.sql` le fait) ; modèle suivi : `20261224181132` (L255) ; `tests/integration/security-chat-attachment-signing.test.ts` pose sa propre règle de lecture, à retirer pour qu'il prouve la vraie.
- **Worktree / branche** : `../ubumaths-wt-ecarts-regles-stockage`, `fix/ecarts-regles-stockage`.

## Écarts

- **L259, L260, L261** : règles à recopier de la prod telles quelles. Aucun changement d'accès en prod.
- **L259, seed** : `chat-attachments` passe à `public = false` dans `supabase/seed.sql`, comme en prod.
- **L258** : la règle de retrait par le créateur du groupe lit `c.name` (nom du groupe) au lieu de `objects.name` (chemin du fichier).

## Question d'accès (L258), posée le 2026-12-25

Qui pourra retirer quoi, qu'il ne pouvait pas retirer avant ? Seuls le prof et l'admin déposent des fichiers dans le chat ; chacun retire déjà les siens.

- (a) corriger la règle : le créateur d'un groupe (prof ou admin) y retire aussi les fichiers déposés par l'autre ;
- (b) supprimer la règle : chacun ne retire que les siens.

Mesuré en prod : aucune pièce jointe dans le chat, 10 groupes, tous créés par le prof ; aucun écran ne retire de fichier.

## Journal

- 2026-12-25 : lot pris par `pnpm ecarts lancer`. Comparaison prod / dépôt faite.
