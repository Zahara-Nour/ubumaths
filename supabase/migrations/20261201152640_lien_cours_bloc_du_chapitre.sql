-- Lien de consultation du cours : type, notion, groupe et partie des séries publiées
-- ==================================================================================
--
-- Chantier `bilan-chapitre` (docs/wip/bilan-chapitre-progress.md, phase 0 « lien de consultation »
-- validée par David le 2026-12-01). Chez l'élève, une série qui a un type (Cours, Applications…)
-- quitte sa section pour le bloc « Je vérifie que j'ai compris », rangé par partie et par groupe.
-- Le lien de consultation sans compte ne le pouvait pas : `get_class_course_by_share_token` ne
-- rendait ni le type, ni la notion, ni le nom de groupe, ni la partie d'une série.
--
-- Accès (question tranchée par David le 2026-12-01) : celui qui a le lien d'une classe lit en plus,
-- pour chaque série DÉJÀ PUBLIÉE d'un chapitre DÉJÀ VISIBLE, ces quatre colonnes de la série. Rien
-- sur les élèves, rien d'une série non publiée : les conditions de `series_publiees` sont inchangées.
-- Le nom de la notion se lit ensuite dans l'arbre, lisible par tous (anon compris).
--
-- Identique à la définition en vigueur (20261104224856_automaths_fin_ancienne_forme.sql), aux
-- quatre colonnes lues et aux quatre clés rendues près. Signature, droits et SECURITY DEFINER
-- inchangés (`create or replace` garde les GRANT).
--
-- Additive. Rollback : rejouer la définition de 20261104224856_automaths_fin_ancienne_forme.sql
-- (section get_class_course_by_share_token), qui ne lit ni ne rend ces quatre colonnes.

create or replace function public.get_class_course_by_share_token(p_token text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
declare
	v_token record;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;

	select t.id, t.class_id into v_token
	from public.class_course_share_tokens t
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now());

	if not found then
		return null;
	end if;

	-- Les ensembles visibles sont calculés UNE fois (CTE) : la règle « une section
	-- n'apparaît que si elle porte un contenu renvoyé » relit exactement ce qui
	-- est renvoyé, sans recopier les conditions de publication.
	with
	chapitres as (
		select ch.*
		from public.class_chapters ch
		where ch.class_id = v_token.class_id
			and ch.is_visible
	),
	documents as (
		select d.*
		from public.chapter_documents d
		join chapitres ch on ch.id = d.chapter_id
		-- `<= now()` et jamais `is not null` seul : une date future = programmé.
		where d.published_at <= now()
	),
	fiches as (
		select cw.*, w.title as worksheet_title
		from public.chapter_worksheets cw
		join chapitres ch on ch.id = cw.chapter_id
		join public.worksheets w on w.id = cw.worksheet_id
		where cw.published_at <= now()
			-- Distribuée à CETTE classe (miroir de student_has_worksheet_access,
			-- branche « par la classe ») : publier sans distribuer ne montre rien.
			and exists (
				select 1
				from public.worksheet_assignments wa
				join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
				where wa.worksheet_id = cw.worksheet_id
					and wac.class_id = v_token.class_id
					and wa.status = 'active'
					and (wa.available_from is null or wa.available_from <= now())
			)
	),
	items as (
		select ci.*
		from public.chapter_checklist_items ci
		join chapitres ch on ch.id = ci.chapter_id
		where ci.published_at <= now()
	),
	series_publiees as (
		select cs.*, s.title as series_title, s.description as series_description,
			s.items as series_items, s.series_type, s.notion_node_id, s.group_name, s.part_name
		from public.chapter_series cs
		join chapitres ch on ch.id = cs.chapter_id
		join public.series s on s.id = cs.series_id
		where cs.published_at <= now()
	),
	sections as (
		select sec.*
		from public.chapter_sections sec
		join chapitres ch on ch.id = sec.chapter_id
		where exists (select 1 from documents x where x.section_id = sec.id)
			or exists (select 1 from fiches x where x.section_id = sec.id)
			or exists (select 1 from items x where x.section_id = sec.id)
			or exists (select 1 from series_publiees x where x.section_id = sec.id)
	)
	select jsonb_build_object(
		'class_name', c.name,
		'class_grade', c.grade,
		'chapters', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', ch.id,
					'title', ch.title,
					'description', ch.description,
					'color', ch.color,
					'icon', ch.icon,
					'display_order', ch.display_order,
					'sections', coalesce((
						select jsonb_agg(
							jsonb_build_object(
								'id', sec.id,
								'title', sec.title,
								'display_order', sec.display_order
							) order by sec.display_order, sec.id
						)
						from sections sec
						where sec.chapter_id = ch.id
					), '[]'::jsonb),
					-- SANS storage_path : le fichier passe par
					-- get_course_document_by_share_token puis une URL signée courte.
					'documents', coalesce((
						select jsonb_agg(
							jsonb_build_object(
								'id', d.id,
								'title', d.title,
								'description', d.description,
								'source_type', d.source_type,
								'file_name', d.file_name,
								'mime_type', d.mime_type,
								'file_size', d.file_size,
								'google_drive_url', d.google_drive_url,
								'section_id', d.section_id,
								'section_order', d.section_order,
								'display_order', d.display_order
							) order by d.display_order, d.id
						)
						from documents d
						where d.chapter_id = ch.id
					), '[]'::jsonb),
					'worksheets', coalesce((
						select jsonb_agg(
							jsonb_build_object(
								'id', f.id,
								'worksheet_id', f.worksheet_id,
								'title', f.worksheet_title,
								'section_id', f.section_id,
								'section_order', f.section_order,
								'display_order', f.display_order
							) order by f.display_order, f.id
						)
						from fiches f
						where f.chapter_id = ch.id
					), '[]'::jsonb),
					-- Aucune progression : student_checklist_progress n'est pas lue.
					'checklist_items', coalesce((
						select jsonb_agg(
							jsonb_build_object(
								'id', i.id,
								'content', i.content,
								'description', i.description,
								'section_id', i.section_id,
								'section_order', i.section_order,
								'display_order', i.display_order
							) order by i.display_order, i.id
						)
						from items i
						where i.chapter_id = ch.id
					), '[]'::jsonb),
					'series', coalesce((
						select jsonb_agg(
							jsonb_build_object(
								'id', sp.id,
								'series_id', sp.series_id,
								'title', sp.series_title,
								'description', sp.series_description,
								'items', sp.series_items,
								'form', sp.form,
								-- Bloc « Je vérifie que j'ai compris » (chantier `bilan-chapitre`)
								'series_type', sp.series_type,
								'notion_node_id', sp.notion_node_id,
								'group_name', sp.group_name,
								'part_name', sp.part_name,
								'section_id', sp.section_id,
								'section_order', sp.section_order,
								'display_order', sp.display_order
							) order by sp.display_order, sp.id
						)
						from series_publiees sp
						where sp.chapter_id = ch.id
					), '[]'::jsonb)
				)
				order by ch.display_order, ch.id
			)
			from chapitres ch
		), '[]'::jsonb)
	) into v_result
	from public.classes c
	where c.id = v_token.class_id
		-- Archiver une classe vaut révocation de son lien.
		and c.is_active;

	-- Classe archivée : même réponse qu'un jeton invalide.
	if v_result is null then
		return null;
	end if;

	-- Comptabilité d'accès, après la lecture : un échec de mise à jour ne doit
	-- pas priver le lecteur de son cours.
	update public.class_course_share_tokens
	set access_count = access_count + 1,
		last_accessed_at = now()
	where id = v_token.id;

	return v_result;
end;
$function$;
