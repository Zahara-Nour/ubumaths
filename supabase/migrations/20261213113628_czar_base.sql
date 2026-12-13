-- =============================================================================
-- Bataille contre le Czar (PR 2 du chantier `boss`) : la base
-- =============================================================================
--
-- ADR 0056 (septième forme de série). Phase 0 validée par David le 2026-12-13 :
-- docs/wip/boss-progress.md § Phase 0 de la PR 2, avec Q1 (rejoindre en
-- cours, PV inchangés), Q2 (un élève suffit au départ), Q3 (2 s de tolérance
-- après le sablier), Q4 (une seule partie ouverte par classe, Grand Prix et
-- bataille confondus).
--
-- Toute la classe affronte le Czar, projeté au tableau. Chaque bonne réponse
-- lui retire 1 PV ; une erreur ne lui en rend aucun. La classe gagne si le Czar
-- tombe à 0 avant la fin du sablier.
--
-- ── QUESTION D'ACCÈS (ADR 0056, tranchée par David le 2026-12-13) ────────────
--   « L'élève voit la bataille de sa classe (PV, temps restant) et son propre
--   bilan, jamais qui d'autre joue ni les coups d'un autre. Le prof de la
--   bataille voit qui a rejoint, pas les coups de chaque élève, et par question
--   les justes et les fausses sans nom. Personne d'autre : rien. »
--   Traduit en droits (tout est NEUF : personne ne perd rien) :
--   · Le PROF de la bataille (czar_battles.teacher_id) lit sa bataille. Il ne
--     lit AUCUNE ligne de `czar_fighters` : elles portent les coups de chacun.
--     « Qui a rejoint » (noms seuls) et la réussite par question lui viennent du
--     serveur (service_role), qui choisit ce qu'il montre (PR 3).
--   · Un ÉLÈVE INSCRIT lit sa bataille et SA SEULE ligne de `czar_fighters`.
--   · Questions tirées (`czar_questions`) et signalements (`czar_flags`) :
--     service_role SEUL (RLS sans policy, droits révoqués).
--   · Autre prof, admin, anon : rien.
--   · ÉCRITURES : AUCUNE par un client (prof compris). Lancer, rejoindre,
--     répondre, arrêter, signaler passent par le serveur (service_role).
--
-- ── CANAL TEMPS RÉEL ─────────────────────────────────────────────────────────
--   Canal PRIVÉ `czar:<battle_id>`. RECEVOIR : le prof de la bataille et ses
--   inscrits. DIFFUSER : personne (aucune policy INSERT) ; le serveur diffuse en
--   service_role. Annonces (PR 3) : un nombre d'inscrits, le départ, les PV
--   restants, la fin, le nombre de signalements — jamais un identifiant d'élève.
--   Non-croisement : les policies permissives de realtime.messages se combinent
--   en OU ; préfixes `chat-`, `trade:`, `grand-prix:`, `czar:` : aucun n'est
--   préfixe d'un autre.
--   LIMITE CONNUE (comme les autres canaux) : la policy n'est vérifiée qu'à la
--   jonction et au rafraîchissement du JWT.
--
-- ── UNE SEULE PARTIE OUVERTE PAR CLASSE (Q4) ─────────────────────────────────
--   Dans chaque table, un index unique partiel (une bataille non finie par
--   classe ; une course non finie par classe, déjà là). Entre les deux tables,
--   le trigger `class_game_one_open_per_class` prend un verrou consultatif sur
--   la classe et refuse (23P01) l'insertion si l'autre jeu y a une partie non
--   finie. Il termine d'abord les batailles de la classe au sablier vide (sinon
--   une bataille que personne n'a relue bloquerait la classe). Le Grand Prix gagne ce trigger : son lancement est refusé quand une
--   bataille est ouverte dans la classe (avant : impossible, rien n'existait).
--
-- ── SABLIER (Q3) ─────────────────────────────────────────────────────────────
--   L'heure de fin (ends_at) est écrite au départ. Une réponse arrivée jusqu'à
--   2 s après compte. Au-delà, la première demande au serveur (réponse,
--   arrêt, signalement, relecture `czar_settle`) termine la bataille en défaite,
--   finished_at = ends_at.
--
-- ── EFFACEMENT ───────────────────────────────────────────────────────────────
--   L'effacement nocturne viendra en PR 5 (comme le Grand Prix : finies depuis
--   2 h, jamais finies créées depuis 4 h). D'ici là, aucune bataille n'est
--   créée : les routes arrivent en PR 3. Abandonner = supprimer (cascade).
--   RGPD : un élève effacé emporte ses lignes (CASCADE) ; un prof, ses
--   batailles ; une classe supprimée, ses batailles.
--
-- ── ROLLBACK (une transaction) ───────────────────────────────────────────────
--   ⚠️ Après la mise en prod, il EFFACE les traces des réponses données en
--   bataille (skill_attempts au lieu `czar`) ; les révisions restent.
--   begin;
--   drop trigger if exists class_game_one_open_per_class on public.grand_prix_races;
--   drop trigger if exists class_game_one_open_per_class on public.czar_battles;
--   drop function if exists public.class_game_one_open_per_class();
--   drop policy if exists "czar_realtime_receive" on realtime.messages;
--   drop function if exists public.czar_flag(uuid, uuid, integer, text, text, jsonb);
--   drop function if exists public.czar_stop(uuid, uuid);
--   drop function if exists public.czar_answer(uuid, uuid, integer, boolean);
--   drop function if exists public.czar_start(uuid, uuid);
--   drop function if exists public.czar_join(uuid, uuid);
--   drop function if exists public.czar_settle(uuid);
--   drop function if exists public.czar_lock_settled(uuid);
--   drop table if exists public.czar_flags;
--   drop table if exists public.czar_questions;
--   drop table if exists public.czar_fighters;
--   drop table if exists public.czar_battles;
--   delete from public.skill_attempts where place = 'czar';
--   alter table public.skill_attempts drop constraint chk_trace_place_values;
--   alter table public.skill_attempts add constraint chk_trace_place_values check (
--     place is null
--     or place in ('flash_cards', 'typing', 'mock_test', 'number_race', 'review', 'evaluation',
--       'descente', 'grand_prix')
--   );
--   alter policy "skill_attempts_insert_own_student" on public.skill_attempts
--     with check (
--       student_id = auth.uid()
--       and source = any (array['auto', 'srs', 'student_self'])
--       and code is null
--       and task_id is null
--       and (place is null or place not in ('evaluation', 'descente', 'grand_prix'))
--     );
--   commit;
--
-- Tests : tests/integration/czar-base.test.ts, tests/integration/czar-serveur.test.ts
-- =============================================================================

