-- =============================================================================
-- Grand Prix de Phynances (PR 2 du chantier `course-chevaux`) : le serveur
-- =============================================================================
--
-- ADR 0051 (et son complément du 2026-12-10 : course individuelle), ADR 0052.
-- Phase 0 validée par David le 2026-12-10 : docs/wip/course-chevaux-progress.md.
--
-- ── QUESTION D'ACCÈS (David, 2026-12-10) ─────────────────────────────────────
--   « Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? » → PERSONNE.
--   · Les quatre fonctions sont réservées à service_role (EXECUTE révoqué à
--     public, anon, authenticated) : le serveur les appelle APRÈS avoir vérifié
--     l'identité de l'appelant (prof de la course, élève connecté).
--   · Forme individuelle : chaque cavalier a son propre couloir (une « écurie »
--     d'un seul cavalier). Un cavalier lit l'avancée des couloirs de sa course,
--     comme celle des écuries : des numéros et des foulées, jamais un prénom
--     (les noms de course n'arrivent que par les annonces). Rien de neuf.
--   · `grand_prix_questions.instance` : service_role seul, comme la table.
--   · Traces au lieu `grand_prix` : écrites par le serveur ; l'élève lit les
--     siennes et le prof celles de ses élèves, comme tous les autres lieux.
--     L'élève ne peut PAS en écrire lui-même (policy d'insertion élargie au
--     refus de ce lieu, comme `evaluation` et `descente`).
--
-- ── CE QUE FAIT LA MIGRATION (additive) ──────────────────────────────────────
--   1. Forme de la course : `teams` (écuries, 2 à 6) ou `solo` (individuelle,
--      8 couloirs au plus). Index d'écurie élargi à 0..7.
--   2. Une seule course non finie par classe (décision C) : index unique.
--   3. Instance figée de chaque question tirée (comme les évaluations, Q42) ;
--      début de la question en cours d'un cavalier (durée de réponse).
--   4. Lieu de trace `grand_prix`, réservé au serveur.
--   5. Fonctions service_role, chacune verrouille la ligne de la course
--      (FOR UPDATE) : rejoindre, départ, réponse, arrêt. Le verrou sérialise les
--      écritures d'une course : foulées sans perte, un seul vainqueur, aucune
--      inscription pendant le départ. Une réponse prend quelques millisecondes ;
--      26 élèves qui répondent toutes les 10 s ne font pas file.
--
-- ── ROLLBACK (une transaction) ───────────────────────────────────────────────
--   begin;
--   drop function if exists public.grand_prix_join(uuid, uuid, text[]);
--   drop function if exists public.grand_prix_start(uuid, uuid);
--   drop function if exists public.grand_prix_answer(uuid, uuid, integer, boolean);
--   drop function if exists public.grand_prix_stop(uuid, uuid);
--   delete from public.skill_attempts where place = 'grand_prix';
--   alter table public.skill_attempts drop constraint chk_trace_place_values;
--   alter table public.skill_attempts add constraint chk_trace_place_values check (
--     place is null
--     or place in ('flash_cards', 'typing', 'mock_test', 'number_race', 'review', 'evaluation', 'descente')
--   );
--   alter policy "skill_attempts_insert_own_student" on public.skill_attempts
--     with check (
--       student_id = auth.uid()
--       and source = any (array['auto', 'srs', 'student_self'])
--       and code is null
--       and task_id is null
--       and (place is null or place not in ('evaluation', 'descente'))
--     );
--   drop index if exists public.grand_prix_races_one_open_per_class;
--   delete from public.grand_prix_races where format = 'solo';
--   alter table public.grand_prix_riders drop column question_since;
--   alter table public.grand_prix_questions drop column instance;
--   alter table public.grand_prix_teams drop constraint grand_prix_teams_index_check;
--   alter table public.grand_prix_teams add constraint grand_prix_teams_index_check
--     check (team_index between 0 and 5);
--   alter table public.grand_prix_races drop constraint grand_prix_races_team_count_check;
--   alter table public.grand_prix_races add constraint grand_prix_races_team_count_check
--     check (team_count between 2 and 6);
--   alter table public.grand_prix_races drop column format;
--   commit;
--
-- Tests : tests/integration/grand-prix-serveur.test.ts
-- =============================================================================

-- ============================================================================
-- 1. Forme de la course
-- ============================================================================

alter table public.grand_prix_races
	add column format text not null default 'teams'
		constraint grand_prix_races_format_check check (format in ('teams', 'solo'));

comment on column public.grand_prix_races.format is
	'teams : écuries (2 à 6), la ligne vaut strides_per_rider × cavaliers de l''écurie. solo : course individuelle, un couloir par cavalier (8 au plus), la ligne vaut strides_per_rider.';

alter table public.grand_prix_races drop constraint grand_prix_races_team_count_check;
alter table public.grand_prix_races
	add constraint grand_prix_races_team_count_check check (
		(format = 'teams' and team_count between 2 and 6)
		or (format = 'solo' and team_count between 2 and 8)
	);

alter table public.grand_prix_teams drop constraint grand_prix_teams_index_check;
alter table public.grand_prix_teams
	add constraint grand_prix_teams_index_check check (team_index between 0 and 7);

-- ============================================================================
-- 2. Une seule course non finie par classe (décision C)
-- ============================================================================

create unique index grand_prix_races_one_open_per_class
	on public.grand_prix_races (class_id)
	where status <> 'finished';

-- ============================================================================
-- 3. Instance figée, début de la question en cours
-- ============================================================================

-- Réponses attendues comprises : service_role seul (la table l'est déjà)
alter table public.grand_prix_questions add column instance jsonb;

comment on column public.grand_prix_questions.instance is
	'Question générée au lancement, figée (réponses attendues comprises) : un modèle modifié en cours de course ne change ni la question ni sa correction. service_role seul.';

alter table public.grand_prix_riders add column question_since timestamptz;

comment on column public.grand_prix_riders.question_since is
	'Début de la question en cours (départ, réponse précédente ou fin du trébuchement) : durée de réponse de la trace.';

-- ============================================================================
-- 4. Lieu de trace `grand_prix`, réservé au serveur
-- ============================================================================

alter table public.skill_attempts drop constraint chk_trace_place_values;
alter table public.skill_attempts
	add constraint chk_trace_place_values check (
		place is null
		or place in (
			'flash_cards', 'typing', 'mock_test', 'number_race', 'review', 'evaluation', 'descente',
			'grand_prix'
		)
	);

comment on column public.skill_attempts.place is
	'Lieu de la réponse : flash_cards, typing (Saisie), mock_test (Contrôle blanc), number_race (Course aux nombres), review (révision), evaluation (contrôle), descente (combat de la Descente de la Vistule), grand_prix (Grand Prix de Phynances). NULL : trace antérieure à l''ADR 0038.';

alter policy "skill_attempts_insert_own_student" on public.skill_attempts
	with check (
		student_id = auth.uid()
		and source = any (array['auto', 'srs', 'student_self'])
		and code is null
		and task_id is null
		and (place is null or place not in ('evaluation', 'descente', 'grand_prix'))
	);

comment on policy "skill_attempts_insert_own_student" on public.skill_attempts is
	'L''élève insère ses propres traces en source auto/srs/student_self, jamais une trace de contrôle (evaluation), de combat (descente) ni de Grand Prix (grand_prix) : écrites par le serveur (ADR 0038, Descente de la Vistule, ADR 0052). Famille B reste réservée au prof (skill_attempts_insert_teacher).';

-- ============================================================================
-- 5. Rejoindre
-- ============================================================================
--   Le serveur passe l'élève CONNECTÉ (jamais un identifiant venu du navigateur)
--   et une liste de noms de course mélangée ; la fonction prend le premier
--   libre. Réponse : { outcome, team_index, race_name }.
--   outcome : joined | already | not_found | not_member | teacher | started |
--             finished | full | no_name

create function public.grand_prix_join(p_race_id uuid, p_student_id uuid, p_names text[])
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_race public.grand_prix_races%rowtype;
	v_rider public.grand_prix_riders%rowtype;
	v_team smallint;
	v_name text;
begin
	select * into v_race from public.grand_prix_races where id = p_race_id for update;
	if not found then
		return jsonb_build_object('outcome', 'not_found');
	end if;

	-- Déjà inscrit : sa place, quel que soit l'état (il recharge sa page)
	select * into v_rider from public.grand_prix_riders
	where race_id = p_race_id and student_id = p_student_id;
	if found then
		return jsonb_build_object(
			'outcome', 'already', 'team_index', v_rider.team_index, 'race_name', v_rider.race_name
		);
	end if;

	if p_student_id = v_race.teacher_id then
		return jsonb_build_object('outcome', 'teacher');
	end if;
	if v_race.status = 'finished' then
		return jsonb_build_object('outcome', 'finished');
	end if;
	if v_race.status = 'running' then
		return jsonb_build_object('outcome', 'started');
	end if;
	-- Membre ACTIF de la classe de la course (ADR 0052, point 3)
	if not exists (
		select 1 from public.class_members cm
		where cm.class_id = v_race.class_id
			and cm.student_id = p_student_id
			and cm.status = 'active'
			and cm.left_at is null
	) then
		return jsonb_build_object('outcome', 'not_member');
	end if;

	if v_race.format = 'solo' then
		-- Un couloir libre, au hasard
		select t.team_index into v_team
		from public.grand_prix_teams t
		where t.race_id = p_race_id
			and not exists (
				select 1 from public.grand_prix_riders r
				where r.race_id = p_race_id and r.team_index = t.team_index
			)
		order by random()
		limit 1;
		if v_team is null then
			return jsonb_build_object('outcome', 'full');
		end if;
	else
		-- L'écurie la moins remplie, au hasard à égalité
		select t.team_index into v_team
		from public.grand_prix_teams t
		left join public.grand_prix_riders r
			on r.race_id = t.race_id and r.team_index = t.team_index
		where t.race_id = p_race_id
		group by t.team_index
		order by count(r.student_id), random()
		limit 1;
		if v_team is null then
			return jsonb_build_object('outcome', 'full');
		end if;
	end if;

	select n into v_name
	from unnest(p_names) with ordinality as u(n, i)
	where char_length(n) between 1 and 60
		and not exists (
			select 1 from public.grand_prix_riders r
			where r.race_id = p_race_id and r.race_name = u.n
		)
	order by i
	limit 1;
	if v_name is null then
		return jsonb_build_object('outcome', 'no_name');
	end if;

	insert into public.grand_prix_riders (race_id, teacher_id, student_id, team_index, race_name)
	values (p_race_id, v_race.teacher_id, p_student_id, v_team, v_name);

	return jsonb_build_object('outcome', 'joined', 'team_index', v_team, 'race_name', v_name);
end;
$$;

comment on function public.grand_prix_join(uuid, uuid, text[]) is
	'Grand Prix : inscrit un élève (membre actif de la classe, course au lobby) dans l''écurie la moins remplie ou un couloir libre, avec le premier nom de course libre de la liste. Rend sa place à un cavalier déjà inscrit. Serveur seul (service_role).';

-- ============================================================================
-- 6. Départ
-- ============================================================================
--   outcome : started | not_found | not_lobby | too_few
--   Écuries (couloirs) vides retirées ; lignes figées.

create function public.grand_prix_start(p_race_id uuid, p_teacher_id uuid)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_race public.grand_prix_races%rowtype;
	v_riders integer;
	v_teams jsonb;
begin
	select * into v_race from public.grand_prix_races
	where id = p_race_id and teacher_id = p_teacher_id
	for update;
	if not found then
		return jsonb_build_object('outcome', 'not_found');
	end if;
	if v_race.status <> 'lobby' then
		return jsonb_build_object('outcome', 'not_lobby');
	end if;

	select count(*) into v_riders from public.grand_prix_riders where race_id = p_race_id;
	if v_riders < 2 then
		return jsonb_build_object('outcome', 'too_few');
	end if;

	delete from public.grand_prix_teams t
	where t.race_id = p_race_id
		and not exists (
			select 1 from public.grand_prix_riders r
			where r.race_id = p_race_id and r.team_index = t.team_index
		);

	update public.grand_prix_teams t
	set finish_line = v_race.strides_per_rider * (
		select count(*) from public.grand_prix_riders r
		where r.race_id = p_race_id and r.team_index = t.team_index
	)
	where t.race_id = p_race_id;

	update public.grand_prix_riders set question_since = now() where race_id = p_race_id;

	update public.grand_prix_races
	set status = 'running', started_at = now()
	where id = p_race_id;

	select jsonb_agg(
		jsonb_build_object('team_index', team_index, 'finish_line', finish_line)
		order by team_index
	) into v_teams
	from public.grand_prix_teams where race_id = p_race_id;

	return jsonb_build_object('outcome', 'started', 'teams', v_teams);
end;
$$;

comment on function public.grand_prix_start(uuid, uuid) is
	'Grand Prix : donne le départ (prof de la course, 2 cavaliers au moins) ; retire les écuries vides et fige les lignes d''arrivée. Serveur seul (service_role).';

-- ============================================================================
-- 7. Réponse
-- ============================================================================
--   Le serveur a CORRIGÉ la réponse (p_correct) à la question p_position.
--   outcome : recorded | duplicate | wrong_position | stumbling | not_rider |
--             not_started | finished | not_found
--   recorded : { team_index, strides, finish_line, next_position,
--                stumbled_until, response_ms, finished, winner_team }

create function public.grand_prix_answer(
	p_race_id uuid,
	p_student_id uuid,
	p_position integer,
	p_correct boolean
)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_race public.grand_prix_races%rowtype;
	v_rider public.grand_prix_riders%rowtype;
	v_now timestamptz := clock_timestamp();
	v_strides integer;
	v_line integer;
	v_stumbled timestamptz;
	v_response_ms integer;
	v_finished boolean := false;
begin
	select * into v_race from public.grand_prix_races where id = p_race_id for update;
	if not found then
		return jsonb_build_object('outcome', 'not_found');
	end if;

	select * into v_rider from public.grand_prix_riders
	where race_id = p_race_id and student_id = p_student_id
	for update;
	if not found then
		return jsonb_build_object('outcome', 'not_rider');
	end if;

	if v_race.status = 'lobby' then
		return jsonb_build_object('outcome', 'not_started');
	end if;
	if v_race.status = 'finished' then
		return jsonb_build_object('outcome', 'finished', 'winner_team', v_race.winner_team);
	end if;
	-- Double envoi : déjà comptée, rien n'est écrit
	if p_position < v_rider.next_position then
		return jsonb_build_object(
			'outcome', 'duplicate',
			'next_position', v_rider.next_position,
			'stumbled_until', v_rider.stumbled_until
		);
	end if;
	if p_position > v_rider.next_position then
		return jsonb_build_object('outcome', 'wrong_position', 'next_position', v_rider.next_position);
	end if;
	if v_rider.stumbled_until is not null and v_rider.stumbled_until > v_now then
		return jsonb_build_object('outcome', 'stumbling', 'stumbled_until', v_rider.stumbled_until);
	end if;

	v_response_ms := case
		when v_rider.question_since is null then null
		else least(
			86400000,
			greatest(0, (extract(epoch from (v_now - v_rider.question_since)) * 1000)::integer)
		)
	end;
	v_stumbled := case
		when p_correct then null
		else v_now + make_interval(secs => v_race.stumble_seconds)
	end;

	update public.grand_prix_riders
	set next_position = next_position + 1,
		correct_count = correct_count + case when p_correct then 1 else 0 end,
		wrong_count = wrong_count + case when p_correct then 0 else 1 end,
		stumbled_until = v_stumbled,
		question_since = coalesce(v_stumbled, v_now)
	where race_id = p_race_id and student_id = p_student_id;

	if p_correct then
		update public.grand_prix_teams
		set strides = strides + 1
		where race_id = p_race_id and team_index = v_rider.team_index
		returning strides, finish_line into v_strides, v_line;

		-- Un seul vainqueur : la ligne de la course est verrouillée
		if v_line is not null and v_strides >= v_line then
			update public.grand_prix_races
			set status = 'finished', finished_at = v_now, winner_team = v_rider.team_index
			where id = p_race_id;
			v_finished := true;
		end if;
	else
		select strides, finish_line into v_strides, v_line
		from public.grand_prix_teams
		where race_id = p_race_id and team_index = v_rider.team_index;
	end if;

	return jsonb_build_object(
		'outcome', 'recorded',
		'team_index', v_rider.team_index,
		'strides', v_strides,
		'finish_line', v_line,
		'next_position', v_rider.next_position + 1,
		'stumbled_until', v_stumbled,
		'response_ms', v_response_ms,
		'finished', v_finished,
		'winner_team', case when v_finished then v_rider.team_index else null end
	);
end;
$$;

comment on function public.grand_prix_answer(uuid, uuid, integer, boolean) is
	'Grand Prix : enregistre le verdict du SERVEUR pour la question en cours d''un cavalier (foulée, trébuchement, arrivée). Idempotente par next_position ; un seul vainqueur (ligne de la course verrouillée). Serveur seul (service_role).';

-- ============================================================================
-- 8. Arrêter la course
-- ============================================================================
--   Arrivée immédiate : gagne la plus grande part de piste parcourue (à
--   égalité : le plus de foulées, puis la première écurie) ; aucun vainqueur
--   si personne n'a avancé. outcome : stopped | not_found | not_running

create function public.grand_prix_stop(p_race_id uuid, p_teacher_id uuid)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_race public.grand_prix_races%rowtype;
	v_winner smallint;
begin
	select * into v_race from public.grand_prix_races
	where id = p_race_id and teacher_id = p_teacher_id
	for update;
	if not found then
		return jsonb_build_object('outcome', 'not_found');
	end if;
	if v_race.status <> 'running' then
		return jsonb_build_object('outcome', 'not_running');
	end if;

	select team_index into v_winner
	from public.grand_prix_teams
	where race_id = p_race_id and strides > 0 and finish_line is not null
	order by strides::numeric / finish_line desc, strides desc, team_index
	limit 1;

	update public.grand_prix_races
	set status = 'finished', finished_at = clock_timestamp(), winner_team = v_winner
	where id = p_race_id;

	return jsonb_build_object('outcome', 'stopped', 'winner_team', v_winner);
end;
$$;

comment on function public.grand_prix_stop(uuid, uuid) is
	'Grand Prix : le prof arrête la course en cours ; gagne la plus grande part de piste parcourue. Serveur seul (service_role).';

-- ============================================================================
-- 9. Droits : service_role seul
-- ============================================================================

revoke all on function public.grand_prix_join(uuid, uuid, text[]) from public, anon, authenticated;
revoke all on function public.grand_prix_start(uuid, uuid) from public, anon, authenticated;
revoke all on function public.grand_prix_answer(uuid, uuid, integer, boolean)
	from public, anon, authenticated;
revoke all on function public.grand_prix_stop(uuid, uuid) from public, anon, authenticated;

grant execute on function public.grand_prix_join(uuid, uuid, text[]) to service_role;
grant execute on function public.grand_prix_start(uuid, uuid) to service_role;
grant execute on function public.grand_prix_answer(uuid, uuid, integer, boolean) to service_role;
grant execute on function public.grand_prix_stop(uuid, uuid) to service_role;
