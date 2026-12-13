-- ============================================================================
-- Grand Prix : une réponse d'élève en deux appels à la base
-- (chantier grand-prix-requetes, levier A)
-- ============================================================================
--
-- Avant : une réponse coûtait cinq lectures ou écritures des tables de la
-- course (cavalier, course, question, `grand_prix_answer`, question suivante),
-- et trois de plus à l'arrivée (cavalier, classement lu deux fois). Mesure du
-- 2026-12-13 : docs/wip/grand-prix-requetes-progress.md.
--
-- Après : deux appels, autour de la correction (faite par le serveur, en
-- TypeScript, ADR 0052) :
--   1. `grand_prix_answer_context` (NOUVELLE, lecture seule) : le rang du
--      cavalier, la course, et la question à corriger ;
--   2. `grand_prix_answer` (même signature) rend EN PLUS la question suivante,
--      et à l'arrivée le classement et les compteurs du cavalier.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-13, phase 0 : « même
-- affichage, mêmes refus, rien de plus lisible qu'avant ») : personne ne lit ni
-- n'écrit rien de plus. Les deux fonctions sont réservées au serveur
-- (service_role), qui lisait déjà ces mêmes lignes une à une avec le même
-- client. Elles sont SECURITY INVOKER : elles n'ont que les droits de leur
-- appelant. L'identité (p_student_id) vient de la session, vérifiée par le
-- serveur avant l'appel, comme pour `grand_prix_answer`.
--
-- Additive : aucune donnée touchée ; le code déjà en prod ignore les clés
-- ajoutées à la réponse de `grand_prix_answer`.
--
-- Prouvée par tests/integration/grand-prix-reponse-deux-appels.test.ts.
--
-- ROLLBACK (après retour du code aux lectures une à une) :
--   begin;
--   drop function public.grand_prix_answer_context(uuid, uuid, integer);
--   -- puis rejouer la fonction grand_prix_answer de
--   -- 20261210113936_grand_prix_reussite_des_questions.sql
--   commit;
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. Contexte d'une réponse (lecture seule)
-- ----------------------------------------------------------------------------
--   Réponse : { outcome: 'not_found' } si l'élève n'est pas cavalier de cette
--   course (ou course inconnue) — rien de la course n'est rendu ;
--   sinon { outcome: 'ok', next_position, race: {…}, question }.
--   `question` = { template_id, instance } SEULEMENT si la course est partie
--   et que p_position est le rang du cavalier ; null sinon (le serveur refuse
--   alors sans corriger). Les tours bouclent sur les questions tirées.

create function public.grand_prix_answer_context(
	p_race_id uuid,
	p_student_id uuid,
	p_position integer
)
returns jsonb
language plpgsql
stable
security invoker
set search_path = ''
as $$
declare
	v_race public.grand_prix_races%rowtype;
	v_next integer;
	v_question jsonb;
begin
	select r.next_position into v_next
	from public.grand_prix_riders r
	where r.race_id = p_race_id and r.student_id = p_student_id;
	if not found then
		return jsonb_build_object('outcome', 'not_found');
	end if;

	select * into v_race from public.grand_prix_races where id = p_race_id;
	if not found then
		return jsonb_build_object('outcome', 'not_found');
	end if;

	if v_race.status = 'running' and p_position = v_next then
		select jsonb_build_object('template_id', q.template_id, 'instance', q.instance)
		into v_question
		from public.grand_prix_questions q
		where q.race_id = p_race_id and q.position = p_position % v_race.question_count;
	end if;

	return jsonb_build_object(
		'outcome', 'ok',
		'next_position', v_next,
		'race', jsonb_build_object(
			'id', v_race.id,
			'teacher_id', v_race.teacher_id,
			'status', v_race.status,
			'format', v_race.format,
			'question_count', v_race.question_count,
			'winner_team', v_race.winner_team
		),
		'question', v_question
	);
end;
$$;

comment on function public.grand_prix_answer_context(uuid, uuid, integer) is
	'Grand Prix : ce qu''il faut au serveur pour corriger la reponse d''un cavalier (son rang, la course, la question a corriger si c''est bien la sienne). Lecture seule. Rien si l''eleve n''est pas cavalier. Serveur seul (service_role).';

revoke all on function public.grand_prix_answer_context(uuid, uuid, integer)
	from public, anon, authenticated;
grant execute on function public.grand_prix_answer_context(uuid, uuid, integer) to service_role;

-- ----------------------------------------------------------------------------
-- 2. La réponse rend la suite
-- ----------------------------------------------------------------------------
--   Inchangé : verrous, refus, écritures. Ajouté à la réponse `recorded` :
--   · `next_instance` : la question suivante du cavalier (null à l'arrivée) ;
--   · à l'arrivée : `standings` (écuries : team_index, strides, finish_line),
--     `correct_count` et `wrong_count` du cavalier.

create or replace function public.grand_prix_answer(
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
	v_finished boolean := false;
	v_next_instance jsonb;
	v_standings jsonb;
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

	v_stumbled := case
		when p_correct then null
		else v_now + make_interval(secs => v_race.stumble_seconds)
	end;

	update public.grand_prix_riders
	set next_position = next_position + 1,
		correct_count = correct_count + case when p_correct then 1 else 0 end,
		wrong_count = wrong_count + case when p_correct then 0 else 1 end,
		stumbled_until = v_stumbled
	where race_id = p_race_id and student_id = p_student_id;

	-- Réussite de la question (les tours bouclent sur les questions tirées)
	update public.grand_prix_questions
	set correct_count = correct_count + case when p_correct then 1 else 0 end,
		wrong_count = wrong_count + case when p_correct then 0 else 1 end
	where race_id = p_race_id and position = p_position % v_race.question_count;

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

	if v_finished then
		-- Classement à l'arrivée (annonce et bilan du vainqueur), sans relecture
		select jsonb_agg(
			jsonb_build_object(
				'team_index', t.team_index, 'strides', t.strides, 'finish_line', t.finish_line
			)
		)
		into v_standings
		from public.grand_prix_teams t
		where t.race_id = p_race_id;
	else
		-- Question suivante du cavalier (les tours bouclent)
		select q.instance into v_next_instance
		from public.grand_prix_questions q
		where q.race_id = p_race_id
			and q.position = (v_rider.next_position + 1) % v_race.question_count;
	end if;

	return jsonb_build_object(
		'outcome', 'recorded',
		'team_index', v_rider.team_index,
		'strides', v_strides,
		'finish_line', v_line,
		'next_position', v_rider.next_position + 1,
		'stumbled_until', v_stumbled,
		'finished', v_finished,
		'winner_team', case when v_finished then v_rider.team_index else null end,
		'next_instance', v_next_instance,
		'standings', v_standings,
		'correct_count', v_rider.correct_count + case when p_correct then 1 else 0 end,
		'wrong_count', v_rider.wrong_count + case when p_correct then 0 else 1 end
	);
end;
$$;

comment on function public.grand_prix_answer(uuid, uuid, integer, boolean) is
	'Grand Prix : enregistre le verdict du SERVEUR pour la question en cours d''un cavalier (foulée, trébuchement, arrivée), compte la réussite de la question, et rend la question suivante (ou, à l''arrivée, le classement et les compteurs du cavalier). Idempotente par next_position ; un seul vainqueur (ligne de la course verrouillée). Serveur seul (service_role).';

-- Droits inchangés (create or replace les garde) : service_role seul
revoke all on function public.grand_prix_answer(uuid, uuid, integer, boolean)
	from public, anon, authenticated;
grant execute on function public.grand_prix_answer(uuid, uuid, integer, boolean) to service_role;
