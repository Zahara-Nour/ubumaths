-- Versions d'une fiche : composition d'une version prête figée hors brouillon (ADR 0050)
-- ==================================================================================
--
-- Chantier versions-fiches, défaut relevé par l'audit de sécurité de la 2b-1, correction validée
-- par David le 2026-12-04 (« je valide »).
--
-- Une version prête d'une fiche publiée ne change pas de composition : ses exercices ne
-- s'ajoutent, ne se retirent ni ne se déplacent que dans un brouillon ou dans une version en
-- préparation (même règle que `isWorksheetVersionEditable`, tenue jusqu'ici par les routes
-- seules). Une écriture directe (PostgREST) de l'auteur pouvait retirer un exercice d'une version
-- distribuée : les copies de ses élèves le perdaient. La base refuse désormais (VF012). Même règle
-- que VF011 (exclusions d'une déclinaison, PR 2b-1).
--
-- Remplacer l'exercice d'une ligne par un autre (`exercise_id`) compte comme un retrait plus un
-- ajout : refusé de même (revues de la PR).
--
-- Restent permis :
-- - les coquilles (points, consigne, traductions, cadres de réponse…) : ni ajout, ni retrait, ni
--   déplacement (D1, A5 ; les routes les tiennent encore au brouillon) ;
-- - le passage d'un exercice à une autre de SES versions (ADR 0044, permis sur une fiche publiée) ;
-- - les cascades : fiche ou version supprimées (une version prête inutilisée se supprime),
--   exercice supprimé (suppression d'un exercice ou d'un compte, comportement d'avant inchangé) ;
-- - la recopie par « Nouvelle version » (version en préparation) et la duplication (brouillon) ;
-- - toute écriture du rôle service ou d'une migration (scripts de contenu `scripts/create-*.ts`,
--   `scripts/update-*.ts`, qui écrivent des fiches publiées) : seuls `anon` et `authenticated`
--   sont gardés.
-- Q28 (tranchée le 2026-12-04) : une fiche repassée au brouillon redevient modifiable, comme avant.
--
-- Accès (validé par David le 2026-12-04) : personne ne gagne d'accès ; l'auteur perd l'ajout, le
-- retrait et le déplacement directs d'un exercice d'une version prête hors brouillon.
--
-- Additive (deux fonctions et trois déclencheurs ajoutés ; aucune donnée touchée).
--
-- Tests : tests/integration/versions-fiche-lignes-figees.test.ts (rollback ci-dessous joué, preuve
-- rouge sans la migration).
--
-- ROLLBACK:BEGIN
-- drop trigger worksheet_exercises_guard_composition_insert on public.worksheet_exercises;
-- drop trigger worksheet_exercises_guard_composition_update on public.worksheet_exercises;
-- drop trigger worksheet_exercises_guard_composition_delete on public.worksheet_exercises;
-- drop function public.worksheet_exercises_composition_guard();
-- drop function public.worksheet_version_editable(uuid);
-- ROLLBACK:END

-- ============================================================================
-- 1. LE CONTENU D'UNE VERSION SE MODIFIE-T-IL ?
-- ============================================================================

-- Même règle que `isWorksheetVersionEditable` (src/lib/server/worksheets/worksheet-version.ts) :
-- fiche brouillon, ou version en préparation. Droits de l'appelant (seuls l'auteur et l'admin
-- écrivent une ligne, RLS) ; `false` si la version est illisible.
create function public.worksheet_version_editable(p_version_id uuid)
returns boolean
language sql
stable
set search_path = public, pg_temp
as $$
	select coalesce((
		select w.status = 'draft' or v.status = 'preparing'
		from public.worksheet_versions v
		join public.worksheets w on w.id = v.worksheet_id
		where v.id = p_version_id
	), false);
$$;

comment on function public.worksheet_version_editable(uuid) is
	'Contenu d''une version modifiable : fiche brouillon ou version en preparation (ADR 0050).';

