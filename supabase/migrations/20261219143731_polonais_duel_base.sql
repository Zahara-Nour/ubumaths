-- =============================================================================
-- Le Polonais masqué : la base du duel par lien (lot 3a du chantier `qui-est-ce`)
-- =============================================================================
--
-- Deux élèves d'une même école jouent l'un contre l'autre : chacun a un Polonais
-- (une carte secrète de la grille commune) et doit démasquer celui de l'autre
-- par des questions fermées. Décisions de David du 2026-12-19 :
-- docs/wip/qui-est-ce-progress.md (D2, D8, D12 à D19).
--
-- ── QUESTION D'ACCÈS (D8, D16, D18, tranchées par David le 2026-12-19) ───────
--   « Chaque joueur voit la grille, les questions, les réponses, ses cartes
--   passées à la trappe et SON Polonais. Il ne voit jamais celui de l'autre,
--   même en lisant la base : seul le serveur le lit. Un élève ne voit que les
--   parties où il joue, et n'en rejoint une que si elle vient de son école. Le
--   prof voit toutes les parties de ses élèves, l'admin voit tout ; le prof ne
--   voit les Polonais qu'une fois la partie finie (par le serveur). »
--   Traduit en droits (tout est NEUF : personne ne perd rien) :
--   · `polonais_duels` (la partie) : lue par ses deux joueurs, le prof, l'admin.
--   · `polonais_duel_players` (un joueur et sa trappe) : chaque joueur lit SA
--     seule ligne ; le prof et l'admin lisent tout.
--   · `polonais_duel_secrets` (les Polonais) : service_role SEUL (RLS sans
--     policy, droits révoqués), prof et admin compris. L'API rend à chacun le
--     sien, et les deux à la fin.
--   · ÉCRITURES : AUCUNE par un client. Créer, rejoindre, jouer, passer à la
--     trappe, abandonner passent par le serveur (service_role), qui fait jouer
--     l'arbitre de src/lib/games/polonais-masque/referee.ts.
--   · Le prénom de l'adversaire vient de l'API, rien d'autre.
--
-- ── GARDE D'INSCRIPTION (trigger, avant insertion d'un joueur) ──────────────
--   Même pour le serveur, une ligne de joueur n'entre que si :
--   · le compte est un ÉLÈVE (`polonais_not_student`) ;
--   · de l'école de la partie, non nulle (`polonais_other_school`, ADR 0002) ;
--   · la partie attend son second joueur et l'invitation n'a pas expiré
--     (`polonais_invitation_closed`) ;
--   · le créateur n'a pas déjà une invitation ouverte (`polonais_one_invitation`,
--     D13), et ni l'élève ni, quand il rejoint, le créateur n'ont déjà 3 parties
--     en cours (`polonais_too_many_duels`, D13). Avant de compter, leurs parties
--     sans coup depuis 5 minutes sont terminées (D12). Verrou consultatif par
--     élève, pris dans l'ordre des identifiants.
--   L'arrivée du joueur 1 démarre la partie dans la même transaction
--   (`polonais_duel_start_on_join`). Élève, partie, place et école ne changent
--   plus ensuite (`polonais_duel_identity_frozen`, même pour le serveur).
--   Messages sans accent : PostgREST rend le code à coup sûr.
--
-- ── DÉLAI DE 5 MINUTES (D12) ─────────────────────────────────────────────────
--   Si celui qui doit jouer (le questionneur, ou l'autre pendant la phase de
--   réponse) ne joue pas pendant 5 minutes, il perd. Pas de tâche de fond :
--   `polonais_duels_settle(ids)` le constate quand le serveur relit la partie,
--   la garde et la purge l'appellent aussi. finished_at = dernier coup + 5 min.
--
-- ── CANAL TEMPS RÉEL ─────────────────────────────────────────────────────────
--   Canal PRIVÉ `polonais:<duel_id>`. RECEVOIR : les deux joueurs. DIFFUSER :
--   personne (aucune policy INSERT) ; le serveur diffuse en service_role un
--   numéro de version, rien d'autre ; la page relit alors la partie par l'API.
--   Préfixes existants `chat-`, `trade:`, `grand-prix:`, `czar:` : aucun n'est
--   préfixe d'un autre (les policies permissives se combinent en OU).
--   LIMITE CONNUE (comme les autres canaux) : la policy n'est vérifiée qu'à la
--   jonction et au rafraîchissement du JWT.
--
-- ── EFFACEMENT (D15) ─────────────────────────────────────────────────────────
--   `polonais_duels_purge()` (service_role, appelée la nuit, lot 3b) efface les
--   parties finies depuis 30 jours et les invitations expirées. RGPD : un élève
--   effacé emporte sa ligne de joueur (CASCADE) ; une école, ses parties.
--
-- ── ROLLBACK (une transaction ; efface toutes les parties) ───────────────────
--   begin;
--   drop policy if exists "polonais_realtime_receive" on realtime.messages;
--   drop function if exists public.polonais_duels_purge();
--   drop trigger if exists polonais_duel_identity_frozen on public.polonais_duels;
--   drop trigger if exists polonais_duel_identity_frozen on public.polonais_duel_players;
--   drop function if exists public.polonais_duel_identity_frozen();
--   drop trigger if exists polonais_duel_start_on_join on public.polonais_duel_players;
--   drop function if exists public.polonais_duel_start_on_join();
--   drop trigger if exists polonais_duel_player_guard on public.polonais_duel_players;
--   drop function if exists public.polonais_duel_player_guard();
--   drop function if exists public.polonais_duels_settle(uuid[]);
--   drop table if exists public.polonais_duel_secrets;
--   drop table if exists public.polonais_duel_players;
--   drop table if exists public.polonais_duels;
--   commit;
--
-- Tests : tests/integration/polonais-duel-base.test.ts
-- =============================================================================

