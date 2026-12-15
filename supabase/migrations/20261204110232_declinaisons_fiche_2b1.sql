-- Déclinaisons d'une fiche : exclusions figées, numéros d'une déclinaison (ADR 0050, PR 2b-1)
-- ===========================================================================================
--
-- Chantier versions-fiches, PR 2b-1, plan validé par David le 2026-12-04 (Q19, Q22).
--
-- Q19 : réserver un exercice à une déclinaison change la composition d'une version. Comme le reste
-- du contenu, cela ne se fait que dans un brouillon ou dans une version en préparation. Jusqu'ici la
-- règle n'était tenue que par les routes ; une écriture directe (PostgREST) de l'auteur pouvait
-- ajouter ou retirer une exclusion d'une version prête déjà distribuée, et changer ce que lisent
-- ses élèves. La base refuse désormais (VF011), à l'ajout comme au retrait.
--
-- Numéros d'une déclinaison (ADR 0050 point 10, Q27 tranchée le 2026-12-04) : les exercices de la
-- principale gardent leur numéro partout (trous chez une déclinaison qui en retire) ; un exercice en
-- plus prend le numéro du dernier exercice principal qui le précède dans la fiche, suivi de « + »,
-- « ++ »… comptés parmi les exercices en plus de CETTE déclinaison. L'élève ne lit pas les
-- exclusions (D6) : il reçoit les numéros de SA copie par `student_worksheet_line_labels`
-- (SECURITY DEFINER), sans nom de déclinaison ni ligne exclue. Ordre de la fiche : celui de
-- `groupExercisesForDisplay` (src/lib/worksheets/exercise-numbering.ts) ; un test compare les deux.
--
-- Restent permis : les suppressions en cascade (fiche supprimée, ligne supprimée, déclinaison
-- supprimée : une déclinaison qu'aucune affectation n'utilise se supprime à tout moment, ses
-- exclusions partent avec elle, Q19) et la recopie par « Nouvelle version » (version en
-- préparation).
--
-- Accès (Q22, validé le 2026-12-04) : personne ne gagne de lecture ni d'écriture ; l'auteur perd
-- l'écriture directe des exclusions d'une version prête hors brouillon. L'élève reçoit les numéros
-- des lignes qu'il lit déjà, rien d'autre.
--
-- Additive (une fonction remplacée, quatre fonctions et un déclencheur ajoutés ; aucune donnée
-- touchée).
--
-- Tests : tests/integration/versions-fiche-declinaisons-2b1.test.ts (rollback ci-dessous joué,
-- preuve rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- drop trigger worksheet_exercise_track_exclusions_guard_delete on public.worksheet_exercise_track_exclusions;
-- drop function public.worksheet_exclusion_guard_delete();
-- create or replace function public.worksheet_exclusion_guard()
-- returns trigger
-- language plpgsql
-- set search_path = public, pg_temp
-- as $$
-- begin
-- 	select we.worksheet_id into new.worksheet_id
-- 	from public.worksheet_exercises we
-- 	where we.id = new.worksheet_exercise_id;
-- 	perform 1 from public.worksheets w where w.id = new.worksheet_id for no key update;
-- 	if (
-- 		select count(*) + 1 from public.worksheet_exercise_track_exclusions x
-- 		where x.worksheet_exercise_id = new.worksheet_exercise_id
-- 	) >= (
-- 		select count(*) from public.worksheet_tracks t where t.worksheet_id = new.worksheet_id
-- 	) then
-- 		raise exception 'an exercise must stay in at least one track' using errcode = 'VF009';
-- 	end if;
-- 	return new;
-- end $$;
-- drop function public.worksheet_line_version_editable(uuid);
-- drop function public.student_worksheet_line_labels(uuid);
-- drop function public.worksheet_track_line_labels(uuid, uuid);
-- ROLLBACK:END

-- ============================================================================
-- 1. LA VERSION D'UNE LIGNE SE MODIFIE-T-ELLE ?
-- ============================================================================

-- Même règle que `isWorksheetVersionEditable` (src/lib/server/worksheets/worksheet-version.ts) :
-- fiche brouillon, ou version en préparation. Lue avec les droits de l'appelant (seuls l'auteur
-- et l'admin écrivent une exclusion, RLS) ; `false` si la ligne est illisible.
create function public.worksheet_line_version_editable(p_line_id uuid)
returns boolean
language sql
stable
set search_path = public, pg_temp
as $$
	select coalesce((
		select w.status = 'draft' or v.status = 'preparing'
		from public.worksheet_exercises we
		join public.worksheets w on w.id = we.worksheet_id
		join public.worksheet_versions v on v.id = we.worksheet_version_id
		where we.id = p_line_id
	), false);
$$;

comment on function public.worksheet_line_version_editable(uuid) is
	'Contenu de la version d''une ligne modifiable : fiche brouillon ou version en preparation (ADR 0050, Q19).';

revoke all on function public.worksheet_line_version_editable(uuid) from public, anon;
grant execute on function public.worksheet_line_version_editable(uuid) to authenticated, service_role;

-- ============================================================================
-- 2. AJOUT : LA GARDE DE LA 2a, PLUS LA VERSION MODIFIABLE (VF011)
-- ============================================================================

create or replace function public.worksheet_exclusion_guard()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	select we.worksheet_id into new.worksheet_id
	from public.worksheet_exercises we
	where we.id = new.worksheet_exercise_id;
	-- Verrou sur la fiche : deux exclusions de la même ligne (deux onglets) ou une exclusion et la
	-- suppression d'une déclinaison passent l'une après l'autre ; la seconde compte la première
	perform 1 from public.worksheets w where w.id = new.worksheet_id for no key update;
	-- Q19 : une version prête d'une fiche distribuée ne change pas de composition
	if not public.worksheet_line_version_editable(new.worksheet_exercise_id) then
		raise exception 'exclusions of a ready version are fixed' using errcode = 'VF011';
	end if;
	if (
		select count(*) + 1 from public.worksheet_exercise_track_exclusions x
		where x.worksheet_exercise_id = new.worksheet_exercise_id
	) >= (
		select count(*) from public.worksheet_tracks t where t.worksheet_id = new.worksheet_id
	) then
		raise exception 'an exercise must stay in at least one track' using errcode = 'VF009';
	end if;
	return new;
end;
$$;

comment on function public.worksheet_exclusion_guard() is
	'Une ligne reste dans au moins une declinaison (ADR 0050, B12, VF009) ; version prete figee hors brouillon (Q19, VF011).';

-- ============================================================================
-- 3. RETRAIT : VERSION MODIFIABLE, SAUF CASCADE (VF011)
-- ============================================================================

-- Une cascade passe après la suppression de la fiche, de la ligne ou de la déclinaison, que la
-- garde ne voit plus : elle laisse faire.
create function public.worksheet_exclusion_guard_delete()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	if not exists (select 1 from public.worksheet_exercises we where we.id = old.worksheet_exercise_id)
		or not exists (select 1 from public.worksheet_tracks t where t.id = old.track_id)
	then
		return old;
	end if;
	if not public.worksheet_line_version_editable(old.worksheet_exercise_id) then
		raise exception 'exclusions of a ready version are fixed' using errcode = 'VF011';
	end if;
	return old;
end;
$$;

comment on function public.worksheet_exclusion_guard_delete() is
	'Retrait d''une exclusion : version prete figee hors brouillon (ADR 0050, Q19, VF011), sauf cascade.';

create trigger worksheet_exercise_track_exclusions_guard_delete
	before delete on public.worksheet_exercise_track_exclusions
	for each row execute function public.worksheet_exclusion_guard_delete();

-- ============================================================================
-- 4. LES NUMÉROS D'UNE DÉCLINAISON (ADR 0050 point 10, Q27)
-- ============================================================================

-- Les lignes d'une version qui sont dans une déclinaison, avec leur numéro affiché (« 3 », « 3+ »).
-- Droits de l'appelant : le prof et l'admin lisent toutes les lignes et les exclusions ; appelée
-- par un élève, la RLS lui cache exclusions et lignes des autres déclinaisons (il passe par
-- `student_worksheet_line_labels`). Ordre : sections par position, lignes par position dans leur
-- section, lignes hors section à la fin (comme `groupExercisesForDisplay`). Un exercice en plus
-- avant le premier exercice principal (refusé par l'éditeur, Q26) s'écrit « + », « ++ ».
create function public.worksheet_track_line_labels(p_version_id uuid, p_track_id uuid)
returns table (worksheet_exercise_id uuid, label text)
language sql
stable
set search_path = public, pg_temp
as $$
	with principale as (
		select t.id
		from public.worksheet_versions v
		join public.worksheet_tracks t on t.worksheet_id = v.worksheet_id and t.is_main
		where v.id = p_version_id
	),
	lignes as (
		select
			we.id,
			row_number() over (order by s.position nulls last, we.position) as rang,
			not exists (
				select 1 from public.worksheet_exercise_track_exclusions x
				where x.worksheet_exercise_id = we.id and x.track_id = (select id from principale)
			) as principal,
			not exists (
				select 1 from public.worksheet_exercise_track_exclusions x
				where x.worksheet_exercise_id = we.id and x.track_id = p_track_id
			) as dans_la_declinaison
		from public.worksheet_exercises we
		left join public.worksheet_sections s
			on s.id = we.section_id and s.worksheet_version_id = we.worksheet_version_id
		where we.worksheet_version_id = p_version_id
			-- Une déclinaison d'une autre fiche ne numérote rien
			and exists (
				select 1 from public.worksheet_tracks t
				where t.id = p_track_id and t.worksheet_id = we.worksheet_id
			)
	),
	numerotees as (
		select
			l.*,
			count(*) filter (where l.principal) over (order by l.rang) as dernier_principal
		from lignes l
	)
	select
		n.id,
		case
			when n.principal then n.dernier_principal::text
			else coalesce(nullif(n.dernier_principal, 0)::text, '')
				|| repeat('+', (count(*) filter (where not n.principal) over (
					partition by n.dernier_principal order by n.rang
				))::int)
		end
	from numerotees n
	where n.dans_la_declinaison
	order by n.rang;
$$;

comment on function public.worksheet_track_line_labels(uuid, uuid) is
	'Lignes d''une version dans une declinaison, avec leur numero affiche (3, 3+) : principale numerotee partout, exercice en plus d''apres le dernier principal qui le precede (ADR 0050 point 10, Q27).';

revoke all on function public.worksheet_track_line_labels(uuid, uuid) from public, anon;
grant execute on function public.worksheet_track_line_labels(uuid, uuid) to authenticated, service_role;

-- L'élève : les numéros des lignes de SA copie (version et déclinaison de l'affectation), si
-- l'affectation lui est atteinte ; rien sinon. Ni nom de déclinaison ni ligne exclue (D6, B10).
create function public.student_worksheet_line_labels(p_assignment_id uuid)
returns table (worksheet_exercise_id uuid, label text)
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select l.worksheet_exercise_id, l.label
	from public.worksheet_assignments wa
	cross join lateral public.worksheet_track_line_labels(wa.worksheet_version_id, wa.worksheet_track_id) l
	where wa.id = p_assignment_id
		and public.student_reaches_worksheet_assignment(p_assignment_id);
$$;

comment on function public.student_worksheet_line_labels(uuid) is
	'Numeros affiches des lignes de la copie de l''eleve (version et declinaison de SON affectation), rien si l''affectation ne lui est pas atteinte (ADR 0050, Q22).';

revoke all on function public.student_worksheet_line_labels(uuid) from public, anon;
grant execute on function public.student_worksheet_line_labels(uuid) to authenticated, service_role;