-- ============================================================================
-- 1. La bataille
-- ============================================================================

create table public.czar_battles (
	id uuid primary key default gen_random_uuid(),
	teacher_id uuid not null references public.profiles(id) on delete cascade,
	class_id uuid not null references public.classes(id) on delete cascade,
	series_id uuid references public.series(id) on delete set null,
	title text not null,
	-- Code affiché au tableau : 4 signes sans ambiguïté (ni I, O, 0, 1)
	join_code text not null,
	-- Bonnes réponses par élève, en moyenne, pour faire tomber le Czar
	-- (courte 3, normale 5, longue 8)
	hits_per_student smallint not null,
	-- Sablier : 5, 8 ou 12 minutes dans l'écran de lancement
	duration_seconds smallint not null,
	-- Attente après une erreur, correction affichée
	wait_seconds smallint not null default 3,
	question_count smallint not null,
	status text not null default 'lobby',
	-- PV : fixés au départ (hits_per_student × inscrits), NULL au lobby
	max_hp integer,
	hp integer,
	-- Issue : victory (Czar à 0) ou defeat (sablier vide ou arrêt)
	outcome text,
	created_at timestamptz not null default now(),
	started_at timestamptz,
	ends_at timestamptz,
	finished_at timestamptz,
	constraint czar_battles_title_check check (char_length(title) between 1 and 200),
	constraint czar_battles_join_code_check check (join_code ~ '^[A-HJ-NP-Z2-9]{4}$'),
	constraint czar_battles_hits_check check (hits_per_student between 1 and 50),
	constraint czar_battles_duration_check check (duration_seconds between 60 and 1800),
	constraint czar_battles_wait_check check (wait_seconds between 0 and 30),
	constraint czar_battles_question_count_check check (question_count between 1 and 500),
	constraint czar_battles_status_check check (status in ('lobby', 'running', 'finished')),
	constraint czar_battles_outcome_values_check check (
		outcome is null or outcome in ('victory', 'defeat')
	),
	-- Au lobby : ni départ, ni fin, ni PV ; ensuite : les quatre
	constraint czar_battles_started_check check (
		(status = 'lobby') = (started_at is null)
		and (started_at is null) = (ends_at is null)
		and (started_at is null) = (max_hp is null)
		and (started_at is null) = (hp is null)
	),
	constraint czar_battles_hp_check check (
		max_hp is null or (max_hp >= 1 and hp between 0 and max_hp)
	),
	constraint czar_battles_finished_check check (
		(status = 'finished') = (finished_at is not null)
		and (status = 'finished') = (outcome is not null)
	),
	-- Victoire ⇔ Czar à 0 ; une bataille en cours a encore des PV
	constraint czar_battles_outcome_hp_check check (
		(outcome is null and (hp is null or hp > 0))
		or (outcome = 'victory' and hp = 0)
		or (outcome = 'defeat' and hp > 0)
	),
	constraint czar_battles_dates_order_check check (
		(ends_at is null or ends_at > started_at)
		and (finished_at is null or finished_at >= started_at)
	)
);