-- ============================================================================
-- 1. La partie
-- ============================================================================

create table public.polonais_duels (
	id uuid primary key default gen_random_uuid(),
	-- École du créateur : seule une élève ou un élève de cette école rejoint
	school_id uuid not null references public.schools(id) on delete cascade,
	pack text not null default 'integers_2_99',
	-- 24 cartes distinctes, communes aux deux joueurs
	grid smallint[] not null,
	-- waiting : invitation ouverte ; playing : en cours ; finished : finie
	status text not null default 'waiting',
	-- Joueur qui pose la question (0 = le créateur, qui commence)
	turn smallint not null default 0,
	phase text not null default 'asking',
	-- Question posée, en attente de la réponse de l'autre (phase answering seule)
	pending_question jsonb,
	-- Questions et réponses (posée par, question, réponse donnée, vraie réponse)
	exchanges jsonb not null default '[]'::jsonb,
	winner smallint,
	-- found : Polonais démasqué ; wrong_guess : devinette fausse ;
	-- timeout : 5 min sans jouer (D12) ; resigned : abandon
	end_reason text,
	-- Incrémentée à chaque coup : deux coups simultanés, le second est refusé
	version integer not null default 0,
	created_at timestamptz not null default now(),
	-- Fin de l'invitation (D13 : 1 heure)
	expires_at timestamptz not null default now() + interval '1 hour',
	started_at timestamptz,
	-- Dernier coup ; départ du délai de 5 minutes (D12)
	last_move_at timestamptz,
	finished_at timestamptz,
	constraint polonais_duels_pack_check check (pack in ('integers_2_99')),
	constraint polonais_duels_grid_check check (cardinality(grid) = 24),
	constraint polonais_duels_status_check check (status in ('waiting', 'playing', 'finished')),
	constraint polonais_duels_turn_check check (turn in (0, 1)),
	constraint polonais_duels_phase_check check (
		phase in ('asking', 'answering', 'trapping', 'finished')
	),
	constraint polonais_duels_exchanges_check check (jsonb_typeof(exchanges) = 'array'),
	constraint polonais_duels_pending_check check (
		(phase = 'answering') = (pending_question is not null)
		and (pending_question is null or jsonb_typeof(pending_question) = 'object')
	),
	constraint polonais_duels_winner_check check (winner is null or winner in (0, 1)),
	constraint polonais_duels_end_reason_values_check check (
		end_reason is null or end_reason in ('found', 'wrong_guess', 'timeout', 'resigned')
	),
	constraint polonais_duels_version_check check (version >= 0),
	-- En attente : ni départ, ni coup ; ensuite : les deux
	constraint polonais_duels_started_check check (
		(status = 'waiting') = (started_at is null)
		and (started_at is null) = (last_move_at is null)
	),
	-- Finie ⇔ phase finie ⇔ gagnant, raison et date
	constraint polonais_duels_finished_check check (
		(status = 'finished') = (phase = 'finished')
		and (status = 'finished') = (winner is not null)
		and (status = 'finished') = (end_reason is not null)
		and (status = 'finished') = (finished_at is not null)
	),
	constraint polonais_duels_dates_order_check check (
		expires_at > created_at
		and (finished_at is null or finished_at >= started_at)
	)
);

