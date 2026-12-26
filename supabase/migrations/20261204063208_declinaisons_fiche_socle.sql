-- Déclinaisons d'une fiche : le socle invisible (ADR 0050, PR 2a)
-- ===============================================================
--
-- Chantier versions-fiches, PR 2a. Une fiche a des DÉCLINAISONS (points 8 à 13 de l'ADR 0050) :
-- une principale, sans nom, et d'autres nommées par le prof (« Autonomes », « Soutien »). Une
-- ligne de fiche est dans TOUTES les déclinaisons, sauf celles d'où elle est exclue. Une
-- affectation désigne une déclinaison. Rien ne change à l'écran : aucun écran ne crée encore de
-- déclinaison (2b), aucun n'en choisit une à l'affectation (2c).
--
-- 1. `worksheet_tracks` : les déclinaisons d'une fiche (elles appartiennent à la fiche, B7). Une
--    principale par fiche, créée pour chaque fiche (reprise et déclencheur), sans nom, ni
--    renommée ni supprimée tant que la fiche existe (VF008). Nom unique dans la fiche, casse
--    ignorée (B15).
-- 2. `worksheet_exercise_track_exclusions` : une ligne exclue d'une déclinaison. Le contenu d'une
--    déclinaison appartient donc à la version (B7) et une déclinaison neuve contient tout (B2,
--    B3). Une ligne exclue de toutes les déclinaisons est refusée (B12, VF009), comme la
--    suppression d'une déclinaison qui laisserait une ligne sans déclinaison (VF010).
-- 3. Une affectation désigne une déclinaison de SA fiche (clé composée, B14), la principale par
--    défaut ; reprise : toutes les affectations désignent la principale. Une déclinaison utilisée
--    par une affectation ne se supprime pas (clé NO ACTION, B11).
-- 4. « Nouvelle version » recopie les exclusions (B7).
-- 5. L'élève ne lit que les lignes de la déclinaison de son affectation (B10), et une section
--    seulement si l'une de ses lignes lui est lisible, ou si elle est vide (Q17). Même règle pour
--    l'exercice lu par une fiche (`student_has_exercise_access`).
-- 6. Liens de partage (cahier de texte, cours) : la principale de la dernière version prête.
--
-- Question d'accès (« qui pourra lire quoi, qu'il ne pouvait pas lire avant ? »), tranchée par
-- David le 2026-12-04 (Q16) : PERSONNE. Les profs qui lisent une fiche lisent les noms de ses
-- déclinaisons et les exclusions, comme la note d'une version : aujourd'hui l'auteur et l'admin
-- seuls (la RLS de `worksheets` ne montre pas la fiche d'un collègue). L'élève ne lit jamais une déclinaison ni une exclusion (son affectation
-- porte un identifiant opaque) ; il PERD les lignes des autres déclinaisons (Q4) et les sections
-- qui n'ont que de ces lignes (Q17). Le lecteur d'un lien de partage perd les lignes exclues de
-- la principale (aucune aujourd'hui).
--
-- Additive (deux tables, une colonne, des fonctions) ; les données en place ne changent pas de
-- sens : chaque fiche reçoit sa principale, aucune exclusion, chaque affectation la principale.
--
-- Rollback : remet les fonctions et les policies de la 1a et de la 1b, puis retire colonne,
-- tables et fonctions. Joué par tests/integration/versions-fiche-declinaisons.test.ts.
--
-- ROLLBACK:BEGIN
-- -- Fonctions et policies d'avant (1a, 1b)
--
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
-- 				-- L'élève : la version de SON affectation, aucune autre (ADR 0050, Q4)
-- 				or public.student_has_worksheet_version_access(worksheet_exercises.worksheet_version_id)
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
-- 				-- L'élève : la version de SON affectation, aucune autre (ADR 0050, Q4)
-- 				or public.student_has_worksheet_version_access(worksheet_sections.worksheet_version_id)
-- 			)
-- 	)
-- 	);
--
-- CREATE OR REPLACE FUNCTION public.student_has_exercise_access(p_exercise_id uuid)
--  RETURNS boolean
--  LANGUAGE sql
--  STABLE SECURITY DEFINER
--  SET search_path TO 'public', 'pg_temp'
-- AS $function$
-- 	select
-- 		-- Par une fiche distribuée à l'élève (inchangé)
-- 		exists (
-- 			select 1
-- 			from worksheet_exercises we
-- 			where we.exercise_id = p_exercise_id
-- 				and public.student_has_worksheet_version_access(we.worksheet_version_id)
-- 		)
-- 		-- Par une assignation hors fiche, active, à lui ou à sa classe
-- 		or exists (
-- 			select 1
-- 			from exercise_assignments ea
-- 			-- L'assignation ne compte que si elle vient de l'AUTEUR de l'exercice
-- 			join exercises e on e.id = ea.exercise_id and e.created_by = ea.assigned_by
-- 			where ea.exercise_id = p_exercise_id
-- 				and ea.is_active = true
-- 				and (
-- 					(ea.assigned_to_type = 'student' and ea.student_id = auth.uid())
-- 					or (
-- 						ea.assigned_to_type = 'class'
-- 						and ea.class_id in (
-- 							select cm.class_id
-- 							from class_members cm
-- 							where cm.student_id = auth.uid()
-- 								and cm.status = 'active'
-- 						)
-- 					)
-- 				)
-- 		);
-- $function$;
--
-- CREATE OR REPLACE FUNCTION public.create_worksheet_version(p_worksheet_id uuid, p_note text default null)
-- returns public.worksheet_versions
-- language plpgsql
-- security invoker
-- set search_path = ''
-- as $$
-- declare
-- 	v_last public.worksheet_versions;
-- 	v_created public.worksheet_versions;
-- begin
-- 	-- Verrou sur la fiche : deux créations simultanées passent l'une après l'autre, la seconde
-- 	-- lit la version créée par la première (et bute sur Q10). Il faut le droit d'écrire la fiche.
-- 	perform 1 from public.worksheets w where w.id = p_worksheet_id for update;
-- 	if not found then
-- 		raise exception 'worksheet not found' using errcode = 'P0002';
-- 	end if;
--
-- 	select v.* into v_last
-- 	from public.worksheet_versions v
-- 	where v.worksheet_id = p_worksheet_id
-- 	order by v.number desc
-- 	limit 1;
-- 	if v_last.id is null then
-- 		raise exception 'worksheet not found' using errcode = 'P0002';
-- 	end if;
-- 	-- Q10 : une seule version en préparation à la fois
-- 	if v_last.status = 'preparing' then
-- 		raise exception 'last version is still preparing' using errcode = 'VF001';
-- 	end if;
--
-- 	insert into public.worksheet_versions (worksheet_id, number, note, status, total_points)
-- 	values (
-- 		p_worksheet_id,
-- 		v_last.number + 1,
-- 		nullif(btrim(p_note), ''),
-- 		'preparing',
-- 		v_last.total_points
-- 	)
-- 	returning * into v_created;
--
-- 	-- Sections : mêmes champs, même référence fixe
-- 	insert into public.worksheet_sections (
-- 		worksheet_id, worksheet_version_id, line_id, title, instructions, position, points_total,
-- 		translations
-- 	)
-- 	select
-- 		s.worksheet_id, v_created.id, s.line_id, s.title, s.instructions, s.position,
-- 		s.points_total, s.translations
-- 	from public.worksheet_sections s
-- 	where s.worksheet_version_id = v_last.id;
--
-- 	-- Lignes : mêmes champs, même référence fixe ; la section est sa copie (même référence fixe)
-- 	insert into public.worksheet_exercises (
-- 		worksheet_id, worksheet_version_id, line_id, section_id, exercise_id, exercise_version_id,
-- 		position, points, custom_instructions, translations, is_essential, correction_visible,
-- 		answer_frame_lines, variant_config, variant_mode, variation_index
-- 	)
-- 	select
-- 		we.worksheet_id, v_created.id, we.line_id, ns.id, we.exercise_id, we.exercise_version_id,
-- 		we.position, we.points, we.custom_instructions, we.translations, we.is_essential,
-- 		we.correction_visible, we.answer_frame_lines, we.variant_config, we.variant_mode,
-- 		we.variation_index
-- 	from public.worksheet_exercises we
-- 	left join public.worksheet_sections os on os.id = we.section_id
-- 	left join public.worksheet_sections ns
-- 		on ns.worksheet_version_id = v_created.id and ns.line_id = os.line_id
-- 	where we.worksheet_version_id = v_last.id;
--
-- 	return v_created; end;
-- $$;
--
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
-- 		'total_points', (
-- 			-- Total fixé à la main : celui de la version montrée (ADR 0050, Q6)
-- 			select wv.total_points from public.worksheet_versions wv
-- 			where wv.id = public.latest_ready_worksheet_version(w.id)
-- 		),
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
-- 		'total_points', (
-- 			-- Total fixé à la main : celui de la version montrée (ADR 0050, Q6)
-- 			select wv.total_points from public.worksheet_versions wv
-- 			where wv.id = public.latest_ready_worksheet_version(w.id)
-- 		),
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
-- drop trigger worksheet_assignments_default_track on public.worksheet_assignments;
-- drop function public.worksheet_assignment_default_track();
-- alter table public.worksheet_assignments drop column worksheet_track_id;
-- drop function public.student_has_worksheet_section_access(uuid);
-- drop function public.student_has_worksheet_line_access(uuid);
-- drop function public.student_reaches_worksheet_assignment(uuid);
-- drop table public.worksheet_exercise_track_exclusions;
-- drop function public.worksheet_exclusion_guard();
-- alter table public.worksheet_exercises drop constraint worksheet_exercises_worksheet_id_id_key;
-- drop trigger worksheets_main_track on public.worksheets;
-- drop function public.worksheet_main_track();
-- drop table public.worksheet_tracks;
-- drop function public.worksheet_track_guard();
-- ROLLBACK:END

