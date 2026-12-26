-- Versions d'une fiche : l'éditeur (ADR 0050, PR 1b)
-- ==================================================
--
-- Chantier versions-fiches, PR 1b. Le socle (20261203192014) a rangé sections et lignes dans des
-- versions ; cette migration donne au prof de quoi en créer, en supprimer et en changer l'état.
--
-- 1. Total fixé à la main porté par la VERSION (Q6) : `worksheet_versions.total_points`, recopié
--    de la fiche. Tant que le code d'avant écrit `worksheets.total_points`, un déclencheur le
--    recopie dans la dernière version ; une fiche neuve passe le sien à sa v1.
-- 2. `create_worksheet_version` : « Nouvelle version » recopie la dernière (sections, lignes, leur
--    référence fixe, version de chaque exercice, points, consignes, cadres, total) en préparation.
--    Refus (VF001) si la dernière est encore en préparation (Q10). Droits de l'appelant (invoker) :
--    les policies d'écriture des versions, sections et lignes décident (auteur ou admin).
-- 3. Gardes sur une version (déclencheurs SECURITY DEFINER, pour voir toutes les affectations et
--    tous les signalements ; jouées aussi par PostgREST direct) :
--    - suppression refusée si c'est la seule version de la fiche (VF002) ou si un signalement
--      d'élève cite une de ses lignes (VF003 : la cascade l'effacerait) ; la suppression de la
--      fiche entière, elle, emporte tout comme avant ;
--    - une version prête ne redevient « en préparation » que si aucune affectation ne l'utilise
--      (VF004, Q11), ni si une autre version est déjà en préparation (VF001, Q10) ; numéro et
--      fiche ne changent pas (VF005).
-- 4. `student_worksheet_version_total_points` : l'élève lit le total de la version de SON
--    affectation (il lisait celui de la fiche), jamais la version elle-même.
-- 5. Liens de partage : le total de la version montrée.
-- 6. Réordonner (`reorder_worksheet_exercises` / `_sections`, DEFINER, signature égale) : permis
--    dans un brouillon, ou si toutes les lignes déplacées sont d'une version en préparation.
--
-- Question d'accès (« qui pourra lire quoi, qu'il ne pouvait pas lire avant ? »), tranchée par
-- David le 2026-12-03 (Q9) : PERSONNE. Le total passe de la fiche à la version ; l'élève lit celui
-- de la version de son affectation, comme il lisait celui de la fiche. Les versions (note
-- comprise) restent illisibles pour lui. Question en miroir : personne ne perd de lecture.
--
-- Additive (une colonne, deux fonctions, des déclencheurs, deux fonctions réécrites à signature
-- égale). `worksheets.total_points` reste (plus lu par le nouveau code), à retirer plus tard.
--
-- Rollback : rend les deux fonctions de partage de la 1a, puis retire fonctions, déclencheurs et
-- colonne (tout total écrit sur une version depuis la 1b serait perdu, v1 comprise : le code de
-- la 1b n'écrit plus `worksheets.total_points`). Joué par
-- tests/integration/versions-fiche-editeur.test.ts.
--
-- ROLLBACK:BEGIN
-- CREATE OR REPLACE FUNCTION public.get_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
--  RETURNS jsonb
--  LANGUAGE plpgsql
--  SECURITY DEFINER
--  SET search_path TO 'public', 'pg_temp'
-- AS $function$
-- declare
-- 	v_class_id uuid;
-- 	v_cite boolean;
-- 	v_result jsonb;
-- begin
-- 	-- Garde de forme avant toute lecture.
-- 	if p_token is null or char_length(p_token) not between 16 and 64 then
-- 		return null;
-- 	end if;
-- 	if p_worksheet_id is null then
-- 		return null;
-- 	end if;
--
-- 	select t.class_id into v_class_id
-- 	from public.class_journal_share_tokens t
-- 	join public.classes c on c.id = t.class_id
-- 	where t.token = p_token
-- 		and t.is_active
-- 		and (t.expires_at is null or t.expires_at > now())
-- 		and c.is_active;
--
-- 	if not found then
-- 		return null;
-- 	end if;
--
-- 	-- La fiche est-elle CITÉE dans une séance visible de ce cahier ?
-- 	-- Dans son contenu de cours, OU dans l'un de ses travaux à faire.
-- 	select exists (
-- 		select 1
-- 		from public.class_journal_entries e
-- 		where e.class_id = v_class_id
-- 			and e.is_published
-- 			and e.entry_date <= current_date
-- 			and (
-- 				position('[[worksheet:' || p_worksheet_id::text in coalesce(e.lesson_content, '')) > 0
-- 				or exists (
-- 					select 1
-- 					from public.journal_entry_homework h
-- 					where h.entry_id = e.id
-- 						and position('[[worksheet:' || p_worksheet_id::text in h.content) > 0
-- 				)
-- 			)
-- 	) into v_cite;
--
-- 	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
-- 	-- la fiche à qui essaierait des identifiants au hasard.
-- 	if not v_cite then
-- 		return null;
-- 	end if;
--
-- 	select jsonb_build_object(
-- 		'id', w.id,
-- 		'title', w.title,
-- 		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
-- 		'custom_title', w.custom_title,
-- 		'description', w.description,
-- 		'type', w.type,
-- 		'config', w.config,
-- 		'status', w.status,
-- 		'grades', w.grades,
-- 		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
-- 		'category', w.category,
-- 		'classifications', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'node_id', n.id,
-- 					'name', n.name,
-- 					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
-- 					'translations', n.translations,
-- 					'kind', n.kind,
-- 					'position', wc.position
-- 				) order by wc.position, n.name
-- 			)
-- 			from public.worksheet_classifications wc
-- 			join public.classification_nodes n on n.id = wc.node_id
-- 			where wc.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'translations', w.translations,
-- 		'total_points', w.total_points,
-- 		'estimated_duration_minutes', w.estimated_duration_minutes,
-- 		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
-- 		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
-- 		-- fiche est transmise (jamais celle d'un autre compte).
-- 		'style_id', w.style_id,
-- 		'template', (
-- 			select jsonb_build_object(
-- 				'id', t.id,
-- 				'name', t.name,
-- 				'description', t.description,
-- 				'style_id', t.style_id,
-- 				'template_content', t.template_content
-- 			)
-- 			from public.worksheet_templates t
-- 			join public.worksheet_styles st on st.id = t.style_id
-- 			where t.style_id = w.style_id
-- 				and t.form = 'worksheet'
-- 				and st.owner_id = w.created_by
-- 		),
-- 		'sections', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', s.id,
-- 					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
-- 					'line_id', s.line_id,
-- 					'worksheet_id', s.worksheet_id,
-- 					'title', s.title,
-- 					'instructions', s.instructions,
-- 					'position', s.position,
-- 					'points_total', s.points_total,
-- 					'translations', s.translations
-- 				) order by s.position
-- 			)
-- 			from public.worksheet_sections s
-- 			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
-- 		), '[]'::jsonb),
-- 		'exercises', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', we.id,
-- 					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
-- 					'line_id', we.line_id,
-- 					'worksheet_id', we.worksheet_id,
-- 					'exercise_id', we.exercise_id,
-- 					'section_id', we.section_id,
-- 					'position', we.position,
-- 					'points', we.points,
-- 					'is_essential', we.is_essential,
-- 					'custom_instructions', we.custom_instructions,
-- 					'variant_mode', we.variant_mode,
-- 					'variant_config', we.variant_config,
-- 					'variation_index', we.variation_index,
-- 					'translations', we.translations,
-- 					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
-- 					-- PDF du lien de partage a les mêmes cadres que celui du prof
-- 					'answer_frame_lines', we.answer_frame_lines,
-- 					'exercise', jsonb_build_object(
-- 						'id', e.id,
-- 						'title', e.title,
-- 						'variables', e.variables,
-- 						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
-- 						'shared', v.shared,
-- 						'variations', v.variations,
-- 						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
-- 						'generic_functions', v.generic_functions
-- 					)
-- 				) order by we.position
-- 			)
-- 			from public.worksheet_exercises we
-- 			join public.exercises e on e.id = we.exercise_id
-- 			join public.exercise_versions v on v.id = we.exercise_version_id
-- 			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
-- 		), '[]'::jsonb)
-- 	) into v_result
-- 	from public.worksheets w
-- 	where w.id = p_worksheet_id;
--
-- 	return v_result; end;
-- $function$;
--
-- CREATE OR REPLACE FUNCTION public.get_course_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
--  RETURNS jsonb
--  LANGUAGE plpgsql
--  SECURITY DEFINER
--  SET search_path TO 'public', 'pg_temp'
-- AS $function$
-- declare
-- 	v_class_id uuid;
-- 	v_visible boolean;
-- 	v_result jsonb;
-- begin
-- 	-- Garde de forme avant toute lecture.
-- 	if p_token is null or char_length(p_token) not between 16 and 64 then
-- 		return null;
-- 	end if;
-- 	if p_worksheet_id is null then
-- 		return null;
-- 	end if;
--
-- 	select t.class_id into v_class_id
-- 	from public.class_course_share_tokens t
-- 	join public.classes c on c.id = t.class_id
-- 	where t.token = p_token
-- 		and t.is_active
-- 		and (t.expires_at is null or t.expires_at > now())
-- 		and c.is_active;
--
-- 	if not found then
-- 		return null;
-- 	end if;
--
-- 	select exists (
-- 		select 1
-- 		from public.chapter_worksheets cw
-- 		join public.class_chapters ch on ch.id = cw.chapter_id
-- 		where cw.worksheet_id = p_worksheet_id
-- 			and ch.class_id = v_class_id
-- 			and ch.is_visible
-- 			and cw.published_at <= now()
-- 	)
-- 	and exists (
-- 		select 1
-- 		from public.worksheet_assignments wa
-- 		join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
-- 		where wa.worksheet_id = p_worksheet_id
-- 			and wac.class_id = v_class_id
-- 			and wa.status = 'active'
-- 			and (wa.available_from is null or wa.available_from <= now())
-- 	) into v_visible;
--
-- 	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
-- 	-- la fiche à qui essaierait des identifiants au hasard.
-- 	if not v_visible then
-- 		return null;
-- 	end if;
--
-- 	select jsonb_build_object(
-- 		'id', w.id,
-- 		'title', w.title,
-- 		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
-- 		'custom_title', w.custom_title,
-- 		'description', w.description,
-- 		'type', w.type,
-- 		'config', w.config,
-- 		'status', w.status,
-- 		'grades', w.grades,
-- 		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
-- 		'category', w.category,
-- 		'classifications', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'node_id', n.id,
-- 					'name', n.name,
-- 					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
-- 					'translations', n.translations,
-- 					'kind', n.kind,
-- 					'position', wc.position
-- 				) order by wc.position, n.name
-- 			)
-- 			from public.worksheet_classifications wc
-- 			join public.classification_nodes n on n.id = wc.node_id
-- 			where wc.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'translations', w.translations,
-- 		'total_points', w.total_points,
-- 		'estimated_duration_minutes', w.estimated_duration_minutes,
-- 		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
-- 		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
-- 		-- fiche est transmise (jamais celle d'un autre compte).
-- 		'style_id', w.style_id,
-- 		'template', (
-- 			select jsonb_build_object(
-- 				'id', t.id,
-- 				'name', t.name,
-- 				'description', t.description,
-- 				'style_id', t.style_id,
-- 				'template_content', t.template_content
-- 			)
-- 			from public.worksheet_templates t
-- 			join public.worksheet_styles st on st.id = t.style_id
-- 			where t.style_id = w.style_id
-- 				and t.form = 'worksheet'
-- 				and st.owner_id = w.created_by
-- 		),
-- 		'sections', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', s.id,
-- 					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
-- 					'line_id', s.line_id,
-- 					'worksheet_id', s.worksheet_id,
-- 					'title', s.title,
-- 					'instructions', s.instructions,
-- 					'position', s.position,
-- 					'points_total', s.points_total,
-- 					'translations', s.translations
-- 				) order by s.position
-- 			)
-- 			from public.worksheet_sections s
-- 			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
-- 		), '[]'::jsonb),
-- 		'exercises', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', we.id,
-- 					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
-- 					'line_id', we.line_id,
-- 					'worksheet_id', we.worksheet_id,
-- 					'exercise_id', we.exercise_id,
-- 					'section_id', we.section_id,
-- 					'position', we.position,
-- 					'points', we.points,
-- 					'is_essential', we.is_essential,
-- 					'custom_instructions', we.custom_instructions,
-- 					'variant_mode', we.variant_mode,
-- 					'variant_config', we.variant_config,
-- 					'variation_index', we.variation_index,
-- 					'translations', we.translations,
-- 					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
-- 					-- PDF du lien de partage a les mêmes cadres que celui du prof
-- 					'answer_frame_lines', we.answer_frame_lines,
-- 					'exercise', jsonb_build_object(
-- 						'id', e.id,
-- 						'title', e.title,
-- 						'variables', e.variables,
-- 						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
-- 						'shared', v.shared,
-- 						'variations', v.variations,
-- 						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
-- 						'generic_functions', v.generic_functions
-- 					)
-- 				) order by we.position
-- 			)
-- 			from public.worksheet_exercises we
-- 			join public.exercises e on e.id = we.exercise_id
-- 			join public.exercise_versions v on v.id = we.exercise_version_id
-- 			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
-- 		), '[]'::jsonb)
-- 	) into v_result
-- 	from public.worksheets w
-- 	where w.id = p_worksheet_id;
--
-- 	return v_result; end;
-- $function$;
--
-- CREATE OR REPLACE FUNCTION "public"."reorder_worksheet_exercises"("p_worksheet_id" "uuid", "p_exercises" "jsonb") RETURNS integer
--     LANGUAGE "plpgsql" SECURITY DEFINER
--     SET "search_path" TO 'public', 'pg_temp'
--     AS $$
-- DECLARE
--   v_updated_count INTEGER := 0;
--   v_user_id UUID;
--   v_is_authorized BOOLEAN;
-- BEGIN
--   -- Get current user
--   v_user_id := auth.uid();
--
--   -- Check authorization: user must be worksheet owner or admin
--   SELECT EXISTS (
--     SELECT 1 FROM worksheets w
--     LEFT JOIN profiles p ON p.id = v_user_id
--     WHERE w.id = p_worksheet_id
--     AND (w.created_by = v_user_id OR p.role = 'admin')
--   ) INTO v_is_authorized;
--
--   IF NOT v_is_authorized THEN
--     RAISE EXCEPTION 'Not authorized to modify this worksheet';
--   END IF;
--
--   -- Check worksheet is in draft status
--   IF NOT EXISTS (
--     SELECT 1 FROM worksheets
--     WHERE id = p_worksheet_id AND status = 'draft'
--   ) THEN
--     RAISE EXCEPTION 'Can only reorder exercises in draft worksheets';
--   END IF;
--
--   -- Use a temporary high offset to avoid unique constraint conflicts
--   -- First pass: move all to temporary positions
--   UPDATE worksheet_exercises we
--   SET position = we.position + 10000
--   FROM jsonb_to_recordset(p_exercises) AS x(id UUID, new_position INTEGER, new_section_id UUID)
--   WHERE we.id = x.id
--   AND we.worksheet_id = p_worksheet_id;
--
--   -- Second pass: set final positions and section_ids
--   UPDATE worksheet_exercises we
--   SET
--     position = x.new_position,
--     section_id = x.new_section_id
--   FROM jsonb_to_recordset(p_exercises) AS x(id UUID, new_position INTEGER, new_section_id UUID)
--   WHERE we.id = x.id
--   AND we.worksheet_id = p_worksheet_id;
--
--   GET DIAGNOSTICS v_updated_count = ROW_COUNT;
--
--   RETURN v_updated_count; END;
-- $$;
-- CREATE OR REPLACE FUNCTION "public"."reorder_worksheet_sections"("p_worksheet_id" "uuid", "p_sections" "jsonb") RETURNS integer
--     LANGUAGE "plpgsql" SECURITY DEFINER
--     SET "search_path" TO 'public', 'pg_temp'
--     AS $$
-- DECLARE
--   v_updated_count INTEGER := 0;
--   v_user_id UUID;
--   v_is_authorized BOOLEAN;
-- BEGIN
--   -- Get current user
--   v_user_id := auth.uid();
--
--   -- Check authorization: user must be worksheet owner or admin
--   SELECT EXISTS (
--     SELECT 1 FROM worksheets w
--     LEFT JOIN profiles p ON p.id = v_user_id
--     WHERE w.id = p_worksheet_id
--     AND (w.created_by = v_user_id OR p.role = 'admin')
--   ) INTO v_is_authorized;
--
--   IF NOT v_is_authorized THEN
--     RAISE EXCEPTION 'Not authorized to modify this worksheet';
--   END IF;
--
--   -- Check worksheet is in draft status
--   IF NOT EXISTS (
--     SELECT 1 FROM worksheets
--     WHERE id = p_worksheet_id AND status = 'draft'
--   ) THEN
--     RAISE EXCEPTION 'Can only reorder sections in draft worksheets';
--   END IF;
--
--   -- Use a temporary high offset to avoid unique constraint conflicts
--   -- First pass: move all to temporary positions
--   UPDATE worksheet_sections ws
--   SET position = ws.position + 10000
--   FROM jsonb_to_recordset(p_sections) AS x(id UUID, new_position INTEGER)
--   WHERE ws.id = x.id
--   AND ws.worksheet_id = p_worksheet_id;
--
--   -- Second pass: set final positions
--   UPDATE worksheet_sections ws
--   SET position = x.new_position
--   FROM jsonb_to_recordset(p_sections) AS x(id UUID, new_position INTEGER)
--   WHERE ws.id = x.id
--   AND ws.worksheet_id = p_worksheet_id;
--
--   GET DIAGNOSTICS v_updated_count = ROW_COUNT;
--
--   RETURN v_updated_count; END;
-- $$;
-- drop function if exists public.student_worksheet_version_total_points(uuid);
-- drop function if exists public.create_worksheet_version(uuid, text);
-- drop trigger if exists worksheet_versions_guard_delete on public.worksheet_versions;
-- drop function if exists public.worksheet_version_guard_delete();
-- drop trigger if exists worksheet_versions_guard_update on public.worksheet_versions;
-- drop function if exists public.worksheet_version_guard_update();
-- drop trigger if exists worksheets_total_points_to_version on public.worksheets;
-- drop function if exists public.worksheet_total_points_to_version();
-- create or replace function public.worksheet_first_version()
-- returns trigger
-- language plpgsql
-- set search_path = public, pg_temp
-- as $$
-- begin
-- 	insert into public.worksheet_versions (worksheet_id, number, status)
-- 	values (new.id, 1, 'ready');
-- 	return new; end;
-- $$;
-- alter table public.worksheet_versions drop column if exists total_points;
-- ROLLBACK:END

