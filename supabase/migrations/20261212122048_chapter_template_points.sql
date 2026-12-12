-- ============================================================================
-- Points du programme d'un modèle de chapitre (ADR 0055)
-- ============================================================================
--
-- Un modèle de chapitre est balisé par les points du programme qu'il traite.
-- Plusieurs à plusieurs, même forme que `exercise_curriculum_points`.
--
-- Question d'accès (David, 2026-12-12) : personne ne gagne rien. Un lien se lit
-- et s'écrit comme le modèle qui le porte : son auteur (prof) et l'admin.
-- Aucun élève, aucun anonyme. Le lien ne coche rien dans le suivi du programme.
--
-- Additive. Rollback :
--   drop table public.chapter_template_points;
--   puis recréer curriculum_point_reference_counts sans la clé chapter_templates
--   (définition de 20260831093000_curriculum_point_delete_guard.sql).

create table public.chapter_template_points (
	template_id uuid not null references public.chapter_templates(id) on delete cascade,
	point_id uuid not null references public.curriculum_points(id) on delete cascade,
	created_at timestamptz not null default now(),
	primary key (template_id, point_id)
);

-- Recherche inverse : « dans quels modèles est ce point ? » (page du modèle, garde).
create index chapter_template_points_point_id_idx on public.chapter_template_points (point_id);

comment on table public.chapter_template_points is
	'Points du programme qu''un modèle de chapitre traite (ADR 0055). Balisage seulement : aucun effet sur le suivi du programme.';

alter table public.chapter_template_points enable row level security;

-- L'auteur du modèle (prof) gère les points de SES modèles.
create policy "Teachers manage points of their templates" on public.chapter_template_points
	for all to authenticated
	using (
		public.is_teacher_or_admin()
		and exists (
			select 1 from public.chapter_templates ct
			where ct.id = chapter_template_points.template_id and ct.created_by = auth.uid()
		)
	)
	with check (
		public.is_teacher_or_admin()
		and exists (
			select 1 from public.chapter_templates ct
			where ct.id = chapter_template_points.template_id and ct.created_by = auth.uid()
		)
	);

-- L'admin, comme pour `chapter_templates` (« Admins can manage all templates »).
create policy "Admins manage all template points" on public.chapter_template_points
	for all to authenticated
	using (public.is_admin())
	with check (public.is_admin());

revoke all on table public.chapter_template_points from anon;
grant select, insert, delete on table public.chapter_template_points to authenticated;
-- Les droits par défaut donnent aussi UPDATE : un lien ne se modifie pas, il se
-- retire puis se recrée.
revoke update on table public.chapter_template_points from authenticated;
grant all on table public.chapter_template_points to service_role;

-- ----------------------------------------------------------------------------
-- Garde de suppression d'un point : un modèle qui le relie compte aussi
-- ----------------------------------------------------------------------------
-- Même signature, même droits ; seule la clé `chapter_templates` s'ajoute.
-- Un compteur de modèles, aucune donnée de compte.

create or replace function public.curriculum_point_reference_counts(p_point_id uuid)
returns jsonb
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $function$
	SELECT jsonb_strip_nulls(jsonb_build_object(
		'question_templates', nullif((SELECT count(*) FROM public.question_template_points      WHERE point_id = p_point_id), 0),
		'exercises',          nullif((SELECT count(*) FROM public.exercise_curriculum_points    WHERE point_id = p_point_id), 0),
		'journal_entries',    nullif((SELECT count(*) FROM public.journal_entry_points          WHERE point_id = p_point_id), 0),
		'student_states',     nullif((SELECT count(*) FROM public.student_point_state           WHERE point_id = p_point_id), 0),
		'automatisme_lists',  nullif((SELECT count(*) FROM public.curriculum_point_automatismes WHERE point_id = p_point_id), 0),
		'srs_flags',          nullif((SELECT count(*) FROM public.srs_anti_fraud_flags          WHERE capacity_point_id = p_point_id), 0),
		'chapter_templates',  nullif((SELECT count(*) FROM public.chapter_template_points       WHERE point_id = p_point_id), 0)
	));
$function$;
