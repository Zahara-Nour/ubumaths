-- ============================================================================
-- Cours particuliers : des cours datés, à heure libre
-- ============================================================================
-- Chantier `horaires-cours-particuliers` (docs/wip/horaires-cours-particuliers-progress.md), PR 1.
--
-- `class_schedules` ne connaît qu'un jour de semaine et les heures de la grille d'une école.
-- `class_lessons` tient une ligne PAR COURS : date et heures de Paris. Un cours « chaque
-- semaine » crée une ligne par semaine, reliées par `series_id` : l'heure de Paris reste la
-- même toute l'année, changements d'heure compris.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : l'élève lit les cours de sa classe
-- ACTIVE (dates, heures, annulé ou déplacé) ; ni un élève archivé, ni un autre élève, ni un
-- visiteur. Seuls le prof et l'admin écrivent. Le parent les lira par le carnet (PR 3).
--
-- Les deux fonctions de déplacement et d'annulation tournent aux droits de l'appelant : la
-- RLS s'applique, un élève n'y touche aucune ligne.
--
-- ADDITIVE : une table, deux fonctions neuves, deux corps de fonction complétés.
--
-- ROLLBACK :
--   rejouer `journal_session_end_at` de 20261209000829 et `run_daily_summaries` de
--   20261224181410, puis :
--   drop function if exists public.move_class_lesson(uuid, date, time, time, boolean);
--   drop function if exists public.cancel_class_lesson(uuid, boolean);
--   drop table if exists public.class_lessons;  -- perd les cours saisis
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Table
-- ---------------------------------------------------------------------------
create table if not exists public.class_lessons (
	id uuid primary key default gen_random_uuid(),
	class_id uuid not null references public.classes(id) on delete cascade,
	series_id uuid,
	lesson_date date not null,
	start_time time not null,
	end_time time not null,
	status text not null default 'planned' check (status in ('planned', 'cancelled')),
	original_date date,
	original_start_time time,
	created_at timestamptz not null default now(),
	updated_at timestamptz not null default now(),
	constraint class_lessons_time_range check (end_time > start_time),
	constraint class_lessons_original_both check ((original_date is null) = (original_start_time is null))
);

comment on table public.class_lessons is
	'Cours particuliers : une ligne par cours, date et heures de Paris (Europe/Paris).';
comment on column public.class_lessons.series_id is
	'Cours créés ensemble par « chaque semaine » ; null = cours ajouté une seule fois.';
comment on column public.class_lessons.original_date is
	'Date d''avant un déplacement de ce seul cours ; null = à sa place.';

create index if not exists class_lessons_class_date_idx
	on public.class_lessons (class_id, lesson_date);
create index if not exists class_lessons_series_idx
	on public.class_lessons (series_id) where series_id is not null;

drop trigger if exists class_lessons_updated_at on public.class_lessons;
create trigger class_lessons_updated_at
	before update on public.class_lessons
	for each row execute function public.update_updated_at_column();

-- ---------------------------------------------------------------------------
-- 2. Droits
-- ---------------------------------------------------------------------------
alter table public.class_lessons enable row level security;

revoke all on public.class_lessons from anon, authenticated;
grant select, insert, update, delete on public.class_lessons to authenticated;
grant all on public.class_lessons to service_role;

create policy "Teachers and admins manage class lessons" on public.class_lessons
	for all to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

create policy "Students read the lessons of their active classes" on public.class_lessons
	for select to authenticated
	using (exists (
		select 1 from public.class_members cm
		where cm.class_id = class_lessons.class_id
			and cm.student_id = (select auth.uid())
			and cm.status = 'active'
	));

-- ---------------------------------------------------------------------------
-- 3. Déplacer, annuler
-- ---------------------------------------------------------------------------
-- Rendent le nombre de cours touchés (0 : introuvable ou refusé par la RLS).
-- Codes d'erreur sans accent : PostgREST rend une 500 sans code sur un message accentué.