-- ============================================================================
-- 1. TOTAL FIXÉ À LA MAIN PORTÉ PAR LA VERSION (Q6)
-- ============================================================================

alter table public.worksheet_versions
	add column total_points numeric(10, 2)
		check (total_points is null or total_points >= 0);

comment on column public.worksheet_versions.total_points is
	'Total de points fixé à la main pour cette version (ADR 0050, Q6) ; null = total calculé.';

update public.worksheet_versions v
set total_points = w.total_points
from public.worksheets w
where w.id = v.worksheet_id and w.total_points is not null;

-- Une fiche neuve passe son total à sa v1.
create or replace function public.worksheet_first_version()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	insert into public.worksheet_versions (worksheet_id, number, status, total_points)
	values (new.id, 1, 'ready', new.total_points);
	return new;
end;
$$;

-- Le code d'avant (en prod entre `db:migrate` et `deploy:prod`) écrit le total sur la fiche : il
-- va dans la dernière version. Le nouveau code n'écrit plus `worksheets.total_points`.
create function public.worksheet_total_points_to_version()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	update public.worksheet_versions v
	set total_points = new.total_points
	where v.id = (
		select lv.id from public.worksheet_versions lv
		where lv.worksheet_id = new.id
		order by lv.number desc
		limit 1
	);
	return new;
