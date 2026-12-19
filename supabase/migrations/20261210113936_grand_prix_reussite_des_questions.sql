-- ============================================================================
-- Grand Prix : réussite de chaque question de la course (PR 3, chantier course-chevaux)
-- ============================================================================
--
-- Idée de David (2026-12-10) : à la fin de la course, revenir sur les questions
-- les moins réussies. Chaque question tirée compte ses réponses justes et
-- fausses, sans nom ; `grand_prix_answer` les incrémente sous le verrou de la
-- course (la question d'un tour suivant compte sur la ligne de sa question).
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-10) : le prof de la course lit,
-- pour chaque question, combien de réponses justes et fausses sa classe a
-- données, sans savoir qui a répondu quoi, jusqu'à l'effacement de la course.
-- Les élèves et les autres : rien de plus. `grand_prix_questions` reste lue par
-- service_role SEUL ; le serveur ne la montre qu'au prof de la course finie.
--
-- ROLLBACK (perd les compteurs des courses en cours, éphémères) :
--   begin;
--   alter table public.grand_prix_questions drop column correct_count, drop column wrong_count;
--   -- puis rejouer la fonction grand_prix_answer de 20261210055258_grand_prix_serveur.sql
--   commit;

alter table public.grand_prix_questions
	add column correct_count integer not null default 0,
	add column wrong_count integer not null default 0,
	add constraint grand_prix_questions_counts_check check (correct_count >= 0 and wrong_count >= 0);

comment on column public.grand_prix_questions.correct_count is
	'Réponses justes à cette question, tous cavaliers et tous tours confondus (sans nom). Lu par le serveur pour le prof de la course finie.';
comment on column public.grand_prix_questions.wrong_count is
	'Réponses fausses à cette question, tous cavaliers et tous tours confondus (sans nom).';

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

	return jsonb_build_object(
		'outcome', 'recorded',
		'team_index', v_rider.team_index,
		'strides', v_strides,
		'finish_line', v_line,
		'next_position', v_rider.next_position + 1,
		'stumbled_until', v_stumbled,
		'finished', v_finished,
		'winner_team', case when v_finished then v_rider.team_index else null end
	);
end;
$$;

comment on function public.grand_prix_answer(uuid, uuid, integer, boolean) is
	'Grand Prix : enregistre le verdict du SERVEUR pour la question en cours d''un cavalier (foulée, trébuchement, arrivée) et compte la réussite de la question. Idempotente par next_position ; un seul vainqueur (ligne de la course verrouillée). Serveur seul (service_role).';

-- Droits inchangés (create or replace les garde) : service_role seul
revoke all on function public.grand_prix_answer(uuid, uuid, integer, boolean)
	from public, anon, authenticated;
grant execute on function public.grand_prix_answer(uuid, uuid, integer, boolean) to service_role;
