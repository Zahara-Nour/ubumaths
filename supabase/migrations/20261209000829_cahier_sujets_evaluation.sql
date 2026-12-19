-- =============================================================================
-- Cahier de texte, PR 5 : sujets d'évaluation montrés après l'évaluation
-- =============================================================================
--
-- Décisions de David (2026-12-08 et 2026-12-09, docs/wip/cahier-de-texte-progress.md,
-- section « PR 5 — évaluation : comportements validés ») :
--
--   - une fiche citée dans un encadré Évaluation (`> [!évaluation]`) est un
--     SUJET ; énoncé et correction s'ouvrent dès la fin du cours de la DERNIÈRE
--     séance (toutes classes) dont un encadré Évaluation le cite ;
--   - avant : ni lien, ni nom, ni fiche — partout où il est cité (encadré
--     Exercices, travail à faire compris), sur le lien public comme pour
--     l'élève avec compte ;
--   - fin du cours : dernier créneau de la classe ce jour-là ; à défaut, fin de
--     la dernière heure de cours de l'école ; à défaut, lendemain 0 h ;
--   - une séance ajoutée plus tard re-cache le sujet jusqu'à sa propre fin.
--
-- Question d'accès (tranchée par David le 2026-12-09) — qui lit quoi, qu'il ne
-- lisait pas avant :
--   - l'élève AVEC compte lit énoncé + correction d'un sujet NON distribué,
--     après l'heure, s'il est cité dans une séance publiée de sa classe
--     (`get_assessment_worksheet_for_student`) ;
--   - le lien public gagne la correction à la même heure (`correction_visible`),
--     et voit l'énoncé PLUS TARD qu'avant (fin du cours au lieu de minuit) ;
--   - personne d'autre.
--
-- Où vit l'information « ce sujet est un sujet » : une colonne de la séance,
-- `assessment_worksheet_ids`, écrite par l'application dans le MÊME UPDATE que
-- le texte (journal.ts) : le texte et ses sujets ne peuvent pas diverger par un
-- échec à mi-chemin. Le texte est de l'ubumark ; reconnaître un encadré en SQL
-- serait fragile, le parser de l'application fait foi.
--
-- Additive : une colonne avec défaut, des fonctions neuves, deux fonctions
-- remplacées (mêmes signatures).
--
-- ROLLBACK (dans cet ordre) :
--   1. Restaurer `get_worksheet_by_share_token` telle qu'écrite dans
--      20261204063208_declinaisons_fiche_socle.sql (CREATE OR REPLACE, lignes 1107-1296).
--   2. Restaurer `get_class_journal_by_share_token` telle qu'écrite dans
--      20260910180000_drop_legacy_homework_columns.sql (lignes 60-135), puis
--      `alter function public.get_class_journal_by_share_token(text)
--       set search_path = public, pg_temp;` (20261003210000).
--   3. drop function public.get_assessment_worksheet_for_student(uuid);
--      drop function public.hidden_assessment_worksheets(uuid[]);
--      drop function public.worksheet_reader_payload(uuid);
--      drop function public.strip_worksheet_references(text, uuid[]);
--      drop function public.cited_worksheet_ids(text);
--      drop function public.unreleased_assessment_worksheets(uuid[]);
--      drop function public.assessment_release_at(uuid);
--      drop function public.journal_session_end_at(uuid, date);
--      drop function public.safe_time_zone(text);
--   4. drop index public.idx_class_journal_entries_assessment_worksheets;
--      alter table public.class_journal_entries drop column assessment_worksheet_ids;
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Les sujets d'une séance
-- -----------------------------------------------------------------------------

alter table public.class_journal_entries
	add column assessment_worksheet_ids uuid[] not null default '{}';

-- Borne : une séance n'a pas 50 sujets ; l'application refuse au-delà plutôt
-- que de tronquer (un sujet tronqué serait un sujet montré trop tôt).
alter table public.class_journal_entries
	add constraint class_journal_entries_assessment_worksheet_ids_max
	check (cardinality(assessment_worksheet_ids) <= 50);

create index idx_class_journal_entries_assessment_worksheets
	on public.class_journal_entries using gin (assessment_worksheet_ids);

comment on column public.class_journal_entries.assessment_worksheet_ids is
	'Fiches citées dans un encadré Évaluation du texte de la séance (sujets), écrites par l''application avec le texte. Un sujet reste caché aux élèves et au lien public jusqu''à la fin du cours de la dernière séance qui le cite ainsi (assessment_release_at).';

-- -----------------------------------------------------------------------------
-- 2. Heure de fin d'une séance
-- -----------------------------------------------------------------------------