-- ============================================================================
-- 1. LES DÉCLINAISONS D'UNE FICHE
-- ============================================================================

create table public.worksheet_tracks (
	id uuid primary key default gen_random_uuid(),
	worksheet_id uuid not null references public.worksheets (id) on delete cascade,
	-- La principale n'a pas de nom (« Principale » à l'écran, Q20) ; les autres en ont un. Le nom
	-- peut nommer un élève (« Aménagée — Léa ») : jamais lu par un élève (D6)
	is_main boolean not null default false,
	name text check (name is null or (char_length(btrim(name)) between 1 and 60 and name = btrim(name))),
	position integer not null default 0,
	created_at timestamptz not null default now(),
	updated_at timestamptz not null default now(),
	constraint worksheet_tracks_main_has_no_name check (is_main = (name is null)),
	-- Cible des clés composées : une exclusion, une affectation pointent une déclinaison de LEUR
	-- fiche (B14)
	constraint worksheet_tracks_worksheet_id_id_key unique (worksheet_id, id)
);

comment on table public.worksheet_tracks is
	'Déclinaisons d''une fiche (ADR 0050, points 8 à 13) : une principale sans nom, d''autres nommées par le prof ; une affectation désigne la sienne. Jamais lues par un élève.';

create unique index worksheet_tracks_one_main on public.worksheet_tracks (worksheet_id) where is_main;
create unique index worksheet_tracks_name_unique
	on public.worksheet_tracks (worksheet_id, lower(name)) where name is not null;