comment on table public.czar_battles is
	'Bataille contre le Czar (ADR 0056) : toute une classe contre le Czar, lancée par un prof. Éphémère. Lue par son prof et ses inscrits ; écrite par le serveur seul.';
comment on column public.czar_battles.join_code is
	'Code affiché au tableau pour rejoindre ; unique parmi les batailles non finies.';
comment on column public.czar_battles.ends_at is
	'Fin du sablier, fixée au départ. Une réponse arrivée jusqu''à 2 s après compte encore.';

create unique index czar_battles_join_code_open
	on public.czar_battles (join_code)
	where status <> 'finished';
create unique index czar_battles_one_open_per_class
	on public.czar_battles (class_id)
	where status <> 'finished';

create index idx_czar_battles_teacher on public.czar_battles (teacher_id);
create index idx_czar_battles_series on public.czar_battles (series_id);
-- Effacement nocturne (PR 5)
create index idx_czar_battles_finished_at on public.czar_battles (finished_at);
create index idx_czar_battles_created_at on public.czar_battles (created_at);

-- ============================================================================
-- 2. Les élèves inscrits
-- ============================================================================

create table public.czar_fighters (
	battle_id uuid not null references public.czar_battles(id) on delete cascade,
	student_id uuid not null references public.profiles(id) on delete cascade,
	-- Rang de la prochaine question (mêmes questions pour tous, même ordre)
	next_position integer not null default 0,
	-- Bilan personnel, visible de l'élève seul (jamais du prof : ADR 0056)
	hit_count integer not null default 0,
	wrong_count integer not null default 0,
	-- Fin de l'attente après une erreur ; NULL = aucune
	waiting_until timestamptz,
	joined_at timestamptz not null default now(),
	primary key (battle_id, student_id),
	constraint czar_fighters_position_check check (next_position >= 0),
	constraint czar_fighters_counts_check check (hit_count >= 0 and wrong_count >= 0)
);

comment on table public.czar_fighters is
	'Élèves inscrits à une Bataille contre le Czar et leur bilan. Un élève ne lit QUE sa ligne ; le prof ne lit aucune ligne (pas de coups par élève, ADR 0056). Écrite par le serveur seul.';

create index idx_czar_fighters_student on public.czar_fighters (student_id);

-- ============================================================================
-- 3. Les questions tirées — service_role SEUL
-- ============================================================================

create table public.czar_questions (
	battle_id uuid not null references public.czar_battles(id) on delete cascade,
	position integer not null,
	template_id uuid not null references public.question_templates(id), -- NO ACTION, comme le Grand Prix
	seed integer not null,
	category_key text not null,
	-- Question générée au lancement, figée (réponses attendues comprises)
	instance jsonb,
	-- Réussite de la question, tous élèves et tous tours confondus, sans nom
	correct_count integer not null default 0,
	wrong_count integer not null default 0,
	-- Rapport de bug de la question (auteur : le prof de la bataille)
	bug_report_id uuid references public.bug_reports(id) on delete set null,
	primary key (battle_id, position),
	constraint czar_questions_position_check check (position >= 0),
	constraint czar_questions_seed_check check (seed >= 0),
	constraint czar_questions_category_key_check check (
		char_length(category_key) between 1 and 200
	),
	constraint czar_questions_counts_check check (correct_count >= 0 and wrong_count >= 0)
);

comment on table public.czar_questions is
	'Questions d''une Bataille contre le Czar (modèle + graine + instance figée), les mêmes pour tous, et leur réussite sans nom. service_role SEULEMENT.';

create index idx_czar_questions_template on public.czar_questions (template_id);
create index idx_czar_questions_bug_report on public.czar_questions (bug_report_id)
	where bug_report_id is not null;

-- ============================================================================
-- 4. Qui a signalé quelle question — service_role SEUL
-- ============================================================================

create table public.czar_flags (
	battle_id uuid not null references public.czar_battles(id) on delete cascade,
	-- Rang de la question TIRÉE (un tour suivant signale la même ligne)
	question_position integer not null,
	student_id uuid not null references public.profiles(id) on delete cascade,
	created_at timestamptz not null default now(),
	primary key (battle_id, question_position, student_id),
	foreign key (battle_id, question_position)
		references public.czar_questions(battle_id, position) on delete cascade
);

comment on table public.czar_flags is
	'Bataille contre le Czar : questions signalées (une ligne par élève et par question tirée). service_role SEULEMENT ; effacée avec la bataille.';