-- Fuseau de l'école ; un identifiant invalide (la colonne n'est pas contrôlée)
-- retombe sur Paris au lieu de faire échouer la lecture du cahier.
create or replace function public.safe_time_zone(p_tz text)
returns text
language plpgsql
stable
set search_path = public, pg_temp
as $$
begin
	if p_tz is null then
		return 'Europe/Paris';
	end if;
	perform now() at time zone p_tz;
	return p_tz;
exception when others then
	return 'Europe/Paris';
end;
$$;

-- Fin du cours de la séance du jour `p_date` de la classe `p_class_id` :
--   1. dernier créneau de la classe ce jour de la semaine (class_schedules,
--      0 = dimanche, comme extract(dow)) — plusieurs cours le même jour : le
--      dernier (David, 2026-12-09) ;
--   2. à défaut (classe sans emploi du temps, ou séance un jour sans cours),
--      fin de la dernière heure de cours de l'école (schools.timetable) ;
--   3. à défaut, le lendemain à 0 h.
-- Heure locale de l'école, rendue en instant absolu.
create or replace function public.journal_session_end_at(p_class_id uuid, p_date date)
returns timestamptz
language plpgsql
stable
set search_path = public, pg_temp
as $$
declare
	v_tz text;
	v_end time;
begin
	select public.safe_time_zone(s.timezone) into v_tz
	from public.classes c
	join public.schools s on s.id = c.school_id
	where c.id = p_class_id;
	v_tz := coalesce(v_tz, 'Europe/Paris');

	select max(cs.end_time) into v_end
	from public.class_schedules cs
	where cs.class_id = p_class_id
		and cs.day_of_week = extract(dow from p_date)::int;

	if v_end is null then
		select max((p ->> 'end_time')::time) into v_end
		from public.classes c
		join public.schools s on s.id = c.school_id
		cross join lateral jsonb_array_elements(
			case
				when jsonb_typeof(s.timetable -> 'periods') = 'array' then s.timetable -> 'periods'
				else '[]'::jsonb
			end
		) p
		where c.id = p_class_id
			-- Une heure mal écrite est ignorée, sans faire échouer la lecture.
			and (p ->> 'end_time') ~ '^([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9])?$';
	end if;

	if v_end is null then
		return ((p_date + 1)::timestamp) at time zone v_tz;
	end if;

	return (p_date + v_end) at time zone v_tz;
end;
$$;

-- -----------------------------------------------------------------------------
-- 3. Heure d'ouverture d'un sujet
-- -----------------------------------------------------------------------------

-- NULL : la fiche n'est le sujet d'aucune évaluation (règle ordinaire).
-- Sinon : la plus tardive des fins de cours des séances (toutes classes,
-- publiées OU NON : une séance encore en brouillon garde le sujet caché) dont
-- un encadré Évaluation la cite.
create or replace function public.assessment_release_at(p_worksheet_id uuid)
returns timestamptz
language sql
stable
set search_path = public, pg_temp
as $$
	select max(public.journal_session_end_at(e.class_id, e.entry_date))
	from public.class_journal_entries e
	where e.assessment_worksheet_ids @> array[p_worksheet_id];
$$;

-- Parmi `p_ids`, les sujets encore cachés.
create or replace function public.unreleased_assessment_worksheets(p_ids uuid[])
returns uuid[]
language sql
stable
set search_path = public, pg_temp
as $$
	select coalesce(array_agg(distinct w), '{}'::uuid[])
	from unnest(coalesce(p_ids, '{}'::uuid[])) w
	where public.assessment_release_at(w) > now();
$$;

-- Retire d'un texte les références aux fiches `p_ids` (`[[worksheet:<id>…|…]]`,
-- sélection comprise), avec l'espace qui précède : ni lien, ni nom.
-- Même grammaire que REFERENCE_REGEX (src/lib/resources/references.ts).
create or replace function public.strip_worksheet_references(p_content text, p_ids uuid[])
returns text
language plpgsql
immutable
set search_path = public, pg_temp
as $$
declare
	v_id uuid;
	v_content text := p_content;
begin
	if v_content is null or p_ids is null then
		return v_content;
	end if;
	foreach v_id in array p_ids loop
		-- Un uuid ne contient que [0-9a-f-] : rien à échapper dans le motif.
		v_content := regexp_replace(
			v_content,
			'[ \t]?\[\[worksheet:' || v_id::text || '(#[0-9,-]{1,60})?\|[^\]]+\]\]',
			'',
			'gi'
		);
	end loop;
	return v_content;
end;
$$;

-- Fiches citées dans un texte (`[[worksheet:<uuid>`), en minuscules.
create or replace function public.cited_worksheet_ids(p_content text)
returns uuid[]
language sql
immutable
set search_path = public, pg_temp
as $$
	select coalesce(array_agg(distinct lower(m[1])::uuid), '{}'::uuid[])
	from regexp_matches(
		coalesce(p_content, ''),
		'\[\[worksheet:([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})',
		'gi'
	) m;
