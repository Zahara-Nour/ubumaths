# ecarts-regles-stockage

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : migration `20261225075851` et tests écrits, verts ; onze règles sur douze identiques à la prod (texte comparé), L258 corrigée.
- **Prochaine action** : merge de la PR (revues faites, rien de bloquant), puis `pnpm db:migrate` depuis la branche mergée et relecture des règles en prod ; clore le lot.
- **En attente de David** : rien.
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

**Réponse de David (2026-12-25) : (a), réparer la règle.**

Mesuré en prod : aucune pièce jointe dans le chat, 10 groupes, tous créés par le prof ; aucun écran ne retire de fichier.

## Journal

- 2026-12-25 : lot pris par `pnpm ecarts lancer`. Comparaison prod / dépôt faite.
- 2026-12-25 : tests rouges sans la migration (21 sur 23), verts avec. L'ancienne règle fausse, reposée exprès, fait échouer les deux tests de L258.
