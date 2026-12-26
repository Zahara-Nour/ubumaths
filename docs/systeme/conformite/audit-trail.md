---
rubrique: rgpd
couvre:
  - 'supabase/migrations/*_security_audit_trigger_minimize.sql'
verifie: 2026-12-08
---

# Les journaux de la base

> Revérifiée en entier le 2026-12-08 (`verifie:`) contre le baseline et les migrations qui le
> suivent. `audit_logs` trace les **écritures** sur `profiles`, `exercise_completions`,
> `student_exercise_mastery` (pas les lectures) ; rétention réelle **60 j** via
> `run_cleanup_expired_data()`. Voir [`README.md`](README.md) §5.

> Migrations « **Migration** » citées : création d'origine, antérieure au baseline, archivée sous
> `supabase/migrations_archive/` ; le schéma courant est
> `supabase/migrations/20260616220000_baseline_schema.sql` plus les migrations qui le suivent
> (citées là où elles changent une table).

> Schema documentation for the audit trail tables.

## En clair

### Ce que ça fait

Chiphre garde, dans sa base, plusieurs **journaux** : des listes où chaque ligne dit ce qui s'est
passé, quand et pour qui. Ils servent à montrer un historique à l'écran, à retrouver l'origine
d'une erreur, et à pouvoir répondre, si la CNIL ou un parent le demande, à la question « qui a
modifié les données de cet enfant ? » (le RGPD demande de pouvoir le prouver). Il y en a quatre.

- **Le journal des récompenses** : chaque gidouille gagnée ou dépensée, chaque point bonus, chaque
  carte VIP gagnée, utilisée, vendue ou échangée, chaque succès débloqué et chaque avertissement
  donné ou retiré. Il se remplit **tout seul** : quand l'appli ajoute une gidouille, la ligne du
  journal s'écrit en même temps, avec une phrase en français (« Chatterie : naissance de
  Sommet ») et le nouveau total. Il est gardé tant que le compte existe.
- **Le journal de la modération** : chaque message supprimé et chaque élève restreint ou libéré par
  le prof, avec la raison. Il reste même quand le message a disparu. Si le compte du prof est
  supprimé, la ligne reste sans son nom.
- **Le journal des erreurs** : chaque erreur de l'appli (page qui plante, requête refusée), avec la
  page, le navigateur et, si quelqu'un était connecté, son compte. Effacé au bout de **30 jours**.
