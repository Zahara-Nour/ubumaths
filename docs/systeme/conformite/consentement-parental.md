---
rubrique: rgpd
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

# L'accord des parents

> Revérifiée en entier le 2026-12-08 (`verifie:`) contre le code et les migrations. Les phases
> ci-dessous gardent le plan de janvier 2026 ; chaque ligne y dit l'état actuel.

> ⚠️ **Règle actuelle des niveaux** : tout niveau sauf 1re/Tle (base, 2026-10-01 ; code aligné le
> 2026-10-10) — voir [`README.md`](README.md) §4. Ce document cite encore « grades 6-2 ».

> ⚠️ **DOCUMENT DATÉ (2026-01-16).** Drifts actuels : période de grâce **= 30 jours glissants** (la date
> fixe 2026-06-30 a disparu) ; emails via **Brevo** (et non Gmail) ; **22** routes API protégées par
> `requireConsent` (liste en phase 3). Voir [`README.md`](README.md) §4.

> **Invitation de cours particulier (2026-11-25)** : le consentement d'un élève invité par l'admin
> est recueilli sur la page du lien d'invitation (`/auth/register/invitation/[token]`), dans le même
> formulaire que la création du compte : case explicite, toujours exigée, **le même texte à tout
> âge** depuis le 2026-12-27 (« Je suis le parent ou le responsable légal de <prénom>. J'accepte
> qu'il ou elle utilise Chiphre pour ses cours particuliers. »). Le texte coché n'est pas gardé en
> base : il se retrouve par la date de l'accord et celle de la mise en production du texte. Le serveur
> crée une demande `parental_consents` à l'adresse de l'invitation (`createParentRequest`) et
> l'accorde aussitôt par `grant_parental_consent`, avec l'IP et le navigateur de la requête : la
> preuve a la même forme qu'un clic sur `/consent/[token]`, et l'adresse est confirmée (lien reçu à
> cette adresse), donc « Mot de passe oublié » y part. Le courriel final
> (`sendPrivateLessonWelcomeEmail`, `src/lib/email-templates/private-lesson-welcome.ts`) redit
> l'identifiant et donne le lien du carnet de liaison ; il ne porte aucun lien de consentement.
> Élève qui a **déjà un compte** (2026-12-27) : même case, même texte, même preuve, sur la même page ;
> l'accord est enregistré par `apply_private_lesson_transfer`, avec le changement d'école et de classe.
> Rien ne change avant le clic. Courriel final : `sendPrivateLessonTransferDone`, avec l'identifiant
> de l'élève (2026-12-28), sauf s'il n'a pas d'adresse confirmée. « Mot de passe oublié » n'écrit jamais à l'adresse donnée pour ce passage.
> [comptes-classes-ecoles.md § Admin : cours particuliers](../comptes-classes-ecoles.md#admin--cours-particuliers).

> **Adresse du parent et lien (2026-10-21, PR 3 de l'inscription par le parent)** : l'adresse
> d'une demande `granted` est celle où part le lien « Mot de passe oublié » d'un enfant à
> identifiant. Elle est donc **figée** : `updateParentEmail` répond 409. Une demande `pending`
> n'est jamais réécrite vers une autre adresse : son lien, peut-être déjà reçu à l'ancienne,
> l'accorderait à la nouvelle sans confirmation. `closePendingConsentRequest`
> (`src/lib/server/parental-consent-requests.ts`) la ferme (`expired` **et** `expires_at` =
> maintenant : `grant_parental_consent` refuse l'un ou l'autre) et une nouvelle demande, à
> jeton neuf, est créée — par `updateParentEmail` comme par le renvoi `/api/consent/send-email`
> (`consentRequestPlan` : même adresse → même demande, autre adresse → `replace`). Preuve :
> `tests/integration/consentement-changement-adresse.test.ts`.
>
> **Le lien n'est gardé qu'en empreinte** (T52, 2026-12-21) : le serveur fabrique le code du lien
> (`newConsentLink`) et la base n'en garde que l'empreinte SHA-256 (`consent_token_hash`), comme
> le carnet et les invitations ; `get_consent_info` et `grant_parental_consent` cherchent la
> demande par l'empreinte du code reçu. Chaque envoi, renvoi compris, fabrique donc un lien neuf :
> le lien du courriel précédent cesse de marcher, sauf si l'envoi échoue (l'ancienne empreinte est
> remise). Seul le serveur change l'empreinte d'une demande (client service) : la garde Q76 la
> refuse aux rôles de l'API, sinon un lien reçu pour un élève pourrait être déplacé sur la demande
> d'un autre. Les demandes créées avant ont reçu l'empreinte de leur code : leurs liens marchent
> encore. L'ancienne colonne en clair `consent_token` est retirée (migration
> `20261221204718_consentement_jeton_retrait_clair`). Preuve : `tests/integration/consentement-jeton-empreinte.test.ts`.
>
> **Demande créée par le serveur seul** (T53, 2026-12-21) : qui crée la demande choisit
> l'empreinte, donc connaîtrait le lien qui l'accorde. Le serveur crée la demande par le client
> service, après avoir vérifié l'accès à l'élève (`updateParentEmail` de la page prof,
> `/api/consent/send-email`, `createParentRequest`) ; la garde Q76 refuse la création aux rôles de
> l'API (prof, admin, anonyme). Limite : le prof choisit toujours l'adresse du
> parent ; en mettant la sienne, il recevrait le lien. T53 protège donc la **preuve** (l'accord
> forgé laisse une trace : envoi Brevo, adresse enregistrée), pas l'issue : le prof peut de toute
> façon écrire `profiles.consent_granted_at` ou dispenser l'élève. Après l'accord, `send-email`
> refuse toute nouvelle demande (409), comme `updateParentEmail`. Preuve :
> `tests/integration/consentement-creation-serveur.test.ts`,
> `src/routes/api/consent/send-email/__tests__/compteur-envois.test.ts`.
>
> **Demande modifiée par le serveur** (T55, 2026-12-22) : fermeture, changement d'adresse,
> compteur et date d'envoi s'écrivent par le client service, après la même vérification d'accès.
> La page du prof liste les élèves hors classe dans la rubrique « Non assignés »
> (`getUnassignedStudents`), et l'adresse de leur parent s'y corrige, ce que la policy UPDATE (liée
> à `class_members`) refusait. Un accord sur n'importe quelle demande de l'élève, pas seulement la
> dernière, bloque le changement d'adresse (409). Un envoi ne part que sur une demande encore en
> attente.
>
> **Aucune modification ni suppression directe** (T54, migration `20261222151115_consentement_modification_serveur`) :
> les rôles de l'API n'ont plus les droits `UPDATE` et `DELETE` sur la table, et la garde Q76 refuse
> aussi toute modification. L'admin ne peut donc plus effacer la preuve d'un accord ; seul le droit
> retiré l'en empêche, sa policy `ALL` reste. Le prof et l'admin ne peuvent plus non plus, hors de la page, réécrire l'adresse d'une
> demande accordée ni rouvrir une demande fermée. `grant_parental_consent` verrouille la demande et
> refuse une demande fermée, même si le parent clique pendant la fermeture. Preuve :
> `tests/integration/consentement-modification-serveur.test.ts`.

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

## En clair

### Ce que ça fait

La loi (article 8 du RGPD) demande l'**accord d'un parent** avant qu'un enfant de moins de 15 ans
utilise un service en ligne. Chiphre le recueille par courriel : le prof envoie un lien au parent,
le parent clique, l'élève a accès à tout.

**Qui est concerné** : tout élève qui n'est pas en 1re ou en terminale, du CP à la Seconde, et
aussi un élève dont le niveau est inconnu (par prudence). En **Seconde**, l'âge varie : l'élève voit
une seule fois la question « As-tu 15 ans ou plus ? ». S'il répond oui, il est dispensé ; s'il
répond non, il est concerné comme les autres. Chiphre ne demande jamais de date de naissance.

**Le délai de 30 jours** : un élève concerné a d'abord un accès complet pendant 30 jours, comptés
depuis la création de son compte, son passage dans un niveau concerné, ou le retour en classe d'un
ancien compte. Un bandeau orange « Période de grâce » lui dit combien de jours il lui reste.
L'enfant inscrit **par son parent** (« J'inscris mon enfant ») n'a pas ce délai : son accès est
limité dès la création, tant que le parent n'a pas cliqué le lien qu'il a reçu.