end;
$$;

create trigger worksheets_total_points_to_version
	after update of total_points on public.worksheets
	for each row
	when (new.total_points is distinct from old.total_points)
	execute function public.worksheet_total_points_to_version();

-- ============================================================================
-- 2. « NOUVELLE VERSION » : RECOPIE DE LA DERNIÈRE
-- ============================================================================

create function public.create_worksheet_version(p_worksheet_id uuid, p_note text default null)
returns public.worksheet_versions
language plpgsql
security invoker
set search_path = ''
as $$
declare
	v_last public.worksheet_versions;
	v_created public.worksheet_versions;
begin
	-- Verrou sur la fiche : deux créations simultanées passent l'une après l'autre, la seconde
	-- lit la version créée par la première (et bute sur Q10). Il faut le droit d'écrire la fiche.
	perform 1 from public.worksheets w where w.id = p_worksheet_id for update;
	if not found then
		raise exception 'worksheet not found' using errcode = 'P0002';
	end if;

	select v.* into v_last
	from public.worksheet_versions v
	where v.worksheet_id = p_worksheet_id
	order by v.number desc
	limit 1;
	if v_last.id is null then
		raise exception 'worksheet not found' using errcode = 'P0002';
	end if;
	-- Q10 : une seule version en préparation à la fois
	if v_last.status = 'preparing' then
		raise exception 'last version is still preparing' using errcode = 'VF001';
	end if;

	insert into public.worksheet_versions (worksheet_id, number, note, status, total_points)
	values (
		p_worksheet_id,
		v_last.number + 1,
		nullif(btrim(p_note), ''),
		'preparing',
		v_last.total_points
	)
	returning * into v_created;

	-- Sections : mêmes champs, même référence fixe
	insert into public.worksheet_sections (
		worksheet_id, worksheet_version_id, line_id, title, instructions, position, points_total,
		translations
	)
	select
		s.worksheet_id, v_created.id, s.line_id, s.title, s.instructions, s.position,
		s.points_total, s.translations
	from public.worksheet_sections s
	where s.worksheet_version_id = v_last.id;

	-- Lignes : mêmes champs, même référence fixe ; la section est sa copie (même référence fixe)
	insert into public.worksheet_exercises (
		worksheet_id, worksheet_version_id, line_id, section_id, exercise_id, exercise_version_id,
		position, points, custom_instructions, translations, is_essential, correction_visible,
		answer_frame_lines, variant_config, variant_mode, variation_index
	)
	select
		we.worksheet_id, v_created.id, we.line_id, ns.id, we.exercise_id, we.exercise_version_id,
		we.position, we.points, we.custom_instructions, we.translations, we.is_essential,
		we.correction_visible, we.answer_frame_lines, we.variant_config, we.variant_mode,
		we.variation_index
	from public.worksheet_exercises we
	left join public.worksheet_sections os on os.id = we.section_id
	left join public.worksheet_sections ns
		on ns.worksheet_version_id = v_created.id and ns.line_id = os.line_id
	where we.worksheet_version_id = v_last.id;

	return v_created;
