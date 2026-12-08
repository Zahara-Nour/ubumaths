---
couvre:
  - src/lib/utils/consent.ts
  - src/lib/stores/consent.svelte.ts
  - src/lib/server/middleware/consent.ts
  - src/lib/server/parental-consent-requests.ts
  - src/lib/email-templates/parental-consent.ts
  - src/lib/email-templates/child-registration.ts
  - 'src/lib/server/email/**'
  - 'src/lib/components/{ConsentBanner,ConsentButton}.svelte'
  - 'src/routes/(public)/consent/**'
  - 'src/routes/(protected)/dashboard/teacher/consent/**'
  - 'src/routes/api/consent/**'
  - 'supabase/migrations/*consentement*.sql'
verifie: 2026-12-08
---

# Parental Consent System - Progress Document

> Revérifiée en entier le 2026-12-08 (`verifie:`) contre le code et les migrations. Les phases
> ci-dessous gardent le plan de janvier 2026 ; chaque ligne y dit l'état actuel.

> ⚠️ **Règle actuelle des niveaux** : tout niveau sauf 1re/Tle (base, 2026-10-01 ; code aligné le
> 2026-10-10) — voir [`README.md`](README.md) §4. Ce document cite encore « grades 6-2 ».

> ⚠️ **DOCUMENT DATÉ (2026-01-16).** Drifts actuels : période de grâce **= 30 jours glissants** (la date
> fixe 2026-06-30 a disparu) ; emails via **Brevo** (et non Gmail) ; **22** routes API protégées par
> `requireConsent` (liste en phase 3). Voir [`README.md`](README.md) §4.

