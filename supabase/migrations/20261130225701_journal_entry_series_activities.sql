-- ============================================================================
-- Cahier de texte : noter la SÉRIE travaillée pendant une séance (outil 108)
-- ============================================================================
-- David, 2026-11-30 : dans le cahier de texte, on ajoute une série de questions
-- existante (ou une évaluation), jamais les questions une par une. Les modèles
-- publiés de la série apportent leurs points à la couverture automatique de la
-- séance, y compris ceux d'un autre niveau (automatismes de 2de travaillés en
-- 1re), comme le fait déjà une évaluation.
--
-- Accès (tranché par David le 2026-11-30) : personne ne lit rien de neuf. La
-- table reste sous sa seule policy « Teachers manage journal entry activities »
-- (prof et admin) ; les élèves ne lisent pas les activités d'une séance.
--
-- ON DELETE CASCADE, comme `question_template_id` : le CHECK de forme exige la
-- colonne du `kind`, et SET NULL est un UPDATE que le CHECK refuserait. Une
-- série supprimée retire donc sa ligne du cahier (validé par David).
--
-- Additive : une colonne nullable, un index, deux CHECK élargis (toute ligne
-- valide avant l'est encore après).
--
-- Rollback (aucune ligne `series` ne doit rester, sinon le CHECK refuse) :
--   delete from public.journal_entry_activities where kind = 'series';
--   alter table public.journal_entry_activities
--     drop constraint journal_entry_activities_valid_kind,
--     add constraint journal_entry_activities_valid_kind
--       check (kind = any (array['exercise', 'textbook', 'course', 'question', 'assessment'])),
--     drop constraint journal_entry_activities_kind_shape,
--     add constraint journal_entry_activities_kind_shape check (
--       (kind = 'exercise' and exercise_id is not null)
--       or (kind = 'course' and (chapter_id is not null or label is not null))
--       or (kind = 'textbook' and textbook_ref is not null)
--       or (kind = 'question' and question_template_id is not null)
--       or (kind = 'assessment' and evaluation_id is not null)
--     );
--   drop index public.idx_journal_entry_activities_series;
--   alter table public.journal_entry_activities drop column series_id;
-- ============================================================================

alter table public.journal_entry_activities
	add column series_id uuid references public.series (id) on delete cascade;

alter table public.journal_entry_activities
	drop constraint journal_entry_activities_valid_kind,
	add constraint journal_entry_activities_valid_kind
		check (kind = any (array['exercise', 'textbook', 'course', 'question', 'assessment', 'series'])),
	drop constraint journal_entry_activities_kind_shape,
	add constraint journal_entry_activities_kind_shape check (
		(kind = 'exercise' and exercise_id is not null)
		or (kind = 'course' and (chapter_id is not null or label is not null))
		or (kind = 'textbook' and textbook_ref is not null)
		or (kind = 'question' and question_template_id is not null)
		or (kind = 'assessment' and evaluation_id is not null)
		or (kind = 'series' and series_id is not null)
	);

create index idx_journal_entry_activities_series
	on public.journal_entry_activities (series_id)
	where series_id is not null;

comment on column public.journal_entry_activities.series_id is
	'Série travaillée pendant la séance (kind = series) : ses modèles publiés apportent leurs points à la couverture auto.';