comment on table public.polonais_duels is
	'Le Polonais masqué : duel par lien entre deux élèves d''une même école (chantier qui-est-ce, D8). Lue par ses deux joueurs, le prof et l''admin ; écrite par le serveur seul. Les Polonais sont dans polonais_duel_secrets.';
comment on column public.polonais_duels.expires_at is
	'Fin de l''invitation (1 h, D13). Au-delà, plus personne ne rejoint et la purge l''efface.';
comment on column public.polonais_duels.last_move_at is
	'Dernier coup. Sans coup pendant 5 min, celui qui doit jouer perd (polonais_duels_settle, D12).';

create index idx_polonais_duels_school on public.polonais_duels (school_id);
-- Délai de 5 minutes et purge
create index idx_polonais_duels_status on public.polonais_duels (status, last_move_at);
create index idx_polonais_duels_finished_at on public.polonais_duels (finished_at)
	where finished_at is not null;

-- ============================================================================
-- 2. Les joueurs et leur trappe
-- ============================================================================

create table public.polonais_duel_players (
	duel_id uuid not null references public.polonais_duels(id) on delete cascade,
	-- 0 = le créateur, 1 = celui qui a ouvert le lien
	player smallint not null,
	student_id uuid not null references public.profiles(id) on delete cascade,
	-- Cartes passées à la trappe : [{ card, afterExchange }] (bilan de fin, D4)
	trap jsonb not null default '[]'::jsonb,
	joined_at timestamptz not null default now(),
	primary key (duel_id, player),
	constraint polonais_duel_players_student_unique unique (duel_id, student_id),
	constraint polonais_duel_players_player_check check (player in (0, 1)),
	constraint polonais_duel_players_trap_check check (jsonb_typeof(trap) = 'array')
);

comment on table public.polonais_duel_players is
	'Le Polonais masqué : les deux joueurs d''un duel et leur trappe. Un joueur ne lit QUE sa ligne (D8) ; le prof et l''admin lisent tout. Écrite par le serveur seul, sous la garde polonais_duel_player_guard.';

create index idx_polonais_duel_players_student on public.polonais_duel_players (student_id);

-- ============================================================================
-- 3. Les Polonais — service_role SEUL
-- ============================================================================

create table public.polonais_duel_secrets (
	duel_id uuid not null references public.polonais_duels(id) on delete cascade,
	player smallint not null,
	card smallint not null,
	primary key (duel_id, player),
	constraint polonais_duel_secrets_player_check check (player in (0, 1))
);

comment on table public.polonais_duel_secrets is
	'Le Polonais masqué : la carte secrète de chaque joueur. service_role SEULEMENT, prof et admin compris (D8, D16) : l''API rend à chacun la sienne, et les deux une fois la partie finie.';

-- ============================================================================
-- 4. Droits et lectures
-- ============================================================================

alter table public.polonais_duels enable row level security;
alter table public.polonais_duel_players enable row level security;
alter table public.polonais_duel_secrets enable row level security;

revoke all on public.polonais_duels from public, anon, authenticated;
revoke all on public.polonais_duel_players from public, anon, authenticated;
revoke all on public.polonais_duel_secrets from public, anon, authenticated;
grant select on public.polonais_duels to authenticated;
grant select on public.polonais_duel_players to authenticated;
grant all on public.polonais_duels to service_role;
grant all on public.polonais_duel_players to service_role;
grant all on public.polonais_duel_secrets to service_role;

-- PAS DE RÉCURSION : la policy des joueurs ne lit aucune autre table du duel ;
-- celle des parties lit les joueurs.

create policy "polonais_duel_players_select_self" on public.polonais_duel_players
	for select to authenticated
	using (student_id = (select auth.uid()));

create policy "polonais_duel_players_select_teacher_admin" on public.polonais_duel_players
	for select to authenticated
	using ((select public.is_teacher_or_admin()));

-- La sous-requête passe par la RLS de l'appelant : un élève n'y voit que sa
-- ligne, ce qui suffit.
create policy "polonais_duels_select_player" on public.polonais_duels
	for select to authenticated
	using (
		exists (
			select 1 from public.polonais_duel_players p
			where p.duel_id = polonais_duels.id
				and p.student_id = (select auth.uid())
		)
	);

create policy "polonais_duels_select_teacher_admin" on public.polonais_duels
	for select to authenticated
	using ((select public.is_teacher_or_admin()));

-- ============================================================================
-- 5. Délai de 5 minutes (D12)
-- ============================================================================
--   Perd celui qui doit jouer : l'autre que le questionneur pendant la phase de
--   réponse, le questionneur sinon. Rend le nombre de parties terminées.