create trigger worksheet_tracks_updated_at
	before update on public.worksheet_tracks
	for each row execute function public.update_updated_at_column();

alter table public.worksheet_tracks enable row level security;

revoke all on public.worksheet_tracks from public, anon, authenticated;
grant select, insert, update, delete on public.worksheet_tracks to authenticated;
grant all on public.worksheet_tracks to service_role;

-- Lecture : un prof ou l'admin qui lit la fiche, comme les versions. Jamais un élève (D6).
create policy "Teachers read tracks of readable worksheets" on public.worksheet_tracks
	for select to authenticated
	using (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheets w where w.id = worksheet_tracks.worksheet_id)
	);

create policy "Authors manage tracks of own worksheets" on public.worksheet_tracks
	for all to authenticated
	using (
		exists (
			select 1 from public.worksheets w
			where w.id = worksheet_tracks.worksheet_id
				and (w.created_by = (select auth.uid()) or public.is_admin())
		)
	)
	with check (
		exists (
			select 1 from public.worksheets w
			where w.id = worksheet_tracks.worksheet_id
				and (w.created_by = (select auth.uid()) or public.is_admin())
		)
	);

-- Reprise : chaque fiche reçoit sa principale.
insert into public.worksheet_tracks (worksheet_id, is_main, created_at)
select w.id, true, w.created_at
from public.worksheets w;