create index idx_czar_flags_student on public.czar_flags (student_id);

-- ============================================================================
-- 5. Droits et lectures
-- ============================================================================

alter table public.czar_battles enable row level security;
alter table public.czar_fighters enable row level security;
alter table public.czar_questions enable row level security;
alter table public.czar_flags enable row level security;

revoke all on public.czar_battles from public, anon, authenticated;
revoke all on public.czar_fighters from public, anon, authenticated;
revoke all on public.czar_questions from public, anon, authenticated;
revoke all on public.czar_flags from public, anon, authenticated;
grant select on public.czar_battles to authenticated;
grant select on public.czar_fighters to authenticated;
grant all on public.czar_battles to service_role;
grant all on public.czar_fighters to service_role;
grant all on public.czar_questions to service_role;
grant all on public.czar_flags to service_role;

-- PAS DE RÉCURSION : la policy de czar_fighters ne lit aucune autre table ;
-- celle des batailles lit czar_fighters.

-- Inscrits : chacun SA ligne. Aucune policy pour le prof (ADR 0056).
create policy "czar_fighters_select_self" on public.czar_fighters
	for select to authenticated
	using (student_id = (select auth.uid()));

-- Bataille : son prof et ses inscrits. La sous-requête passe par la RLS de
-- l'appelant : un élève n'y voit que sa ligne, ce qui suffit.
create policy "czar_battles_select_teacher" on public.czar_battles
	for select to authenticated
	using (teacher_id = (select auth.uid()));

create policy "czar_battles_select_fighter" on public.czar_battles
	for select to authenticated
	using (
		exists (
			select 1 from public.czar_fighters f
			where f.battle_id = czar_battles.id
				and f.student_id = (select auth.uid())
		)
	);

-- ============================================================================
-- 6. Canal privé `czar:<battle_id>` : recevoir seulement
-- ============================================================================
--   Comparaison TEXTE ('czar:' || id::text = topic) : un topic mal formé ne
--   correspond à rien. AUCUNE policy INSERT : seul le serveur diffuse.

create policy "czar_realtime_receive"
on realtime.messages
for select
to authenticated
using (
	realtime.messages.extension = 'broadcast'
	and (
		exists (
			select 1 from public.czar_battles b
			where 'czar:' || b.id::text = (select realtime.topic())
				and b.teacher_id = (select auth.uid())
		)
		or exists (
			select 1 from public.czar_fighters f
			where 'czar:' || f.battle_id::text = (select realtime.topic())
				and f.student_id = (select auth.uid())
		)
	)
);

comment on policy "czar_realtime_receive" on realtime.messages is
	'Bataille contre le Czar : le prof de la bataille et ses inscrits reçoivent les annonces du serveur sur le canal privé czar:<battle_id>. Personne n''y diffuse (pas de policy INSERT).';

-- ============================================================================
-- 7. Une seule partie ouverte par classe, tous jeux confondus (Q4)
-- ============================================================================
--   Verrou consultatif par classe (relâché à la fin de la transaction) : deux
--   lancements simultanés, un de chaque jeu, se suivent ; le second voit le
--   premier (lecture COMMITTED : chaque requête de la fonction relit).
--   Message sans accent : PostgREST rend le code (23P01) à coup sûr.

create function public.class_game_one_open_per_class()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	perform pg_advisory_xact_lock(hashtextextended('class-game:' || new.class_id::text, 0));
	-- Une bataille au sablier vide que personne n'a relue ne bloque pas la classe :
	-- elle est terminée ici comme le ferait czar_lock_settled (défaite).
	update public.czar_battles
	set status = 'finished', outcome = 'defeat', finished_at = ends_at
	where class_id = new.class_id
		and status = 'running'
		and clock_timestamp() > ends_at + interval '2 seconds';
	if tg_table_name = 'czar_battles' then
		-- Mono-professeur : la propriété d'une classe tient au rôle (classes n'a pas
		-- de teacher_id). Le lanceur doit être le prof.
		if not exists (
			select 1 from public.profiles p where p.id = new.teacher_id and p.role = 'teacher'
		) then
			raise exception 'czar_battle_not_teacher' using errcode = '23514';
		end if;
		if exists (
			select 1 from public.grand_prix_races r
			where r.class_id = new.class_id and r.status <> 'finished'
		) then
			raise exception 'class_game_open: grand_prix' using errcode = '23P01';
		end if;
	elsif exists (
		select 1 from public.czar_battles b
		where b.class_id = new.class_id and b.status <> 'finished'
	) then
		raise exception 'class_game_open: czar' using errcode = '23P01';
	end if;
	return new;
end;
$$;