end;
$$;

comment on function public.create_worksheet_version(uuid, text) is
	'Nouvelle version d''une fiche : recopie de la derniere, en preparation (ADR 0050). Refus VF001 si la derniere est en preparation. Droits de l''appelant.';

revoke all on function public.create_worksheet_version(uuid, text) from public, anon;
grant execute on function public.create_worksheet_version(uuid, text) to authenticated, service_role;

-- ============================================================================
-- 3. GARDES SUR UNE VERSION
-- ============================================================================

create function public.worksheet_version_guard_delete()
returns trigger
language plpgsql
-- DEFINER : la garde doit voir TOUTES les affectations et tous les signalements, pas seulement
-- ceux que la RLS montre à l'appelant (un prof ne lit que les affectations qu'il a créées). Elle ne
-- rend aucune donnée, seulement un refus.
security definer
set search_path = public, pg_temp
as $$
begin
	-- Garde d'appelant : seuls un prof ou un admin (ou le service, cascades comprises) arrivent ici
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
		raise exception 'version change refused' using errcode = 'insufficient_privilege';
	end if;
	-- Suppression de la fiche entière (cascade) : elle emporte tout, comme avant
	if not exists (select 1 from public.worksheets w where w.id = old.worksheet_id) then
		return old;
	end if;
	if not exists (
		select 1 from public.worksheet_versions v
		where v.worksheet_id = old.worksheet_id and v.id <> old.id
	) then
		raise exception 'only version of the worksheet' using errcode = 'VF002';
	end if;
	-- Un signalement d'élève cite une ligne de la version : la cascade l'effacerait (A10)
	if exists (
		select 1
		from public.worksheet_error_reports r
		join public.worksheet_exercises we on we.id = r.worksheet_exercise_id
		where we.worksheet_version_id = old.id
	) then
		raise exception 'version cited by an error report' using errcode = 'VF003';
	end if;
	return old;