-- Une fiche neuve reçoit sa principale.
create function public.worksheet_main_track()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	insert into public.worksheet_tracks (worksheet_id, is_main) values (new.id, true);
	return new;
end;
$$;

create trigger worksheets_main_track
	after insert on public.worksheets
	for each row execute function public.worksheet_main_track();

-- La principale ne se supprime pas, ne change pas de fiche, ne perd pas son rôle (VF008) ; une
-- déclinaison ne devient pas principale. Supprimer la fiche l'emporte : la cascade passe après la
-- suppression de la fiche, que la garde ne voit plus.
create function public.worksheet_track_guard()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	if tg_op = 'DELETE' then
		if not exists (select 1 from public.worksheets w where w.id = old.worksheet_id) then
			return old;
		end if;
		if old.is_main then
			raise exception 'main track cannot be deleted' using errcode = 'VF008';
		end if;
		-- Verrou sur la fiche : une exclusion écrite en même temps attend, puis compte sans cette
		-- déclinaison (même verrou que la garde des exclusions)
		perform 1 from public.worksheets w where w.id = old.worksheet_id for no key update;
		-- B12 : une ligne qui n'est que dans cette déclinaison resterait sans déclinaison
		if exists (
			select 1
			from public.worksheet_exercises we
			where we.worksheet_id = old.worksheet_id
				and not exists (
					select 1 from public.worksheet_exercise_track_exclusions x
					where x.worksheet_exercise_id = we.id and x.track_id = old.id
				)
				and (
					select count(*) from public.worksheet_exercise_track_exclusions x
					where x.worksheet_exercise_id = we.id
				) = (
					select count(*) - 1 from public.worksheet_tracks t
					where t.worksheet_id = old.worksheet_id
				)
		) then
			raise exception 'an exercise would be in no track' using errcode = 'VF010';
		end if;
		return old;
	end if;
	if new.is_main is distinct from old.is_main or new.worksheet_id is distinct from old.worksheet_id then
		raise exception 'main track and worksheet of a track are fixed' using errcode = 'VF008';
	end if;
	return new;
end;
$$;

comment on function public.worksheet_track_guard() is
	'Principale intouchable (VF008) ; suppression refusee si une ligne resterait sans declinaison (VF010) (ADR 0050).';

create trigger worksheet_tracks_guard
	before update of is_main, worksheet_id or delete on public.worksheet_tracks
	for each row execute function public.worksheet_track_guard();

-- ============================================================================
-- 2. UNE LIGNE EXCLUE D'UNE DÉCLINAISON
-- ============================================================================

alter table public.worksheet_exercises
	add constraint worksheet_exercises_worksheet_id_id_key unique (worksheet_id, id);

create table public.worksheet_exercise_track_exclusions (
	worksheet_exercise_id uuid not null,
	track_id uuid not null,
	worksheet_id uuid not null,
	created_at timestamptz not null default now(),
	primary key (worksheet_exercise_id, track_id),
	constraint worksheet_exercise_track_exclusions_line_fkey foreign key (worksheet_id, worksheet_exercise_id)
		references public.worksheet_exercises (worksheet_id, id) on delete cascade,
	-- B14 : une déclinaison de la fiche de la ligne
	constraint worksheet_exercise_track_exclusions_track_fkey foreign key (worksheet_id, track_id)
		references public.worksheet_tracks (worksheet_id, id) on delete cascade
);