comment on function public.class_game_one_open_per_class() is
	'Une seule partie ouverte par classe, Grand Prix et Bataille contre le Czar confondus (ADR 0056, Q4 du 2026-12-13) : termine d''abord les batailles de la classe au sablier vide, puis refuse (23P01) l''insertion si l''autre jeu a une partie non finie dans la classe. Une bataille n''est lancée que par un prof (23514).';

revoke all on function public.class_game_one_open_per_class() from public, anon, authenticated;

create trigger class_game_one_open_per_class
	before insert on public.czar_battles
	for each row execute function public.class_game_one_open_per_class();

create trigger class_game_one_open_per_class
	before insert on public.grand_prix_races
	for each row execute function public.class_game_one_open_per_class();

-- ============================================================================
-- 8. Lieu de trace `czar`, réservé au serveur
-- ============================================================================

alter table public.skill_attempts drop constraint chk_trace_place_values;
alter table public.skill_attempts
	add constraint chk_trace_place_values check (
		place is null
		or place in (
			'flash_cards', 'typing', 'mock_test', 'number_race', 'review', 'evaluation', 'descente',
			'grand_prix', 'czar'
		)
	);

comment on column public.skill_attempts.place is
	'Lieu de la réponse : flash_cards, typing (Saisie), mock_test (Contrôle blanc), number_race (Course aux nombres), review (révision), evaluation (contrôle), descente (combat de la Descente de la Vistule), grand_prix (Grand Prix de Phynances), czar (Bataille contre le Czar). NULL : trace antérieure à l''ADR 0038.';

alter policy "skill_attempts_insert_own_student" on public.skill_attempts
	with check (
		student_id = auth.uid()
		and source = any (array['auto', 'srs', 'student_self'])
		and code is null
		and task_id is null
		and (place is null or place not in ('evaluation', 'descente', 'grand_prix', 'czar'))
	);

comment on policy "skill_attempts_insert_own_student" on public.skill_attempts is
	'L''élève insère ses propres traces en source auto/srs/student_self, jamais une trace de contrôle (evaluation), de combat (descente), de Grand Prix (grand_prix) ni de Bataille contre le Czar (czar) : écrites par le serveur (ADR 0038, Descente de la Vistule, ADR 0052, ADR 0056). Famille B reste réservée au prof (skill_attempts_insert_teacher).';

-- ============================================================================
-- 9. Fonctions du serveur (service_role seul)
-- ============================================================================
--   Chacune verrouille la ligne de la bataille (FOR UPDATE) par
--   czar_lock_settled, qui termine d'abord une bataille au sablier vide depuis
--   plus de 2 s (défaite). Le verrou sérialise les écritures d'une bataille :
--   PV sans perte, une seule issue.

-- 9.1 Verrou + sablier (interne)
create function public.czar_lock_settled(p_battle_id uuid)
returns public.czar_battles
language plpgsql
set search_path = ''
as $$
declare
	v_battle public.czar_battles%rowtype;
begin
	select * into v_battle from public.czar_battles where id = p_battle_id for update;
	if not found then
		return null;
	end if;
	-- Q3 : 2 s de tolérance après le sablier
	if v_battle.status = 'running'
		and clock_timestamp() > v_battle.ends_at + interval '2 seconds' then
		update public.czar_battles
		set status = 'finished', outcome = 'defeat', finished_at = ends_at
		where id = p_battle_id
		returning * into v_battle;
	end if;
	return v_battle;
end;
$$;

comment on function public.czar_lock_settled(uuid) is
	'Bataille contre le Czar (interne) : verrouille la bataille et la termine en défaite si le sablier est vide depuis plus de 2 s. Serveur seul (service_role).';

-- 9.2 Relecture : l'état, après le sablier
--   outcome : lobby | running | finished | not_found
create function public.czar_settle(p_battle_id uuid)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_battle public.czar_battles%rowtype;
begin
	v_battle := public.czar_lock_settled(p_battle_id);
	if v_battle.id is null then
		return jsonb_build_object('outcome', 'not_found');
	end if;
	return jsonb_build_object(
		'outcome', v_battle.status,
		'hp', v_battle.hp,
		'max_hp', v_battle.max_hp,
		'ends_at', v_battle.ends_at,
		'result', v_battle.outcome
	);
end;
$$;

comment on function public.czar_settle(uuid) is
	'Bataille contre le Czar : état de la bataille, terminée en défaite si le sablier est vide (tableau du prof, écran de l''élève). Serveur seul (service_role).';

-- 9.3 Rejoindre (Q1 : aussi en cours de bataille, PV inchangés)
--   outcome : joined | already | not_found | teacher | finished | not_member
--   joined : { fighters } (nombre d'inscrits, pour l'annonce)
create function public.czar_join(p_battle_id uuid, p_student_id uuid)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_battle public.czar_battles%rowtype;
	v_fighters integer;