create or replace function public.move_class_lesson(
	p_lesson_id uuid,
	p_date date,
	p_start time,
	p_end time,
	p_following boolean default false
) returns integer
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_now timestamp := now() at time zone 'Europe/Paris';
	v_lesson public.class_lessons;
	v_anchor date;
	v_shift integer;
	v_count integer;
begin
	select * into v_lesson from public.class_lessons where id = p_lesson_id for update;
	if not found then
		return 0;
	end if;
	if v_lesson.lesson_date + v_lesson.end_time <= v_now then
		raise exception 'lesson_past' using errcode = '22023';
	end if;
	if v_lesson.status = 'cancelled' then
		raise exception 'lesson_cancelled' using errcode = '22023';
	end if;
	if p_date + p_end <= v_now then
		raise exception 'date_past' using errcode = '22023';
	end if;

	v_anchor := coalesce(v_lesson.original_date, v_lesson.lesson_date);

	if p_following and v_lesson.series_id is not null then
		-- La place habituelle change : rien n'est « déplacé ». Les cours déjà déplacés ou
		-- annulés à part gardent ce que le prof a décidé pour eux. Jour inchangé à l'écran :
		-- seules les heures changent, même si ce cours-ci avait été déplacé à part.
		v_shift := case when p_date = v_lesson.lesson_date then 0 else p_date - v_anchor end;
		update public.class_lessons cl
		set lesson_date = case when cl.id = v_lesson.id then p_date else cl.lesson_date + v_shift end,
			start_time = p_start,
			end_time = p_end,
			original_date = case when p_date = v_anchor + v_shift then null else cl.original_date end,
			original_start_time =
				case when p_date = v_anchor + v_shift then null else cl.original_start_time end
		where cl.id = v_lesson.id
			or (
				cl.series_id = v_lesson.series_id
				and cl.lesson_date > v_anchor
				and cl.lesson_date + cl.end_time > v_now
				and cl.original_date is null
				and cl.status = 'planned'
			);
	else
		update public.class_lessons cl
		set lesson_date = p_date,
			start_time = p_start,
			end_time = p_end,
			original_date = case
				when p_date = v_anchor and p_start = coalesce(cl.original_start_time, cl.start_time)
					then null
				else v_anchor
			end,
			original_start_time = case
				when p_date = v_anchor and p_start = coalesce(cl.original_start_time, cl.start_time)
					then null
				else coalesce(cl.original_start_time, cl.start_time)
			end
		where cl.id = v_lesson.id;
	end if;

	get diagnostics v_count = row_count;
	return v_count;
end;
$$;

create or replace function public.cancel_class_lesson(
	p_lesson_id uuid,
	p_following boolean default false
) returns integer
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_now timestamp := now() at time zone 'Europe/Paris';
	v_lesson public.class_lessons;
	v_count integer;
begin
	select * into v_lesson from public.class_lessons where id = p_lesson_id for update;
	if not found then
		return 0;
	end if;
	if v_lesson.lesson_date + v_lesson.end_time <= v_now then
		raise exception 'lesson_past' using errcode = '22023';
	end if;

	if p_following and v_lesson.series_id is not null then
		-- La suite s'arrête : ces cours n'existent plus, ils ne sont pas « annulés » un par un.
		delete from public.class_lessons cl
		where cl.id = v_lesson.id
			or (
				cl.series_id = v_lesson.series_id
				and coalesce(cl.original_date, cl.lesson_date)
					> coalesce(v_lesson.original_date, v_lesson.lesson_date)
				and cl.lesson_date + cl.end_time > v_now
			);
	else
		update public.class_lessons set status = 'cancelled' where id = v_lesson.id;
	end if;

	get diagnostics v_count = row_count;
	return v_count;
end;
$$;

revoke all on function public.move_class_lesson(uuid, date, time, time, boolean) from public, anon;
revoke all on function public.cancel_class_lesson(uuid, boolean) from public, anon;
grant execute on function public.move_class_lesson(uuid, date, time, time, boolean) to authenticated, service_role;
grant execute on function public.cancel_class_lesson(uuid, boolean) to authenticated, service_role;

