-- ============================================================================
-- Un lien sans compte ne donne plus le contenu des exercices d'une fiche
-- (chantier ecarts-fiches-variables, PR 2, L237)
-- ============================================================================
--
-- ⚠️ NE PAS APPLIQUER avant la mise en prod du code de la PR 1 (#4478) : le code d'avant tire les
-- valeurs dans le navigateur, à partir de ce contenu ; ses PDF sortiraient vides.
--
-- Constat (2026-12-23) : la page d'un lien ne reçoit plus que l'énoncé rempli, mais un appel direct
-- aux deux fonctions donnait encore les formules des valeurs tirées (« aire = L × l » donne la
-- réponse).
--
-- Question d'accès (tranchée par David le 2026-12-23) :
--   - qui ne lit plus : le porteur d'un lien sans compte, le contenu brut des exercices (énoncé à
--     trous, formules), sauf sujet d'évaluation passée par le lien du cahier ; il garde l'énoncé
--     rempli, par la page. Le serveur lit le contenu lui-même (`worksheets/line-contents.ts`) ;
--   - qui lit de plus : personne.
--
-- `worksheet_reader_payload` ne change pas : elle sert aussi les sujets d'évaluation passée.
-- Aucune donnée touchée.
--
-- ROLLBACK:BEGIN
-- Rejouer `get_course_worksheet_by_share_token` et `get_worksheet_by_share_token` de
-- 20261222131834, puis :
-- drop function public.without_exercise_content(jsonb);
-- ROLLBACK:END

-- Liste BLANCHE, mêmes clés que `VISIBLE_KEYS` (src/lib/server/worksheets/shared-worksheet.ts) :
-- une clé ajoutée au contenu ne part pas. L'objet `exercise` reste, réduit : sans lui, la page
-- prendrait la ligne pour orpheline et l'imprimerait vide.
create function public.without_exercise_content(p_worksheet jsonb)
returns jsonb
language sql
immutable
set search_path = public, pg_temp
as $$
	select p_worksheet || jsonb_build_object('exercises', coalesce((
		select jsonb_agg(
			l.line || jsonb_build_object('exercise', jsonb_build_object(
				'id', l.line #> '{exercise,id}',
				'title', l.line #> '{exercise,title}',
				'generic_functions', l.line #> '{exercise,generic_functions}'
			)) order by l.position
		)
		from jsonb_array_elements(p_worksheet -> 'exercises') with ordinality l (line, position)
	), '[]'::jsonb));
$$;

comment on function public.without_exercise_content(jsonb) is
	'La fiche rendue par worksheet_reader_payload, chaque exercice reduit a id, title et generic_functions.';

revoke all on function public.without_exercise_content(jsonb) from public, anon, authenticated;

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

	v_result := public.worksheet_reader_payload(p_worksheet_id);
	if v_result is null then
		return null;
	end if;

	-- Un lien de cours ne donne jamais le contenu : ni correction, ni formules (L237).
	return public.without_exercise_content(public.without_corrections(v_result));
end;
$function$;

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

	-- Contenu transmis pour un sujet d'évaluation passée seulement (décision 10, L237).
	if v_release is null then
		v_result := public.without_exercise_content(public.without_corrections(v_result));
	end if;
	return v_result || jsonb_build_object('correction_visible', v_release is not null);
end;
$function$;