begin
	v_battle := public.czar_lock_settled(p_battle_id);
	if v_battle.id is null then
		return jsonb_build_object('outcome', 'not_found');
	end if;

	-- Déjà inscrit : sa place, quel que soit l'état (il recharge sa page)
	if exists (
		select 1 from public.czar_fighters
		where battle_id = p_battle_id and student_id = p_student_id
	) then
		return jsonb_build_object('outcome', 'already', 'status', v_battle.status);
	end if;

	if p_student_id = v_battle.teacher_id then
		return jsonb_build_object('outcome', 'teacher');
	end if;
	if v_battle.status = 'finished' then
		return jsonb_build_object('outcome', 'finished');
	end if;
	-- Membre ACTIF de la classe de la bataille
	if not exists (
		select 1 from public.class_members cm
		where cm.class_id = v_battle.class_id
			and cm.student_id = p_student_id
			and cm.status = 'active'
			and cm.left_at is null
	) then
		return jsonb_build_object('outcome', 'not_member');
	end if;

	insert into public.czar_fighters (battle_id, student_id)
	values (p_battle_id, p_student_id);

	select count(*) into v_fighters from public.czar_fighters where battle_id = p_battle_id;

	return jsonb_build_object('outcome', 'joined', 'status', v_battle.status, 'fighters', v_fighters);
end;
$$;

comment on function public.czar_join(uuid, uuid) is
	'Bataille contre le Czar : inscrit un élève (membre actif de la classe), au lobby ou en cours de bataille, sans changer les PV. Rend sa place à un inscrit. Serveur seul (service_role).';

-- 9.4 Départ (Q2 : un élève suffit)
--   outcome : started | not_found | not_lobby | too_few
create function public.czar_start(p_battle_id uuid, p_teacher_id uuid)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_battle public.czar_battles%rowtype;
	v_fighters integer;
	v_now timestamptz;
begin
	v_battle := public.czar_lock_settled(p_battle_id);
	if v_battle.id is null or v_battle.teacher_id <> p_teacher_id then
		return jsonb_build_object('outcome', 'not_found');
	end if;
	v_now := clock_timestamp();
	if v_battle.status <> 'lobby' then
		return jsonb_build_object('outcome', 'not_lobby');
	end if;

	select count(*) into v_fighters from public.czar_fighters where battle_id = p_battle_id;
	if v_fighters < 1 then
		return jsonb_build_object('outcome', 'too_few');
	end if;

	update public.czar_battles
	set status = 'running',
		started_at = v_now,
		ends_at = v_now + make_interval(secs => duration_seconds),
		max_hp = hits_per_student * v_fighters,
		hp = hits_per_student * v_fighters
	where id = p_battle_id
	returning * into v_battle;

	return jsonb_build_object(
		'outcome', 'started',
		'max_hp', v_battle.max_hp,
		'ends_at', v_battle.ends_at
	);
end;
$$;

comment on function public.czar_start(uuid, uuid) is
	'Bataille contre le Czar : départ (prof de la bataille, un inscrit au moins) ; fixe les PV (hits_per_student × inscrits) et la fin du sablier. Serveur seul (service_role).';

-- 9.5 Réponse
--   Le serveur a CORRIGÉ la réponse (p_correct) à la question p_position.
--   outcome : recorded | duplicate | wrong_position | waiting | not_fighter |
--             not_started | finished | not_found | invalid (rang ou verdict NULL)
--   recorded : { hp, max_hp, next_position, waiting_until, finished, result }
create function public.czar_answer(
	p_battle_id uuid,
	p_student_id uuid,
	p_position integer,
	p_correct boolean
)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_battle public.czar_battles%rowtype;
	v_fighter public.czar_fighters%rowtype;
	v_now timestamptz;
	v_waiting timestamptz;
	v_finished boolean := false;
