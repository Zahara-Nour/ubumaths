-- Déclinaisons d'une fiche : exclusions figées d'une version prête (ADR 0050, PR 2b-1)
-- ====================================================================================
--
-- Chantier versions-fiches, PR 2b-1, plan validé par David le 2026-12-04 (Q19, Q22).
--
-- Q19 : réserver un exercice à une déclinaison change la composition d'une version. Comme le reste
-- du contenu, cela ne se fait que dans un brouillon ou dans une version en préparation. Jusqu'ici la
-- règle n'était tenue que par les routes ; une écriture directe (PostgREST) de l'auteur pouvait
-- ajouter ou retirer une exclusion d'une version prête déjà distribuée, et changer ce que lisent
-- ses élèves. La base refuse désormais (VF011), à l'ajout comme au retrait.
--
-- Restent permis : les suppressions en cascade (fiche supprimée, ligne supprimée, déclinaison
-- supprimée : une déclinaison qu'aucune affectation n'utilise se supprime à tout moment, ses
-- exclusions partent avec elle, Q19) et la recopie par « Nouvelle version » (version en
-- préparation).
--
-- Accès (Q22, validé le 2026-12-04) : personne ne gagne de lecture ni d'écriture ; l'auteur perd
-- l'écriture directe des exclusions d'une version prête hors brouillon.
--
-- Additive (une fonction remplacée, une fonction et un déclencheur ajoutés ; aucune donnée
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
