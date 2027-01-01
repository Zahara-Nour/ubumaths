-- =============================================================================
-- Écriture directe : en son nom, et dans son école
-- =============================================================================
-- 1. Une annonce du Marché se publie dans l'école de son auteur.
-- 2. Sur chaque table gardée par `guard_read_only_author`, une ligne écrite en direct au nom d'un
--    autre est refusée AVANT elle, toujours par le même message. Les règles RLS la refusaient déjà.
--
-- QUI LIT QUOI DE PLUS ? Personne. QUI NE PEUT PLUS ÉCRIRE ? Personne qui le pouvait à l'écran : les
-- routes posent déjà l'école et l'auteur. Aucune donnée n'est modifiée.
--
-- RETOUR ARRIÈRE :
--   alter policy marketplace_listings_insert_student on public.marketplace_listings with check (
--     creator_id = auth.uid() and exists (
--       select 1 from public.profiles p where p.id = auth.uid() and p.role = 'student'));
--   drop trigger guard_author_is_caller_trg on public.marketplace_chat_messages;
--   drop trigger guard_author_is_caller_trg on public.marketplace_listings;
--   drop trigger guard_author_is_caller_trg on public.marketplace_proposals;
--   drop trigger guard_author_is_caller_trg on public.marketplace_trade_offers;
--   drop trigger guard_author_is_caller_trg on public.marketplace_trades;
--   drop trigger guard_author_is_caller_trg on public.message_attachments;
--   drop trigger guard_author_is_caller_trg on public.message_attachments_v2;
--   drop trigger guard_author_is_caller_trg on public.message_reactions;
--   drop trigger guard_author_is_caller_trg on public.messages;
--   drop trigger guard_author_is_caller_trg on public.minesweeper_games;
--   drop trigger guard_author_is_caller_trg on public.minesweeper_multiplayer_game_state;
--   drop trigger guard_author_is_caller_trg on public.minesweeper_multiplayer_queue;
--   drop trigger guard_author_is_caller_trg on public.minesweeper_tournament_games;
--   drop trigger guard_author_is_caller_trg on public.private_messages;
--   drop function public.guard_author_is_caller();
-- =============================================================================

alter policy marketplace_listings_insert_student on public.marketplace_listings
	with check (
		creator_id = auth.uid()
		and school_id = public.my_school()
		and exists (
			select 1 from public.profiles p where p.id = auth.uid() and p.role = 'student'
		)
	);

-- SECURITY INVOKER, à dessein : `current_user` distingue l'écriture directe d'une fonction du
-- serveur, qui peut écrire pour deux élèves (partie multijoueur) et garde ses propres contrôles.
create or replace function public.guard_author_is_caller()
returns trigger
language plpgsql
set search_path to ''
as $$
declare
	v_row jsonb := to_jsonb(new);
	v_author uuid;
begin
	if current_user not in ('authenticated', 'anon') then
		return new;
	end if;

	-- Une colonne mal nommée ne doit pas ouvrir la garde en silence.
	if not v_row ? tg_argv[0] then
		raise exception 'guard_author_is_caller: no column % on %', tg_argv[0], tg_table_name;
	end if;

	v_author := (v_row ->> tg_argv[0])::uuid;
	if (v_author is not null and v_author is distinct from auth.uid())
		-- Un échange nomme un second élève : un ami de la même école, comme l'exige sa règle RLS.
		or (
			tg_table_name = 'marketplace_trades'
			and (public.is_student_friend((v_row ->> 'partner_id')::uuid)
				and public.same_school((v_row ->> 'partner_id')::uuid)) is not true
		)
	then
		-- Sans accent : PostgREST rend une erreur 500 sans code sur un message accentué.
		raise exception 'Ecriture interdite pour ce compte.' using errcode = '42501';
	end if;

	return new;
end;
$$;

comment on function public.guard_author_is_caller() is
	'Trigger : une ligne écrite en direct porte l''appelant pour auteur ; même refus dans tous les cas, avant la garde de lecture seule.';

revoke execute on function public.guard_author_is_caller() from public, anon, authenticated;

-- Le nom compte : les triggers BEFORE s'exécutent par ordre alphabétique, celui-ci avant
-- `guard_read_only_author_trg`.
create trigger guard_author_is_caller_trg before insert on public.marketplace_chat_messages
	for each row execute function public.guard_author_is_caller('sender_id');

create trigger guard_author_is_caller_trg before insert on public.marketplace_listings
	for each row execute function public.guard_author_is_caller('creator_id');

create trigger guard_author_is_caller_trg before insert on public.marketplace_proposals
	for each row execute function public.guard_author_is_caller('proposer_id');

create trigger guard_author_is_caller_trg before insert on public.marketplace_trade_offers
	for each row execute function public.guard_author_is_caller('offered_by');

create trigger guard_author_is_caller_trg before insert on public.marketplace_trades
	for each row execute function public.guard_author_is_caller('initiator_id');

create trigger guard_author_is_caller_trg before insert on public.message_attachments
	for each row execute function public.guard_author_is_caller('uploaded_by');

create trigger guard_author_is_caller_trg before insert on public.message_attachments_v2
	for each row execute function public.guard_author_is_caller('uploaded_by');

create trigger guard_author_is_caller_trg before insert on public.message_reactions
	for each row execute function public.guard_author_is_caller('user_id');

create trigger guard_author_is_caller_trg before insert on public.messages
	for each row execute function public.guard_author_is_caller('sender_id');

create trigger guard_author_is_caller_trg before insert on public.minesweeper_games
	for each row execute function public.guard_author_is_caller('student_id');

create trigger guard_author_is_caller_trg before insert on public.minesweeper_multiplayer_game_state
	for each row execute function public.guard_author_is_caller('player_id');

create trigger guard_author_is_caller_trg before insert on public.minesweeper_multiplayer_queue
	for each row execute function public.guard_author_is_caller('student_id');

create trigger guard_author_is_caller_trg before insert on public.minesweeper_tournament_games
	for each row execute function public.guard_author_is_caller('student_id');

create trigger guard_author_is_caller_trg before insert on public.private_messages
	for each row execute function public.guard_author_is_caller('sender_id');
