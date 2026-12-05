-- Déclinaisons d'une fiche : pas de « + » en tête (ADR 0050, Q26, PR 2b-2)
-- ========================================================================
--
-- Chantier versions-fiches, PR 2b-2 (éditeur des déclinaisons). Un exercice absent de la
-- principale se numérote d'après le dernier exercice principal qui le précède (« 3+ », Q27). En
-- tête de fiche, il n'en a aucun : il s'écrirait « + », sans numéro. Q26 (validée par David le
-- 2026-12-04) : un geste qui mettrait un « + » en tête est refusé, avec un message. Q29 (validée
-- le 2026-12-04, « je te suis ») : la base refuse, quel que soit le geste (VF013).
--
-- La règle : le PREMIER exercice d'une version (ordre de `worksheet_track_line_labels` : sections
-- par position, exercices sans section en dernier, puis position) est dans la principale. C'est
-- équivalent à « aucune déclinaison ne commence par un « + » » : un exercice hors de la principale
-- est dans une autre déclinaison (VF009), où il serait en tête.
--
-- Gestes regardés, à la fin de la transaction (déclencheurs DIFFÉRÉS : `reorder_worksheet_exercises`
-- passe par des positions provisoires, la règle ne vaut que pour l'état final) :
-- - retirer un exercice de la principale (exclusion ajoutée) ;
-- - déplacer un exercice (position, section), en ajouter un, en supprimer un ;
-- - déplacer une section, en supprimer une.
--
-- Comme VF012 : seuls `anon` et `authenticated` sont gardés (rôle service, migrations, décors de
-- test passent) ; les cascades (fiche, version supprimées) ne laissent aucune ligne à regarder ;
-- la suppression d'un exercice (cascade vers les lignes de toutes les fiches qui le citent) n'est
-- pas refusée.
-- Le filtre est dans le WHEN de chaque déclencheur, pas seulement dans la fonction : un événement
-- différé reste en attente jusqu'à la fin de la transaction, et une migration qui écrirait une
-- ligne puis modifierait la table (`alter table`) dans la même transaction échouerait (« pending
-- trigger events », vu dans tests/integration/versions-exercices.test.ts).
--
-- Accès (validé par David le 2026-12-04) : personne ne gagne de lecture ; l'auteur perd le droit
-- de faire commencer une fiche par un exercice absent de la principale. Aucune donnée en prod ne
-- l'enfreint (0 exclusion au 2026-12-04).
--
-- Additive (deux fonctions, six déclencheurs ; aucune donnée touchée).
--
-- Tests : tests/integration/versions-fiche-declinaisons-tete.test.ts (rollback ci-dessous joué,
-- preuve rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- drop trigger worksheet_exercise_track_exclusions_head on public.worksheet_exercise_track_exclusions;
-- drop trigger worksheet_exercises_head_insert on public.worksheet_exercises;
-- drop trigger worksheet_exercises_head_update on public.worksheet_exercises;
-- drop trigger worksheet_exercises_head_delete on public.worksheet_exercises;
-- drop trigger worksheet_sections_head_update on public.worksheet_sections;
-- drop trigger worksheet_sections_head_delete on public.worksheet_sections;
-- drop function public.worksheet_head_guard();
-- drop function public.worksheet_version_starts_in_main(uuid);
-- ROLLBACK:END

-- ============================================================================
-- 1. LA VERSION COMMENCE-T-ELLE PAR UN EXERCICE DE LA PRINCIPALE ?
-- ============================================================================

-- `true` pour une version vide ou disparue. Appelée par le déclencheur seul (droits du
-- propriétaire : toutes les exclusions sont lues, quelle que soit la RLS de l'appelant).
create function public.worksheet_version_starts_in_main(p_version_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select coalesce((
		select not exists (
			select 1
			from public.worksheet_exercise_track_exclusions x
			join public.worksheet_tracks t on t.id = x.track_id and t.is_main
			where x.worksheet_exercise_id = premiere.id
		)
		from (
			select we.id
			from public.worksheet_exercises we
			left join public.worksheet_sections s
				on s.id = we.section_id and s.worksheet_version_id = we.worksheet_version_id
			where we.worksheet_version_id = p_version_id
			-- Même ordre que `worksheet_track_line_labels`
			order by s.position nulls last, we.position, we.id
			limit 1
		) premiere
	), true);
$$;

comment on function public.worksheet_version_starts_in_main(uuid) is
	'Le premier exercice de la version est dans la principale (ADR 0050, Q26) ; true si vide.';

revoke execute on function public.worksheet_version_starts_in_main(uuid) from public, anon, authenticated;

-- ============================================================================
-- 2. LA GARDE (VF013), EN FIN DE TRANSACTION
-- ============================================================================

-- Une version par déclencheur : celle de la ligne, de la section, ou de la ligne exclue. Une ligne
-- ou une section disparue (cascade) laisse une version sans elle, regardée telle quelle ; une
-- version disparue n'a plus de ligne. Message sans accent (PostgREST, voir
-- reference_postgrest-message-accentue) : la route lit le code.
create function public.worksheet_head_guard()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_row record;
	v_version uuid;
	v_worksheet uuid;
begin
	if tg_op = 'DELETE' then
		v_row := old;
	else
		v_row := new;
	end if;
	-- Le service et les migrations (scripts de contenu, décors) ne sont pas gardés, comme VF012
	if coalesce(auth.role(), '') not in ('anon', 'authenticated') then
		return null;
	end if;
	-- Garde d'appelant, comme VF012 : seuls un prof ou un admin écrivent une ligne (RLS)
	if not public.is_teacher_or_admin() then
		raise exception 'worksheet change refused' using errcode = 'insufficient_privilege';
	end if;
	-- Cascade : exercice supprimé (suppression d'un exercice ou d'un compte) ; sa ligne part de
	-- toutes les fiches qui le citent, celles d'autres comptes comprises : ne pas la refuser
	-- Deux `if` : PL/pgSQL n'évalue pas un `and` dans l'ordre, et `v_row` n'a de
	-- `exercise_id` que pour une ligne de fiche
	if tg_table_name = 'worksheet_exercises' and tg_op = 'DELETE' then
		if not exists (
			select 1 from public.exercises e where e.id = (to_jsonb(v_row) ->> 'exercise_id')::uuid
		) then
			return null;
		end if;
	end if;

	if tg_table_name = 'worksheet_exercise_track_exclusions' then
		select we.worksheet_version_id into v_version
		from public.worksheet_exercises we
		where we.id = v_row.worksheet_exercise_id;
	else
		v_version := v_row.worksheet_version_id;
	end if;
	v_worksheet := v_row.worksheet_id;
	if v_version is null then
		return null;
	end if;

	-- Verrou sur la fiche, comme VF011 et VF012 : deux écritures de la même fiche passent l'une
	-- après l'autre, la seconde regarde l'état laissé par la première
	perform 1 from public.worksheets w where w.id = v_worksheet for no key update;

	if not public.worksheet_version_starts_in_main(v_version) then
		raise exception 'a worksheet must start with an exercise of the main track'
			using errcode = 'VF013';
	end if;
	return null;
end;
$$;

comment on function public.worksheet_head_guard() is
	'Pas de + en tete : le premier exercice d''une version est dans la principale (ADR 0050, Q26, VF013).';

revoke execute on function public.worksheet_head_guard() from public, anon, authenticated;

-- Retirer un exercice de la principale (une exclusion d'une autre déclinaison ne change rien, mais
-- la regarder coûte moins que de lire la déclinaison ici)
create constraint trigger worksheet_exercise_track_exclusions_head
	after insert on public.worksheet_exercise_track_exclusions
	deferrable initially deferred
	for each row
	when (coalesce(auth.role(), '') in ('anon', 'authenticated'))
	execute function public.worksheet_head_guard();

create constraint trigger worksheet_exercises_head_insert
	after insert on public.worksheet_exercises
	deferrable initially deferred
	for each row
	when (coalesce(auth.role(), '') in ('anon', 'authenticated'))
	execute function public.worksheet_head_guard();

create constraint trigger worksheet_exercises_head_update
	after update of position, section_id on public.worksheet_exercises
	deferrable initially deferred
	for each row
	when (
		coalesce(auth.role(), '') in ('anon', 'authenticated')
		and (old.position is distinct from new.position or old.section_id is distinct from new.section_id)
	)
	execute function public.worksheet_head_guard();

create constraint trigger worksheet_exercises_head_delete
	after delete on public.worksheet_exercises
	deferrable initially deferred
	for each row
	when (coalesce(auth.role(), '') in ('anon', 'authenticated'))
	execute function public.worksheet_head_guard();

create constraint trigger worksheet_sections_head_update
	after update of position on public.worksheet_sections
	deferrable initially deferred
	for each row
	when (
		coalesce(auth.role(), '') in ('anon', 'authenticated')
		and old.position is distinct from new.position
	)
	execute function public.worksheet_head_guard();

create constraint trigger worksheet_sections_head_delete
	after delete on public.worksheet_sections
	deferrable initially deferred
	for each row
	when (coalesce(auth.role(), '') in ('anon', 'authenticated'))
	execute function public.worksheet_head_guard();
