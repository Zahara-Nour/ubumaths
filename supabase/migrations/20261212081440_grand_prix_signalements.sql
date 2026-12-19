-- ============================================================================
-- Grand Prix : signaler une question qui bloque (chantier grand-prix, PR B)
-- ============================================================================
--
-- Phase 0 validée par David le 2026-12-11 (docs/wip/grand-prix-progress.md § B) :
-- sous la question, « Signaler cette question » envoie un rapport de bug sans
-- texte à écrire ; la question en cours est alors sautée, ni juste ni fausse
-- (B1), au premier signalement de l'élève seulement ; le prof voit un compteur discret (B2). Sous la correction montrée après
-- un trébuchement, le même bouton signale sans rien sauter (2026-12-12).
-- Un seul rapport par question de la course, avec le nombre d'élèves.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-12) :
--   1. Qui a signalé quelle question : table `grand_prix_flags`, service_role
--      SEUL (RLS sans policy, droits révoqués), effacée avec la course la nuit
--      même (cascade). Personne ne gagne de lecture.
--   2. Le rapport (`bug_reports`) a pour AUTEUR le prof de la course, jamais
--      l'élève : l'auteur relit son rapport (« Mes rapports »), et le rapport
--      porte la graine et la réponse attendue d'une question qui revient au tour
--      suivant. Le rapport ne nomme aucun élève : il dit combien l'ont signalée.
--      Lecteurs : le prof de la course et l'admin (comme tout rapport).
--   3. Le compteur du prof passe par le canal privé de la course, que les
--      cavaliers écoutent aussi (leur page l'ignore) : un nombre, sans rang ni
--      nom. Accepté tel quel par David.
--   Les élèves, les autres profs, anon : rien de plus.
--
-- Le rapport survit à l'effacement de la course : aucun lien de clé vers elle,
-- le modèle et la graine sont recopiés dans son contexte.
--
-- Écritures : la fonction `grand_prix_flag`, serveur seul (service_role), sous
-- le verrou de la course comme `grand_prix_answer`. Elle n'est pas SECURITY
-- DEFINER : elle tourne avec les droits de service_role. Les triggers de garde
-- de `bug_reports` laissent passer le serveur (auth.uid() NULL).
--
-- Prouvée par tests/integration/grand-prix-signalements.test.ts.
--
-- ROLLBACK (perd les signalements des courses en cours, éphémères ; les
-- rapports déjà écrits restent) :
--   begin;
--   drop function if exists public.grand_prix_flag(uuid, uuid, integer, text, text, jsonb);
--   alter table public.grand_prix_questions drop column if exists bug_report_id;
--   drop table if exists public.grand_prix_flags;
--   commit;
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. Qui a signalé quelle question — service_role SEUL
-- ----------------------------------------------------------------------------

create table public.grand_prix_flags (
	race_id uuid not null,
	-- Recopie de races.teacher_id, comme pour les écuries et les cavaliers
	teacher_id uuid not null,
	-- Rang de la question TIRÉE (un tour suivant signale la même ligne)
	question_position integer not null,
	student_id uuid not null references public.profiles(id) on delete cascade,
	created_at timestamptz not null default now(),
	primary key (race_id, question_position, student_id),
	foreign key (race_id, teacher_id)
		references public.grand_prix_races(id, teacher_id) on delete cascade on update cascade,
	foreign key (race_id, question_position)
		references public.grand_prix_questions(race_id, position) on delete cascade
);

comment on table public.grand_prix_flags is
	'Grand Prix : questions signalées par les cavaliers (une ligne par élève et par question tirée). service_role SEULEMENT ; effacée avec la course.';

create index idx_grand_prix_flags_student on public.grand_prix_flags (student_id);
create index idx_grand_prix_flags_race_teacher on public.grand_prix_flags (race_id, teacher_id);

-- RLS activée, AUCUNE policy, droits révoqués : double porte fermée.
alter table public.grand_prix_flags enable row level security;
revoke all on public.grand_prix_flags from public, anon, authenticated;
grant all on public.grand_prix_flags to service_role;

-- ----------------------------------------------------------------------------
-- 2. Le rapport de chaque question signalée
-- ----------------------------------------------------------------------------

alter table public.grand_prix_questions
	add column bug_report_id uuid references public.bug_reports(id) on delete set null;

comment on column public.grand_prix_questions.bug_report_id is
	'Rapport de bug de cette question, écrit au premier signalement (auteur : le prof de la course). Rapport supprimé par l''admin : NULL, le signalement suivant en écrit un neuf.';

create index idx_grand_prix_questions_bug_report on public.grand_prix_questions (bug_report_id)
	where bug_report_id is not null;

-- ----------------------------------------------------------------------------
-- 3. Signaler (serveur seul)
-- ----------------------------------------------------------------------------
--   Le serveur a composé le rapport (titre, description, contexte : modèle,
--   graine, énoncé, réponse attendue). p_position = rang du cavalier :
--     = next_position → la question en cours est signalée ET sautée ;
--     < next_position → une question passée est signalée, rien n'est sauté ;
--     > next_position → refus.
--   outcome : flagged | already_flagged | wrong_position | stumbling | not_rider |
--             not_started | finished | not_found
--   already_flagged : question en cours déjà signalée par cet élève (tour
--             précédent) : ni sautée, ni rien d'écrit ; il doit y répondre.
--   flagged : { new, skipped, next_position, question_flags, race_flags }

create function public.grand_prix_flag(
	p_race_id uuid,
	p_student_id uuid,
	p_position integer,
	p_title text,
	p_description text,
	p_context jsonb
)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_race public.grand_prix_races%rowtype;
	v_rider public.grand_prix_riders%rowtype;
	v_question integer;
	v_report uuid;
	v_new boolean;
	v_skip boolean;
	v_question_flags integer;
	v_race_flags integer;
	v_title text;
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
		return jsonb_build_object('outcome', 'finished');
	end if;
	if p_position < 0 or p_position > v_rider.next_position then
		return jsonb_build_object('outcome', 'wrong_position', 'next_position', v_rider.next_position);
	end if;

	v_skip := p_position = v_rider.next_position;
	-- Sauter pendant un trébuchement l'écourterait
	if v_skip and v_rider.stumbled_until is not null and v_rider.stumbled_until > clock_timestamp() then
		return jsonb_build_object('outcome', 'stumbling', 'stumbled_until', v_rider.stumbled_until);
	end if;

	v_question := p_position % v_race.question_count;

	insert into public.grand_prix_flags (race_id, teacher_id, question_position, student_id)
	values (p_race_id, v_race.teacher_id, v_question, p_student_id)
	on conflict do nothing;
	v_new := found;

	-- Une question ne se saute qu'au premier signalement de l'élève (décision du
	-- 2026-12-12, audit C1) : sinon il sauterait sans trébucher, à chaque tour,
	-- toute question qu'il ne sait pas faire, sans que le compteur bouge.
	if v_skip and not v_new then
		return jsonb_build_object('outcome', 'already_flagged', 'next_position', v_rider.next_position);
	end if;

	if v_skip then
		-- Sautée : ni juste ni fausse, ni foulée ni trébuchement
		update public.grand_prix_riders
		set next_position = next_position + 1
		where race_id = p_race_id and student_id = p_student_id;
	end if;

	select count(*) into v_question_flags from public.grand_prix_flags
	where race_id = p_race_id and question_position = v_question;
	select count(*) into v_race_flags from public.grand_prix_flags
	where race_id = p_race_id;

	if v_new then
		v_title := left(p_title, 170) || ' (' || v_question_flags || ' élève'
			|| case when v_question_flags > 1 then 's' else '' end || ')';
		select bug_report_id into v_report from public.grand_prix_questions
		where race_id = p_race_id and position = v_question;

		if v_report is null then
			insert into public.bug_reports (user_id, category, severity, title, description, session_context)
			values (
				v_race.teacher_id,
				'content',
				'medium',
				v_title,
				p_description,
				coalesce(p_context, '{}'::jsonb) || jsonb_build_object('flagCount', v_question_flags)
			)
			returning id into v_report;
			update public.grand_prix_questions set bug_report_id = v_report
			where race_id = p_race_id and position = v_question;
		else
			-- Rapport déjà pris en charge (titre corrigé, résolu…) : laissé tel quel
			update public.bug_reports
			set title = v_title,
				session_context = coalesce(session_context, '{}'::jsonb)
					|| jsonb_build_object('flagCount', v_question_flags)
			where id = v_report and status = 'pending';
		end if;
	end if;

	return jsonb_build_object(
		'outcome', 'flagged',
		'new', v_new,
		'skipped', v_skip,
		'next_position', v_rider.next_position + case when v_skip then 1 else 0 end,
		'question_flags', v_question_flags,
		'race_flags', v_race_flags
	);
end;
$$;

comment on function public.grand_prix_flag(uuid, uuid, integer, text, text, jsonb) is
	'Grand Prix : un cavalier signale une question (rapport de bug du prof de la course, un par question ; la question en cours est sautée). Serveur seul (service_role).';

revoke all on function public.grand_prix_flag(uuid, uuid, integer, text, text, jsonb)
	from public, anon, authenticated;
grant execute on function public.grand_prix_flag(uuid, uuid, integer, text, text, jsonb) to service_role;