create function public.polonais_duels_settle(p_duel_ids uuid[])
returns integer
language plpgsql
set search_path = ''
as $$
declare
	v_count integer;
begin
	-- Verrous pris dans l'ordre des identifiants : deux appels concurrents ne
	-- s'attendent pas l'un l'autre en croix.
	perform 1 from public.polonais_duels d
	where d.id = any (p_duel_ids)
		and d.status = 'playing'
		and d.last_move_at + interval '5 minutes' < clock_timestamp()
	order by d.id
	for update;

	update public.polonais_duels d
	set status = 'finished',
		phase = 'finished',
		pending_question = null,
		winner = case when d.phase = 'answering' then d.turn else 1 - d.turn end,
		end_reason = 'timeout',
		finished_at = d.last_move_at + interval '5 minutes',
		version = d.version + 1
	where d.id = any (p_duel_ids)
		and d.status = 'playing'
		and d.last_move_at + interval '5 minutes' < clock_timestamp();
	get diagnostics v_count = row_count;
	return v_count;
end;
$$;

comment on function public.polonais_duels_settle(uuid[]) is
	'Le Polonais masqué (D12) : termine les parties données sans coup depuis 5 minutes ; celui qui devait jouer perd. service_role seul.';

revoke all on function public.polonais_duels_settle(uuid[]) from public, anon, authenticated;
grant execute on function public.polonais_duels_settle(uuid[]) to service_role;

-- ============================================================================
-- 6. Garde d'inscription d'un joueur
-- ============================================================================

create function public.polonais_duel_player_guard()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
	v_duel public.polonais_duels%rowtype;
	v_role text;
	v_school uuid;
	v_creator uuid;
	v_counted uuid[];
	v_student uuid;
	v_mine uuid[];