**Sans accord à l'échéance**, l'accès est limité (bandeau rouge « Accès limité ») : l'élève peut
encore lire ses cours et ses devoirs, mais il ne peut plus répondre aux exercices, envoyer de
messages, jouer, rien acheter (avatars, cartes, marché). Il peut encore retirer ce qu'il a déjà
fait : supprimer ou signaler un de ses messages, annuler une de ses annonces du marché. Ses annonces
sont cachées aux autres élèves, et les récompenses de la semaine le sautent (le prof peut toujours
lui en donner à la main). Dès que le parent a donné son accord, tout se débloque.

**Le parcours du lien** :

1. Le prof tape l'adresse du parent et clique « Envoyer ». Le courriel « Consentement parental
   requis » part ; son lien vaut **7 jours**. Cinq envois au plus par élève.
2. Le parent ouvre la page : le prénom et le niveau de l'enfant, le nom du prof, ce que l'accord
   permet. Il coche « Je suis le parent ou le responsable légal… » et clique « J'autorise
   l'accès ».
3. Chiphre garde la preuve : la date, l'adresse internet et le navigateur du clic. Si le compte est
   supprimé, il n'en reste qu'un an la date, celle de la suppression et l'empreinte de l'adresse du parent. Le parent voit
   une page de remerciement.

