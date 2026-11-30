-- « Vu en classe » : l'élève lit les points du programme de ses séances
-- =====================================================================
--
-- Chantier `travail-libre`, PR 3. La page de travail libre (`/automaths`)
-- met en avant les notions travaillées en classe. Elle les lit dans
-- `journal_entry_points` (points du programme cochés sur une séance du cahier
-- de texte), jusqu'ici réservé au professeur.
--
-- QUI PEUT LIRE QUOI, QU'IL NE POUVAIT PAS LIRE AVANT (décision de David,
-- 2026-11-30, « oui ») :
--   un élève lit les points cochés sur les séances PUBLIÉES et PASSÉES (le jour
--   même compris) des classes où il est inscrit et ACTIF. Rien d'une séance non
--   publiée ou future, rien d'une autre classe, rien d'une classe quittée.
--   Le visiteur (anon) ne lit toujours rien. Aucune écriture n'est ouverte.
--
-- Les trois conditions sont celles de « Students read homework of visible
-- entries » (`journal_entry_homework`) et de « Students can view published
-- journal entries » (`class_journal_entries`) : l'élève lit déjà le contenu de
-- ces séances, il n'apprend ici que les points du programme qui y sont cochés.
--
-- ⚠️ Deux policies SELECT permissives se combinent en OU : celle-ci ÉLARGIT la
-- lecture aux élèves, elle ne touche pas « Teachers manage journal entry points ».
--
-- ROLLBACK :
--   drop policy if exists "Students read points of visible entries"
--     on public.journal_entry_points;

drop policy if exists "Students read points of visible entries" on public.journal_entry_points;
create policy "Students read points of visible entries"
	on public.journal_entry_points for select
	to authenticated
	using (
		exists (
			select 1
			from public.class_journal_entries e
			join public.class_members m on m.class_id = e.class_id
			where e.id = journal_entry_points.entry_id
				and e.is_published
				and e.entry_date <= current_date
				and m.student_id = auth.uid()
				and m.status = 'active'
		)
	);
