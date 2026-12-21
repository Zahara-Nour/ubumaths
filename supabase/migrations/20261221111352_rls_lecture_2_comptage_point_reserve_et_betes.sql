-- ============================================================================
-- Lot d'écarts rls-lecture-2 : T48 et L229
-- ============================================================================
-- Décisions de David du 2026-12-21 (docs/wip/ecarts-rls-lecture-2-progress.md).
--
-- T48 : `curriculum_point_reference_counts` (SECURITY DEFINER) était appelable
-- par tout compte connecté, sans garde : un élève lisait, pour un point, le
-- nombre d'élèves de toutes les écoles qui l'avaient travaillé et le nombre de
-- signalements anti-fraude. L'appli ne l'appelle plus (la page Programme ne
-- supprime plus de point) : seuls les blocs de suppression des migrations
-- (rôle postgres) et le client service s'en servent. EXECUTE est retiré à
-- PUBLIC, anon et authenticated (comme au lot 5, 20261003230000).
--
-- L229 : `student_beasts.point_id` est en ON DELETE SET NULL ; la fonction ne
-- comptait pas les Bêtes, et la suppression d'un point vidait en silence le
-- lien d'une Bête d'élève à son besoin. Clé ajoutée : `student_beasts`.
--
-- Qui gagne quel accès : personne. Qui perd : élève, prof et admin connectés
-- perdent l'appel direct de la fonction, qu'aucune page n'utilise.
--
-- Additive (aucune donnée touchée). Rollback (corps de 20261212122048, droit
-- rendu à authenticated seul, plus fermé que l'origine qui avait aussi anon) :
--   create or replace function public.curriculum_point_reference_counts(p_point_id uuid)
--   returns jsonb language sql stable security definer
--   set search_path to 'public', 'pg_temp'
--   as $function$
--   	SELECT jsonb_strip_nulls(jsonb_build_object(
--   		'question_templates', nullif((SELECT count(*) FROM public.question_template_points      WHERE point_id = p_point_id), 0),
--   		'exercises',          nullif((SELECT count(*) FROM public.exercise_curriculum_points    WHERE point_id = p_point_id), 0),
--   		'journal_entries',    nullif((SELECT count(*) FROM public.journal_entry_points          WHERE point_id = p_point_id), 0),
--   		'student_states',     nullif((SELECT count(*) FROM public.student_point_state           WHERE point_id = p_point_id), 0),
--   		'automatisme_lists',  nullif((SELECT count(*) FROM public.curriculum_point_automatismes WHERE point_id = p_point_id), 0),
--   		'srs_flags',          nullif((SELECT count(*) FROM public.srs_anti_fraud_flags          WHERE capacity_point_id = p_point_id), 0),
--   		'chapter_templates',  nullif((SELECT count(*) FROM public.chapter_template_points       WHERE point_id = p_point_id), 0)
--   	));
--   $function$;
--   grant execute on function public.curriculum_point_reference_counts(uuid) to authenticated;
-- ============================================================================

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
		'chapter_templates',  nullif((SELECT count(*) FROM public.chapter_template_points       WHERE point_id = p_point_id), 0),
		'student_beasts',     nullif((SELECT count(*) FROM public.student_beasts                WHERE point_id = p_point_id), 0)
	));
$function$;

comment on function public.curriculum_point_reference_counts(uuid) is
	'Ce qu''une suppression du point emporterait ou viderait, par nature (Bêtes d''élève comprises). `{}` = point libre. Réservée aux migrations et au client service.';

revoke execute on function public.curriculum_point_reference_counts(uuid) from public, anon, authenticated;
grant execute on function public.curriculum_point_reference_counts(uuid) to service_role;