$$;

-- -----------------------------------------------------------------------------
-- 4. Ce que lit un lecteur d'une fiche (lien public, élève d'un sujet ouvert)
-- -----------------------------------------------------------------------------

-- Corps repris de get_worksheet_by_share_token (20261204063208, déclinaisons : seules
-- les lignes de la principale), sans changement :
-- une seule définition de « ce que voit un lecteur » pour les deux chemins.
create or replace function public.worksheet_reader_payload(p_worksheet_id uuid)
returns jsonb
language sql
stable
set search_path = public, pg_temp
as $function$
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
	)
	from public.worksheets w
	where w.id = p_worksheet_id;
$function$;

-- Fonctions internes : appelées par les fonctions SECURITY DEFINER ci-dessous
-- (droits du propriétaire), jamais directement par un client.
revoke all on function public.safe_time_zone(text) from public, anon, authenticated;
revoke all on function public.journal_session_end_at(uuid, date) from public, anon, authenticated;
revoke all on function public.assessment_release_at(uuid) from public, anon, authenticated;
revoke all on function public.unreleased_assessment_worksheets(uuid[]) from public, anon, authenticated;
revoke all on function public.strip_worksheet_references(text, uuid[]) from public, anon, authenticated;
revoke all on function public.cited_worksheet_ids(text) from public, anon, authenticated;
revoke all on function public.worksheet_reader_payload(uuid) from public, anon, authenticated;
-- Le client service (tests d'intégration) peut les sonder.
grant execute on function public.journal_session_end_at(uuid, date) to service_role;
grant execute on function public.assessment_release_at(uuid) to service_role;

-- -----------------------------------------------------------------------------
-- 5. Élève avec compte : quels sujets cacher dans ce qu'il lit
-- -----------------------------------------------------------------------------

-- L'élève lit ses séances sous la RLS ; le serveur retire, avant l'envoi, les
-- références aux sujets encore cachés. Il ne peut pas lire les séances des
-- autres classes (qui fixent l'heure) : d'où DEFINER.
-- Rend seulement, parmi les identifiants DONNÉS ET cités dans une séance
-- publiée et passée d'une classe dont l'appelant est membre actif, ceux encore cachés : rien
-- sur une fiche que ses propres séances ne citent pas (pas d'oracle d'une école
-- à l'autre).
create or replace function public.hidden_assessment_worksheets(p_ids uuid[])
returns uuid[]
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
begin
	if auth.uid() is null then
		return '{}'::uuid[];
	end if;
	if p_ids is null or cardinality(p_ids) > 500 then
		raise exception 'hidden_assessment_worksheets: 500 identifiants au plus'
			using errcode = '22023';
	end if;
	return public.unreleased_assessment_worksheets(array(
		select w
		from unnest(p_ids) w
		where exists (
			-- Même portée que la RLS élève de class_journal_entries (classe
			-- désactivée comprise) : toute séance qu'il lit est masquée.
			select 1
			from public.class_members cm
			join public.class_journal_entries e on e.class_id = cm.class_id
			where cm.student_id = auth.uid()
				and cm.status = 'active'
				and e.is_published
				and e.entry_date <= current_date
				and (
					position('[[worksheet:' || w::text in lower(coalesce(e.lesson_content, ''))) > 0
					or exists (
						select 1
						from public.journal_entry_homework h
						where h.entry_id = e.id
							and position('[[worksheet:' || w::text in lower(h.content)) > 0
					)
				)
		)
	));
end;
$$;

revoke all on function public.hidden_assessment_worksheets(uuid[]) from public, anon;
grant execute on function public.hidden_assessment_worksheets(uuid[]) to authenticated;

-- -----------------------------------------------------------------------------
-- 6. Élève avec compte : ouvrir un sujet ouvert
-- -----------------------------------------------------------------------------

-- Un sujet n'est jamais distribué : `student_has_worksheet_access` ne l'ouvre
-- pas. Ouvert seulement si :
--   - l'appelant est membre ACTIF d'une classe active ;
--   - une séance PUBLIÉE et passée de cette classe cite la fiche (texte ou
--     travail à faire) — même règle que le lien public ;
--   - la fiche est un sujet d'évaluation ET son heure est passée.
-- Sinon NULL, sans distinguer les cas.
create or replace function public.get_assessment_worksheet_for_student(p_worksheet_id uuid)
returns jsonb
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
declare
	v_release timestamptz;
	v_cite boolean;
begin
	if auth.uid() is null or p_worksheet_id is null then
		return null;
	end if;

	select exists (
		select 1
		from public.class_members cm
		join public.classes c on c.id = cm.class_id
		join public.class_journal_entries e on e.class_id = cm.class_id
		where cm.student_id = auth.uid()
			and cm.status = 'active'
			and c.is_active
			and e.is_published
			and e.entry_date <= current_date
			and (
				position('[[worksheet:' || p_worksheet_id::text in lower(coalesce(e.lesson_content, ''))) > 0
				or exists (
					select 1
					from public.journal_entry_homework h
					where h.entry_id = e.id
						and position('[[worksheet:' || p_worksheet_id::text in lower(h.content)) > 0
				)
			)
	) into v_cite;

	if not v_cite then
		return null;
	end if;

	v_release := public.assessment_release_at(p_worksheet_id);
	if v_release is null or v_release > now() then
		return null;
	end if;

	return public.worksheet_reader_payload(p_worksheet_id)
		|| jsonb_build_object('correction_visible', true);
end;
$$;

revoke all on function public.get_assessment_worksheet_for_student(uuid) from public, anon;
grant execute on function public.get_assessment_worksheet_for_student(uuid) to authenticated;

-- -----------------------------------------------------------------------------
-- 7. Lien public : la fiche
-- -----------------------------------------------------------------------------

create or replace function public.get_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $function$
declare
	v_class_id uuid;
	v_cite boolean;
	v_release timestamptz;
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
				position('[[worksheet:' || p_worksheet_id::text in lower(coalesce(e.lesson_content, ''))) > 0
				or exists (
					select 1
					from public.journal_entry_homework h
					where h.entry_id = e.id
						and position('[[worksheet:' || p_worksheet_id::text in lower(h.content)) > 0
				)
			)
	) into v_cite;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_cite then
		return null;
	end if;

	-- Sujet d'évaluation pas encore passée (toutes classes) : même réponse.
	v_release := public.assessment_release_at(p_worksheet_id);
	if v_release is not null and v_release > now() then
		return null;
	end if;

	v_result := public.worksheet_reader_payload(p_worksheet_id);
	if v_result is null then
		return null;
	end if;

	-- Correction montrée pour un sujet d'évaluation passée seulement (décision 10).
	return v_result || jsonb_build_object('correction_visible', v_release is not null);
end;
$function$;

-- -----------------------------------------------------------------------------
-- 8. Lien public : le cahier
-- -----------------------------------------------------------------------------

-- Inchangée, sauf : les références aux sujets encore cachés sont retirées du
-- texte et des travaux à faire, EN BASE (un porteur du jeton qui appelle la
-- fonction directement ne voit ni le nom ni l'identifiant).
create or replace function public.get_class_journal_by_share_token(p_token text)
returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
	v_token record;
	v_hidden uuid[];
	v_result jsonb;
begin
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;

	select t.id, t.class_id into v_token
	from public.class_journal_share_tokens t
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now());

	if not found then
		return null;
	end if;

	-- Sujets encore cachés parmi les fiches citées dans les séances visibles.
	select public.unreleased_assessment_worksheets(coalesce(array_agg(distinct cited), '{}'::uuid[]))
	into v_hidden
	from (
		select unnest(public.cited_worksheet_ids(e.lesson_content)) as cited
		from public.class_journal_entries e
		where e.class_id = v_token.class_id
			and e.is_published
			and e.entry_date <= current_date
		union
		select unnest(public.cited_worksheet_ids(h.content))
		from public.class_journal_entries e
		join public.journal_entry_homework h on h.entry_id = e.id
		where e.class_id = v_token.class_id
			and e.is_published
			and e.entry_date <= current_date
	) c;

	select jsonb_build_object(
		'class_name', c.name,
		'class_grade', c.grade,
		'entries', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', e.id,
					'entry_date', e.entry_date,
					'lesson_content', public.strip_worksheet_references(e.lesson_content, v_hidden),
					'homework', coalesce((
						select jsonb_agg(
							jsonb_build_object(
								'id', h.id,
								'content', public.strip_worksheet_references(h.content, v_hidden),
								'due_date', h.due_date
							)
							order by h.display_order, h.created_at
						)
						from public.journal_entry_homework h
						where h.entry_id = e.id
					), '[]'::jsonb)
				)
				order by e.entry_date desc
			)
			from public.class_journal_entries e
			where e.class_id = v_token.class_id
				and e.is_published
				and e.entry_date <= current_date
		), '[]'::jsonb)
	) into v_result
	from public.classes c
	where c.id = v_token.class_id
		and c.is_active;

	if v_result is null then
		return null;
	end if;

	update public.class_journal_share_tokens
	set access_count = access_count + 1,
		last_accessed_at = now()
	where id = v_token.id;

	return v_result;
end;
$$;