-- ---------------------------------------------------------------------------
-- 4. Fin d'une séance du cahier : corps de 20261209000829, plus les cours datés
-- ---------------------------------------------------------------------------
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
		if v_next is not null then
			return v_next;
		end if;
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

-- ---------------------------------------------------------------------------
-- 5. Bilan quotidien : corps de 20261224181410, plus les cours datés
-- ---------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.run_daily_summaries() RETURNS void
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path = public, pg_temp
    AS $$
DECLARE
    v_run_id UUID;
    v_school RECORD;
    v_class RECORD;
    v_summary RECORD;
    v_current_hour INTEGER;
    v_yesterday DATE;
    v_day_of_week INTEGER;
    v_day_start TIMESTAMPTZ;
    v_day_end TIMESTAMPTZ;
    v_has_schedule BOOLEAN;
    v_processed_schools INTEGER := 0;
    v_skipped_schools INTEGER := 0;
    v_processed_classes INTEGER := 0;
    v_total_summaries INTEGER := 0;
    v_class_summaries INTEGER;
BEGIN
    -- Start job run tracking
    v_run_id := start_job_run('daily_summaries', '{}'::jsonb);

    BEGIN
        -- Process each school with distinct timezone
        FOR v_school IN
            SELECT DISTINCT ON (s.id)
                s.id,
                s.name,
                s.timezone
            FROM schools s
            WHERE s.timezone IS NOT NULL
        LOOP
            -- Get current hour in school's timezone
            v_current_hour := EXTRACT(HOUR FROM NOW() AT TIME ZONE v_school.timezone)::INTEGER;

            -- Only process if it's 18:00 local time
            IF v_current_hour != 18 THEN
                v_skipped_schools := v_skipped_schools + 1;
                CONTINUE;
            END IF;

            v_processed_schools := v_processed_schools + 1;

            -- Calculate yesterday in school's timezone
            v_yesterday := ((NOW() AT TIME ZONE v_school.timezone) - INTERVAL '1 day')::DATE;
            v_day_of_week := EXTRACT(DOW FROM v_yesterday)::INTEGER;

            -- Calculate day boundaries for yesterday (timezone-aware)
            v_day_start := (v_yesterday::TIMESTAMP AT TIME ZONE v_school.timezone);
            v_day_end := ((v_yesterday + 1)::TIMESTAMP AT TIME ZONE v_school.timezone) - INTERVAL '1 microsecond';

            -- Process each active class in this school
            FOR v_class IN
                SELECT c.id, c.name
                FROM classes c
                WHERE c.school_id = v_school.id
                  AND c.is_active = true
            LOOP
                -- Check if class had a scheduled lesson yesterday
                SELECT EXISTS (
                    SELECT 1 FROM class_schedules cs
                    WHERE cs.class_id = v_class.id
                      AND cs.day_of_week = v_day_of_week
                ) OR EXISTS (
                    -- Cours particuliers : un cours daté, non annulé
                    SELECT 1 FROM class_lessons cl
                    WHERE cl.class_id = v_class.id
                      AND cl.lesson_date = v_yesterday
                      AND cl.status = 'planned'
                ) INTO v_has_schedule;

                IF NOT v_has_schedule THEN
                    CONTINUE;
                END IF;

                v_class_summaries := 0;

                -- ============================================================
                -- OPTIMIZED AGGREGATION: 5 queries per class (not per student)
                -- ============================================================
                FOR v_summary IN
                    WITH students AS (
                        SELECT cm.student_id
                        FROM class_members cm
                        JOIN profiles p ON p.id = cm.student_id
                        WHERE cm.class_id = v_class.id
                          AND cm.status = 'active'
                          -- `is_test` vit sur `profiles`, pas sur `class_members` (V375)
                          AND p.is_test = false
                    ),
                    gidouilles_agg AS (
                        SELECT
                            ga.student_id,
                            COALESCE(SUM(CASE WHEN ga.delta > 0 THEN ga.delta ELSE 0 END), 0) as gained,
                            COALESCE(SUM(CASE WHEN ga.delta < 0 THEN ABS(ga.delta) ELSE 0 END), 0) as lost
                        FROM gidouilles_activity ga
                        WHERE ga.class_id = v_class.id
                          AND ga.created_at >= v_day_start
                          AND ga.created_at <= v_day_end
                        GROUP BY ga.student_id
                    ),
                    bonus_agg AS (
                        SELECT
                            bh.student_id,
                            COALESCE(SUM(CASE WHEN bh.delta > 0 THEN bh.delta ELSE 0 END), 0)::INTEGER as gained,
                            COALESCE(SUM(CASE WHEN bh.delta < 0 THEN ABS(bh.delta) ELSE 0 END), 0)::INTEGER as lost
                        FROM bonus_history bh
                        WHERE bh.class_id = v_class.id
                          AND bh.created_at >= v_day_start
                          AND bh.created_at <= v_day_end
                        GROUP BY bh.student_id
                    ),
                    vip_agg AS (
                        SELECT
                            vca.student_id,
                            COUNT(*) FILTER (WHERE vca.action = 'gained')::INTEGER as gained,
                            COUNT(*) FILTER (WHERE vca.action = 'used')::INTEGER as used
                        FROM vip_cards_activity vca
                        WHERE vca.created_at >= v_day_start
                          AND vca.created_at <= v_day_end
                        GROUP BY vca.student_id
                    ),
                    warnings_issued_agg AS (
                        SELECT
                            sw.student_id,
                            COUNT(*)::INTEGER as issued
                        FROM student_warnings sw
                        WHERE sw.class_id = v_class.id
                          AND sw.created_at >= v_day_start
                          AND sw.created_at <= v_day_end
                          -- Donné par erreur et retiré le jour même : jamais annoncé
                          AND (sw.deleted_at IS NULL OR sw.deleted_at > v_day_end)
                        GROUP BY sw.student_id
                    ),
                    warnings_removed_agg AS (
                        SELECT
                            sw.student_id,
                            COUNT(*)::INTEGER as removed
                        FROM student_warnings sw
                        WHERE sw.class_id = v_class.id
                          AND sw.deleted_at IS NOT NULL
                          AND sw.created_at < v_day_start
                          AND sw.deleted_at >= v_day_start
                          AND sw.deleted_at <= v_day_end
                        GROUP BY sw.student_id
                    )
                    SELECT
                        s.student_id,
                        COALESCE(g.gained, 0) as gidouilles_gained,
                        COALESCE(g.lost, 0) as gidouilles_lost,
                        COALESCE(b.gained, 0) as bonus_gained,
                        COALESCE(b.lost, 0) as bonus_used,
                        COALESCE(v.gained, 0) as vip_cards_gained,
                        COALESCE(v.used, 0) as vip_cards_used,
                        COALESCE(wi.issued, 0) as warnings_issued,
                        COALESCE(wr.removed, 0) as warnings_removed
                    FROM students s
                    LEFT JOIN gidouilles_agg g ON g.student_id = s.student_id
                    LEFT JOIN bonus_agg b ON b.student_id = s.student_id
                    LEFT JOIN vip_agg v ON v.student_id = s.student_id
                    LEFT JOIN warnings_issued_agg wi ON wi.student_id = s.student_id
                    LEFT JOIN warnings_removed_agg wr ON wr.student_id = s.student_id
                    -- Only include students with at least one change
                    WHERE COALESCE(g.gained, 0) > 0
                       OR COALESCE(g.lost, 0) > 0
                       OR COALESCE(b.gained, 0) > 0
                       OR COALESCE(b.lost, 0) > 0
                       OR COALESCE(v.gained, 0) > 0
                       OR COALESCE(v.used, 0) > 0
                       OR COALESCE(wi.issued, 0) > 0
                       OR COALESCE(wr.removed, 0) > 0
                LOOP
                    -- Insert into daily_summaries
                    INSERT INTO daily_summaries (
                        student_id,
                        class_id,
                        summary_date,
                        gidouilles_gained,
                        gidouilles_lost,
                        bonus_gained,
                        bonus_used,
                        warnings_issued,
                        warnings_removed,
                        vip_cards_gained,
                        vip_cards_used
                    ) VALUES (
                        v_summary.student_id,
                        v_class.id,
                        v_yesterday,
                        v_summary.gidouilles_gained,
                        v_summary.gidouilles_lost,
                        v_summary.bonus_gained,
                        v_summary.bonus_used,
                        v_summary.warnings_issued,
                        v_summary.warnings_removed,
                        v_summary.vip_cards_gained,
                        v_summary.vip_cards_used
                    )
                    ON CONFLICT (student_id, class_id, summary_date) DO NOTHING;

                    -- Bilan déjà parti (tâche relancée dans l'heure) : pas de deuxième notification
                    IF NOT FOUND THEN
                        CONTINUE;
                    END IF;

                    -- Create notification with raw metadata (client formats at display)
                    INSERT INTO notifications (
                        title,
                        message,
                        type,
                        is_system,
                        system_event_type,
                        target_type,
                        target_user_ids,
                        metadata
                    ) VALUES (
                        '📊 Bilan quotidien',
                        -- `message` est NOT NULL ; la page affiche le détail tiré de `metadata`
                        'Bilan du ' || TO_CHAR(v_yesterday, 'DD/MM/YYYY') || ' - ' || v_class.name,
                        'info',
                        true,
                        'daily_summary',
                        'users',
                        ARRAY[v_summary.student_id],
                        jsonb_build_object(
                            'class_name', v_class.name,
                            'summary_date', v_yesterday,
                            'gidouilles_gained', v_summary.gidouilles_gained,
                            'gidouilles_lost', v_summary.gidouilles_lost,
                            'bonus_gained', v_summary.bonus_gained,
                            'bonus_used', v_summary.bonus_used,
                            'warnings_issued', v_summary.warnings_issued,
                            'warnings_removed', v_summary.warnings_removed,
                            'vip_cards_gained', v_summary.vip_cards_gained,
                            'vip_cards_used', v_summary.vip_cards_used
                        )
                    );

                    v_class_summaries := v_class_summaries + 1;
                END LOOP;

                IF v_class_summaries > 0 THEN
                    v_processed_classes := v_processed_classes + 1;
                    v_total_summaries := v_total_summaries + v_class_summaries;
                    RAISE NOTICE 'Class %: generated % summaries', v_class.name, v_class_summaries;
                END IF;
            END LOOP;
        END LOOP;

        -- Complete job run with success
        PERFORM complete_job_run(
            v_run_id,
            'success',
            NULL,
            jsonb_build_object(
                'schools_processed', v_processed_schools,
                'schools_skipped', v_skipped_schools,
                'classes_processed', v_processed_classes,
                'total_summaries', v_total_summaries
            )
        );

        RAISE NOTICE 'Daily summaries complete: % schools processed, % skipped, % classes, % summaries',
            v_processed_schools, v_skipped_schools, v_processed_classes, v_total_summaries;

    EXCEPTION WHEN OTHERS THEN
        -- Le bloc est annulé : aucun bilan de ce passage n'est parti
        PERFORM complete_job_run(
            v_run_id,
            'failed',
            SQLERRM,
            jsonb_build_object(
                'schools_processed', v_processed_schools,
                'schools_skipped', v_skipped_schools,
                'classes_processed', 0,
                'total_summaries', 0
            )
        );
        -- Pas de RAISE : il annulerait aussi la ligne « failed » écrite juste au-dessus
        RAISE WARNING 'run_daily_summaries : %', SQLERRM;
    END;
END;
$$;

revoke execute on function public.run_daily_summaries() from public, anon, authenticated;
grant execute on function public.run_daily_summaries() to service_role;
