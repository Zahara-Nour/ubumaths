-- =============================================================================
-- Fiches entre élèves : lectures bornées (PR 1, ADDITIVE)
-- =============================================================================
-- Règle de David (2026-12-31) : un élève ne lit d'un autre que ce qu'un écran
-- utilise. Cette migration ajoute les lectures bornées et y raccorde la règle de
-- création d'échange et le classement des tournois. Elle ne retire aucun accès.
--
-- QUI LIT QUOI DE PLUS ? Pour les fiches, personne : mêmes élèves que les règles de
-- `profiles`, moins de colonnes. Pour les cartes, le participant d'un échange en
-- négociation lit celles que l'autre lui offre, même si l'amitié a pris fin entre-temps.
--
-- ROLLBACK (non destructif) :
--   1. alter policy marketplace_trades_insert_friend_rules : remettre
--      `EXISTS (SELECT 1 FROM public.profiles p WHERE p.id = partner_id AND p.role = 'student')`
--      à la place d'`is_student_friend(partner_id)` (texte : 20261004190000) ;
--   2. remettre la vue minesweeper_tournament_standings de 20261228060220 ;
--   3. drop function public.get_peer_profiles(uuid[]), public.search_peer_profiles(text),
--      public.get_trade_offered_cards(uuid), public.is_student_friend(uuid),
--      public.tournament_player_name(uuid).
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. La fiche d'un autre : prénom, nom, avatar, rôle
-- -----------------------------------------------------------------------------
create or replace function public.get_peer_profiles(p_user_ids uuid[])
returns table (
	id uuid,
	firstname text,
	lastname text,
	full_name text,
	avatar_url text,
	role public.user_role
)
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	select
		p.id,
		p.firstname,
		case when v.entiere then p.lastname end,
		case when v.entiere then p.full_name end,
		case when v.entiere then p.avatar_url end,
		p.role
	from public.profiles p
	cross join lateral (
		select
			p.id = auth.uid()
			or public.are_classmates(p.id)
			or public.is_friend(p.id)
			-- Sens unique : celui qui REÇOIT la demande lit la fiche du demandeur.
			or public.has_pending_request_from(p.id)
			or (p.role = 'student' and public.is_my_student(p.id))
			or public.is_admin() as entiere
	) v
	where p.id = any (p_user_ids)
		-- Co-participant d'un tournoi : le prénom seul.
		and (v.entiere or public.shares_tournament(p.id));
$$;

comment on function public.get_peer_profiles(uuid[]) is
	'Fiche d''affichage (prénom, nom, avatar, rôle) de soi, d''un camarade actif, d''un ami ou d''un demandeur d''amitié ; co-participant de tournoi : prénom et rôle ; prof : ses élèves ; admin : tous.';

revoke execute on function public.get_peer_profiles(uuid[]) from public, anon;
grant execute on function public.get_peer_profiles(uuid[]) to authenticated, service_role;

-- -----------------------------------------------------------------------------
-- 2. Recherche d'amis : même école ET même niveau, filtrés ici
-- -----------------------------------------------------------------------------
-- Un co-participant de tournoi se trouve par son prénom, seul rendu avec son rôle.
create or replace function public.search_peer_profiles(p_query text)
returns table (
	id uuid,
	firstname text,
	lastname text,
	full_name text,
	avatar_url text,
	role public.user_role
)
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	select f.id, f.firstname, f.lastname, f.full_name, f.avatar_url, f.role
	from public.get_peer_profiles(array(
		select p.id
		from public.profiles me
		join public.profiles p on p.school_id = me.school_id and p.grade = me.grade and p.id <> me.id
		where me.id = auth.uid()
	)) f
	-- Cherché dans ce qui est RENDU : un nom masqué ne se devine pas par la recherche.
	where char_length(btrim(p_query)) between 2 and 100
		and (
			strpos(lower(f.full_name), lower(btrim(p_query))) > 0
			or strpos(lower(f.firstname), lower(btrim(p_query))) > 0
			or strpos(lower(f.lastname), lower(btrim(p_query))) > 0
		)
	order by f.lastname, f.firstname, f.id
	limit 20;
$$;

comment on function public.search_peer_profiles(text) is
	'Recherche d''amis par le nom, bornée à l''école et au niveau de l''appelant, parmi les élèves qu''il peut déjà voir ; ne rend ni l''école ni le niveau.';

revoke execute on function public.search_peer_profiles(text) from public, anon;
grant execute on function public.search_peer_profiles(text) to authenticated, service_role;

-- -----------------------------------------------------------------------------
-- 3. Échange en cours : les cartes que l'AUTRE a mises dans son offre
-- -----------------------------------------------------------------------------
create or replace function public.get_trade_offered_cards(p_trade_id uuid)
returns table (instance_id text, card_id text)
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	with autre as (
		select
			case when t.initiator_id = auth.uid() then t.partner_id else t.initiator_id end as eleve,
			t.current_offer
				-> case when t.initiator_id = auth.uid() then 'from_partner' else 'from_initiator' end
				-> 'cards' as cartes
		from public.marketplace_trades t
		where t.id = p_trade_id
			and t.status = 'negotiating'
			and auth.uid() in (t.initiator_id, t.partner_id)
	)
	select c.instance_id, p.vip_cards -> c.instance_id ->> 'cardId'
	from autre a
	join public.profiles p on p.id = a.eleve
	cross join lateral (
		select distinct e.instance_id
		from jsonb_array_elements_text(
			case when jsonb_typeof(a.cartes) = 'array' then a.cartes else '[]'::jsonb end
		) as e (instance_id)
	) c
	-- La carte est encore à lui, et n'a pas servi.
	where p.vip_cards -> c.instance_id ->> 'cardId' is not null
		and p.vip_cards -> c.instance_id ->> 'usedAt' is null
	order by c.instance_id;