- **Le journal des écritures** (le plus sensible) : chaque création, modification ou suppression
  d'un **profil**, d'un **exercice fait** ou d'une **maîtrise d'exercice**, avec la date, qui l'a
  faite, ce qui a changé (l'ancienne et la nouvelle valeur). Il ne note **pas les lectures** : il
  sait qui a modifié la fiche d'un élève, pas qui l'a regardée. Effacé au bout de **60 jours**.

<!-- capture: /dashboard/teacher/students/5eed0000-0000-4000-8000-000000000001/journal compte=prof -->

![Le journal des récompenses d'un élève, côté prof : filtres par type (gidouilles, bonus, cartes VIP, succès, objets, avertissements), puis une ligne par événement avec le gain et le nouveau total](images/audit-journal-recompenses-prof.webp)

### Comment s'en servir

- **Prof** : le journal des récompenses d'un élève (« Journal de… ») s'ouvre depuis la liste des
  Bataillons, l'accueil ou le suivi de l'élève ; un filtre par type (gidouilles, bonus, cartes VIP, succès, objets, avertissements). Le journal de la
  modération apparaît dans la gestion de la modération : il dit si un message marqué a été
  supprimé par la modération. Le prof **ne lit pas** le journal des écritures.
- **Élève** : voit son propre journal des récompenses, par type, dans les fenêtres « Journal des
  Gidouilles », « Journal des Bonus » et « Journal des Avertissements » de ses récompenses ;
  il le retrouve aussi dans l'export de ses données.
- **Admin (David)** : lit les erreurs sur la page de surveillance des erreurs ; il est le seul à
  pouvoir lire tout le journal des écritures, mais **aucun écran ne l'affiche** : il se lit en
  base, sur demande (par exemple si un parent demande qui a changé la fiche de son enfant).
- **Personne n'écrit à la main** dans ces journaux : c'est la base qui les remplit, pour qu'on ne
  puisse pas les arranger.

### Les décisions et pourquoi

- **Un seul journal des récompenses, rempli par la base elle-même** (2025-11) : chaque sorte de
  récompense a sa propre liste, mais l'élève et le prof veulent tout voir au même endroit. La base
  recopie chaque ligne dans le journal commun au moment où elle s'écrit : rien ne peut être oublié
  par le code de l'appli.
- **Le journal des écritures ne note que les écritures** (2026-01-16) : noter chaque lecture
  ferait une ligne à chaque page ouverte ; la question à laquelle il faut pouvoir répondre est
  « qui a modifié ».
- **Moins de choses copiées** (2026-09-02) : une modification ne garde que ce qui a changé, et une
  suppression ne garde aucune valeur, seulement le fait qu'elle a eu lieu.
- **Le prof ne lit plus le journal des écritures** (2026-12-13, décision de David) : il voyait
  toutes les lignes, y compris celles d'élèves qui ne sont pas les siens ; maintenant, l'admin seul.
- **Un compte supprimé ne laisse plus ses données dans le journal** (2026-12-19, décision de
  David) : ses lignes gardent la date, l'action et ce qui a été touché, mais perdent les valeurs
  copiées (nom, adresse…). Avant, une copie de son profil restait jusqu'à 60 jours après son départ.
- **Le journal de la modération survit au message supprimé** : il doit pouvoir dire qu'un message
  a été effacé, et par qui, même quand le message n'existe plus.

### Ce qu'on pourrait améliorer

- **Aucun écran pour le journal des écritures** : répondre à un parent demande une requête en base.
- **Deux colonnes jamais remplies** (adresse IP et navigateur du journal des écritures) : soit les
  remplir, soit les retirer.
- **Pas d'index** sur le journal des écritures : une recherche « tout ce qui concerne cet élève »
  parcourt toute la table. Peu gênant tant qu'il ne garde que 60 jours.
- **Le journal des récompenses n'a pas de durée** : il vit autant que le compte de l'élève (effacé
  5 ans après la dernière connexion).
- **Accents manquants** sur la page du journal côté prof (« Historique des recompenses et
  activites », « Rafraichir »).

## Table of Contents

- [Unified Audit Table](#unified-audit-table)
  - [reward_events](#reward_events)
- [Source Audit Tables](#source-audit-tables)
  - [gidouilles_activity](#gidouilles_activity)
  - [bonus_history](#bonus_history)
  - [vip_cards_activity](#vip_cards_activity)
  - [Tables supprimées](#tables-supprimées)
- [Specialized Audit Tables](#specialized-audit-tables)
  - [moderation_logs](#moderation_logs)
  - [error_logs](#error_logs)
- [RGPD Compliance Audit](#rgpd-compliance-audit)
  - [audit_logs](#audit_logs)
- [Enum Types](#enum-types)

---

## Unified Audit Table

### reward_events

**Migration**: `supabase/migrations_archive/20251121115959_create_reward_events_table.sql`

The central audit table that aggregates reward-related events via `AFTER INSERT` triggers on
`gidouilles_activity`, `bonus_history`, `vip_cards_activity`, `student_achievements` and
`student_warnings` (functions `log_*_to_events`, each skipping a source row already logged).
Read by `/api/rewards/journal`, `/api/rewards/journal/[studentId]`, the account export
(`/api/account/export`) and `src/lib/server/reward-journal-balance.ts`.

#### Columns

| Column         | Type                | Nullable | Default             | Description                                          |
| -------------- | ------------------- | -------- | ------------------- | ---------------------------------------------------- |
| `id`           | `UUID`              | NOT NULL | `gen_random_uuid()` | Primary key                                          |
| `student_id`   | `UUID`              | NOT NULL | -                   | FK → `profiles(id)` ON DELETE CASCADE                |
| `reward_type`  | `reward_type`       | NOT NULL | -                   | Type of reward (enum)                                |
| `event_type`   | `reward_event_type` | NOT NULL | -                   | Action type (enum)                                   |
| `amount`       | `NUMERIC`           | NULL     | -                   | Required (CHECK `valid_amount`) for gidouilles/bonus |
| `item_name`    | `TEXT`              | NULL     | -                   | Display name for items/cards                         |
| `description`  | `TEXT`              | NOT NULL | -                   | Human-readable French description                    |
| `metadata`     | `JSONB`             | NULL     | `'{}'`              | Additional context data                              |
| `source_table` | `TEXT`              | NOT NULL | -                   | Origin table name                                    |
| `source_id`    | `UUID`              | NULL     | -                   | ID in source table                                   |
| `class_id`     | `UUID`              | NULL     | -                   | FK → `classes(id)` ON DELETE SET NULL                |
| `created_by`   | `UUID`              | NULL     | -                   | FK → `profiles(id)` ON DELETE SET NULL               |
| `created_at`   | `TIMESTAMPTZ`       | NOT NULL | `now()`             | Event timestamp                                      |

#### Indexes

| Name                                  | Columns                                                               | Purpose            |
| ------------------------------------- | --------------------------------------------------------------------- | ------------------ |
| `idx_reward_events_student_time`      | `(student_id, created_at DESC)`                                       | Main journal query |
| `idx_reward_events_student_type_time` | `(student_id, reward_type, created_at DESC)`                          | Filtered by type   |
| `idx_reward_events_source_lookup`     | `(source_table, source_id, student_id)` WHERE `source_id IS NOT NULL` | Deduplication      |
| `idx_reward_events_event_type`        | `(event_type, created_at DESC)`                                       | Analytics          |

#### RLS Policies

Lecture : l'élève ses lignes (`student_id = auth.uid()`), le prof celles de ses élèves
(`is_my_student`), l'admin tout (`is_admin`) ; écriture directe : `service_role` seul (les triggers
sont `SECURITY DEFINER`). Depuis `20261226183612`, `authenticated` n'a que le droit SELECT sur
`reward_events`, `gidouilles_activity` et `vip_cards_activity` : une écriture depuis une session est
refusée par la base (42501), même si une policy trop large était ajoutée. Preuve :
`tests/integration/journaux-ecriture-serveur-seul.test.ts`.

#### Example Query

```sql
-- Student journal with filtering
SELECT * FROM reward_events
WHERE student_id = $1
  AND ($2::reward_type IS NULL OR reward_type = $2)
ORDER BY created_at DESC
LIMIT 20;
```

_Vérifié le 2026-12-08._

---

## Source Audit Tables

### gidouilles_activity

**Migration**: `supabase/migrations_archive/20251113140344_create_gidouilles_history_table.sql`
(créée sous le nom `gidouilles_history`, renommée `gidouilles_activity` par
`20260103235000_rename_gidouilles_history_to_activity.sql` ; les contraintes gardent le préfixe
`gidouilles_history_`).

Tracks all changes to student gidouilles (virtual currency).

#### Columns

| Column       | Type            | Nullable | Default             | Description                                            |
| ------------ | --------------- | -------- | ------------------- | ------------------------------------------------------ |
| `id`         | `UUID`          | NOT NULL | `gen_random_uuid()` | Primary key                                            |
| `student_id` | `UUID`          | NOT NULL | -                   | FK → `profiles(id)` ON DELETE CASCADE                  |
| `class_id`   | `UUID`          | NULL     | -                   | FK → `classes(id)` ON DELETE SET NULL                  |
| `delta`      | `NUMERIC(10,2)` | NOT NULL | -                   | Change amount (+/-)                                    |
| `reason`     | `TEXT`          | NULL     | -                   | Reason for change                                      |
| `created_by` | `UUID`          | NULL     | -                   | FK → `profiles(id)` ON DELETE SET NULL (NULL = system) |
| `created_at` | `TIMESTAMPTZ`   | NOT NULL | `now()`             | Timestamp                                              |

#### Indexes

| Name                                   | Columns                         |
| -------------------------------------- | ------------------------------- |
| `idx_gidouilles_activity_student_time` | `(student_id, created_at DESC)` |
| `idx_gidouilles_activity_class_time`   | `(class_id, created_at DESC)`   |
| `idx_gidouilles_activity_created_at`   | `(created_at DESC)`             |

#### Event Mapping to reward_events

Trigger `trigger_log_gidouilles_to_events` → `log_gidouilles_activity_to_events()` ;
`amount = ABS(delta)`.

| delta | event_type |
| ----- | ---------- |
| `> 0` | `earned`   |
| `≤ 0` | `spent`    |

Échange entre élèves : `counterpart_id` (partenaire) est recopié, jamais son nom
(`20261226115638`).

_Vérifié le 2026-12-08._

---

### bonus_history

**Migration**: `supabase/migrations_archive/20251113140345_create_bonus_history_table.sql`

Tracks all changes to student bonus points. Structure identical to `gidouilles_activity`, except
`delta` is `INTEGER` ; indexes `idx_bonus_history_{student_time,class_time,created_at}`.

#### Columns

Same as `gidouilles_activity` (`delta` : `INTEGER`).

#### Event Mapping to reward_events

Trigger `trigger_log_bonus_to_events` → `log_bonus_history_to_events()` ; `amount = delta`.

| delta | event_type |
| ----- | ---------- |
| `> 0` | `earned`   |
| `≤ 0` | `used`     |

_Vérifié le 2026-12-08._

---

### vip_cards_activity

**Migration**: `supabase/migrations_archive/20251113140346_create_vip_cards_activity_table.sql`

Tracks VIP card lifecycle events (gained, used, removed, marketplace actions). Feeds
`reward_events` through `trigger_log_vip_cards_to_events`. Direct INSERT : `service_role` only
(policy « System can insert VIP cards activity », restricted by `20261003150000_vip_cartes_verrou.sql` ;
`authenticated` has SELECT only since `20261226183612`).

#### Columns

| Column             | Type          | Nullable | Default             | Description                                                                                   |
| ------------------ | ------------- | -------- | ------------------- | --------------------------------------------------------------------------------------------- |
| `id`               | `UUID`        | NOT NULL | `gen_random_uuid()` | Primary key                                                                                   |
| `student_id`       | `UUID`        | NOT NULL | -                   | FK → `profiles(id)` ON DELETE CASCADE                                                         |
| `card_instance_id` | `TEXT`        | NOT NULL | -                   | Unique instance ID                                                                            |
| `card_template_id` | `TEXT`        | NOT NULL | -                   | Template ID (e.g., `time-master`)                                                             |
| `action`           | `TEXT`        | NOT NULL | -                   | CHECK IN (`gained`, `used`, `removed`, `traded`, `approved`, `rejected`, `requested`, `sold`) |
| `metadata`         | `JSONB`       | NULL     | -                   | Additional context                                                                            |
| `created_at`       | `TIMESTAMPTZ` | NOT NULL | `now()`             | Timestamp                                                                                     |

#### Indexes

| Name                                   | Columns                                                     |
| -------------------------------------- | ----------------------------------------------------------- |
| `idx_vip_cards_activity_student_time`  | `(student_id, created_at DESC)`                             |
| `idx_vip_cards_activity_action_time`   | `(action, created_at DESC)`                                 |
| `idx_vip_cards_activity_card_instance` | `(card_instance_id)`                                        |
| `idx_vip_cards_activity_dedup`         | `(student_id, card_instance_id, action, created_at)` UNIQUE |

#### Constraints

- `UNIQUE(student_id, card_instance_id, action, created_at)` - Prevents race condition duplicates

_Vérifié le 2026-12-08._

---

### Tables supprimées

`shop_purchase_history` et `item_usage_log` (créées par
`supabase/migrations_archive/20251121080310_create_shop_system.sql`) ont été supprimées avec le
système d'objets (`supabase/migrations_archive/20260103120000_remove_items_system.sql`) ; elles
n'existent plus dans le schéma courant.

_Vérifié le 2026-12-08._

---

## Specialized Audit Tables

### moderation_logs

**Migration**: `supabase/migrations_archive/20251110120001_create_moderation_logs_and_update_rls.sql` (lines 17-45)

Audit trail for chat moderation actions.

#### Columns

| Column         | Type          | Nullable | Default             | Description                                |
| -------------- | ------------- | -------- | ------------------- | ------------------------------------------ |
| `id`           | `UUID`        | NOT NULL | `gen_random_uuid()` | Primary key                                |
| `moderator_id` | `UUID`        | NULL     | -                   | FK → `profiles(id)` ON DELETE SET NULL (¹) |
| `action`       | `TEXT`        | NOT NULL | -                   | Action type (see below)                    |
| `target_type`  | `TEXT`        | NOT NULL | -                   | Target entity type                         |
| `target_id`    | `UUID`        | NOT NULL | -                   | Affected entity ID (no FK)                 |
| `reason`       | `TEXT`        | NULL     | -                   | Action reason                              |
| `metadata`     | `JSONB`       | NULL     | `'{}'`              | Additional context                         |
| `created_at`   | `TIMESTAMPTZ` | NOT NULL | `now()`             | Timestamp                                  |

(¹) Nullable et `SET NULL` depuis `20260902100000_security_rgpd_erasure.sql` : supprimer le compte
d'un prof ou d'un admin qui a modéré garde le journal en anonymisant le modérateur.

Policies : un prof ou un admin lit tout le journal et n'y écrit qu'à son nom
(`moderator_id = auth.uid()`). Lu par `/dashboard/teacher/moderation/gestion`.

#### Action Types

```sql
CHECK (action IN (
  'delete_message', 'mute_user', 'unmute_user',
  'timeout_user', 'ban_user', 'unban_user',
  'review_report', 'export_conversation'
))
```

#### Target Types

```sql
CHECK (target_type IN ('message', 'user', 'conversation', 'report'))
```

#### Design Note

`target_id` has no foreign key constraint intentionally - audit records must persist even if the target entity is deleted.

#### Indexes

| Name                         | Columns                     |
| ---------------------------- | --------------------------- |
| `idx_moderation_logs_target` | `(target_type, target_id)`  |
| `idx_moderation_logs_action` | `(action, created_at DESC)` |

(`idx_moderation_logs_moderator` existe mais porte sur la table voisine `message_moderation_logs`.)

_Vérifié le 2026-12-08._

---

### error_logs

**Migration**: `supabase/migrations_archive/100_create_error_monitoring_system.sql` (lines 24-97)

Comprehensive error monitoring and tracking system.

#### Columns

| Column             | Type          | Nullable | Default             | Description                              |
| ------------------ | ------------- | -------- | ------------------- | ---------------------------------------- |
| `id`               | `UUID`        | NOT NULL | `gen_random_uuid()` | Primary key                              |
| `error_type`       | `TEXT`        | NOT NULL | -                   | Error category                           |
| `severity`         | `TEXT`        | NOT NULL | `'error'`           | Severity level                           |
| `message`          | `TEXT`        | NOT NULL | -                   | Error message                            |
| `stack_trace`      | `TEXT`        | NULL     | -                   | Sanitized stack trace                    |
| `error_name`       | `TEXT`        | NULL     | -                   | Error constructor name                   |
| `url`              | `TEXT`        | NOT NULL | -                   | Page URL or endpoint                     |
| `file_path`        | `TEXT`        | NULL     | -                   | Source file location                     |
| `line_number`      | `INTEGER`     | NULL     | -                   | Line number                              |
| `column_number`    | `INTEGER`     | NULL     | -                   | Column number                            |
| `user_id`          | `UUID`        | NULL     | -                   | FK → `profiles(id)` ON DELETE SET NULL   |
| `user_role`        | `TEXT`        | NULL     | -                   | CHECK IN (`student`, `teacher`, `admin`) |
| `session_id`       | `TEXT`        | NULL     | -                   | Session identifier                       |
| `request_method`   | `TEXT`        | NULL     | -                   | HTTP method                              |
| `status_code`      | `INTEGER`     | NULL     | -                   | HTTP status code                         |
| `request_headers`  | `JSONB`       | NULL     | -                   | Sanitized request headers                |
| `request_body`     | `JSONB`       | NULL     | -                   | Sanitized request body                   |
| `response_time`    | `INTEGER`     | NULL     | -                   | Response time (ms)                       |
| `user_agent`       | `TEXT`        | NULL     | -                   | Browser user agent                       |
| `browser_name`     | `TEXT`        | NULL     | -                   | Parsed browser name                      |
| `browser_version`  | `TEXT`        | NULL     | -                   | Parsed browser version                   |
| `os_name`          | `TEXT`        | NULL     | -                   | Operating system                         |
| `device_type`      | `TEXT`        | NULL     | -                   | Device type                              |
| `viewport_width`   | `INTEGER`     | NULL     | -                   | Viewport width                           |
| `viewport_height`  | `INTEGER`     | NULL     | -                   | Viewport height                          |
| `context`          | `JSONB`       | NULL     | -                   | Additional context                       |
| `tags`             | `TEXT[]`      | NULL     | -                   | Categorization tags                      |
| `resolved`         | `BOOLEAN`     | NULL     | `false`             | Resolution status                        |
| `resolved_by`      | `UUID`        | NULL     | -                   | FK → `profiles(id)` ON DELETE SET NULL   |
| `resolved_at`      | `TIMESTAMPTZ` | NULL     | -                   | Resolution timestamp                     |
| `resolution_notes` | `TEXT`        | NULL     | -                   | Resolution notes                         |
| `error_signature`  | `TEXT`        | NULL     | -                   | Hash for deduplication                   |
| `created_at`       | `TIMESTAMPTZ` | NOT NULL | `now()`             | Timestamp                                |

#### Error Types

```sql
CHECK (error_type IN (
  'client_js', 'server_api', 'server_load',
  'server_action', 'validation', 'performance', 'database'
))
```

#### Severity Levels

```sql
CHECK (severity IN ('info', 'warning', 'error', 'critical'))
```

Autres contraintes : `message` non vide ; `resolved = true` exige `resolved_by` et `resolved_at`.
Triggers `trigger_set_error_signature` (BEFORE INSERT) et `trigger_update_error_occurrence`
(AFTER INSERT). Policies : l'admin lit, écrit, modifie, supprime (`is_admin`) ; `service_role`
insère.

_Vérifié le 2026-12-08._

---

## RGPD Compliance Audit

### audit_logs

**Migration**: `supabase/migrations_archive/20260116100000_create_audit_trail.sql`

Generic audit trail for RGPD compliance (Art. 5(2) accountability). Tracks **writes** (INSERT,
UPDATE, DELETE) on three tables via database triggers. **Reads are not traced** : the table
answers "who modified my child's data?", not "who accessed it?".

Contenu enregistré (`audit_trigger_func()`, redéfinie par
`20260902107000_security_audit_trigger_minimize.sql`, test
`tests/integration/security-audit-minimize.test.ts`) :

- INSERT : `new_values` = la ligne entière (pour `profiles` : courriel, noms, etc.) ;
- UPDATE : seulement les clés modifiées, dans `old_values` et `new_values` ;
- DELETE : aucun instantané (`old_values` et `new_values` NULL), seul `record_id` garde la trace.

`delete_user_account` vide (`20261218235423_purges_conformite.sql`, écart D50, décision de David
du 2026-12-19) `old_values`, `new_values`, `ip_address` et `user_agent` des lignes du compte
effacé : ce qu'il a écrit, son profil quel que soit l'auteur, les lignes qui le nomment par
`student_id`, ses lignes d'exercices par `record_id`. Date, action, table, auteur et ligne visée
restent jusqu'à la purge à 60 jours (`user_id` passe ensuite à NULL par la FK). Les lignes écrites
par l'effacement lui-même sont des DELETE, déjà sans valeurs. Test :
`tests/integration/purges-conformite.test.ts`.

#### Columns

| Column       | Type          | Nullable | Default             | Description                                                                                              |
| ------------ | ------------- | -------- | ------------------- | -------------------------------------------------------------------------------------------------------- |
| `id`         | `UUID`        | NOT NULL | `gen_random_uuid()` | Primary key                                                                                              |
| `user_id`    | `UUID`        | NULL     | -                   | FK → `auth.users(id)` ON DELETE SET NULL - `auth.uid()` of the writer (NULL for `service_role` / system) |
| `action`     | `TEXT`        | NOT NULL | -                   | CHECK IN (`INSERT`, `UPDATE`, `DELETE`)                                                                  |
| `table_name` | `TEXT`        | NOT NULL | -                   | Source table name                                                                                        |
| `record_id`  | `UUID`        | NULL     | -                   | ID of affected record                                                                                    |
| `old_values` | `JSONB`       | NULL     | -                   | Changed keys before (UPDATE only)                                                                        |
| `new_values` | `JSONB`       | NULL     | -                   | Whole row (INSERT) or changed keys after (UPDATE)                                                        |
| `ip_address` | `TEXT`        | NULL     | -                   | Never filled (no code writes it)                                                                         |
| `user_agent` | `TEXT`        | NULL     | -                   | Never filled (no code writes it)                                                                         |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | `now()`             | Timestamp                                                                                                |

#### Indexes

Aucun index hors la clé primaire `audit_logs_pkey (id)` (les `idx_audit_logs_*` de la migration
d'origine ne sont pas dans le baseline).

#### Triggers

`AFTER INSERT OR UPDATE OR DELETE … FOR EACH ROW EXECUTE FUNCTION audit_trigger_func()` on
three tables:

| Table                      | Trigger Name                     | Events                 |
| -------------------------- | -------------------------------- | ---------------------- |
| `profiles`                 | `audit_profiles`                 | INSERT, UPDATE, DELETE |
| `exercise_completions`     | `audit_exercise_completions`     | INSERT, UPDATE, DELETE |
| `student_exercise_mastery` | `audit_student_exercise_mastery` | INSERT, UPDATE, DELETE |

#### RLS Policies

| Policy                                       | Condition (role `authenticated`)                                                                          | Access |
| -------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------ |
| Admins can view all audit logs               | `profiles.role = 'admin'`                                                                                 | SELECT |
| Users can view audit logs for their own data | `user_id = auth.uid()`, or own `profiles` row, or `old_values`/`new_values ->> 'student_id' = auth.uid()` | SELECT |

Le prof ne lit pas le journal de ses élèves : la policy « Teachers can view audit logs for their
students » (`is_teacher_or_admin()`, toutes les lignes) est retirée par `20261213092758` (écart
L174, décision de David du 2026-12-13 : l'admin seul). Test :
`tests/integration/ecarts-rgpd-acces.test.ts`.

**Note**: No INSERT/UPDATE/DELETE policies - only the trigger (`SECURITY DEFINER`) and
`service_role` write. `anon` has no right on the table
(`20261001170000_anon_retrait_droits_herites.sql`). Aucun code de `src/` ne lit `audit_logs`.

#### Example Queries

```sql
-- Who modified this student's profile? (reads are not traced)
SELECT * FROM audit_logs
WHERE table_name = 'profiles' AND record_id = $student_id
ORDER BY created_at DESC;

-- All actions by a specific user
SELECT * FROM audit_logs
WHERE user_id = $user_id
ORDER BY created_at DESC;

-- Recent changes to student progress for a specific student
SELECT * FROM audit_logs
WHERE table_name IN ('exercise_completions', 'student_exercise_mastery')
AND ((old_values->>'student_id')::UUID = $student_id
   OR (new_values->>'student_id')::UUID = $student_id)
ORDER BY created_at DESC;
```

(Après un UPDATE, `student_id` n'apparaît dans les valeurs que s'il a changé.)

#### Retention

Rétention réelle : **60 jours** — bloc « CLEANUP 6 » de `run_cleanup_expired_data()` (dernière
définition : `20261218235423_purges_conformite.sql`), lancé par le job pg_cron
`rgpd-retention-cleanup` le dimanche à 03:00 UTC (planifié par
`supabase/migrations_archive/20260115100000_pg_cron_rgpd_retention_cleanup.sql` ; présence du job
en prod non vérifiée le 2026-12-08). `cleanup_old_audit_logs(retention_days)` (défaut 730, son
commentaire SQL « 2 years » est périmé) permet une purge ponctuelle ; exécutable par `service_role`
seul (`20261003180000_rpc_lot2_maintenance_prof.sql`, test
`tests/integration/rpc-lot2-maintenance-prof.test.ts`) :

```sql
-- Cleanup logs older than 2 years (730 days)
SELECT cleanup_old_audit_logs(730);
```

_Vérifié le 2026-12-08._

---

## Enum Types

### reward_type

```sql
CREATE TYPE public.reward_type AS ENUM (
  'gidouilles',
  'bonus',
  'vip_card',
  'achievement',
  'item',
  'warning'
);
```

### reward_event_type

```sql
CREATE TYPE public.reward_event_type AS ENUM (
  'earned',
  'spent',
  'traded',
  'used',
  'expired',
  'unlocked',
  'purchased',
  'awarded',
  'removed'
);
```

_Vérifié le 2026-12-08._

---

## Schema Relationships Diagram

```
profiles (id)
    │
    ├──< gidouilles_activity (student_id, created_by)
    │         │
    │         └──> reward_events (via trigger)
    │
    ├──< bonus_history (student_id, created_by)
    │         │
    │         └──> reward_events (via trigger)
    │
    ├──< vip_cards_activity (student_id)
    │         │
    │         └──> reward_events (via trigger)
    │
    ├──< student_achievements (student_id)
    │         │
    │         └──> reward_events (via trigger)
    │
    ├──< student_warnings (student_id)
    │         │
    │         └──> reward_events (via triggers: added, removed)
    │
    ├──< moderation_logs (moderator_id)
    │
    └──< error_logs (user_id, resolved_by)

auth.users (id)
    │
    └──< audit_logs (user_id) [RGPD Art. 5(2)]
              │
              └── Triggered by: profiles, exercise_completions, student_exercise_mastery
```

_Vérifié le 2026-12-08._