end;
$$;

alter function public.worksheet_version_guard_delete() owner to postgres;
revoke execute on function public.worksheet_version_guard_delete() from public, anon, authenticated;

create trigger worksheet_versions_guard_delete
	before delete on public.worksheet_versions
	for each row execute function public.worksheet_version_guard_delete();

create function public.worksheet_version_guard_update()
returns trigger
language plpgsql
-- DEFINER : la garde doit voir TOUTES les affectations et tous les signalements, pas seulement
-- ceux que la RLS montre à l'appelant (un prof ne lit que les affectations qu'il a créées). Elle ne
-- rend aucune donnée, seulement un refus.
security definer
set search_path = public, pg_temp
as $$
begin
	-- Garde d'appelant : seuls un prof ou un admin (ou le service, cascades comprises) arrivent ici
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher_or_admin() then
		raise exception 'version change refused' using errcode = 'insufficient_privilege';
	end if;
	if new.number <> old.number or new.worksheet_id <> old.worksheet_id then
		raise exception 'version number and worksheet are fixed' using errcode = 'VF005';
	end if;
	-- Q11 : une version prête redevient « en préparation » si aucune affectation ne l'utilise
	if old.status = 'ready' and new.status = 'preparing' and exists (
		select 1 from public.worksheet_assignments wa where wa.worksheet_version_id = old.id
	) then
		raise exception 'version used by an assignment' using errcode = 'VF004';
	end if;
	-- Q10 : une seule version en préparation à la fois, retour en préparation compris
	if old.status = 'ready' and new.status = 'preparing' and exists (
		select 1 from public.worksheet_versions o
		where o.worksheet_id = old.worksheet_id and o.id <> old.id and o.status = 'preparing'
	) then
		raise exception 'another version is preparing' using errcode = 'VF001';
	end if;
	return new;
