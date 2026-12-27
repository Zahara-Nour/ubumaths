-- ============================================================================
-- Cours particuliers : fuseau de l'élève, prochains cours dans le carnet de liaison
-- ============================================================================
-- Chantier `horaires-cours-particuliers` (docs/wip/horaires-cours-particuliers-progress.md), PR 3.
--
-- 1. `classes.time_zone` : fuseau de l'élève (nom IANA), réglé par le prof. Les cours restent
--    enregistrés à l'heure de Paris ; la conversion se fait à l'affichage seulement.
-- 2. `carnet_payload` : corps de 20261205145217, plus `private_lessons` pour chaque classe de
--    cours particuliers (prochains cours, vacances, fuseau) ; null pour les autres classes.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27 : D2, D7, S3, S8) : le parent, par son lien
-- du carnet, lit les prochains cours de la classe de son enfant (date, heures, annulé ou déplacé)
-- et le nom et les dates des vacances ; jamais l'académie ni les cours sautés. L'élève les lisait
-- déjà ; il lit en plus le fuseau de sa classe (élève archivé compris : `view_member_classes`,
-- antérieure, ne filtre pas le statut ; l'écran ne le montre pas). Seuls le prof et l'admin règlent le fuseau
-- (`update_own_classes`).
--
-- ADDITIVE : une colonne avec valeur par défaut, un corps de fonction complété.
--
-- ROLLBACK :
--   rejouer `carnet_payload` de 20261205145217, puis :
--   alter table public.classes drop column if exists time_zone;  -- perd les fuseaux réglés
-- ============================================================================

alter table public.classes
	add column if not exists time_zone text not null default 'Europe/Paris'
	constraint classes_time_zone_length check (char_length(time_zone) between 1 and 60);
comment on column public.classes.time_zone is
	'Fuseau de l''élève en cours particulier (nom IANA) ; les cours restent à l''heure de Paris.';

create or replace function public.carnet_payload(p_student_id uuid)
returns jsonb
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
declare
	v_today date := (now() at time zone 'Europe/Paris')::date;
	v_monday date := v_today - (extract(isodow from v_today)::integer - 1);
	-- Fenêtre des évaluations : 5 semaines (Q14), inchangée
	v_start date := v_monday - 28;
	-- Fenêtre de la régularité : depuis la rentrée (D2), calculée plus bas
	v_weeks_start date;
	v_year_id uuid;
	v_first_day date;
	-- Arrivée dans une classe au carnet (Q43) : la plus ancienne des adhésions actives
	v_joined timestamptz;
	-- Début de l'année de l'élève chez nous (D39) : comme v_joined, mais une
	-- classe quittée depuis la rentrée compte aussi (changement de classe)
	v_since timestamptz;
	v_result jsonb;
begin
	select y.year_id, y.first_day into v_year_id, v_first_day
	from public.carnet_school_year(p_student_id) y;

	-- Régularité depuis le lundi de la semaine de la rentrée, au plus 53
	-- semaines (L4). Année scolaire inconnue (classe sans école, ou école sans
	-- année active) : 5 semaines, comme avant (L3).
	if v_year_id is null then
		v_weeks_start := v_start;
	else
		v_weeks_start := greatest(
			v_first_day - (extract(isodow from v_first_day)::integer - 1),
			v_monday - 52 * 7
		);
	end if;

	select min(cm.joined_at) into v_joined
	from public.class_members cm
	join public.classes c on c.id = cm.class_id
	join public.class_carnet_settings s on s.class_id = cm.class_id
	where cm.student_id = p_student_id
		and cm.status = 'active'
		and c.is_active
		and s.enabled;

	-- D39 : un changement de classe archive l'ancienne adhésion (left_at posé
	-- par trigger). Celle quittée depuis la rentrée garde le début de l'année ;
	-- left_at inconnu (avant 20260915160000) : non comptée. `least` ignore NULL.
	select least(v_joined, min(cm.joined_at)) into v_since
	from public.class_members cm
	where cm.student_id = p_student_id
		and cm.status = 'archived'
		and cm.left_at >= v_first_day::timestamp at time zone 'Europe/Paris';

	with
	classes_du_carnet as (
		select c.id, c.name, c.time_zone, coalesce(sc.is_private_lessons, false) as is_private
		from public.class_members cm
		join public.classes c on c.id = cm.class_id
		join public.class_carnet_settings s on s.class_id = cm.class_id
		left join public.schools sc on sc.id = c.school_id
		where cm.student_id = p_student_id
			and cm.status = 'active'
			and c.is_active
			and s.enabled
	),
	jours_actifs as (
		select (a.created_at at time zone 'Europe/Paris')::date as day
		from public.skill_attempts a
		where a.student_id = p_student_id
			and a.source in ('auto', 'srs', 'student_self')
			and a.place is distinct from 'evaluation'
			-- Un jour de marge : minuit à Paris tombe la veille en UTC (index)
			and a.created_at >= (v_weeks_start - 1)::timestamp at time zone 'UTC'
			and (a.created_at at time zone 'Europe/Paris')::date >= greatest(v_weeks_start, v_first_day)
		group by day
		having count(*) >= 5
	),
	semaines as (
		select gs::date as week_start
		from generate_series(v_weeks_start, v_monday, interval '7 days') gs
		-- Semaine qui touche la rentrée et l'arrivée de l'élève (Q43, classe
		-- quittée depuis la rentrée comprise : D39), ou après (greatest ignore
		-- une arrivée inconnue)
		where gs::date + 6 >= greatest(v_first_day, (v_since at time zone 'Europe/Paris')::date)
	),
	paliers as (
		select
			s.week_start,
			(select count(*) from jours_actifs j
				where j.day >= s.week_start and j.day < s.week_start + 7) as n,
			exists (
				select 1
				from public.school_holidays h
				where h.school_year_id = v_year_id
					and h.start_date <= s.week_start + 6 and h.end_date >= s.week_start
			) as holiday
		from semaines s
	),
	-- Évaluations : à venir, et passées dans une fenêtre de 5 semaines (Q14),
	-- distincte de celle de la régularité, mais pas échues avant l'arrivée de l'élève (Q43) ;
	-- une évaluation sans échéance de l'année scolaire en cours, si créée dans
	-- la fenêtre, ou tant qu'elle n'est pas faite (Q27, bornée le 2026-11-17).
	evaluations_eleve as (
		select distinct e.id, sr.title, e.deadline
		from public.evaluations e
		join public.series sr on sr.id = e.series_id
		join public.evaluation_assignments ea on ea.evaluation_id = e.id
		where e.status = 'published'
			and (
				ea.student_id = p_student_id
				or ea.class_id in (select k.id from classes_du_carnet k)
			)
			and (
				(
					e.deadline >= v_start::timestamp at time zone 'Europe/Paris'
					and e.deadline >= coalesce(v_joined, '-infinity'::timestamptz)
				)
				or (
					e.deadline is null
					and (
						e.created_at >= v_start::timestamp at time zone 'Europe/Paris'
						or (
							-- Non faite : seulement de l'année en cours (Q27 bornée). Un
							-- mois de marge avant la rentrée : le professeur prépare en
							-- été ; juin de l'année passée reste dehors.
							e.created_at >= (v_first_day - 31)::timestamp at time zone 'Europe/Paris'
							and not exists (
								select 1 from public.test_sessions ts
								where ts.evaluation_id = e.id
									and ts.user_id = p_student_id
									and ts.completed_at is not null
							)
						)
					)
				)
			)
	)
	select jsonb_build_object(
		'firstname', (select p.firstname from public.profiles p where p.id = p_student_id),
		'weeks', (
			select coalesce(jsonb_agg(jsonb_build_object(
				'week_start', pa.week_start,
				'level', case
					when pa.n = 0 then '0'
					when pa.n = 1 then '1'
					when pa.n <= 3 then '2-3'
					else '4+'
				end,
				'holiday', pa.holiday
			) order by pa.week_start), '[]'::jsonb)
			from paliers pa
		),
		'revisions', jsonb_build_object(
			'overdue', (
				select count(*)
				from public.srs_card_stats st
				where st.user_id = p_student_id
					-- Carte déjà révisée ; une carte jamais vue n'est pas un retard (Q24)
					and st.last_review is not null
					and (st.next_review at time zone 'Europe/Paris')::date < v_today
			)
		),
		'evaluations', (
			select coalesce(jsonb_agg(jsonb_build_object(
				'title', ev.title,
				'deadline', ev.deadline,
				'done', exists (
					select 1 from public.test_sessions ts
					where ts.evaluation_id = ev.id
						and ts.user_id = p_student_id
						and ts.completed_at is not null
				)
			) order by ev.deadline nulls last, ev.title), '[]'::jsonb)
			from evaluations_eleve ev
		),
		'classes', (
			select coalesce(jsonb_agg(jsonb_build_object(
				'name', k.name,
				'journal_token', (
					select t.token from public.class_journal_share_tokens t
					where t.class_id = k.id and t.is_active
						and (t.expires_at is null or t.expires_at > now())
					order by t.created_at desc limit 1
				),
				'course_token', (
					select t.token from public.class_course_share_tokens t
					where t.class_id = k.id and t.is_active
						and (t.expires_at is null or t.expires_at > now())
					order by t.created_at desc limit 1
				),
				-- Cours particuliers seulement : date, heures de Paris, annulé ou déplacé
				-- (S3), nom et dates des vacances (D7). Ni cours sauté, ni académie.
				'private_lessons', case when k.is_private then jsonb_build_object(
					'time_zone', k.time_zone,
					'lessons', (
						select coalesce(jsonb_agg(jsonb_build_object(
							'date', l.lesson_date,
							'start', to_char(l.start_time, 'HH24:MI'),
							'end', to_char(l.end_time, 'HH24:MI'),
							'status', l.status,
							'moved', l.original_date is not null
						) order by l.lesson_date, l.start_time, l.id), '[]'::jsonb)
						from (
							select cl.id, cl.lesson_date, cl.start_time, cl.end_time, cl.status,
								cl.original_date
							from public.class_lessons cl
							where cl.class_id = k.id
								and cl.status <> 'skipped'
								and cl.lesson_date + cl.end_time > now() at time zone 'Europe/Paris'
							order by cl.lesson_date, cl.start_time, cl.id
							limit 200
						) l
					),
					'holidays', (
						select coalesce(jsonb_agg(jsonb_build_object(
							'name', h.name,
							'start_date', h.start_date,
							'end_date', h.end_date
						) order by h.start_date, h.id), '[]'::jsonb)
						from (
							select ch.id, ch.name, ch.start_date, ch.end_date
							from public.class_holidays ch
							where ch.class_id = k.id and ch.end_date >= v_today
							order by ch.start_date, ch.id
							limit 50
						) h
					)
				) end
			) order by k.name), '[]'::jsonb)
			from classes_du_carnet k
		)
	) into v_result;

	return v_result;
end;
$$;

-- Droits inchangés (interne : appelée par `get_carnet_by_token` et `get_my_carnet`).
revoke all on function public.carnet_payload(uuid) from public, anon, authenticated;
