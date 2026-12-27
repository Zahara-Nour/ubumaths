-- ============================================================================
-- Adresse personnelle de l'élève : confirmée par un clic, puis connexion et mot de passe
-- ============================================================================
-- Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), PR 3 (S4, D3 à D6).
--
-- Une ligne par élève au plus :
--   * `email` : adresse CONFIRMÉE d'un compte à identifiant (`noelie042`). L'adresse de son
--     compte reste fictive ; celle-ci ouvre la connexion et reçoit « mot de passe oublié ».
--     Toujours null pour un compte ouvert avec une vraie adresse : chez lui, la nouvelle
--     adresse remplace celle du compte à la confirmation, et la ligne disparaît.
--   * `pending_email` : adresse saisie (parent à la création, prof ou admin sur la fiche), sans
--     effet avant le clic.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : le prof et l'admin lisent l'adresse
-- de tout élève ; l'élève lit la sienne ; ni les autres élèves, ni le parent.
--
-- PORTES : aucune policy `anon`, aucune écriture par un compte connecté (l'élève ne peut pas
-- changer son adresse lui-même, D6) ; le serveur écrit en service role, après sa garde. Lien
-- stocké HACHÉ (sha256), jamais lisible par un compte connecté (droits par colonne).
--
-- ADDITIVE : une table et deux fonctions neuves.
--
-- ROLLBACK :
--   drop function if exists public.resolve_student_login_email(text);
--   drop function if exists public.student_email_is_taken(text, uuid);
--   drop table if exists public.student_emails;
--   (⚠️ perd les adresses confirmées des comptes à identifiant : ces élèves se connectent
--   toujours avec leur identifiant, et le lien « mot de passe oublié » repart au parent.)
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Table
-- ---------------------------------------------------------------------------
create table if not exists public.student_emails (
	student_id uuid primary key references public.profiles(id) on delete cascade,
	email text
		constraint student_emails_email check (
			char_length(email) <= 254
			and email = lower(email)
			and email ~ '^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'
			and email not like '%@eleves.chiph.re'
		),
	confirmed_at timestamptz,
	pending_email text
		constraint student_emails_pending_email check (
			char_length(pending_email) <= 254
			and pending_email = lower(pending_email)
			and pending_email ~ '^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'
			and pending_email not like '%@eleves.chiph.re'
		),
	-- sha256 (hex) du jeton du dernier courriel ; un nouvel envoi le remplace.
	token_hash text unique
		constraint student_emails_token_hash check (token_hash ~ '^[0-9a-f]{64}$'),
	expires_at timestamptz,
	-- Null tant que le courriel du lien ACTUEL n'est pas parti.
	email_sent_at timestamptz,
	-- L'adresse en attente est celle d'un autre compte : aucun lien actif, la fiche le dit au
	-- prof (le parent, lui, ne l'apprend pas).
	pending_taken boolean not null default false,
	-- Compte à identifiant : la page du lien demande l'identifiant, que le courriel ne dit pas
	-- (adresse mal tapée = un inconnu tient le lien). 5 essais par lien.
	confirm_attempts smallint not null default 0
		constraint student_emails_confirm_attempts check (confirm_attempts between 0 and 5),
	created_at timestamptz not null default now(),
	constraint student_emails_confirmed check ((email is null) = (confirmed_at is null)),
	constraint student_emails_pending check ((pending_email is null) = (expires_at is null)),
	constraint student_emails_token_needs_pending check (token_hash is null or pending_email is not null),
	constraint student_emails_taken_has_no_link check (
		not pending_taken or (pending_email is not null and token_hash is null)
	),
	constraint student_emails_not_empty check (email is not null or pending_email is not null)
);

-- Une adresse confirmée n'ouvre qu'un seul compte.
create unique index if not exists idx_student_emails_email
	on public.student_emails (email)
	where email is not null;

comment on table public.student_emails is
	'Adresse personnelle d''un élève : confirmée (comptes à identifiant) ou en attente du clic. Lue par le prof, l''admin et l''élève lui-même ; écrite par le serveur seul.';

alter table public.student_emails enable row level security;

drop policy if exists "Staff and owner read student emails" on public.student_emails;
create policy "Staff and owner read student emails"
	on public.student_emails for select
	to authenticated
	using (student_id = (select auth.uid()) or (select public.is_teacher_or_admin()));

-- Droits PAR COLONNE : jamais l'empreinte du lien, ni `email_sent_at`, `pending_taken` et
-- `confirm_attempts`. Un parent a le mot de passe du compte qu'il crée : il lirait par ce compte
-- que l'adresse donnée sert déjà à quelqu'un. La fiche du prof les lit par le serveur.
revoke all on public.student_emails from public, anon, authenticated;
grant select (
	student_id, email, confirmed_at, pending_email, expires_at, created_at
) on public.student_emails to authenticated;
grant select, insert, update, delete on public.student_emails to service_role;

-- ---------------------------------------------------------------------------
-- 2. Adresse tapée → adresse du compte (connexion, mot de passe oublié)
-- ---------------------------------------------------------------------------
-- L'adresse du compte est lue dans auth.users : `profiles.email` est modifiable par l'élève.
-- Un compte ouvert APRÈS COUP avec cette adresse, et confirmé, l'emporte : sinon il serait
-- inaccessible. Non confirmé, il ne compte pas : n'importe qui pourrait, en s'inscrivant avec
-- l'adresse d'un élève sans lire sa boîte, l'empêcher de se connecter.
create or replace function public.resolve_student_login_email(p_email text)
returns text
language sql
stable
security definer
set search_path = pg_catalog, pg_temp
as $$
	select u.email::text
	from public.student_emails s
	join auth.users u on u.id = s.student_id
	where s.email = lower(btrim(p_email))
		and not exists (
			select 1 from auth.users o
			where lower(o.email) = lower(btrim(p_email)) and o.email_confirmed_at is not null
		);
$$;

comment on function public.resolve_student_login_email(text) is
	'Adresse du compte (fictive) de l''élève qui a confirmé cette adresse personnelle ; null sinon. Service role seul : dirait sinon quelles adresses ont un compte.';

revoke execute on function public.resolve_student_login_email(text) from public, anon, authenticated;
grant execute on function public.resolve_student_login_email(text) to service_role;

-- ---------------------------------------------------------------------------
-- 3. Adresse déjà prise par un AUTRE compte
-- ---------------------------------------------------------------------------
-- `profiles.email` compte aussi : elle est unique et peut différer d'auth.users ; oubliée, elle
-- ferait échouer le remplacement d'une adresse après l'écriture dans auth.users.
create or replace function public.student_email_is_taken(p_email text, p_student_id uuid)
returns boolean
language sql
stable
security definer
set search_path = pg_catalog, pg_temp
as $$
	select exists (
		select 1 from auth.users u
		where lower(u.email) = lower(btrim(p_email)) and u.id is distinct from p_student_id
	) or exists (
		select 1 from public.profiles p
		where lower(p.email) = lower(btrim(p_email)) and p.id is distinct from p_student_id
	) or exists (
		select 1 from public.student_emails s
		where s.email = lower(btrim(p_email)) and s.student_id is distinct from p_student_id
	);
$$;

comment on function public.student_email_is_taken(text, uuid) is
	'Vrai si l''adresse est celle d''un autre compte (connexion ou adresse personnelle confirmée). Service role seul.';

revoke execute on function public.student_email_is_taken(text, uuid) from public, anon, authenticated;
grant execute on function public.student_email_is_taken(text, uuid) to service_role;
