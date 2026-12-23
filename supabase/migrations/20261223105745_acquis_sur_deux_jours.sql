-- Un acquis se prouve sur deux jours (ADR 0060, David, 2026-12-23)
-- =================================================================
--
-- Suivi d'un point du programme (`student_point_state`) :
--   * pour chaque modèle, seule la DERNIÈRE réponse de chaque jour (heure de Paris) est
--     retenue, comme dans la maîtrise des séries (`src/lib/server/series-mastery.ts`) ;
--   * les seuils de l'acquis (2 modèles différents, ou 5 réussites ; échecs récents) se lisent
--     sur ces résultats de jour ;
--   * en plus, il faut des réussites sur 2 jours différents (colonne `success_days`) ;
--   * « à remédier » se lit, lui, sur CHAQUE réponse récente (3 ou 5 dernières) : 2 échecs au
--     moins, sans compter un échec rattrapé le même jour (dernière réponse du jour juste, même
--     modèle). Trois échecs le même soir restent donc un signal.
-- `last_success_at` et `last_attempt_at` restent lus sur toutes les réponses : un Mathou né
-- d'une réussite ne redevient pas une silhouette.
--
-- Question d'accès : personne ne lit rien de nouveau. La colonne ajoutée suit les policies de
-- la table (l'élève lit les siennes, le prof celles de ses élèves). Fonction inchangée quant
-- aux droits (`create or replace` garde l'ACL : service_role seul, 20260928180000).
--
-- Données : les états existants sont recalculés ici depuis `skill_attempts`. Aucune réponse
-- effacée. Effet voulu (David) : 13 des 16 points acquis en prod le 2026-12-23, réussis un
-- seul jour, cessent de l'être jusqu'à une réussite un autre jour.
--
-- ⚠️ À pousser avec la mise en prod du code : l'ancien code prendrait un point réussi un seul
-- jour pour un point « perdu » et endormirait son Mathou (`isPointLost`).
--
-- Rollback : réappliquer `update_student_point_state` de
-- 20260928160000_badges_hors_cartes_de_cours.sql, relancer le bloc de recalcul ci-dessous,
-- puis `alter table public.student_point_state drop column success_days;`

-- Verrou refusé au bout de 5 s plutôt que de bloquer les réponses des élèves
set local lock_timeout = '5s';

alter table public.student_point_state
	add column if not exists success_days integer not null default 0;

comment on column public.student_point_state.success_days is
	'Nombre de jours (Paris) où un modèle du point a été réussi, dernière réponse du jour. Un acquis en demande 2 (ADR 0060).';

create or replace function public.update_student_point_state(
	p_student_id uuid,
	p_point_id uuid
)
returns void
language plpgsql
security definer
set search_path to 'public', 'pg_temp'
as $function$
declare
	v_regime           text;
	v_window           integer;
	v_total_successes  integer;
	v_distinct_tpl     integer;
	v_success_days     integer;
	v_last_success_at  timestamptz;
	v_last_attempt_at  timestamptz;
	v_recent_successes integer;
	v_recent_failures  integer;
	v_open_failures    integer;
	v_is_acquired      boolean;
	v_needs_remed      boolean;
begin
	select cp.regime_acquisition
	  into v_regime
	  from public.curriculum_points cp
	 where cp.id = p_point_id;

	-- regime_acquisition est NOT NULL : un NULL signifie « point inexistant ».
	if v_regime is null then
		return;
	end if;

	v_window := case v_regime when 'diversite' then 3 when 'fluence' then 5 end;

	with answers as (
		-- Les réponses n'ont pas de lien direct vers le point : on les retrouve par les modèles
		-- tagués. Carte de cours : auto-évaluation, ne mesure pas une capacité (A1).
		select sa.id, sa.template_id, sa.success, sa.created_at,
		       (sa.created_at at time zone 'Europe/Paris')::date as school_day
		  from public.skill_attempts sa
		  join public.question_template_points qtp on qtp.template_id = sa.template_id
		  join public.question_templates qt on qt.id = sa.template_id
		 where sa.student_id = p_student_id
		   and qtp.point_id = p_point_id
		   and sa.success is not null
		   and qt.type <> 'course_card'
	),
	day_results as (
		-- La dernière réponse du jour, par modèle
		select distinct on (template_id, school_day) *
		  from answers
		 order by template_id, school_day, created_at desc, id desc
	),
	recent as (
		select success
		  from day_results
		 order by created_at desc, id desc
		 limit v_window
	),
	recent_answers as (
		-- Les dernières réponses, toutes comptées (« à remédier »)
		select template_id, school_day, success
		  from answers
		 order by created_at desc, id desc
		 limit v_window
	)
	select (select count(*) from day_results where success),
	       (select count(distinct template_id) from day_results where success),
	       (select count(distinct school_day) from day_results where success),
	       (select max(created_at) from answers where success),
	       (select max(created_at) from answers),
	       (select count(*) from recent where success),
	       (select count(*) from recent where not success),
	       -- Échecs récents non rattrapés le même jour, sur le même modèle
	       (select count(*)
	          from recent_answers ra
	          join day_results dr using (template_id, school_day)
	         where not ra.success and not dr.success)
	  into v_total_successes, v_distinct_tpl, v_success_days, v_last_success_at,
	       v_last_attempt_at, v_recent_successes, v_recent_failures,
	       v_open_failures;

	-- Aucune réponse : pas d'état
	if v_last_attempt_at is null then
		delete from public.student_point_state
		 where student_id = p_student_id
		   and point_id = p_point_id;
		return;
	end if;

	if v_regime = 'diversite' then
		v_is_acquired := v_distinct_tpl >= 2 and v_recent_failures = 0;
	else
		v_is_acquired := v_total_successes >= 5 and v_recent_successes >= 3;
	end if;
	v_is_acquired := v_is_acquired and v_success_days >= 2;

	v_needs_remed := (not v_is_acquired) and v_open_failures >= 2;

	insert into public.student_point_state (
		student_id, point_id, is_acquired, total_successes, distinct_template_successes,
		success_days, last_success_at, last_attempt_at, needs_remediation, updated_at
	) values (
		p_student_id, p_point_id, v_is_acquired, v_total_successes, v_distinct_tpl,
		v_success_days, v_last_success_at, v_last_attempt_at, v_needs_remed, now()
	)
	on conflict (student_id, point_id) do update
		set is_acquired                 = excluded.is_acquired,
		    total_successes             = excluded.total_successes,
		    distinct_template_successes = excluded.distinct_template_successes,
		    success_days                = excluded.success_days,
		    last_success_at             = excluded.last_success_at,
		    last_attempt_at             = excluded.last_attempt_at,
		    needs_remediation           = excluded.needs_remediation,
		    updated_at                  = now();
end
$function$;

-- Recalcul des états existants. Un état dont aucune réponse ne reste liée au point (modèle
-- retagué depuis) est laissé tel quel : la fonction l'effacerait, et ce n'est pas demandé.
do $$
declare
	v_state record;
begin
	for v_state in
		select s.student_id, s.point_id
		  from public.student_point_state s
		 where exists (
			select 1
			  from public.skill_attempts sa
			  join public.question_template_points qtp on qtp.template_id = sa.template_id
			  join public.question_templates qt on qt.id = sa.template_id
			 where sa.student_id = s.student_id
			   and qtp.point_id = s.point_id
			   and sa.success is not null
			   and qt.type <> 'course_card'
		 )
	loop
		perform public.update_student_point_state(v_state.student_id, v_state.point_id);
	end loop;
end
$$;
