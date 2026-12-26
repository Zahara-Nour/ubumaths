-- =============================================================================
-- Grand Prix de Phynances (PR 1 du chantier `course-chevaux`) : la base
-- =============================================================================
--
-- ADR 0051 (sixième forme de série, course par écuries, noms de course) et
-- ADR 0052 (réponses corrigées par le serveur, course effacée après coup).
-- Journal : docs/wip/course-chevaux-progress.md.
--
-- Une course réunit les élèves connectés d'UNE classe, lancée par le prof. Le
-- tableau projeté suit les chevaux ; l'appareil de l'élève ne montre que son
-- écurie, son nom de course, la question et son bilan personnel.
--
-- ── QUESTION D'ACCÈS (ADR 0052, point 5, tranchée par David le 2026-12-10) ───
--   « Pendant la course, un élève voit les noms de course et l'avancée des
--   écuries, jamais un prénom ni la réponse d'un autre élève ; le prof voit qui
--   est qui. »
--   Traduit en droits (tout est NEUF : personne ne perd rien) :
--   · Le PROF qui a lancé la course (races.teacher_id) lit la course, ses
--     écuries et TOUS ses cavaliers (élève ↔ nom de course, foulées, bonnes
--     réponses). Aucun autre prof, ni l'admin.
--   · Un ÉLÈVE CAVALIER lit sa course, les écuries de sa course (lettre,
--     avancée, ligne d'arrivée) et SA SEULE ligne de cavalier. Il ne lit jamais
--     la ligne d'un autre : elle relie un élève à son nom de course.
--     Les noms de course des autres lui parviennent par le canal privé (le
--     serveur les annonce sans prénom), pas par la base.
--   · Les questions tirées (modèle + graine) : service_role SEUL, comme
--     `evaluation_attempt_questions` (D18) — lecture client = erreur 42501.
--   · Anon : rien.
--   · ÉCRITURES : AUCUNE par un client (prof compris). Lancer, rejoindre,
--     répondre, arriver passent par le serveur (service_role), PR 2, qui vérifie
--     lui-même l'identité et la classe. Tables : RLS activée, seules des policies
--     SELECT, droits d'écriture révoqués (double porte fermée).
--
-- ── CANAL TEMPS RÉEL (décision A, 2026-12-10) ────────────────────────────────
--   Canal PRIVÉ `grand-prix:<race_id>`. Le serveur y annonce l'avancée des
--   écuries après avoir corrigé une réponse (ex. « Sinusborg : 18 foulées »),
--   sans prénom ni réponse. Policies de `realtime.messages` :
--   · RECEVOIR (SELECT) : le prof de la course et ses cavaliers.
--   · DIFFUSER (INSERT) : PERSONNE. Aucune policy INSERT n'est créée pour ce
--     préfixe : aucun élève, aucun prof ne peut y émettre. Le serveur diffuse en
--     service_role (qui contourne la RLS).
--   Non-croisement : les policies permissives de realtime.messages se combinent
--   en OU. Celles du chat exigent `chat-<uuid>`, celles du troc `trade:<uuid>`,
--   celles-ci `grand-prix:<uuid>` : aucun préfixe n'est préfixe d'un autre.
--   LIMITE CONNUE (comme chat et troc) : Realtime ne vérifie la policy qu'à la
--   jonction et au rafraîchissement du JWT ; un canal ouvert le reste jusque-là.
--   Sans gravité ici : rien ne retire un cavalier d'une course en cours.
--
-- ── EFFACEMENT (décision B, ADR 0052 point 4) ────────────────────────────────
--   Chaque nuit, les courses finies depuis plus de 2 h sont supprimées (PR 4) ;
--   écuries, cavaliers et questions partent en CASCADE. Une course jamais
--   finie (prof qui ferme l'onglet au lobby ou en pleine course) n'a pas de
--   finished_at : la PR 4 la supprime aussi, d'après created_at, sans quoi
--   noms de course et liens élève ↔ nom resteraient, et son code bloqué.
--   Annuler une course au lobby = la supprimer (pas d'état « annulée »). Seules restent les
--   traces des réponses (test_sessions / test_answers, PR 2).
--   RGPD : un élève effacé emporte ses lignes de cavalier (CASCADE) ; un prof
--   effacé, ses courses ; une classe supprimée, ses courses.
--
-- ── CLÉS ÉTRANGÈRES ──────────────────────────────────────────────────────────
--   · grand_prix_questions.template_id : NO ACTION, comme les évaluations :
--     sans le modèle, la question ne se régénère plus et la course en cours ne
--     se corrige plus. Supprimer un modèle tiré dans une course est refusé
--     jusqu'à l'effacement nocturne (quelques heures).
--   · Ce que la base ne vérifie PAS, au serveur de le faire (PR 2) : que
--     teacher_id soit le prof, qu'un cavalier soit membre actif de class_id,
--     que team_index < team_count, que finish_line soit figée au départ (une
--     écurie sans ligne ne finirait jamais), que les annonces partent en
--     `private: true` (un canal PUBLIC de même nom existe à côté, ouvert à
--     tous : il ne reçoit pas les diffusions privées, cf. test).
--     Les écritures concurrentes (foulée +1, un seul vainqueur, réponse
--     idempotente) passeront par une fonction réservée à service_role, dans
--     la migration de la PR 2.
--   · grand_prix_races.series_id : SET NULL. La série sert au lancement ; les
--     questions sont déjà tirées (grand_prix_questions).
--
-- ── ROLLBACK (une transaction ; ADDITIVE, ne perd que des courses éphémères) ─
--   begin;
--   drop policy if exists "grand_prix_realtime_receive" on realtime.messages;
--   drop table if exists public.grand_prix_questions;
--   drop table if exists public.grand_prix_riders;
--   drop table if exists public.grand_prix_teams;
--   drop table if exists public.grand_prix_races;
--   commit;
--
-- Tests : tests/integration/grand-prix-base.test.ts
-- =============================================================================

-- ============================================================================
-- 1. La course
-- ============================================================================

create table public.grand_prix_races (
	id uuid primary key default gen_random_uuid(),
	teacher_id uuid not null references public.profiles(id) on delete cascade,
	class_id uuid not null references public.classes(id) on delete cascade,
	series_id uuid references public.series(id) on delete set null,
	title text not null,
	-- Code affiché au tableau : 4 signes sans ambiguïté (ni I, O, 0, 1)
	join_code text not null,
	team_count smallint not null,
	-- Bonnes réponses par cavalier, en moyenne, pour franchir la ligne
	-- (courte 3, normale 5, longue 8 dans la maquette)
	strides_per_rider smallint not null,
	-- Durée du trébuchement après une mauvaise réponse
	stumble_seconds smallint not null default 3,
	question_count smallint not null,
	status text not null default 'lobby',
	winner_team smallint,
	created_at timestamptz not null default now(),
	started_at timestamptz,
	finished_at timestamptz,
	constraint grand_prix_races_title_check check (char_length(title) between 1 and 200),
	constraint grand_prix_races_join_code_check check (join_code ~ '^[A-HJ-NP-Z2-9]{4}$'),
	constraint grand_prix_races_team_count_check check (team_count between 2 and 6),
	constraint grand_prix_races_strides_check check (strides_per_rider between 1 and 50),
	constraint grand_prix_races_stumble_check check (stumble_seconds between 0 and 30),
	constraint grand_prix_races_question_count_check check (question_count between 1 and 500),
	constraint grand_prix_races_status_check check (status in ('lobby', 'running', 'finished')),
	constraint grand_prix_races_winner_check check (
		winner_team is null or (winner_team >= 0 and winner_team < team_count)
	),
	-- Cohérence des dates avec l'état
	constraint grand_prix_races_started_check check (
		(status = 'lobby') = (started_at is null)
	),
	constraint grand_prix_races_finished_check check (
		(status = 'finished') = (finished_at is not null)
	),
	-- Un vainqueur seulement à l'arrivée ; l'arrivée suit le départ
	constraint grand_prix_races_winner_finished_check check (
		winner_team is null or status = 'finished'
	),
	constraint grand_prix_races_dates_order_check check (
		finished_at is null or finished_at >= started_at
	),
	-- Cible des clés composées (race_id, teacher_id) des écuries et cavaliers
	constraint grand_prix_races_id_teacher_unique unique (id, teacher_id)
);

comment on table public.grand_prix_races is
	'Grand Prix de Phynances (ADR 0051, 0052) : une course lancée par un prof pour une classe. Éphémère : effacée quelques heures après la fin. Écrite par le serveur seul.';
comment on column public.grand_prix_races.join_code is
	'Code affiché au tableau pour rejoindre ; unique parmi les courses non finies.';
comment on column public.grand_prix_races.strides_per_rider is
	'Bonnes réponses par cavalier en moyenne pour franchir la ligne : la ligne d''une écurie vaut strides_per_rider × nombre de ses cavaliers.';

-- Un code ne désigne qu'une course ouverte à la fois
create unique index grand_prix_races_join_code_open
	on public.grand_prix_races (join_code)
	where status <> 'finished';
create index idx_grand_prix_races_teacher on public.grand_prix_races (teacher_id);
create index idx_grand_prix_races_class on public.grand_prix_races (class_id);
create index idx_grand_prix_races_series on public.grand_prix_races (series_id);
-- Effacement nocturne (PR 4) : courses finies, et courses jamais finies
create index idx_grand_prix_races_finished_at on public.grand_prix_races (finished_at);
create index idx_grand_prix_races_created_at on public.grand_prix_races (created_at);

-- ============================================================================
-- 2. Les écuries
-- ============================================================================

create table public.grand_prix_teams (
	race_id uuid not null,
	-- Recopie de races.teacher_id (clé composée : toujours exacte), pour que la
	-- policy du prof ne relise pas grand_prix_races (cf. § 5, récursion)
	teacher_id uuid not null,
	-- 0 = A, 1 = B… (lettre, nom et casaque sont fixés par le code)
	team_index smallint not null,
	-- Foulées = bonnes réponses de ses cavaliers
	strides integer not null default 0,
	-- Ligne d'arrivée, figée au départ (strides_per_rider × cavaliers)
	finish_line integer,
	primary key (race_id, team_index),
	foreign key (race_id, teacher_id)
		references public.grand_prix_races(id, teacher_id) on delete cascade on update cascade,
	constraint grand_prix_teams_index_check check (team_index between 0 and 5),
	constraint grand_prix_teams_strides_check check (strides >= 0),
	constraint grand_prix_teams_finish_line_check check (finish_line is null or finish_line >= 1)
);

comment on table public.grand_prix_teams is
	'Écuries d''un Grand Prix et leur avancée. Lue par le prof de la course et ses cavaliers ; écrite par le serveur seul.';

-- ============================================================================
-- 3. Les cavaliers
-- ============================================================================

create table public.grand_prix_riders (
	race_id uuid not null,
	-- Recopie de races.teacher_id, comme pour les écuries
	teacher_id uuid not null,
	student_id uuid not null references public.profiles(id) on delete cascade,
	team_index smallint not null,
	-- Nom tiré au hasard : jamais un prénom au tableau (ADR 0051, point 6)
	race_name text not null,
	-- Rang de la prochaine question (mêmes questions pour tous, même ordre)
	next_position integer not null default 0,
	-- Bilan personnel, visible de l'élève seul (et du prof)
	correct_count integer not null default 0,
	wrong_count integer not null default 0,
	-- Fin du trébuchement en cours ; NULL = aucun
	stumbled_until timestamptz,
	joined_at timestamptz not null default now(),
	primary key (race_id, student_id),
	foreign key (race_id, teacher_id)
		references public.grand_prix_races(id, teacher_id) on delete cascade on update cascade,
	foreign key (race_id, team_index)
		references public.grand_prix_teams(race_id, team_index) on delete cascade,
	constraint grand_prix_riders_race_name_check check (char_length(race_name) between 1 and 60),
	constraint grand_prix_riders_position_check check (next_position >= 0),
	constraint grand_prix_riders_counts_check check (correct_count >= 0 and wrong_count >= 0),
	constraint grand_prix_riders_race_name_unique unique (race_id, race_name)
);

comment on table public.grand_prix_riders is
	'Cavaliers d''un Grand Prix : élève, écurie, nom de course, bilan. Un élève ne lit QUE sa ligne (elle relie un élève à son nom de course) ; le prof de la course les lit toutes. Écrite par le serveur seul.';

create index idx_grand_prix_riders_student on public.grand_prix_riders (student_id);
create index idx_grand_prix_riders_team on public.grand_prix_riders (race_id, team_index);
create index idx_grand_prix_riders_race_teacher on public.grand_prix_riders (race_id, teacher_id);
create index idx_grand_prix_teams_race_teacher on public.grand_prix_teams (race_id, teacher_id);

-- ============================================================================
-- 4. Les questions tirées — service_role SEUL
-- ============================================================================

create table public.grand_prix_questions (
	race_id uuid not null references public.grand_prix_races(id) on delete cascade,
	position integer not null,
	template_id uuid not null references public.question_templates(id), -- NO ACTION : cf. en-tête
	seed integer not null,
	category_key text not null,
	primary key (race_id, position),
	constraint grand_prix_questions_position_check check (position >= 0),
	constraint grand_prix_questions_seed_check check (seed >= 0),
	constraint grand_prix_questions_category_key_check check (
		char_length(category_key) between 1 and 200
	)
);

comment on table public.grand_prix_questions is
	'Questions d''un Grand Prix (modèle + graine), les mêmes pour tous les cavaliers, pour les régénérer et les corriger côté serveur. service_role SEULEMENT, comme evaluation_attempt_questions.';

create index idx_grand_prix_questions_template on public.grand_prix_questions (template_id);

-- RLS activée, AUCUNE policy, droits révoqués : double porte fermée.
alter table public.grand_prix_questions enable row level security;
revoke all on public.grand_prix_questions from public, anon, authenticated;
grant all on public.grand_prix_questions to service_role;

-- ============================================================================
-- 5. Droits : lecture seule pour le prof de la course et ses cavaliers
-- ============================================================================

alter table public.grand_prix_races enable row level security;
alter table public.grand_prix_teams enable row level security;
alter table public.grand_prix_riders enable row level security;

revoke all on public.grand_prix_races from public, anon, authenticated;
revoke all on public.grand_prix_teams from public, anon, authenticated;
revoke all on public.grand_prix_riders from public, anon, authenticated;
grant select on public.grand_prix_races to authenticated;
grant select on public.grand_prix_teams to authenticated;
grant select on public.grand_prix_riders to authenticated;
grant all on public.grand_prix_races to service_role;
grant all on public.grand_prix_teams to service_role;
grant all on public.grand_prix_riders to service_role;

-- PAS DE RÉCURSION : les policies de grand_prix_riders ne lisent AUCUNE autre
-- table (teacher_id recopié) ; celles des courses et des écuries lisent
-- grand_prix_riders. Si une policy des cavaliers relisait grand_prix_races,
-- Postgres refuserait toute lecture (« infinite recursion detected in policy »).

-- Cavaliers : chacun sa ligne ; le prof de la course, toutes.
create policy "grand_prix_riders_select_self" on public.grand_prix_riders
	for select to authenticated
	using (student_id = (select auth.uid()));

create policy "grand_prix_riders_select_teacher" on public.grand_prix_riders
	for select to authenticated
	using (teacher_id = (select auth.uid()));

-- Course : son prof et ses cavaliers. La sous-requête sur grand_prix_riders
-- passe par la RLS de l'appelant : un élève n'y voit que sa ligne, ce qui
-- suffit (« suis-je cavalier de cette course ? »).
create policy "grand_prix_races_select_teacher" on public.grand_prix_races
	for select to authenticated
	using (teacher_id = (select auth.uid()));

create policy "grand_prix_races_select_rider" on public.grand_prix_races
	for select to authenticated
	using (
		exists (
			select 1 from public.grand_prix_riders gr
			where gr.race_id = grand_prix_races.id
				and gr.student_id = (select auth.uid())
		)
	);

-- Écuries : idem.
create policy "grand_prix_teams_select_teacher" on public.grand_prix_teams
	for select to authenticated
	using (teacher_id = (select auth.uid()));

create policy "grand_prix_teams_select_rider" on public.grand_prix_teams
	for select to authenticated
	using (
		exists (
			select 1 from public.grand_prix_riders gr
			where gr.race_id = grand_prix_teams.race_id
				and gr.student_id = (select auth.uid())
		)
	);

-- ============================================================================
-- 6. Canal privé `grand-prix:<race_id>` : recevoir seulement
-- ============================================================================
--   Comparaison TEXTE ('grand-prix:' || id::text = topic), sans cast ::uuid du
--   topic : un topic mal formé ne correspond à rien → refus, jamais 22P02.
--   Pas de SECURITY DEFINER : les sous-requêtes passent par la RLS ci-dessus.
--   AUCUNE policy INSERT : personne ne diffuse, sauf le serveur (service_role).

create policy "grand_prix_realtime_receive"
on realtime.messages
for select
to authenticated
using (
	realtime.messages.extension = 'broadcast'
	and (
		exists (
			select 1 from public.grand_prix_races r
			where 'grand-prix:' || r.id::text = (select realtime.topic())
				and r.teacher_id = (select auth.uid())
		)
		or exists (
			select 1 from public.grand_prix_riders gr
			where 'grand-prix:' || gr.race_id::text = (select realtime.topic())
				and gr.student_id = (select auth.uid())
		)
	)
);

comment on policy "grand_prix_realtime_receive" on realtime.messages is
	'Grand Prix : le prof de la course et ses cavaliers reçoivent les annonces du serveur sur le canal privé grand-prix:<race_id>. Personne n''y diffuse (pas de policy INSERT).';
