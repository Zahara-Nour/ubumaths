-- Lignes et sections d'une fiche : la branche morte « fiche publiée d'un collègue » retirée (M68)
-- ============================================================================================
--
-- Les policies de lecture de `worksheet_exercises` et `worksheet_sections` gardaient une branche
-- « fiche publiée, prof du même établissement ». Elle ne peut jamais servir : elle est posée
-- dans un `exists (select … from worksheets)`, et la policy de `worksheets` ne montre au prof que
-- SES fiches depuis 20260618093000 (fin du partage entre profs, ADR « option B »). Inoffensive
-- mais trompeuse : elle laisse croire à un partage qui n'existe pas, et se réveillerait si un
-- jour la lecture des fiches s'ouvrait.
--
-- Qui ne pourra plus lire ce qu'il lisait : personne (question d'accès en miroir, tranchée par
-- David le 2026-12-18). Auteur, admin et élève (sa version, sa déclinaison) : inchangés.
-- Aucune donnée touchée.
--
-- ROLLBACK:BEGIN
-- drop policy "Users can view worksheet exercises" on public.worksheet_exercises;
-- create policy "Users can view worksheet exercises" on public.worksheet_exercises
-- 	for select to authenticated
-- 	using (
-- 	exists (
-- 		select 1 from public.worksheets
-- 		where worksheets.id = worksheet_exercises.worksheet_id
-- 			and (
-- 				worksheets.created_by = auth.uid()
-- 				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
-- 				or (
-- 					worksheets.status = 'published'
-- 					and exists (
-- 						select 1 from public.profiles p1, public.profiles p2
-- 						where p1.id = auth.uid() and p2.id = worksheets.created_by
-- 							and p1.school_id = p2.school_id and p1.school_id is not null
-- 							and p1.role = 'teacher'::public.user_role
-- 					)
-- 				)
-- 				or public.student_has_worksheet_line_access(worksheet_exercises.id)
-- 			)
-- 	)
-- 	);
--
-- drop policy "Users can view worksheet sections" on public.worksheet_sections;
-- create policy "Users can view worksheet sections" on public.worksheet_sections
-- 	for select to authenticated
-- 	using (
-- 	exists (
-- 		select 1 from public.worksheets
-- 		where worksheets.id = worksheet_sections.worksheet_id
-- 			and (
-- 				worksheets.created_by = auth.uid()
-- 				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
-- 				or (
-- 					worksheets.status = 'published'
-- 					and exists (
-- 						select 1 from public.profiles p1, public.profiles p2
-- 						where p1.id = auth.uid() and p2.id = worksheets.created_by
-- 							and p1.school_id = p2.school_id and p1.school_id is not null
-- 							and p1.role = 'teacher'::public.user_role
-- 					)
-- 				)
-- 				or public.student_has_worksheet_section_access(worksheet_sections.id)
-- 			)
-- 	)
-- 	);
-- ROLLBACK:END

drop policy "Users can view worksheet exercises" on public.worksheet_exercises;
create policy "Users can view worksheet exercises" on public.worksheet_exercises
	for select to authenticated
	using (
	exists (
		select 1 from public.worksheets
		where worksheets.id = worksheet_exercises.worksheet_id
			and (
				worksheets.created_by = auth.uid()
				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
				-- L'élève : la version et la déclinaison de SON affectation (ADR 0050, B10)
				or public.student_has_worksheet_line_access(worksheet_exercises.id)
			)
	)
	);

drop policy "Users can view worksheet sections" on public.worksheet_sections;
create policy "Users can view worksheet sections" on public.worksheet_sections
	for select to authenticated
	using (
	exists (
		select 1 from public.worksheets
		where worksheets.id = worksheet_sections.worksheet_id
			and (
				worksheets.created_by = auth.uid()
				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
				-- L'élève : une section de SA version, vide ou avec une ligne de SA déclinaison (Q17)
				or public.student_has_worksheet_section_access(worksheet_sections.id)
			)
	)
	);
