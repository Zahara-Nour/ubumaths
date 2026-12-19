-- =============================================================================
-- Travaux d'une séance : écriture vérifiée (L192)
-- =============================================================================
--
-- Les raccourcis « Ajouter au cahier de texte » (fiches, séries, contrôles,
-- exercices, Blocs, Python, constructions) lisent la liste des travaux de la
-- séance, y ajoutent une ligne, puis réécrivent toute la liste. Deux ajouts
-- lancés en même temps sur la même séance lisent la même liste : le second
-- réécrit la liste sans la ligne du premier, qui disparaît sans erreur.
--
-- `set_journal_entry_homework_checked` reçoit, en plus de la liste, les
-- identifiants des lignes LUES avant l'écriture. Sous un verrou propre à la
-- séance (verrou consultatif de transaction), elle compare ces identifiants
-- aux lignes présentes :
--   * mêmes lignes → écrit, par `set_journal_entry_homework` (inchangée) ;
--   * lignes différentes → refus `40001`, rien d'écrit : le serveur relit et
--     recommence.
--
-- Accès : personne ne gagne de lecture ni d'écriture. SECURITY INVOKER (la RLS
-- s'applique comme dans `set_journal_entry_homework`), réservée au professeur et
-- à l'admin, la comparaison ne voit que les lignes que l'appelant lit déjà.
--
-- Additive : `set_journal_entry_homework` reste telle quelle (l'éditeur de la
-- séance s'en sert).
--
-- Rollback :
--   drop function if exists public.set_journal_entry_homework_checked(uuid, jsonb, uuid[]);
-- =============================================================================

create or replace function public.set_journal_entry_homework_checked(
	p_entry_id uuid,
	p_items jsonb,
	p_expected_ids uuid[]
)
returns setof public.journal_entry_homework
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_current uuid[];
	v_expected uuid[];
begin
	if not public.is_teacher_or_admin() then
		raise exception 'Reserve au professeur'
			using errcode = '42501';
	end if;

	if p_expected_ids is null or cardinality(p_expected_ids) > 50 then
		raise exception 'Lignes lues manquantes ou trop nombreuses'
			using errcode = '22023';
	end if;

	-- Un écrivain vérifié à la fois par séance, jusqu'à la fin de la transaction :
	-- le second attend que le premier ait écrit, puis voit sa ligne.
	perform pg_advisory_xact_lock(hashtextextended('journal_entry_homework:' || p_entry_id::text, 0));

	select coalesce(array_agg(h.id order by h.id), '{}'::uuid[]) into v_current
	from public.journal_entry_homework h
	where h.entry_id = p_entry_id;

	select coalesce(array_agg(distinct e order by e), '{}'::uuid[]) into v_expected
	from unnest(p_expected_ids) e;

	-- Messages sans accent : PostgREST rend un message accentué en 500 sans code.
	if v_current is distinct from v_expected then
		raise exception 'Liste des travaux changee entre-temps'
			using errcode = '40001';
	end if;

	return query
	select * from public.set_journal_entry_homework(p_entry_id, p_items);
end;
$$;

comment on function public.set_journal_entry_homework_checked(uuid, jsonb, uuid[]) is
	'Comme set_journal_entry_homework, mais refuse (40001, rien d''écrit) si les lignes de la séance ne sont plus celles lues (p_expected_ids) : deux ajouts simultanés ne s''effacent plus (L192). Verrou consultatif par séance. SECURITY INVOKER, professeur ou admin.';

revoke all on function public.set_journal_entry_homework_checked(uuid, jsonb, uuid[]) from public, anon;
grant execute on function public.set_journal_entry_homework_checked(uuid, jsonb, uuid[]) to authenticated;

-- -----------------------------------------------------------------------------
-- Séance créée par un raccourci qui échoue : effacée seulement si elle est vide
-- -----------------------------------------------------------------------------
-- Un autre raccourci a pu y écrire sa ligne entre-temps ; l'effacer emporterait
-- cette ligne (cascade). Même verrou que l'écriture vérifiée : le test « vide »
-- et l'effacement ne laissent passer aucune écriture entre eux. Rend vrai si la
-- séance est effacée. SECURITY INVOKER : la policy DELETE de la séance s'applique.
--
-- Rollback :
--   drop function if exists public.delete_journal_entry_if_empty(uuid);
create or replace function public.delete_journal_entry_if_empty(p_entry_id uuid)
returns boolean
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	if not public.is_teacher_or_admin() then
		raise exception 'Reserve au professeur'
			using errcode = '42501';
	end if;

	perform pg_advisory_xact_lock(hashtextextended('journal_entry_homework:' || p_entry_id::text, 0));

	delete from public.class_journal_entries e
	where e.id = p_entry_id
		and not exists (
			select 1 from public.journal_entry_homework h where h.entry_id = p_entry_id
		);
	return found;
end;
$$;

comment on function public.delete_journal_entry_if_empty(uuid) is
	'Efface la séance seulement si elle ne porte aucun travail, sous le verrou de set_journal_entry_homework_checked (L192). SECURITY INVOKER, professeur ou admin.';

revoke all on function public.delete_journal_entry_if_empty(uuid) from public, anon;
grant execute on function public.delete_journal_entry_if_empty(uuid) to authenticated;