comment on table public.worksheet_exercise_track_exclusions is
	'Une ligne de fiche exclue d''une declinaison (ADR 0050, B3) : sans exclusion, une ligne est dans toutes. Par version (la ligne appartient a une version). Jamais lue par un eleve.';

create index worksheet_exercise_track_exclusions_track_idx
	on public.worksheet_exercise_track_exclusions (track_id);

alter table public.worksheet_exercise_track_exclusions enable row level security;

revoke all on public.worksheet_exercise_track_exclusions from public, anon, authenticated;
grant select, insert, delete on public.worksheet_exercise_track_exclusions to authenticated;
grant all on public.worksheet_exercise_track_exclusions to service_role;

create policy "Teachers read track exclusions of readable worksheets" on public.worksheet_exercise_track_exclusions
	for select to authenticated
	using (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheets w where w.id = worksheet_exercise_track_exclusions.worksheet_id)
	);

create policy "Authors manage track exclusions of own worksheets" on public.worksheet_exercise_track_exclusions
	for all to authenticated
	using (
		exists (
			select 1 from public.worksheets w
			where w.id = worksheet_exercise_track_exclusions.worksheet_id
				and (w.created_by = (select auth.uid()) or public.is_admin())
		)
	)
	with check (
		exists (
			select 1 from public.worksheets w
			where w.id = worksheet_exercise_track_exclusions.worksheet_id
				and (w.created_by = (select auth.uid()) or public.is_admin())
		)
	);

-- La fiche de l'exclusion est celle de la ligne (donnée ou non par l'appelant) ; B12 : une ligne
-- reste dans au moins une déclinaison (VF009).
create function public.worksheet_exclusion_guard()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	select we.worksheet_id into new.worksheet_id
	from public.worksheet_exercises we
	where we.id = new.worksheet_exercise_id;
	-- Verrou sur la fiche : deux exclusions de la même ligne (deux onglets) ou une exclusion et la
	-- suppression d'une déclinaison passent l'une après l'autre ; la seconde compte la première
	perform 1 from public.worksheets w where w.id = new.worksheet_id for no key update;
	if (
		select count(*) + 1 from public.worksheet_exercise_track_exclusions x
		where x.worksheet_exercise_id = new.worksheet_exercise_id
	) >= (
		select count(*) from public.worksheet_tracks t where t.worksheet_id = new.worksheet_id
	) then
		raise exception 'an exercise must stay in at least one track' using errcode = 'VF009';
	end if;
	return new;
end;
$$;

comment on function public.worksheet_exclusion_guard() is
	'Une ligne reste dans au moins une declinaison (ADR 0050, B12). Refus VF009.';

create trigger worksheet_exercise_track_exclusions_guard
	before insert on public.worksheet_exercise_track_exclusions
	for each row execute function public.worksheet_exclusion_guard();

-- ============================================================================
-- 3. UNE AFFECTATION DÉSIGNE UNE DÉCLINAISON DE SA FICHE
-- ============================================================================

alter table public.worksheet_assignments add column worksheet_track_id uuid;

update public.worksheet_assignments wa
set worksheet_track_id = t.id
from public.worksheet_tracks t
where t.worksheet_id = wa.worksheet_id and t.is_main;

-- NO ACTION : une déclinaison utilisée ne se supprime pas (B11) ; supprimer la fiche emporte
-- déclinaisons et affectations ensemble.
alter table public.worksheet_assignments
	alter column worksheet_track_id set not null,
	add constraint worksheet_assignments_track_fkey foreign key (worksheet_id, worksheet_track_id)
		references public.worksheet_tracks (worksheet_id, id);

create index worksheet_assignments_track_idx on public.worksheet_assignments (worksheet_track_id);