begin
	select * into v_duel from public.polonais_duels d where d.id = new.duel_id for update;
	-- Partie absente ou fermée : un seul message (l'API ne dit pas si elle existe)
	if not found or v_duel.status <> 'waiting' or v_duel.expires_at <= clock_timestamp() then
		raise exception 'polonais_invitation_closed' using errcode = '23514';
	end if;

	select p.role::text, p.school_id into v_role, v_school
	from public.profiles p where p.id = new.student_id;
	if v_role is distinct from 'student' then
		raise exception 'polonais_not_student' using errcode = '23514';
	end if;
	if v_school is null or v_school is distinct from v_duel.school_id then
		raise exception 'polonais_other_school' using errcode = '23514';
	end if;

	if new.player = 1 then
		select p.student_id into v_creator
		from public.polonais_duel_players p where p.duel_id = new.duel_id and p.player = 0;
		if v_creator is null then
			raise exception 'polonais_invitation_closed' using errcode = '23514';
		end if;
		-- Rejoindre démarre la partie : le créateur compte aussi (D13)
		v_counted := array[new.student_id, v_creator];
	else
		v_counted := array[new.student_id];
	end if;

	-- Verrous consultatifs par élève, dans l'ordre : pas d'attente en croix
	for v_student in select unnest(v_counted) order by 1 loop
		perform pg_advisory_xact_lock(hashtextextended('polonais:' || v_student::text, 0));
	end loop;

	-- Une seule invitation ouverte à la fois (D13)
	if new.player = 0 and exists (
		select 1 from public.polonais_duels d
		join public.polonais_duel_players p on p.duel_id = d.id and p.player = 0
		where p.student_id = new.student_id
			and d.status = 'waiting'
			and d.expires_at > clock_timestamp()
	) then
		raise exception 'polonais_one_invitation' using errcode = '23P01';
	end if;

	-- Au plus 3 parties en cours, pour chacun des élèves comptés (D13) ; les
	-- parties sans coup depuis 5 minutes sont d'abord terminées (D12).
	foreach v_student in array v_counted loop
		select coalesce(array_agg(p.duel_id), '{}') into v_mine
		from public.polonais_duel_players p where p.student_id = v_student;
		perform public.polonais_duels_settle(v_mine);
		if (
			select count(*) from public.polonais_duels d
			where d.id = any (v_mine) and d.status = 'playing'
		) >= 3 then
			raise exception 'polonais_too_many_duels' using errcode = '23P01';
		end if;
	end loop;

	return new;
end;
$$;

comment on function public.polonais_duel_player_guard() is
	'Le Polonais masqué : un joueur n''entre que s''il est élève, de l''école de la partie (ADR 0002), dans une invitation ouverte (et, pour le joueur 1, dont le créateur est là), sans autre invitation ouverte s''il crée, et si ni lui ni, quand il rejoint, le créateur n''ont déjà 3 parties en cours (D13).';

revoke all on function public.polonais_duel_player_guard() from public, anon, authenticated;

create trigger polonais_duel_player_guard
	before insert on public.polonais_duel_players
	for each row execute function public.polonais_duel_player_guard();

-- Rejoindre démarre la partie, dans la même transaction : jamais de partie à
-- deux joueurs encore « en attente », que la limite de 3 ne compterait pas.
create function public.polonais_duel_start_on_join()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if new.player = 1 then
		update public.polonais_duels
		set status = 'playing',
			started_at = clock_timestamp(),
			last_move_at = clock_timestamp(),
			version = version + 1
		where id = new.duel_id and status = 'waiting';
	end if;
	return null;
end;
$$;

comment on function public.polonais_duel_start_on_join() is
	'Le Polonais masqué : l''arrivée du joueur 1 fait passer la partie « en cours » dans la même transaction (D13 tenue même en cas d''invitations rejointes en même temps).';

revoke all on function public.polonais_duel_start_on_join() from public, anon, authenticated;

create trigger polonais_duel_start_on_join
	after insert on public.polonais_duel_players
	for each row execute function public.polonais_duel_start_on_join();

-- Qui joue, dans quelle partie, de quelle école : fixé une fois pour toutes.
-- La garde ne regarde que l'insertion ; même le serveur ne contourne pas
-- l'école par une mise à jour.
create function public.polonais_duel_identity_frozen()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if tg_table_name = 'polonais_duel_players' then
		if new.duel_id is distinct from old.duel_id
			or new.player is distinct from old.player
			or new.student_id is distinct from old.student_id then
			raise exception 'polonais_identity_frozen' using errcode = '23514';
		end if;
	elsif new.school_id is distinct from old.school_id then
		raise exception 'polonais_identity_frozen' using errcode = '23514';
	end if;
	return new;
end;
$$;

comment on function public.polonais_duel_identity_frozen() is
	'Le Polonais masqué : une ligne de joueur ne change ni de partie, ni de place, ni d''élève ; une partie ne change pas d''école.';

revoke all on function public.polonais_duel_identity_frozen() from public, anon, authenticated;

create trigger polonais_duel_identity_frozen
	before update on public.polonais_duel_players
	for each row execute function public.polonais_duel_identity_frozen();

create trigger polonais_duel_identity_frozen
	before update on public.polonais_duels
	for each row execute function public.polonais_duel_identity_frozen();

-- ============================================================================
-- 7. Effacement (D15)
-- ============================================================================

create function public.polonais_duels_purge()
returns integer
language plpgsql
set search_path = ''
as $$
declare
	v_ids uuid[];
	v_count integer;
begin
	select coalesce(array_agg(d.id), '{}') into v_ids
	from public.polonais_duels d where d.status = 'playing';
	perform public.polonais_duels_settle(v_ids);

	delete from public.polonais_duels d
	where (d.status = 'finished' and d.finished_at < clock_timestamp() - interval '30 days')
		or (d.status = 'waiting' and d.expires_at <= clock_timestamp());
	get diagnostics v_count = row_count;
	return v_count;
end;
$$;

comment on function public.polonais_duels_purge() is
	'Le Polonais masqué (D15) : termine les parties sans coup depuis 5 min, puis efface les parties finies depuis 30 jours et les invitations expirées (joueurs et Polonais par CASCADE). service_role seul ; appelée la nuit.';

revoke all on function public.polonais_duels_purge() from public, anon, authenticated;
grant execute on function public.polonais_duels_purge() to service_role;

-- ============================================================================
-- 8. Canal privé `polonais:<duel_id>` : recevoir seulement
-- ============================================================================
--   Comparaison TEXTE ('polonais:' || id::text = topic) : un topic mal formé ne
--   correspond à rien. AUCUNE policy INSERT : seul le serveur diffuse.

create policy "polonais_realtime_receive"
on realtime.messages
for select
to authenticated
using (
	realtime.messages.extension = 'broadcast'
	and exists (
		select 1 from public.polonais_duel_players p
		where 'polonais:' || p.duel_id::text = (select realtime.topic())
			and p.student_id = (select auth.uid())
	)
);

comment on policy "polonais_realtime_receive" on realtime.messages is
	'Le Polonais masqué : les deux joueurs d''un duel reçoivent les annonces du serveur sur le canal privé polonais:<duel_id>. Personne n''y diffuse (pas de policy INSERT).';