> **Invitation de cours particulier (2026-11-25)** : le consentement d'un élève invité par l'admin
> est recueilli sur la page du lien d'invitation (`/auth/register/invitation/[token]`), dans le même
> formulaire que la création du compte : case explicite, toujours exigée (décision 6). Le serveur
> crée une demande `parental_consents` à l'adresse de l'invitation (`createParentRequest`) et
> l'accorde aussitôt par `grant_parental_consent`, avec l'IP et le navigateur de la requête : la
> preuve a la même forme qu'un clic sur `/consent/[token]`, et l'adresse est confirmée (lien reçu à
> cette adresse), donc « Mot de passe oublié » y part. Le courriel final
> (`sendPrivateLessonWelcomeEmail`, `src/lib/email-templates/private-lesson-welcome.ts`) redit
> l'identifiant ; il ne porte aucun lien de consentement.
> [comptes-classes-ecoles.md § Admin : cours particuliers](../comptes-classes-ecoles.md#admin--cours-particuliers).

> **Adresse du parent et lien (2026-10-21, PR 3 de l'inscription par le parent)** : l'adresse
> d'une demande `granted` est celle où part le lien « Mot de passe oublié » d'un enfant à
> identifiant. Elle est donc **figée** : `updateParentEmail` répond 409. Une demande `pending`
> n'est jamais réécrite vers une autre adresse : son lien, peut-être déjà reçu à l'ancienne,
> l'accorderait à la nouvelle sans confirmation. `closePendingConsentRequest`
> (`src/lib/server/parental-consent-requests.ts`) la ferme (`expired` **et** `expires_at` =
> maintenant : `grant_parental_consent` ne regarde que l'échéance) et une nouvelle demande, à
> jeton neuf, est créée — par `updateParentEmail` comme par le renvoi `/api/consent/send-email`
> (`consentRequestPlan` : même adresse → même lien, autre adresse → `replace`). Preuve :
> `tests/integration/consentement-changement-adresse.test.ts`.

> **Domaine fictif (2026-10-21)** : `sendEmail` (`src/lib/server/email/brevo.ts`) refuse toute
> adresse `@eleves.chiph.re` (compte d'un enfant inscrit par son parent, voir
> [auth.md](../auth.md#le-domaine-fictif-eleveschiphre)) : le courriel de consentement part
> toujours à l'adresse du parent.
>
> **Base locale (2026-11-17)** : sur la base Supabase locale, `sendEmail` n'envoie rien ; le
> courriel est écrit dans `.captures/courriels/` (`src/lib/server/email/capture.ts`, détail dans
> [environnement-de-dev.md](../../pratiques/environnement-de-dev.md#courriels-en-local--capturés-jamais-envoyés)).

> **Carnet de liaison (2026-11-16, ADR 0040)** : quand le professeur active le carnet d'une
> classe, l'adresse d'un consentement **accordé** (`granted`) devient une adresse confirmée du
> carnet (`parent_contacts`, source `consent`) et reçoit le lien du carnet par Brevo
> (`sendCarnetLinkEmail`). Une autre adresse ne reçoit d'abord qu'une confirmation. Détail :
> [carnet-de-liaison.md](../carnet-de-liaison.md#les-envois).

> Migrations citées : antérieures au baseline, archivées sous `supabase/migrations_archive/` ; le
> schéma courant est dans `supabase/migrations/20260616220000_baseline_schema.sql`.

> **Feature**: RGPD Article 8 compliance for minors under 15
> **Started**: 2026-01-15
> **Status**: COMPLETED

_Vérifié le 2026-12-08._

---

## Decisions Confirmed

| Decision                 | Value                                                                                                                  |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| Grades requiring consent | Tout niveau sauf 1re/Tle (`GRADES_EXEMPT_FROM_CONSENT`)                                                                |
| Unknown grade            | Consent required (safe default)                                                                                        |
| Existing students        | Comptes anciens soumis à leur retour en classe, 30 jours de grâce (`consent_rule_pending`, migration `20261015090100`) |
| Access before consent    | Read-only (view only, no actions)                                                                                      |
| Email trigger            | Manual by teacher                                                                                                      |
| Parent email collection  | Saisie une à une (page du prof) ; l'import CSV ne lit aucune adresse de parent                                         |
| Token expiry             | 7 days                                                                                                                 |
| Max emails per student   | 5                                                                                                                      |

_Vérifié le 2026-12-08._

---

## Phase 1: Database Foundation - COMPLETED

### Files Created

1. `supabase/migrations_archive/20260115140000_add_consent_fields_to_profiles.sql`

   - Added `consent_required`, `consent_granted_at`, `consent_grace_period_ends`
   - Added indexes for filtering

2. `supabase/migrations_archive/20260115140001_create_parental_consents_table.sql`

   - Created `consent_status` enum
   - Created `parental_consents` table with RLS policies
   - Teachers can manage consents for their students
   - Admins have full access

3. `supabase/migrations_archive/20260115140002_add_parent_email_to_pending_students.sql`

   - Added `parent_email` column with email format constraint

4. `src/lib/types/database.ts` (généré : `pnpm db:types`)
   - `consent_status` enum, `parental_consents`, consent fields of `profiles`, `parent_email` of
     `pending_students`

RLS actuelle de `parental_consents` (baseline, puis `20260620090000`) : le professeur lit, crée et
modifie les demandes de ses élèves ; l'admin a tous les droits.

### Database Schema

```
profiles (modified)
├── consent_required: BOOLEAN (default FALSE)
├── consent_granted_at: TIMESTAMPTZ (null until granted)
└── consent_grace_period_ends: TIMESTAMPTZ (null or deadline)

parental_consents (new)
├── id: UUID
├── student_id: UUID → profiles
├── parent_email: TEXT (required, validated)
├── parent_name: TEXT (optional)
├── status: consent_status (pending/granted/expired)
├── consent_token: UUID (for verification link)
├── expires_at: TIMESTAMPTZ (default NOW + 7 days)
├── consent_given_at: TIMESTAMPTZ
├── consent_ip: INET
├── consent_user_agent: TEXT
├── email_count: INTEGER (max 5) — envoi réservé avant Brevo (mise à jour conditionnelle : un double clic → 409), rendu si Brevo refuse
└── last_email_sent_at: TIMESTAMPTZ

pending_students (modified)
└── parent_email: TEXT (optional, validated) — aucun code ne la lit ni ne l'écrit
```

Colonnes ajoutées depuis à `profiles` : `age_declaration`, `age_declared_at` (question d'âge en
2nde, `20261001190000`), `consent_rule_pending` (`20261015090100`). Les champs de consentement ne
sont modifiables que par le serveur, les fonctions `SECURITY DEFINER`, le professeur et l'admin
(trigger `guard_profile_consent_fields_trg`, `20261001160000`).

_Vérifié le 2026-12-08._

---

## Phase 2: Consent Utilities & Middleware - COMPLETED

### Files Created

1. `src/lib/utils/consent.ts`

   - `GRADES_EXEMPT_FROM_CONSENT` constant (niveaux dispensés : 1re et terminale)
   - `requiresParentalConsent(grade)` - check if grade needs consent
   - `hasValidConsent(profile)` - check if student has valid consent
   - `isInGracePeriod(profile)` - check if in grace period
   - `getConsentStatus(profile)` - get status object for UI

2. `src/lib/server/middleware/consent.ts`

   - `RestrictedAction` type for action types
   - `canPerformAction(profile, action)` - check permission
   - `requireConsent(profile, action)` - throw 403 if unauthorized
   - `hasConsentFields(profile)` - type guard

3. `src/lib/utils/__tests__/consent.test.ts` : tests unitaires de ces fonctions

_Vérifié le 2026-12-08._

---

## Garde côté base (2026-10-10, constat A2)

> Les routes ne suffisaient pas : la base laissait un élève en lecture seule écrire directement
> (insert du chat dans `messages`, marché, démineur multijoueur par fonction `SECURITY DEFINER`).
> Prouvé par `tests/integration/lecture-seule-garde-base.test.ts`.

Migration `20261014110000_lecture_seule_garde_base` :

- `has_full_access(uuid)` — copie exacte de `hasValidConsent` (non exposée : `service_role` seul).
  **Les deux doivent rester identiques** ; changer l'une, c'est changer l'autre.
- Trigger `guard_read_only_author_trg` (BEFORE INSERT, fonction `guard_read_only_author`) sur 11
  tables. Il regarde l'**auteur** de la ligne et lève `42501` « Consentement parental requis » :
  `messages`, `private_messages`, `marketplace_chat_messages` (`sender_id`) ;
  `marketplace_listings` (`creator_id`), `marketplace_proposals` (`proposer_id`),
  `marketplace_trade_offers` (`offered_by`), `marketplace_trades` (`initiator_id` **et**
  `partner_id`) ; `minesweeper_games`, `minesweeper_multiplayer_queue`,
  `minesweeper_tournament_games` (`student_id`), `minesweeper_multiplayer_game_state`
  (`player_id`).
- Un trigger s'exécute aussi sous une fonction `SECURITY DEFINER` et sous `service_role` : il ferme
  la route, l'appel direct et les RPC. Le prof qui écrit à un élève en lecture seule n'est pas gêné.
- Même garde à la création sur `message_reactions` (`user_id`), `message_attachments` et
  `message_attachments_v2` (`uploaded_by`).
- **« Retirer oui, agir non »** (décision du 2026-10-10) : trigger `guard_read_only_actor_trg`
  (BEFORE UPDATE, fonction `guard_read_only_actor`) qui regarde **qui agit** (`auth.uid()` ; une
  tâche système passe). Règles en **listes blanches de colonnes** : un élève en lecture seule peut
  supprimer ou signaler ses messages, annuler ses annonces et ses échanges, retirer sa validation
  d'un échange, retirer ou refuser une proposition, abandonner une partie de tournoi ; tout le
  reste est refusé (réécrire ou déplacer un message, réactiver ou modifier une annonce, valider ou
  conclure un échange, accepter une proposition, jouer).
- **Matchmaking** : `join_multiplayer_queue` ignore un adversaire en lecture seule (sinon, resté en
  file, il faisait échouer le matchmaking de tous les suivants).
- **Annonces d'un auteur en lecture seule** : aucune nouvelle proposition (`guard_proposal_listing_open`)
  ; masquage du marché via `marketplace_hidden_creators(p_school_id)`, **`service_role` seul**
  (appelable par un élève, elle nommerait ses camarades sans consentement) ; la route
  `api/marketplace/listings` (GET, parcours du marché) l'appelle par
  `src/lib/server/marketplace/hidden-creators.ts` (client service). Masquage pour les **élèves** ;
  le prof et l'admin voient toujours ces annonces (surveillance). Un élève ne peut lister par
  `creator_id` que ses propres annonces (sinon le paramètre contournait le masquage).
- **Hors périmètre, décidé** : les récompenses. Seules les tâches automatiques sautent ces élèves
  (`run_weekly_rewards` et `award_weekly_best_bonuses` filtrent par `has_full_access`, migration
  `20261014120000_gidouilles_history_e19`) ; le prof peut toujours en donner à la main.
- `requireConsent` reste dans les routes (message clair, 403 avant tout travail).

_Vérifié le 2026-12-08._

## Phase 3: Access Control Integration - COMPLETED

### Changes Made

1. `src/routes/(protected)/+layout.server.ts`

   - Added consent status to layout return data
   - Passes `consentStatus` object to child routes for UI display

2. **22 API Endpoints** appellent `requireConsent()` (état du 2026-12-08) :

   - `/api/exercises/[id]/complete` - submit_exercise
   - `/api/python-exercises/[id]/submit` - submit_exercise
   - `/api/riddles/[id]/submit` - submit_exercise
   - `/api/srs/review/submit` - submit_exercise
   - `/api/srs/chapters/[chapterId]/submit` - submit_exercise
   - `/api/chat` - send_message
   - `/api/messages/send` - send_message
   - `/api/messages/[id]/attachments` - send_message
   - `/api/games/2048/scores` - play_games
   - `/api/games/mathemo/scores` - play_games
   - `/api/games/minesweeper/start` - play_games
   - `/api/games/2048/use-power` - purchase_items
   - `/api/games/mathemo/use-power` - purchase_items
   - `/api/vip-cards/choose` - purchase_items
   - `/api/vip-cards/purchase` - purchase_items
   - `/api/vip-cards/request-activation` - purchase_items
   - `/api/vip-cards/sell` - purchase_items
   - `/api/vip-cards/use-card` - purchase_items
   - `/api/student/avatars/buy` - purchase_items
   - `/api/student/mathoux/decorations/buy` - purchase_items
   - `/api/rewards/draw-vip-cards` - earn_rewards
   - `/api/marketplace/trades` - purchase_items

3. **Security Audit (Opus)** - Passed (janvier 2026, non vérifié le 2026-12-08)

_Vérifié le 2026-12-08._

---

## Phase 4: Parent Consent Flow - COMPLETED

### Files Created

1. `src/lib/email-templates/parental-consent.ts`

   - `CONSENT_EMAIL_SUBJECT` - email subject line
   - `getConsentEmailText()` - plain text version
   - `getConsentEmailHtml()` - styled HTML version
   - `getConsentLink()` - builds consent URL with token

2. `supabase/migrations_archive/20260115141821_add_consent_verification_function.sql`

   - `grant_parental_consent(token, ip, user_agent)` - SECURITY DEFINER function, exécutable par
     `service_role` **seul** depuis `20261001150000` : la page l'appelle avec le client service et
     l'IP et le navigateur de la requête
   - `get_consent_info(token)` - returns student info for consent page (prénom, nom, niveau,
     professeur, école) ; exécutable par `anon`

3. `src/routes/(public)/consent/[token]/+page.server.ts`

   - Load function calls `get_consent_info()` RPC
   - Form action calls `grant_parental_consent()` RPC (client service)
   - Handles token validation, expiry, already-granted cases

4. `src/routes/(public)/consent/[token]/+page.svelte`

   - Displays student info (name, grade, school, teacher)
   - Shows RGPD explanation
   - "J'autorise l'acces" button to grant consent
   - **Case explicite obligatoire** (« Je suis le parent ou le responsable légal… »), exigée aussi
     par l'action serveur (`CONSENT_UNCHECKED`) pour un niveau soumis au consentement (2026-10-21,
     inscription par le parent). En 1re/Tle, pas de case : le bouton « Je confirme mon adresse »
     confirme l'adresse du parent, et la ligne passe aussi à `granted` (décision de David,
     2026-10-21 : même table, pas de colonne « type »).
   - Mention « Mot de passe oublié » (PR 3, 2026-10-21) : si l'enfant se connecte avec un
     identifiant, le lien de réinitialisation arrive à cette adresse. Phrase conditionnelle :
     `get_consent_info` ne dit pas si le compte est celui d'un enfant à identifiant.
   - Error states for expired/invalid tokens

5. `src/routes/(public)/consent/success/+page.svelte`

   - Success confirmation page after consent granted
   - Lists what student can now do

6. `src/routes/api/consent/send-email/+server.ts`

   - Teacher-only endpoint (`requireRole(locals, 'teacher')` : l'admin est refusé ; élève vérifié par
     `verifyTeacherStudent`)
   - Creates/updates parental_consents record (`consentRequestPlan`)
   - Sends email via **Brevo** (`sendConsentEmail` de `src/lib/server/email/brevo.ts`)
   - Respects 5 email limit per student (somme des `email_count` de toutes ses demandes)

7. `src/lib/server/google/gmail.ts` : son `sendConsentEmail()` n'a plus d'appelant (envoi par
   Brevo)

8. `src/lib/types/database.ts`
   - Added `get_consent_info` function type
   - Added `grant_parental_consent` function type

Tests : `src/routes/api/consent/send-email/__tests__/compteur-envois.test.ts`,
`tests/integration/consentement-changement-adresse.test.ts`.

_Vérifié le 2026-12-08._

---

## Phase 5: Teacher Dashboard - COMPLETED

### Files Created

1. `src/routes/(protected)/dashboard/teacher/consent/+page.server.ts`

   - Load function fetches students requiring consent by class
   - Calculates consent status (granted, pending, grace_period, expired)
   - Includes stats for dashboard overview
   - Form action for updating parent email with teacher-student verification

2. `src/routes/(protected)/dashboard/teacher/consent/+page.svelte`

   - Tabbed interface by class
   - Status badges with color coding
   - Inline parent email editing
   - Send/resend consent email buttons
   - Email count tracking (n/5)
   - RGPD compliance help section

### Security Fixes Applied

- Added `verifyTeacherStudent()` check in updateParentEmail action
- Fixed cumulative email limit check across all consent records
- Email normalization (lowercase, trim)

L'action `resetAgeDeclaration` annule la réponse d'âge d'un élève de 2nde (la question lui est
reposée, 30 jours de grâce rouverts).

_Vérifié le 2026-12-08._

---

## Phase 6: UI Read-Only Mode - COMPLETED

### Files Created

1. `src/lib/components/ConsentBanner.svelte`

   - Warning banner for students in grace period
   - Error banner for students without consent (read-only mode)
   - Shows days remaining in grace period

2. `src/lib/stores/consent.svelte.ts`

   - Client-side consent store using Svelte 5 runes
   - Exports `hasFullAccess`, `isReadOnly`, `isInGracePeriod`
   - `getDisabledTooltip()` for button tooltip text

3. `src/lib/components/ConsentButton.svelte`
   - Consent-aware button wrapper
   - Automatically disables when `consent.isReadOnly` is true
   - Shows tooltip explaining why action is disabled
   - Porte son propre `Tooltip.Provider` : aucune page n'a à en fournir un (E66, 2026-11-25 : sans lui, le Marché d'un élève sans consentement rendait une erreur 500)

### Files Modified

1. `src/routes/(protected)/dashboard/student/+layout.svelte`

   - Added ConsentBanner integration
   - Remplit aussi le magasin après la réponse à la question d'âge

   Depuis le 2026-11-25 (E67), le magasin est rempli par `src/routes/(protected)/+layout.svelte`, pour **toutes** les pages protégées et à chaque rechargement des données : « Mon profil » (`/dashboard/profile`, hors de l'espace élève) grise donc aussi « Acheter » un avatar. Le bandeau reste dans le layout de l'espace élève.

2. `src/routes/(protected)/dashboard/student/exercises/[id]/+page.svelte`

   - Completion toggle uses ConsentButton

3. `src/routes/(protected)/dashboard/student/marketplace/+page.svelte`

   - "Nouvelle annonce" button uses ConsentButton

4. `src/lib/components/riddles/RiddleCard.svelte`

   - Submit button uses ConsentButton

5. `src/lib/components/vip-cards/VipCardShopSection.svelte`

   - Purchase buttons use ConsentButton
   - Card click disabled when consent missing

6. `src/lib/components/student/worksheets/ExerciseModal.svelte`
   - Mastery status buttons (desktop + mobile) use ConsentButton

7. `src/lib/components/avatars/AvatarShopSection.svelte` : achat d'un avatar par ConsentButton

_Vérifié le 2026-12-08._

---

## Phase 7: Retroactive Migration - COMPLETED

### Files Created

1. `supabase/migrations_archive/20260115144849_retroactive_consent_grace_period.sql`
   - Sets `consent_required = TRUE` for existing students in grades 6-2
   - Grants 30-day grace period for consent collection
   - One-time migration for existing students

Aujourd'hui, la règle par niveau s'applique à la création du profil et au changement de catégorie
de niveau (`20261001190000`, `20261001210000`) ; les comptes anciens jamais soumis le sont à leur
retour en classe (`20261015090100`).

_Vérifié le 2026-12-08._

---

## Phase 8: Quality Checks - COMPLETED

Typecheck, lint et tests unitaires passés en janvier 2026 (récit retiré ; non vérifié le
2026-12-08).

_Vérifié le 2026-12-08._

---

## Files Modified Summary

| File                                                         | Action   |
| ------------------------------------------------------------ | -------- |
| `supabase/migrations_archive/20260115140000_*.sql`           | Created  |
| `supabase/migrations_archive/20260115140001_*.sql`           | Created  |
| `supabase/migrations_archive/20260115140002_*.sql`           | Created  |
| `supabase/migrations_archive/20260115141821_*.sql`           | Created  |
| `src/lib/types/database.ts`                                  | Modified |
| `src/lib/utils/consent.ts`                                   | Created  |
| `src/lib/server/middleware/consent.ts`                       | Created  |
| `src/lib/utils/__tests__/consent.test.ts`                    | Created  |
| `src/routes/(protected)/+layout.server.ts`                   | Modified |
| `src/routes/api/.../+server.ts` (15+ files)                  | Modified |
| `src/lib/email-templates/parental-consent.ts`                | Created  |
| `src/lib/server/google/gmail.ts` (sans appelant aujourd'hui) | Modified |
| `src/routes/(public)/consent/[token]/*`                      | Created  |
| `src/routes/(public)/consent/success/*`                      | Created  |
| `src/routes/api/consent/send-email/*`                        | Created  |
| `src/routes/(protected)/.../consent/*`                       | Created  |
| `src/lib/components/ConsentBanner.svelte`                    | Created  |
| `src/lib/stores/consent.svelte.ts`                           | Created  |
| `src/lib/components/ConsentButton.svelte`                    | Created  |
| `src/routes/(protected)/dashboard/student/+layout.svelte`    | Modified |
| `src/lib/components/riddles/RiddleCard.svelte`               | Modified |
| `src/lib/components/vip-cards/VipCardShopSection.svelte`     | Modified |
| `src/lib/components/student/worksheets/ExerciseModal.svelte` | Modified |
| `src/routes/(protected)/dashboard/student/exercises/[id]/*`  | Modified |
| `src/routes/(protected)/dashboard/student/marketplace/*`     | Modified |
| `supabase/migrations_archive/20260115144849_*.sql`           | Created  |

_Vérifié le 2026-12-08._

---

## Verification Checklist

Liste de janvier 2026, cochée alors (non vérifié le 2026-12-08) ; l'état actuel est dans les
phases ci-dessus.

_Vérifié le 2026-12-08._

---

## Next Steps (For Deployment)

Faits (migrations archivées, appliquées avant le baseline). Restent des gestes humains :

1. Teachers need to collect parent emails (non vérifié le 2026-12-08)
2. Update RGPD documentation (`docs/systeme/conformite/rgpd.md`)

_Vérifié le 2026-12-08._