create function public.worksheet_assignment_default_track()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	if new.worksheet_track_id is null then
		select t.id into new.worksheet_track_id
		from public.worksheet_tracks t
		where t.worksheet_id = new.worksheet_id and t.is_main;
	end if;
	return new;
end;
$$;

create trigger worksheet_assignments_default_track
	before insert on public.worksheet_assignments
	for each row execute function public.worksheet_assignment_default_track();

-- Contrôle de la reprise
do $$
begin
	if exists (select 1 from public.worksheets w
		where not exists (select 1 from public.worksheet_tracks t where t.worksheet_id = w.id and t.is_main)) then
		raise exception 'reprise : une fiche sans declinaison principale';
	end if;
end;
$$;

-- ============================================================================
-- 4. L'ÉLÈVE NE LIT QUE SA DÉCLINAISON (B10, Q17)
-- ============================================================================

-- L'élève atteint-il cette affectation ? Mêmes conditions que la lecture d'une version (1a).
create function public.student_reaches_worksheet_assignment(p_assignment_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_assignments wa
		where wa.id = p_assignment_id
			and wa.status = 'active'
			and (wa.available_from is null or wa.available_from <= now())
			and (
				exists (
					select 1
					from worksheet_assignment_classes wac
					join class_members cm on cm.class_id = wac.class_id
					join classes c on c.id = wac.class_id
					where wac.assignment_id = wa.id
						and cm.student_id = auth.uid()
						and cm.status = 'active'
						and c.is_active
				)
				or exists (
					select 1
					from worksheet_assignment_students was
					where was.assignment_id = wa.id
						and was.student_id = auth.uid()
				)
				-- Lecture seule rétroactive de l'ancien membre, comme pour la fiche
				or public.had_class_access_to_assignment(wa.id)
			)
	);
$$;

revoke all on function public.student_reaches_worksheet_assignment(uuid) from public, anon;
grant execute on function public.student_reaches_worksheet_assignment(uuid) to authenticated, service_role;

-- Une ligne : une affectation atteinte qui désigne sa version et une déclinaison dont elle n'est
-- pas exclue.
create function public.student_has_worksheet_line_access(p_line_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_exercises we
		join worksheet_assignments wa on wa.worksheet_version_id = we.worksheet_version_id
		where we.id = p_line_id
			and not exists (
				select 1 from worksheet_exercise_track_exclusions x
				where x.worksheet_exercise_id = we.id and x.track_id = wa.worksheet_track_id
			)
			and public.student_reaches_worksheet_assignment(wa.id)
	);
$$;

revoke all on function public.student_has_worksheet_line_access(uuid) from public, anon;
grant execute on function public.student_has_worksheet_line_access(uuid) to authenticated, service_role;

-- Une section (Q17) : une affectation atteinte qui désigne sa version, et la section est vide ou
-- l'une de ses lignes est dans la déclinaison de cette affectation.
create function public.student_has_worksheet_section_access(p_section_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_sections s
		join worksheet_assignments wa on wa.worksheet_version_id = s.worksheet_version_id
		where s.id = p_section_id
			and (
				not exists (select 1 from worksheet_exercises we where we.section_id = s.id)
				or exists (
					select 1 from worksheet_exercises we
					where we.section_id = s.id
						and not exists (
							select 1 from worksheet_exercise_track_exclusions x
							where x.worksheet_exercise_id = we.id and x.track_id = wa.worksheet_track_id
						)
				)
			)
			and public.student_reaches_worksheet_assignment(wa.id)
	);
$$;

revoke all on function public.student_has_worksheet_section_access(uuid) from public, anon;
grant execute on function public.student_has_worksheet_section_access(uuid) to authenticated, service_role;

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
				or (
					worksheets.status = 'published'
					and exists (
						select 1 from public.profiles p1, public.profiles p2
						where p1.id = auth.uid() and p2.id = worksheets.created_by
							and p1.school_id = p2.school_id and p1.school_id is not null
							and p1.role = 'teacher'::public.user_role
					)
				)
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
				or (
					worksheets.status = 'published'
					and exists (
						select 1 from public.profiles p1, public.profiles p2
						where p1.id = auth.uid() and p2.id = worksheets.created_by
							and p1.school_id = p2.school_id and p1.school_id is not null
							and p1.role = 'teacher'::public.user_role
					)
				)
				-- L'élève : une section de SA version, vide ou avec une ligne de SA déclinaison (Q17)
				or public.student_has_worksheet_section_access(worksheet_sections.id)
			)
	)
	);

