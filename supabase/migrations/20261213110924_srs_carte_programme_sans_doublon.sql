-- ============================================================================
-- Paquet Programme : la carte est posée seulement si elle n'existe pas
-- ============================================================================
--
-- Question d'accès (tranchée par David le 2026-12-13) :
--   Personne ne lit ni n'écrit rien de plus. La fonction est réservée au
--   serveur (service_role), qui insérait déjà cette carte lui-même
--   (`ensureProgrammeDeckCard`, client service).
--
-- Avant : le serveur insérait la carte à chaque réponse d'un élève. Dès la
-- deuxième réponse sur un même modèle, l'index unique partiel
-- `uq_srs_cards_deck_template` refusait l'insertion : une requête en échec et
-- une ligne d'erreur dans le journal de la base à chaque réponse (mesuré sur un
-- Grand Prix : 13 réponses, 3 insertions, 10 échecs).
-- L'upsert de l'API ne sait pas viser un index partiel (42P10) : d'où une
-- fonction, qui écrit le prédicat de l'index dans `on conflict`.
--
-- SECURITY INVOKER : elle n'a que les droits de son appelant, et seul
-- service_role peut l'appeler. Elle refuse tout paquet qui n'est pas un paquet
-- Programme (auto-géré, non assigné).
--
-- Additive : aucune donnée touchée.
--
-- ROLLBACK (après retour du code à l'insertion directe) :
--   drop function public.srs_ensure_programme_card(uuid, uuid);
-- ============================================================================

create or replace function public.srs_ensure_programme_card(p_deck_id uuid, p_template_id uuid)
returns boolean
language plpgsql
security invoker
set search_path = ''
as $$
declare
	v_inserted integer;
begin
	if p_deck_id is null or p_template_id is null then
		raise exception 'srs_ensure_programme_card: paquet et modele requis'
			using errcode = '22023';
	end if;

	-- Messages sans accent : l'API rend une 500 sans code sur un message accentué.
	if not exists (
		select 1
		from public.srs_decks d
		where d.id = p_deck_id
			and d.is_auto_managed = true
			and d.is_assigned = false
	) then
		raise exception 'srs_ensure_programme_card: ce paquet n''est pas un paquet Programme'
			using errcode = '22023';
	end if;

	insert into public.srs_cards (deck_id, card_type, template_id)
	values (p_deck_id, 'template', p_template_id)
	on conflict (deck_id, template_id)
		where template_id is not null and card_type = 'template'
	do nothing;

	get diagnostics v_inserted = row_count;
	return v_inserted = 1;
end;
$$;

comment on function public.srs_ensure_programme_card(uuid, uuid) is
	'Paquet Programme : pose la carte du modele si elle n''existe pas (vrai = posee, faux = deja la). Refuse un paquet qui n''est pas un paquet Programme. Serveur seul (service_role).';

revoke all on function public.srs_ensure_programme_card(uuid, uuid)
	from public, anon, authenticated;
grant execute on function public.srs_ensure_programme_card(uuid, uuid) to service_role;
