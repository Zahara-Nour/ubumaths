-- =============================================================================
-- L188 — un sujet d'évaluation pas encore passé ne s'ouvre pas à une classe
-- =============================================================================
--
-- « L'ouvrir à la classe » (cahier) et « Ajouter au cahier de texte » (page
-- d'une fiche) distribuent une fiche à une classe. Le refus par type
-- (assessment, exam) ne voit pas une fiche ORDINAIRE désignée comme sujet par
-- un encadré Évaluation : ouverte à une autre classe, ses élèves la liraient
-- avant l'évaluation.
--
-- L'heure d'ouverture d'un sujet (`assessment_release_at`) dépend des séances
-- de TOUTES les classes et n'est lisible par aucun client : cette fonction en
-- rend seulement un booléen, au professeur ou à l'admin.
--
-- Accès (David, 2026-12-13) : prof et admin apprennent « oui / non, sujet pas
-- encore passé » pour une fiche donnée, ni date ni classe ; élève et visiteur :
-- refusé (42501).
--
-- Rollback :
--   drop function if exists public.is_unreleased_assessment_worksheet(uuid);

create or replace function public.is_unreleased_assessment_worksheet(p_worksheet_id uuid)
returns boolean
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
begin
	if not public.is_teacher_or_admin() then
		raise exception 'Acces reserve aux professeurs'
			using errcode = '42501';
	end if;

	if p_worksheet_id is null then
		return false;
	end if;

	-- NULL (aucun encadré Évaluation ne la cite) → false.
	return coalesce(public.assessment_release_at(p_worksheet_id) > now(), false);
end;
$$;

comment on function public.is_unreleased_assessment_worksheet(uuid) is
	'L188 : vrai si la fiche est le sujet d''un encadré Évaluation dont la dernière séance (toutes classes) n''est pas encore finie. Réservée prof/admin (is_teacher_or_admin), rend un booléen seul.';

revoke all on function public.is_unreleased_assessment_worksheet(uuid) from public, anon;
grant execute on function public.is_unreleased_assessment_worksheet(uuid) to authenticated;