$$;

comment on function public.get_trade_offered_cards(uuid) is
	'Cartes VIP que l''autre participant a mises dans l''offre d''un échange en négociation (instance, modèle) ; vide pour un tiers.';

revoke execute on function public.get_trade_offered_cards(uuid) from public, anon;
grant execute on function public.get_trade_offered_cards(uuid) to authenticated, service_role;

-- -----------------------------------------------------------------------------
-- 4. Création d'un échange : la règle ne lit plus la fiche de l'ami
-- -----------------------------------------------------------------------------
create or replace function public.is_student_friend(p_user_id uuid)
returns boolean
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	select public.is_friend(p_user_id)
		and exists (select 1 from public.profiles p where p.id = p_user_id and p.role = 'student');
$$;

comment on function public.is_student_friend(uuid) is
	'Vrai si p_user_id est un élève ami (amitié acceptée) de l''appelant. Sert à la création d''un échange.';

revoke execute on function public.is_student_friend(uuid) from public, anon;
grant execute on function public.is_student_friend(uuid) to authenticated, service_role;

alter policy marketplace_trades_insert_friend_rules on public.marketplace_trades
	with check (
		initiator_id = (select auth.uid())
		and trade_type = 'friend'
		and status = 'negotiating'
		and listing_id is null
		and proposal_id is null
		and current_offer is null
		and final_trade is null
		and completed_at is null
		and cancelled_at is null
		and validated_at is null
		and confirmation_started_at is null
		and validated_by_initiator is false
		and validated_by_partner is false
		and coalesce(confirmed_by_initiator, false) is false
		and coalesce(confirmed_by_partner, false) is false
		and public.is_student()
		and public.same_school(partner_id)
		-- Amitié acceptée ET compte élève
		and public.is_student_friend(partner_id)
	);

-- -----------------------------------------------------------------------------
-- 5. Classement d'un tournoi : le prénom, sans lire la fiche
-- -----------------------------------------------------------------------------
create or replace function public.tournament_player_name(p_student_id uuid)
returns table (id uuid, firstname text)
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	select p.id, p.firstname
	from public.profiles p
	where p.id = p_student_id
		and (
			public.shares_tournament(p.id)
			or public.are_classmates(p.id)
			or public.is_friend(p.id)
			or public.has_pending_request_from(p.id)
		);
$$;

comment on function public.tournament_player_name(uuid) is
	'Prénom d''un joueur de tournoi, pour un co-participant, un camarade actif, un ami ou le destinataire de sa demande d''amitié.';

revoke execute on function public.tournament_player_name(uuid) from public, anon;
grant execute on function public.tournament_player_name(uuid) to authenticated, service_role;

-- ⚠️ La jointure directe sur `profiles` reste : elle sert le prof, l'admin, l'élève
-- pour sa propre ligne, et surtout `finalize_tournament` et
-- `redistribute_tournament_rewards`, qui lisent cette vue sans élève connecté. Sans elle,
-- plus aucune récompense ne serait distribuée.
create or replace view public.minesweeper_tournament_standings with (security_invoker = on) as
with ranked_games as (
	select
		g.tournament_id,
		g.student_id,
		g.score,
		g.grid_3bv,
		g.time_seconds,
		row_number() over (
			partition by g.tournament_id, g.student_id order by g.score desc nulls last
		) as rank_in_student
	from public.minesweeper_tournament_games g
	where g.status = 'won'::text
), top_games as (
	select rg.tournament_id, rg.student_id, rg.score, rg.grid_3bv, rg.time_seconds
	from ranked_games rg
	join public.minesweeper_tournaments t on t.id = rg.tournament_id
	where rg.rank_in_student <= t.top_x_games and rg.score is not null
), aggregated as (
	select
		top_games.tournament_id,
		top_games.student_id,
		count(*) as games_won,
		avg(top_games.score) as average_score,
		avg(top_games.grid_3bv::numeric / greatest(1, top_games.time_seconds)::numeric) as average_3bvs
	from top_games
	group by top_games.tournament_id, top_games.student_id
)
select
	a.tournament_id,
	a.student_id,
	coalesce(p.firstname, n.firstname) as firstname,
	case when (select public.is_teacher_or_admin()) then p.lastname end as lastname,
	a.games_won::integer as games_won,
	round(a.average_score, 1) as average_score,
	round(a.average_3bvs, 3) as average_3bvs,
	(row_number() over (partition by a.tournament_id order by a.average_score desc))::integer as "position"
from aggregated a
left join public.profiles p on p.id = a.student_id
left join lateral public.tournament_player_name(a.student_id) n on p.id is null
where coalesce(p.id, n.id) is not null;
