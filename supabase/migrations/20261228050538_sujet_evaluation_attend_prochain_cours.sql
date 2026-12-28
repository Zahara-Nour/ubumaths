-- ============================================================================
-- Cours particuliers : un sujet d'évaluation attend le prochain cours, même non prévu
-- ============================================================================
-- Écart L281 (docs/ecarts/registre.md), lot `evaluation-dernier-cours`.
--
-- Dernier cours daté annulé ou sauté pour vacances, aucun cours prévu ensuite : la fin de la
-- séance retombait sur la règle d'origine et le sujet s'ouvrait à minuit, correction comprise,
-- sans que l'évaluation ait eu lieu. Il reste maintenant caché jusqu'à la fin du prochain cours
-- ajouté, sans limite de durée (`infinity`).
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-28) : personne ne lit rien de plus ; l'élève
-- et le lien public lisent ces sujets plus tard. Le prof peut ouvrir un sujet en retirant
-- l'encadré Évaluation de la séance.
--
-- `infinity` ne sort pas de la base : les lecteurs (`assessment_release_at` et ses appelants)
-- ne font que le comparer à now().
--
-- ADDITIVE : un corps de fonction, même signature, mêmes droits.
--
-- ROLLBACK : rejouer `journal_session_end_at` de 20261227102225.
-- ============================================================================

create or replace function public.journal_session_end_at(p_class_id uuid, p_date date)
returns timestamptz
language plpgsql
stable
set search_path = public, pg_temp
as $$
declare
	v_tz text;
	v_end time;
	v_next timestamptz;
begin
	-- Cours particuliers : fin du dernier cours daté du jour, à l'heure de Paris.
	select max(cl.end_time) into v_end
	from public.class_lessons cl
	where cl.class_id = p_class_id
		and cl.lesson_date = p_date
		and cl.status = 'planned';
	if v_end is not null then
		return (p_date + v_end) at time zone 'Europe/Paris';
	end if;

	-- Aucun cours ce jour-là alors que la classe en a des datés : il a été déplacé ou annulé.
	-- Un sujet d'évaluation reste caché jusqu'à la fin du prochain cours, jamais ouvert avant.
	-- Les séances d'avant la saisie des cours gardent la règle d'origine.
	if exists (
		select 1 from public.class_lessons cl
		where cl.class_id = p_class_id
			and (cl.created_at at time zone 'Europe/Paris')::date <= p_date
	) then
		select (cl.lesson_date + cl.end_time) at time zone 'Europe/Paris' into v_next
		from public.class_lessons cl
		where cl.class_id = p_class_id
			and cl.lesson_date > p_date
			and cl.status = 'planned'
		order by cl.lesson_date, cl.end_time desc
		limit 1;
		-- Aucun cours prévu ensuite : la séance n'a pas de fin, le sujet attend.
		return coalesce(v_next, 'infinity'::timestamptz);
	end if;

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

revoke all on function public.journal_session_end_at(uuid, date) from public, anon, authenticated;
grant execute on function public.journal_session_end_at(uuid, date) to service_role;