end;
$$;

alter function public.worksheet_version_guard_update() owner to postgres;
revoke execute on function public.worksheet_version_guard_update() from public, anon, authenticated;

create trigger worksheet_versions_guard_update
	before update on public.worksheet_versions
	for each row execute function public.worksheet_version_guard_update();

-- ============================================================================
-- 4. LE TOTAL POUR L'ÉLÈVE (Q9)
-- ============================================================================

-- L'élève ne lit aucune version (la note peut nommer une classe) : il reçoit le total de la
-- version de SON affectation, rien d'autre. `null` pour tout autre appelant (le prof lit la
-- version directement).
create function public.student_worksheet_version_total_points(p_version_id uuid)
returns numeric
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select v.total_points
	from public.worksheet_versions v
	where v.id = p_version_id
		and public.student_has_worksheet_version_access(p_version_id);
$$;

revoke all on function public.student_worksheet_version_total_points(uuid) from public, anon;
grant execute on function public.student_worksheet_version_total_points(uuid) to authenticated, service_role;

-- ============================================================================
-- 5. LIENS DE PARTAGE : LE TOTAL DE LA VERSION MONTRÉE
-- ============================================================================

CREATE OR REPLACE FUNCTION public.get_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
declare
	v_class_id uuid;
	v_cite boolean;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;
	if p_worksheet_id is null then
		return null;
	end if;

	select t.class_id into v_class_id
	from public.class_journal_share_tokens t
	join public.classes c on c.id = t.class_id
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now())
		and c.is_active;

	if not found then
		return null;
	end if;

	-- La fiche est-elle CITÉE dans une séance visible de ce cahier ?
	-- Dans son contenu de cours, OU dans l'un de ses travaux à faire.
	select exists (
		select 1
		from public.class_journal_entries e
		where e.class_id = v_class_id
			and e.is_published
			and e.entry_date <= current_date
			and (
				position('[[worksheet:' || p_worksheet_id::text in coalesce(e.lesson_content, '')) > 0
				or exists (
					select 1
					from public.journal_entry_homework h
					where h.entry_id = e.id
						and position('[[worksheet:' || p_worksheet_id::text in h.content) > 0
				)
			)
	) into v_cite;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_cite then
		return null;
	end if;

	select jsonb_build_object(
		'id', w.id,
		'title', w.title,
		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
		'custom_title', w.custom_title,
		'description', w.description,
		'type', w.type,
		'config', w.config,
		'status', w.status,
		'grades', w.grades,
		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
		'category', w.category,
		'classifications', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'node_id', n.id,
					'name', n.name,
					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
					'translations', n.translations,
					'kind', n.kind,
					'position', wc.position
				) order by wc.position, n.name
			)
			from public.worksheet_classifications wc
			join public.classification_nodes n on n.id = wc.node_id
			where wc.worksheet_id = w.id
		), '[]'::jsonb),
		'translations', w.translations,
		'total_points', (
			-- Total fixé à la main : celui de la version montrée (ADR 0050, Q6)
			select wv.total_points from public.worksheet_versions wv
			where wv.id = public.latest_ready_worksheet_version(w.id)
		),
		'estimated_duration_minutes', w.estimated_duration_minutes,
		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
		-- fiche est transmise (jamais celle d'un autre compte).
		'style_id', w.style_id,
		'template', (
			select jsonb_build_object(
				'id', t.id,
				'name', t.name,
				'description', t.description,
				'style_id', t.style_id,
				'template_content', t.template_content
			)
			from public.worksheet_templates t
			join public.worksheet_styles st on st.id = t.style_id
			where t.style_id = w.style_id
				and t.form = 'worksheet'
				and st.owner_id = w.created_by
		),
		'sections', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', s.id,
					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
					'line_id', s.line_id,
					'worksheet_id', s.worksheet_id,
					'title', s.title,
					'instructions', s.instructions,
					'position', s.position,
					'points_total', s.points_total,
					'translations', s.translations
				) order by s.position
			)
			from public.worksheet_sections s
			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb),
		'exercises', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', we.id,
					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
					'line_id', we.line_id,
					'worksheet_id', we.worksheet_id,
					'exercise_id', we.exercise_id,
					'section_id', we.section_id,
					'position', we.position,
					'points', we.points,
					'is_essential', we.is_essential,
					'custom_instructions', we.custom_instructions,
					'variant_mode', we.variant_mode,
					'variant_config', we.variant_config,
					'variation_index', we.variation_index,
					'translations', we.translations,
					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
					-- PDF du lien de partage a les mêmes cadres que celui du prof
					'answer_frame_lines', we.answer_frame_lines,
					'exercise', jsonb_build_object(
						'id', e.id,
						'title', e.title,
						'variables', e.variables,
						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
						'shared', v.shared,
						'variations', v.variations,
						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
						'generic_functions', v.generic_functions
					)
				) order by we.position
			)
			from public.worksheet_exercises we
			join public.exercises e on e.id = we.exercise_id
			join public.exercise_versions v on v.id = we.exercise_version_id
			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb)
	) into v_result
	from public.worksheets w
	where w.id = p_worksheet_id;

	return v_result;