CREATE OR REPLACE FUNCTION public.student_has_exercise_access(p_exercise_id uuid)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
	select
		-- Par une fiche distribuée à l'élève : une ligne de SA déclinaison (ADR 0050, B10)
		exists (
			select 1
			from worksheet_exercises we
			where we.exercise_id = p_exercise_id
				and public.student_has_worksheet_line_access(we.id)
		)
		-- Par une assignation hors fiche, active, à lui ou à sa classe
		or exists (
			select 1
			from exercise_assignments ea
			-- L'assignation ne compte que si elle vient de l'AUTEUR de l'exercice
			join exercises e on e.id = ea.exercise_id and e.created_by = ea.assigned_by
			where ea.exercise_id = p_exercise_id
				and ea.is_active = true
				and (
					(ea.assigned_to_type = 'student' and ea.student_id = auth.uid())
					or (
						ea.assigned_to_type = 'class'
						and ea.class_id in (
							select cm.class_id
							from class_members cm
							where cm.student_id = auth.uid()
								and cm.status = 'active'
						)
					)
				)
		);
$function$;

-- ============================================================================
-- 5. « NOUVELLE VERSION » RECOPIE LES EXCLUSIONS (B7)
-- ============================================================================

CREATE OR REPLACE FUNCTION public.create_worksheet_version(p_worksheet_id uuid, p_note text default null)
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

	-- Exclusions des déclinaisons : sur la copie de la ligne (même référence fixe), B7
	insert into public.worksheet_exercise_track_exclusions (worksheet_id, worksheet_exercise_id, track_id)
	select x.worksheet_id, nl.id, x.track_id
	from public.worksheet_exercise_track_exclusions x
	join public.worksheet_exercises ol on ol.id = x.worksheet_exercise_id
	join public.worksheet_exercises nl
		on nl.worksheet_version_id = v_created.id and nl.line_id = ol.line_id
	where ol.worksheet_version_id = v_last.id;

	return v_created;
end;
$$;

-- ============================================================================
-- 6. LIENS DE PARTAGE : LA PRINCIPALE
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
				-- Une section vide, ou avec une ligne de la principale (ADR 0050, Q17)
				and (
					not exists (select 1 from public.worksheet_exercises x where x.section_id = s.id)
					or exists (
						select 1 from public.worksheet_exercises x
						where x.section_id = s.id
							and not exists (
								select 1
								from public.worksheet_exercise_track_exclusions ex
								join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
								where ex.worksheet_exercise_id = x.id
							)
					)
				)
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
				-- Les lignes de la principale (ADR 0050)
				and not exists (
					select 1
					from public.worksheet_exercise_track_exclusions ex
					join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
					where ex.worksheet_exercise_id = we.id
				)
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
				-- Une section vide, ou avec une ligne de la principale (ADR 0050, Q17)
				and (
					not exists (select 1 from public.worksheet_exercises x where x.section_id = s.id)
					or exists (
						select 1 from public.worksheet_exercises x
						where x.section_id = s.id
							and not exists (
								select 1
								from public.worksheet_exercise_track_exclusions ex
								join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
								where ex.worksheet_exercise_id = x.id
							)
					)
				)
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
				-- Les lignes de la principale (ADR 0050)
				and not exists (
					select 1
					from public.worksheet_exercise_track_exclusions ex
					join public.worksheet_tracks t on t.id = ex.track_id and t.is_main
					where ex.worksheet_exercise_id = we.id
				)
		), '[]'::jsonb)
	) into v_result
	from public.worksheets w
	where w.id = p_worksheet_id;

	return v_result;
end;
$function$;