begin
	-- Sans rang ou sans verdict, les gardes ci-dessous laisseraient passer (NULL)
	if p_position is null or p_correct is null then
		return jsonb_build_object('outcome', 'invalid');
	end if;
	v_battle := public.czar_lock_settled(p_battle_id);
	if v_battle.id is null then
		return jsonb_build_object('outcome', 'not_found');
	end if;
	-- Heure lue APRÈS le verrou : l'attente du verrou ne la vieillit pas
	v_now := clock_timestamp();

	select * into v_fighter from public.czar_fighters
	where battle_id = p_battle_id and student_id = p_student_id
	for update;
	if not found then
		return jsonb_build_object('outcome', 'not_fighter');
	end if;

	if v_battle.status = 'lobby' then
		return jsonb_build_object('outcome', 'not_started');
	end if;
	if v_battle.status = 'finished' then
		return jsonb_build_object('outcome', 'finished', 'result', v_battle.outcome, 'hp', v_battle.hp);
	end if;
	-- Double envoi : déjà comptée, rien n'est écrit
	if p_position < v_fighter.next_position then
		return jsonb_build_object(
			'outcome', 'duplicate',
			'next_position', v_fighter.next_position,
			'waiting_until', v_fighter.waiting_until
		);
	end if;
	if p_position > v_fighter.next_position then
		return jsonb_build_object('outcome', 'wrong_position', 'next_position', v_fighter.next_position);
	end if;
	if v_fighter.waiting_until is not null and v_fighter.waiting_until > v_now then
		return jsonb_build_object('outcome', 'waiting', 'waiting_until', v_fighter.waiting_until);
	end if;

	v_waiting := case
		when p_correct then null
		else v_now + make_interval(secs => v_battle.wait_seconds)
	end;

	update public.czar_fighters
	set next_position = next_position + 1,
		hit_count = hit_count + case when p_correct then 1 else 0 end,
		wrong_count = wrong_count + case when p_correct then 0 else 1 end,
		waiting_until = v_waiting
	where battle_id = p_battle_id and student_id = p_student_id;

	-- Réussite de la question (les tours bouclent sur les questions tirées)
	update public.czar_questions
	set correct_count = correct_count + case when p_correct then 1 else 0 end,
		wrong_count = wrong_count + case when p_correct then 0 else 1 end
	where battle_id = p_battle_id and position = p_position % v_battle.question_count;

	-- Une erreur ne rend aucun PV (ADR 0056, point 4)
	if p_correct then
		if v_battle.hp = 1 then
			update public.czar_battles
			-- Coup porté pendant les 2 s de tolérance : fin datée du sablier
			set hp = 0, status = 'finished', outcome = 'victory', finished_at = least(v_now, ends_at)
			where id = p_battle_id
			returning * into v_battle;
			v_finished := true;
		else
			update public.czar_battles set hp = hp - 1
			where id = p_battle_id
			returning * into v_battle;
		end if;
	end if;

	return jsonb_build_object(
		'outcome', 'recorded',
		'hp', v_battle.hp,
		'max_hp', v_battle.max_hp,
		'next_position', v_fighter.next_position + 1,
		'waiting_until', v_waiting,
		'finished', v_finished,
		'result', v_battle.outcome
	);
end;
$$;

comment on function public.czar_answer(uuid, uuid, integer, boolean) is
	'Bataille contre le Czar : enregistre le verdict du SERVEUR pour la question en cours d''un inscrit (−1 PV si juste, attente si faux, victoire à 0) et compte la réussite de la question. Idempotente par next_position. Serveur seul (service_role).';

-- 9.6 Arrêter : comme un sablier vide
--   outcome : stopped | not_found | not_running
create function public.czar_stop(p_battle_id uuid, p_teacher_id uuid)
returns jsonb
language plpgsql
set search_path = ''
as $$
declare
	v_battle public.czar_battles%rowtype;
begin
	v_battle := public.czar_lock_settled(p_battle_id);
	if v_battle.id is null or v_battle.teacher_id <> p_teacher_id then
		return jsonb_build_object('outcome', 'not_found');
	end if;
	if v_battle.status <> 'running' then
		return jsonb_build_object('outcome', 'not_running', 'result', v_battle.outcome);
	end if;

	-- En cours, le Czar a encore des PV (à 0, la bataille est déjà gagnée)
	update public.czar_battles
	-- Arrêt pendant les 2 s de tolérance : fin datée du sablier
	set status = 'finished', outcome = 'defeat', finished_at = least(clock_timestamp(), ends_at)
	where id = p_battle_id
	returning * into v_battle;

	return jsonb_build_object('outcome', 'stopped', 'hp', v_battle.hp, 'result', v_battle.outcome);
end;
$$;

comment on function public.czar_stop(uuid, uuid) is
	'Bataille contre le Czar : le prof arrête la bataille en cours ; défaite (le Czar a encore des PV). Serveur seul (service_role).';