revoke all on function public.worksheet_version_editable(uuid) from public, anon;
grant execute on function public.worksheet_version_editable(uuid) to authenticated, service_role;

-- ============================================================================
-- 2. AJOUT, RETRAIT, DÉPLACEMENT D'UN EXERCICE (VF012)
-- ============================================================================

-- Une cascade (fiche, version, exercice supprimés) passe après la suppression du parent, que la
-- garde ne voit plus : elle laisse faire. SECURITY DEFINER : ce que la RLS cache à l'appelant
-- (exercice privé d'un collègue, cité par la fiche) ne passe pas pour supprimé ; la fonction ne
-- rend rien et ne s'appelle pas hors d'un déclencheur. À l'ajout, la version vient du déclencheur
-- `worksheet_exercises_default_version`, qui passe avant (ordre alphabétique des noms).
create function public.worksheet_exercises_composition_guard()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_version uuid := case when tg_op = 'INSERT' then new.worksheet_version_id
		else old.worksheet_version_id end;
begin
	-- Le service et les migrations (scripts de contenu, décors) ne sont pas gardés : la règle vise
	-- les écritures directes d'un compte connecté (accès validé : « l'auteur perd… »)
	if coalesce(auth.role(), '') not in ('anon', 'authenticated') then
		return case when tg_op = 'DELETE' then old else new end;
	end if;
	-- Garde d'appelant : seuls un prof ou un admin arrivent ici
	if not public.is_teacher_or_admin() then
		raise exception 'worksheet exercise change refused' using errcode = 'insufficient_privilege';
	end if;
	-- Cascade : version (ou fiche) supprimée, ou exercice supprimé (suppression d'un exercice ou
	-- d'un compte : comportement d'avant, inchangé)
	if tg_op <> 'INSERT' and (
		not exists (select 1 from public.worksheets w where w.id = old.worksheet_id)
		or not exists (select 1 from public.worksheet_versions v where v.id = v_version)
		or not exists (select 1 from public.exercises e where e.id = old.exercise_id)
	) then
		return case when tg_op = 'DELETE' then old else new end;
	end if;
	-- Verrou sur la fiche, comme VF011 : une publication (ou un retour au brouillon) et une
	-- écriture de ligne passent l'une après l'autre ; la seconde voit le statut de la première
	perform 1 from public.worksheets w
	where w.id = case when tg_op = 'INSERT' then new.worksheet_id else old.worksheet_id end
	for no key update;
	if not public.worksheet_version_editable(v_version) then
		raise exception 'the exercises of a ready version are fixed' using errcode = 'VF012';
	end if;
	return case when tg_op = 'DELETE' then old else new end;
end;
$$;

comment on function public.worksheet_exercises_composition_guard() is
	'Exercices d''une version prete : ni ajout, ni retrait, ni deplacement hors brouillon (ADR 0050, VF012), sauf cascade.';

revoke execute on function public.worksheet_exercises_composition_guard() from public, anon, authenticated;

create trigger worksheet_exercises_guard_composition_insert
	before insert on public.worksheet_exercises
	for each row execute function public.worksheet_exercises_composition_guard();

-- Déplacement (position, section) ou remplacement de l'exercice par un autre (un retrait plus un
-- ajout en une écriture : les copies garderaient la ligne, pas l'énoncé) ; un changement réel
-- seulement (une mise à jour qui réécrit la même valeur ne change rien). Le passage à une autre
-- version du MÊME exercice (`exercise_version_id`, ADR 0044) n'est pas regardé.
create trigger worksheet_exercises_guard_composition_update
	before update of position, section_id, exercise_id on public.worksheet_exercises
	for each row
	when (
		old.position is distinct from new.position
		or old.section_id is distinct from new.section_id
		or old.exercise_id is distinct from new.exercise_id
	)
	execute function public.worksheet_exercises_composition_guard();

create trigger worksheet_exercises_guard_composition_delete
	before delete on public.worksheet_exercises
	for each row execute function public.worksheet_exercises_composition_guard();
