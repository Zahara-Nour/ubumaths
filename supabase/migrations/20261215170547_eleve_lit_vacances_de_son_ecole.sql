-- L'élève lit les vacances de son école (chantier aujourd-hui, Q8)
-- ================================================================
--
-- « Aujourd'hui », en tête de « Mon travail », calcule le prochain cours de
-- chaque classe de l'élève : jours de l'emploi du temps (`class_schedules`, déjà
-- lisibles par lui), moins les vacances. Or `school_holidays` n'avait AUCUNE
-- policy élève (constaté dans 20260913140000) : la lecture rendait zéro ligne en
-- silence, et le prochain cours tombait en pleines vacances.
--
-- QUI GAGNE QUOI (question d'accès tranchée par David le 2026-12-15) : l'ÉLÈVE
-- lit le nom et les dates des vacances des années scolaires de SON école
-- (`profiles.school_id`), qu'il ne lisait pas. Rien d'autre : ni les vacances
-- d'une autre école, ni aucune autre table. Même frontière que `Students can
-- read their school years`, dont la condition est reprise à l'identique.
--
-- AUCUNE DONNÉE PERSONNELLE : la table ne porte que des noms de périodes
-- (« Vacances de Noël ») et des dates.
--
-- `to authenticated` : écarte la requête anonyme avant l'évaluation, comme
-- les policies du professeur sur ces tables (20260913140000).
--
-- Additive : une policy ajoutée, aucune table, aucune donnée.
--
-- ROLLBACK :
--   drop policy if exists "Students can read their school holidays" on public.school_holidays;

create policy "Students can read their school holidays"
	on public.school_holidays
	for select
	to authenticated
	using (
		exists (
			select 1
			from public.profiles p
			join public.school_years sy on sy.school_id = p.school_id
			where p.id = auth.uid()
				and p.role = 'student'::public.user_role
				and sy.id = school_holidays.school_year_id
		)
	);