-- 9.7 Signaler (règles du Grand Prix, 20261212081440_grand_prix_signalements.sql)
--   p_position = rang de l'inscrit :
--     = next_position → la question en cours est signalée ET sautée (au premier
--       signalement de l'élève seulement) ;
--     < next_position → une question passée est signalée, rien n'est sauté ;
--     > next_position → refus.
--   outcome : flagged | already_flagged | wrong_position | waiting | not_fighter |
--             not_started | finished | not_found | invalid (rang NULL)
--   flagged : { new, skipped, next_position, question_flags, battle_flags }
create function public.czar_flag(
	p_battle_id uuid,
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
	v_battle public.czar_battles%rowtype;
	v_fighter public.czar_fighters%rowtype;
	v_question integer;
	v_report uuid;
	v_new boolean;
	v_skip boolean;
	v_question_flags integer;
	v_battle_flags integer;
	v_title text;
begin
	if p_position is null then
		return jsonb_build_object('outcome', 'invalid');
	end if;
	v_battle := public.czar_lock_settled(p_battle_id);
	if v_battle.id is null then
		return jsonb_build_object('outcome', 'not_found');
	end if;

	select * into v_fighter from public.czar_fighters
	where battle_id = p_battle_id and student_id = p_student_id
	for update;
	if not found then
		return jsonb_build_object('outcome', 'not_fighter');
	end if;
	if v_battle.status = 'lobby' then
		return jsonb_build_object('outcome', 'not_started');
	end if;
	if v_battle.status = 'finished' then
		return jsonb_build_object('outcome', 'finished');
	end if;
	if p_position < 0 or p_position > v_fighter.next_position then
		return jsonb_build_object('outcome', 'wrong_position', 'next_position', v_fighter.next_position);
	end if;

	v_skip := p_position = v_fighter.next_position;
	-- Sauter pendant l'attente l'écourterait
	if v_skip and v_fighter.waiting_until is not null
		and v_fighter.waiting_until > clock_timestamp() then
		return jsonb_build_object('outcome', 'waiting', 'waiting_until', v_fighter.waiting_until);
	end if;

	v_question := p_position % v_battle.question_count;
	insert into public.czar_flags (battle_id, question_position, student_id)
	values (p_battle_id, v_question, p_student_id)
	on conflict do nothing;
	v_new := found;

	-- Une question ne se saute qu'au premier signalement de l'élève
	if v_skip and not v_new then
		return jsonb_build_object('outcome', 'already_flagged', 'next_position', v_fighter.next_position);
	end if;

	if v_skip then
		-- Sautée : ni coup ni erreur
		update public.czar_fighters
		set next_position = next_position + 1
		where battle_id = p_battle_id and student_id = p_student_id;
	end if;

	select count(*) into v_question_flags from public.czar_flags
	where battle_id = p_battle_id and question_position = v_question;
	select count(*) into v_battle_flags from public.czar_flags
	where battle_id = p_battle_id;

	if v_new then
		v_title := left(p_title, 170) || ' (' || v_question_flags || ' élève'
			|| case when v_question_flags > 1 then 's' else '' end || ')';
		select bug_report_id into v_report from public.czar_questions
		where battle_id = p_battle_id and position = v_question;
		if v_report is null then
			insert into public.bug_reports (user_id, category, severity, title, description, session_context)
			values (
				v_battle.teacher_id,
				'content',
				'medium',
				v_title,
				p_description,
				coalesce(p_context, '{}'::jsonb) || jsonb_build_object('flagCount', v_question_flags)
			)
			returning id into v_report;
			update public.czar_questions set bug_report_id = v_report
			where battle_id = p_battle_id and position = v_question;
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
		'next_position', v_fighter.next_position + case when v_skip then 1 else 0 end,
		'question_flags', v_question_flags,
		'battle_flags', v_battle_flags
	);
end;
$$;

comment on function public.czar_flag(uuid, uuid, integer, text, text, jsonb) is
	'Bataille contre le Czar : un inscrit signale une question (rapport de bug du prof de la bataille, un par question ; la question en cours est sautée). Serveur seul (service_role).';

-- 9.8 Droits : service_role seul
revoke all on function public.czar_lock_settled(uuid) from public, anon, authenticated;
revoke all on function public.czar_settle(uuid) from public, anon, authenticated;
revoke all on function public.czar_join(uuid, uuid) from public, anon, authenticated;
revoke all on function public.czar_start(uuid, uuid) from public, anon, authenticated;
revoke all on function public.czar_answer(uuid, uuid, integer, boolean)
	from public, anon, authenticated;
revoke all on function public.czar_stop(uuid, uuid) from public, anon, authenticated;
revoke all on function public.czar_flag(uuid, uuid, integer, text, text, jsonb)
	from public, anon, authenticated;

grant execute on function public.czar_lock_settled(uuid) to service_role;
grant execute on function public.czar_settle(uuid) to service_role;
grant execute on function public.czar_join(uuid, uuid) to service_role;
grant execute on function public.czar_start(uuid, uuid) to service_role;
grant execute on function public.czar_answer(uuid, uuid, integer, boolean) to service_role;
grant execute on function public.czar_stop(uuid, uuid) to service_role;
grant execute on function public.czar_flag(uuid, uuid, integer, text, text, jsonb) to service_role;