<!-- capture: /consent/c0e5e000-0000-4000-8000-0000000000a1 format=telephone -->

![Le haut de la page que le parent ouvre depuis le courriel, au téléphone : informations de l'élève (ici un compte sans prénom, d'où « votre enfant »), niveau, prof, puis l'explication de l'article 8 ; la case et le bouton « J'autorise l'accès » sont plus bas](images/consentement-page-du-parent.webp)

**Ce que l'adresse du parent sert ensuite** : une fois l'accord donné, elle ne change plus. C'est là
qu'arrive le lien « Mot de passe oublié » d'un enfant qui se connecte avec un identifiant (sauf s'il a
confirmé une adresse à lui ; jamais à l'adresse donnée pour un passage en cours particulier), et elle
devient une adresse du carnet de liaison quand le prof l'active pour la classe.

**Les cours particuliers** : quand l'admin invite un parent, l'accord se donne dans le même
formulaire que la création du compte (une case à cocher, toujours exigée, quel que soit l'âge). Aucun courriel de plus.

### Comment s'en servir

**Le prof** : page « Consentements parentaux » (bouton en haut de « Mes classes »).

- En haut, quatre compteurs : élèves concernés, accords donnés, élèves dans leur délai, élèves en
  attente.
- Un onglet par classe. Pour chaque élève : son état (« Accordé », « Période de grâce », « En
  attente », « Expiré » si le lien n'a pas été cliqué à temps), l'adresse du parent à taper ou à
  corriger, « Envoyer » puis « Renvoyer », et le nombre d'envois déjà faits (sur 5).
- Pour un élève de Seconde : sa réponse à la question d'âge, avec « Annuler la déclaration » si elle
  est fausse. La question lui est reposée, et un nouveau délai de 30 jours s'ouvre.
- Changer l'adresse d'une demande pas encore acceptée envoie un **nouveau** lien : l'ancien ne
  marche plus, pour qu'un lien parti à une mauvaise adresse ne donne pas l'accord à la place du
  parent. Une adresse déjà acceptée ne se change plus.
- L'import d'élèves ne lit aucune adresse de parent : elles se tapent une à une.

<!-- capture: /dashboard/teacher/consent compte=prof format=ordi zone="main .grid" -->

![Les quatre compteurs de la page « Consentements parentaux » du prof : Galopins (élèves) concernés, consentements accordés, en période de grâce, en attente](images/consentement-compteurs-du-prof.webp)

**L'élève** : il voit le bandeau orange pendant son délai, puis le bandeau rouge, qui lui dit de
demander à son prof d'écrire à ses parents. Les boutons qu'il ne peut plus utiliser sont grisés,
avec une bulle qui explique pourquoi. En Seconde, il répond une fois à la question d'âge.

**Le parent** : il n'a pas de compte. Il reçoit le courriel, ouvre le lien, coche, clique. S'il
n'a rien demandé, il peut fermer la page.

**L'admin** : ne peut pas envoyer le courriel (c'est le geste du prof de l'élève).

### Les décisions et pourquoi

- **Tout sauf la 1re et la terminale** (2026-10-10) : la règle d'avant (« de la 6e à la Seconde »)
  oubliait le primaire. La base fait foi, et un test vérifie que le site applique la même règle.
- **Une question d'âge en Seconde seulement**, sans date de naissance : c'est le seul niveau où
  l'âge change la règle, et on ne garde pas une donnée dont on n'a pas besoin.
- **30 jours glissants** (confirmé le 2026-11-03) : chaque élève a ses 30 jours, au lieu d'une date
  fixe pour tous (le 30 juin 2026) qui ne laissait presque rien aux élèves arrivés tard.
- **Le délai ne repart qu'au changement de catégorie** (2026-10-01) : passer de 6e en 5e ne redonne
  pas 30 jours. Sinon, un élève dont les parents n'ont jamais répondu regagnait un mois à chaque
  rentrée.
- **Accès limité plutôt que bloqué** : l'élève garde ses cours et ses devoirs ; il perd seulement ce
  qui écrit ou échange avec d'autres.
- **« Retirer oui, agir non »** (2026-10-10) : un élève à l'accès limité peut défaire ce qu'il a
  fait (supprimer un message, annuler une annonce), pas faire du nouveau.
- **Le blocage est aussi dans la base** (2026-10-10) : le site seul ne suffisait pas, un élève à
  l'accès limité pouvait encore écrire dans le chat ou le marché en passant par-dessous.
- **L'envoi est un geste du prof**, élève par élève : rien ne part sans qu'il l'ait voulu.
- **Une adresse acceptée est figée** (2026-10-21) : elle reçoit les liens « Mot de passe oublié » de
  l'enfant ; la changer sans nouvelle confirmation les enverrait à quelqu'un d'autre.
- **Les courriels partent par un prestataire français** ; l'ancien envoi par Gmail a été retiré le
  2026-12-18.

### Ce qu'on pourrait améliorer

- **La dispense par le prof n'a pas de bouton** : la base sait qu'un prof peut dispenser un élève
  (un accord donné sur papier, par exemple), mais aucun écran ne le permet. À ajouter, ou à
  abandonner (D60).
- **Aucune relance automatique** : un lien expiré au bout de 7 jours attend que le prof clique
  « Renvoyer ».
- **Le sous-titre de la page du prof** parle des « élèves de moins de 15 ans », alors que la page
  liste tous les élèves concernés par niveau.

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

RLS actuelle de `parental_consents` (baseline, puis `20260620090000`) : le professeur lit
les demandes de ses élèves, l'admin les lit toutes. La modification et la suppression par l'API
sont refusées à tous (T54) ; la suppression d'un compte emporte ses demandes par cascade. La création par l'API est refusée
à tous par la garde Q76 (T53) : seul le serveur crée une demande (client service).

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
├── consent_token_hash: TEXT (empreinte SHA-256 du code du lien ; le code n'est pas gardé, T52)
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
  Elle ferme aussi en lecture les classements : Comptes, Épures, Péages, énigmes, 2048, Mathémo et
  Démineur (migrations `20261227095315`, `20261227102045` et `20261227105214`, test
  `tests/integration/classements-ecole-consentement.test.ts`). **Les deux doivent rester
  identiques** ; changer l'une, c'est changer l'autre.
- `i_have_full_access()` — la même règle pour le compte connecté lui-même, utilisable dans une policy.
  Elle ferme les parties d'un tournoi de démineur, donc son classement (migration `20261228060220`, test
  `tests/integration/classement-tournois-consentement.test.ts`).
- Trigger `guard_author_is_caller_trg`, sur les mêmes tables et **avant** lui (ordre alphabétique) : une
  ligne écrite en direct au nom d'un autre est refusée, toujours par le même message. Une table qui
  reçoit la garde de lecture seule doit recevoir celle-ci (test `marche-ecole-auteur`).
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
   - les deux cherchent la demande par l'empreinte du code reçu (`consent_token_hash`, migration
     `20261221163158_consentement_jeton_empreinte`)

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

7. L'ancien envoi par Gmail (module `gmail.ts` de `google/`) a été retiré le 2026-12-18 (M73)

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
   - Élève dispensé (`not_required`, par exemple un élève de 2nde qui a répondu « 15 ans ou plus ») :
     étiquette « Dispensé », pas de bouton « Envoyer » (il n'y a pas d'accord à demander) ;
     l'adresse du parent reste modifiable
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
