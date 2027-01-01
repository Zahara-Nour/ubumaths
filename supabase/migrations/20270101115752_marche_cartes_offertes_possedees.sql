-- =============================================================================
-- Marché : une annonce ou une proposition n'offre que les cartes de son auteur
-- =============================================================================
-- Les routes le vérifient déjà (`validateCardOwnership`) ; la base le vérifie aussi.
-- Ensuite, les cartes offertes ne changent plus (gardes de modification existantes).
--
-- QUI LIT QUOI DE PLUS ? Personne. Aucune donnée n'est modifiée : la garde ne vaut que pour les
-- lignes créées après elle.
--
-- RETOUR ARRIÈRE :
--   drop trigger guard_marketplace_offered_cards_trg on public.marketplace_proposals;
--   drop trigger guard_marketplace_offered_cards_trg on public.marketplace_listings;
--   drop function public.guard_marketplace_offered_cards();
-- =============================================================================

create or replace function public.guard_marketplace_offered_cards()
returns trigger
language plpgsql
set search_path to ''
as $$
declare
	v_cards jsonb;
begin
	-- Le serveur (client service) a déjà vérifié, comme pour les autres gardes du Marché.
	if current_user not in ('authenticated', 'anon') then
		return new;
	end if;

	if coalesce(cardinality(new.offered_card_ids), 0) = 0 then
		return new;
	end if;

	-- La collection de l'APPELANT, jamais celle de l'auteur écrit dans la ligne : au nom d'un
	-- autre, le refus est le même quelle que soit la carte citée.
	select p.vip_cards into v_cards from public.profiles p where p.id = auth.uid();

	if exists (
		select 1
		from unnest(new.offered_card_ids) as offerte(id)
		where offerte.id is null
			or v_cards -> offerte.id is null
			or coalesce(v_cards -> offerte.id ->> 'usedAt', '') <> ''
	) then
		-- Sans accent : PostgREST rend une erreur 500 sans code sur un message accentué.
		raise exception 'Une carte offerte manque dans la collection.'
			using errcode = '42501';
	end if;

	return new;
end;
$$;

comment on function public.guard_marketplace_offered_cards() is
	'Trigger : un élève n''offre au Marché que des cartes de sa collection, non utilisées.';

revoke execute on function public.guard_marketplace_offered_cards() from public, anon, authenticated;

create trigger guard_marketplace_offered_cards_trg
	before insert on public.marketplace_proposals
	for each row execute function public.guard_marketplace_offered_cards();

create trigger guard_marketplace_offered_cards_trg
	before insert on public.marketplace_listings
	for each row execute function public.guard_marketplace_offered_cards();