end;
$function$;

CREATE OR REPLACE FUNCTION public.get_course_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
declare
	v_class_id uuid;
	v_visible boolean;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;
	if p_worksheet_id is null then
		return null;
	end if;

	select t.class_id into v_class_id
	from public.class_course_share_tokens t
	join public.classes c on c.id = t.class_id
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now())
		and c.is_active;

	if not found then
		return null;
	end if;

	select exists (
		select 1
		from public.chapter_worksheets cw
		join public.class_chapters ch on ch.id = cw.chapter_id
		where cw.worksheet_id = p_worksheet_id
			and ch.class_id = v_class_id
			and ch.is_visible
			and cw.published_at <= now()
	)
	and exists (
		select 1
		from public.worksheet_assignments wa
		join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
		where wa.worksheet_id = p_worksheet_id
			and wac.class_id = v_class_id
			and wa.status = 'active'
			and (wa.available_from is null or wa.available_from <= now())
	) into v_visible;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_visible then
		return null;
	end if;

	select jsonb_build_object(
		'id', w.id,
		'title', w.title,
		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
		'custom_title', w.custom_title,
		'description', w.description,
		'type', w.type,
		'config', w.config,
		'status', w.status,
		'grades', w.grades,
		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
		'category', w.category,
		'classifications', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'node_id', n.id,
					'name', n.name,
					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
					'translations', n.translations,
					'kind', n.kind,
					'position', wc.position
				) order by wc.position, n.name
			)
			from public.worksheet_classifications wc
			join public.classification_nodes n on n.id = wc.node_id
			where wc.worksheet_id = w.id
		), '[]'::jsonb),
		'translations', w.translations,
		'total_points', (
			-- Total fixé à la main : celui de la version montrée (ADR 0050, Q6)
			select wv.total_points from public.worksheet_versions wv
			where wv.id = public.latest_ready_worksheet_version(w.id)
		),
		'estimated_duration_minutes', w.estimated_duration_minutes,
		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
		-- fiche est transmise (jamais celle d'un autre compte).
		'style_id', w.style_id,
		'template', (
			select jsonb_build_object(
				'id', t.id,
				'name', t.name,
				'description', t.description,
				'style_id', t.style_id,
				'template_content', t.template_content
			)
			from public.worksheet_templates t
			join public.worksheet_styles st on st.id = t.style_id
			where t.style_id = w.style_id
				and t.form = 'worksheet'
				and st.owner_id = w.created_by
		),
		'sections', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', s.id,
					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
					'line_id', s.line_id,
					'worksheet_id', s.worksheet_id,
					'title', s.title,
					'instructions', s.instructions,
					'position', s.position,
					'points_total', s.points_total,
					'translations', s.translations
				) order by s.position
			)
			from public.worksheet_sections s
			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb),
		'exercises', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', we.id,
					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
					'line_id', we.line_id,
					'worksheet_id', we.worksheet_id,
					'exercise_id', we.exercise_id,
					'section_id', we.section_id,
					'position', we.position,
					'points', we.points,
					'is_essential', we.is_essential,
					'custom_instructions', we.custom_instructions,
					'variant_mode', we.variant_mode,
					'variant_config', we.variant_config,
					'variation_index', we.variation_index,
					'translations', we.translations,
					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
					-- PDF du lien de partage a les mêmes cadres que celui du prof
					'answer_frame_lines', we.answer_frame_lines,
					'exercise', jsonb_build_object(
						'id', e.id,
						'title', e.title,
						'variables', e.variables,
						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
						'shared', v.shared,
						'variations', v.variations,
						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
						'generic_functions', v.generic_functions
					)
				) order by we.position
			)
			from public.worksheet_exercises we
			join public.exercises e on e.id = we.exercise_id
			join public.exercise_versions v on v.id = we.exercise_version_id
			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb)
	) into v_result
	from public.worksheets w
	where w.id = p_worksheet_id;

	return v_result;
end;
$function$;

-- ============================================================================
-- 6. RÉORDONNER UNE VERSION EN PRÉPARATION (fiche publiée comprise)
-- ============================================================================

CREATE OR REPLACE FUNCTION "public"."reorder_worksheet_exercises"("p_worksheet_id" "uuid", "p_exercises" "jsonb") RETURNS integer
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
  v_updated_count INTEGER := 0;
  v_user_id UUID;
  v_is_authorized BOOLEAN;
BEGIN
  -- Get current user
  v_user_id := auth.uid();

  -- Check authorization: user must be worksheet owner or admin
  SELECT EXISTS (
    SELECT 1 FROM worksheets w
    LEFT JOIN profiles p ON p.id = v_user_id
    WHERE w.id = p_worksheet_id
    AND (w.created_by = v_user_id OR p.role = 'admin')
  ) INTO v_is_authorized;

  IF NOT v_is_authorized THEN
    RAISE EXCEPTION 'Not authorized to modify this worksheet';
  END IF;

  -- Contenu modifiable (ADR 0050, PR 1b) : fiche brouillon, OU toutes les lignes déplacées
  -- appartiennent à une version en préparation (fiche publiée comprise)
  IF NOT EXISTS (
    SELECT 1 FROM worksheets
    WHERE id = p_worksheet_id AND status = 'draft'
  ) AND EXISTS (
    SELECT 1
    FROM jsonb_to_recordset(p_exercises) AS x(id UUID, new_position INTEGER, new_section_id UUID)
    LEFT JOIN worksheet_exercises we ON we.id = x.id AND we.worksheet_id = p_worksheet_id
    LEFT JOIN worksheet_versions v ON v.id = we.worksheet_version_id
    WHERE v.status IS DISTINCT FROM 'preparing'
  ) THEN
    RAISE EXCEPTION 'Can only reorder exercises in draft worksheets or preparing versions';
  END IF;

  -- Use a temporary high offset to avoid unique constraint conflicts
  -- First pass: move all to temporary positions
  UPDATE worksheet_exercises we
  SET position = we.position + 10000
  FROM jsonb_to_recordset(p_exercises) AS x(id UUID, new_position INTEGER, new_section_id UUID)
  WHERE we.id = x.id
  AND we.worksheet_id = p_worksheet_id;

  -- Second pass: set final positions and section_ids
  UPDATE worksheet_exercises we
  SET
    position = x.new_position,
    section_id = x.new_section_id
  FROM jsonb_to_recordset(p_exercises) AS x(id UUID, new_position INTEGER, new_section_id UUID)
  WHERE we.id = x.id
  AND we.worksheet_id = p_worksheet_id;

  GET DIAGNOSTICS v_updated_count = ROW_COUNT;

  RETURN v_updated_count;
END;
$$;

CREATE OR REPLACE FUNCTION "public"."reorder_worksheet_sections"("p_worksheet_id" "uuid", "p_sections" "jsonb") RETURNS integer
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
  v_updated_count INTEGER := 0;
  v_user_id UUID;
  v_is_authorized BOOLEAN;
BEGIN
  -- Get current user
  v_user_id := auth.uid();

  -- Check authorization: user must be worksheet owner or admin
  SELECT EXISTS (
    SELECT 1 FROM worksheets w
    LEFT JOIN profiles p ON p.id = v_user_id
    WHERE w.id = p_worksheet_id
    AND (w.created_by = v_user_id OR p.role = 'admin')
  ) INTO v_is_authorized;

  IF NOT v_is_authorized THEN
    RAISE EXCEPTION 'Not authorized to modify this worksheet';
  END IF;

  -- Contenu modifiable (ADR 0050, PR 1b) : fiche brouillon, OU toutes les lignes déplacées
  -- appartiennent à une version en préparation (fiche publiée comprise)
  IF NOT EXISTS (
    SELECT 1 FROM worksheets
    WHERE id = p_worksheet_id AND status = 'draft'
  ) AND EXISTS (
    SELECT 1
    FROM jsonb_to_recordset(p_sections) AS x(id UUID, new_position INTEGER)
    LEFT JOIN worksheet_sections ws ON ws.id = x.id AND ws.worksheet_id = p_worksheet_id
    LEFT JOIN worksheet_versions v ON v.id = ws.worksheet_version_id
    WHERE v.status IS DISTINCT FROM 'preparing'
  ) THEN
    RAISE EXCEPTION 'Can only reorder sections in draft worksheets or preparing versions';
  END IF;

  -- Use a temporary high offset to avoid unique constraint conflicts
  -- First pass: move all to temporary positions
  UPDATE worksheet_sections ws
  SET position = ws.position + 10000
  FROM jsonb_to_recordset(p_sections) AS x(id UUID, new_position INTEGER)
  WHERE ws.id = x.id
  AND ws.worksheet_id = p_worksheet_id;

  -- Second pass: set final positions
  UPDATE worksheet_sections ws
  SET position = x.new_position
  FROM jsonb_to_recordset(p_sections) AS x(id UUID, new_position INTEGER)
  WHERE ws.id = x.id
  AND ws.worksheet_id = p_worksheet_id;

  GET DIAGNOSTICS v_updated_count = ROW_COUNT;

  RETURN v_updated_count;
END;
$$;
