-- =============================================================================
-- Exercices Blocs dans un chapitre de « Mon cours »
-- =============================================================================
--
-- Chantier `mon-travail`, PR 5 (docs/wip/mon-travail-progress.md, « PR 5 »,
-- validée par David le 2026-12-13) ; reprend `blockly-suites` (c). ADR 0053 :
-- publier dans un chapitre = OUVRIR, jamais mettre dans « Mon travail ».
--
-- Un sixième type de contenu de chapitre, sur le modèle de `chapter_series` :
-- section, ordre, publication (`published_at`), masque, modèles de chapitre
-- (ADR 0029 : `template_id`, `source_id`, `retired_at`, mêmes triggers).
-- Publier OUVRE l'exercice à la classe : le code crée l'affectation à la classe
-- (`openBlocklyToClass`) AVANT d'écrire `published_at`. Dépublier ne la retire
-- pas (Q24).
--
-- ── QUESTION D'ACCÈS (Q27, validée par David le 2026-12-13) ──────────────────
--   QUI GAGNE QUOI :
--   · Un élève, membre ACTIF d'une classe, lit les lignes PUBLIÉES
--     (`published_at <= now()`) des chapitres VISIBLES de sa classe : quel
--     exercice, où il est rangé. Le titre, la consigne et le programme de départ
--     se lisent par `blockly_exercises`, que l'affectation à la classe (créée en
--     publiant) lui ouvre déjà ; jamais la solution ni les cas cachés.
--   · Rien d'autre : pas de ligne préparée, programmée ou masquée, pas de
--     chapitre masqué, pas d'autre classe, pas de ligne de modèle. Aucune
--     écriture élève. Anon : rien. Absent du lien de consultation du cours (Q26).
--   · Professeur et admin : gèrent les lignes des chapitres (comme les autres
--     contenus). Le professeur ne range que SES exercices (WITH CHECK, chapitre
--     comme modèle) ; l'admin, tous.
--   QUI PERD QUOI : personne. Deux fonctions remplacées par des versions qui
--   traitent une table de plus, à l'identique pour les cinq autres.
--
-- ── CLÉS ÉTRANGÈRES ──────────────────────────────────────────────────────────
--   · chapter_id → class_chapters, template_id → chapter_templates : CASCADE.
--   · blockly_exercise_id → blockly_exercises : CASCADE (exercice supprimé → la
--     ligne disparaît, point 5). Archiver n'efface rien.
--   · source_id → la table elle-même : RESTRICT, comme les autres contenus.
--   · sections : clés composites (section_id, chapter_id) et
--     (section_id, template_id), `set null (section_id)`.
--
-- ── ADDITIVE ─────────────────────────────────────────────────────────────────
--   Une table neuve, ses triggers et policies ; `section_masquee_propage` et
--   `link_chapter_to_template` recréées avec la table en plus. Aucune donnée
--   touchée.
--
-- ── ROLLBACK (dans cet ordre, en une transaction) ────────────────────────────
--   begin;
--   -- remettre les deux fonctions SANS 'chapter_blockly_exercises' dans leur
--   -- tableau (corps de 20261016103600_section_masquee.sql pour
--   -- section_masquee_propage, de 20261016103800_modeles_ancien_systeme_supprime.sql
--   -- § 2 pour link_chapter_to_template — PAS 20261016103300, dont le corps lit des
--   -- colonnes de version supprimées depuis) ;
--   drop table if exists public.chapter_blockly_exercises; -- emporte triggers, index, policies
--   commit;
--   (⚠️ le DROP TABLE perd les rangements créés depuis : quels chapitres et
--   modèles rangeaient quels exercices Blocs, où, et leur publication. Les
--   exercices, les affectations et les essais sont intacts.)
-- =============================================================================

-- ---------------------------------------------------------------------------
-- 1. La table
-- ---------------------------------------------------------------------------

create table public.chapter_blockly_exercises (
	id uuid primary key default gen_random_uuid(),
	chapter_id uuid references public.class_chapters (id) on delete cascade,
	template_id uuid references public.chapter_templates (id) on delete cascade,
	source_id uuid references public.chapter_blockly_exercises (id) on delete restrict,
	blockly_exercise_id uuid not null references public.blockly_exercises (id) on delete cascade,

	display_order integer not null default 0,
	section_id uuid,
	section_order integer not null default 0,

	-- NULL = préparé, invisible ; date future = programmé.
	published_at timestamptz,
	hidden boolean not null default false,
	retired_at timestamptz,

	created_at timestamptz not null default now(),

	constraint chapter_blockly_exercises_un_proprietaire
		check (num_nonnulls(chapter_id, template_id) = 1),
	constraint chapter_blockly_exercises_lien_sur_chapitre
		check (source_id is null or chapter_id is not null),
	constraint chapter_blockly_exercises_masque_non_publie
		check ((not hidden) or (chapter_id is not null and published_at is null)),
	constraint chapter_blockly_exercises_modele_jamais_publie
		check (template_id is null or published_at is null),
	constraint chapter_blockly_exercises_retrait_sur_modele
		check (retired_at is null or template_id is not null),

	-- Un exercice ne se range qu'une fois dans un chapitre (point 5).
	constraint chapter_blockly_exercises_chapter_exercise_key
		unique (chapter_id, blockly_exercise_id),

	constraint chapter_blockly_exercises_section_fkey
		foreign key (section_id, chapter_id)
		references public.chapter_sections (id, chapter_id)
		on delete set null (section_id),
	constraint chapter_blockly_exercises_section_modele_fkey
		foreign key (section_id, template_id)
		references public.chapter_sections (id, template_id)
		on delete set null (section_id)
);

comment on table public.chapter_blockly_exercises is
	'Exercices Blocs rangés dans un chapitre de « Mon cours » ou un modèle (ADR 0029). Publier ouvre l''exercice à la classe (affectation créée par le code) sans le mettre dans « Mon travail » (ADR 0053). L''élève lit la ligne publiée d''un chapitre visible de sa classe ; l''exercice, par son affectation.';
comment on column public.chapter_blockly_exercises.published_at is
	'Mise à disposition des élèves. NULL = préparé, invisible. Comparé à now() par la policy (date future = programmé).';

create index idx_chapter_blockly_exercises_chapter
	on public.chapter_blockly_exercises (chapter_id, display_order);
create index idx_chapter_blockly_exercises_section
	on public.chapter_blockly_exercises (section_id, section_order);
create index idx_chapter_blockly_exercises_exercise
	on public.chapter_blockly_exercises (blockly_exercise_id);
create index idx_chapter_blockly_exercises_template
	on public.chapter_blockly_exercises (template_id);
create unique index chapter_blockly_exercises_un_lien_par_chapitre
	on public.chapter_blockly_exercises (chapter_id, source_id) where source_id is not null;
create unique index chapter_blockly_exercises_un_par_modele
	on public.chapter_blockly_exercises (template_id, blockly_exercise_id)
	where template_id is not null;

-- ---------------------------------------------------------------------------
-- 2. Triggers : horloge de la base, modèles de chapitre (comme chapter_series)
-- ---------------------------------------------------------------------------

create trigger published_at_horloge_base
	before update of published_at on public.chapter_blockly_exercises
	for each row execute function public.set_published_at_database_clock();

create trigger modele_lien_remplir
	before insert on public.chapter_blockly_exercises
	for each row when (new.source_id is not null)
	execute function public.modele_lien_remplir('blockly_exercise_id');

create trigger modele_lien_garde
	before update on public.chapter_blockly_exercises
	for each row when (old.source_id is not null or new.source_id is not null)
	execute function public.modele_lien_garde('blockly_exercise_id');

create trigger modele_recopier
	after update on public.chapter_blockly_exercises
	for each row when (new.template_id is not null)
	execute function public.modele_recopier('blockly_exercise_id');

create trigger modele_ajout_diffuse
	after insert on public.chapter_blockly_exercises
	for each row when (new.template_id is not null)
	execute function public.modele_ajout_diffuse();

create trigger modele_retrait
	after update of retired_at on public.chapter_blockly_exercises
	for each row when (new.retired_at is not null and old.retired_at is null)
	execute function public.modele_retrait();

-- ---------------------------------------------------------------------------
-- 3. Droits et RLS
-- ---------------------------------------------------------------------------

alter table public.chapter_blockly_exercises enable row level security;

revoke all on public.chapter_blockly_exercises from anon, public;
grant select, insert, update, delete on public.chapter_blockly_exercises
	to authenticated, service_role;

create policy "Admins can manage all chapter blockly exercises"
	on public.chapter_blockly_exercises for all to authenticated
	using (public.is_admin()) with check (public.is_admin());

create policy "Teachers can manage blockly exercises of their chapters"
	on public.chapter_blockly_exercises for all to authenticated
	using (
		exists (
			select 1 from public.class_chapters ch
			where ch.id = chapter_blockly_exercises.chapter_id
				and public.is_teacher_or_admin()
		)
	)
	with check (
		exists (
			select 1 from public.class_chapters ch
			where ch.id = chapter_blockly_exercises.chapter_id
				and public.is_teacher_or_admin()
		)
		and exists (
			select 1 from public.blockly_exercises e
			where e.id = chapter_blockly_exercises.blockly_exercise_id
				and (e.author_id = (select auth.uid()) or public.is_admin())
		)
	);

create policy "Teachers can manage content of their templates"
	on public.chapter_blockly_exercises for all to authenticated
	using (
		template_id is not null
		and public.is_teacher_or_admin()
		and exists (
			select 1 from public.chapter_templates ct
			where ct.id = chapter_blockly_exercises.template_id
				and ct.created_by = (select auth.uid())
		)
	)
	with check (
		template_id is not null
		and public.is_teacher_or_admin()
		and exists (
			select 1 from public.chapter_templates ct
			where ct.id = chapter_blockly_exercises.template_id
				and ct.created_by = (select auth.uid())
		)
		and exists (
			select 1 from public.blockly_exercises e
			where e.id = chapter_blockly_exercises.blockly_exercise_id
				and (e.author_id = (select auth.uid()) or public.is_admin())
		)
	);

create policy "Students can view blockly exercises of visible chapters"
	on public.chapter_blockly_exercises for select to authenticated
	using (
		exists (
			select 1 from public.class_chapters ch
			where ch.id = chapter_blockly_exercises.chapter_id
				and ch.is_visible = true
				and public.is_class_student(ch.class_id)
		)
		and published_at <= now()
	);

-- ---------------------------------------------------------------------------
-- 4. Les deux fonctions qui énumèrent les tables de contenu
-- ---------------------------------------------------------------------------

create or replace function public.section_masquee_propage()
returns trigger
language plpgsql
set search_path to ''
as $function$
declare
	t text;
begin
	foreach t in array array[
		'chapter_documents', 'chapter_checklist_items', 'chapter_exercises',
		'chapter_worksheets', 'chapter_series', 'chapter_blockly_exercises'
	] loop
		if new.hidden then
			execute format(
				'update public.%I set hidden = true, published_at = null
				 where chapter_id = $1 and section_id = $2 and not hidden',
				t
			) using new.chapter_id, new.id;
		else
			execute format(
				'update public.%I set hidden = false
				 where chapter_id = $1 and section_id = $2 and hidden',
				t
			) using new.chapter_id, new.id;
		end if;
	end loop;
	return null;
end;
$function$;

create or replace function public.link_chapter_to_template(p_chapter_id uuid, p_template_id uuid)
returns void
language plpgsql
set search_path to ''
as $function$
declare
	v_inst public.chapter_template_instantiations;
	t text;
begin
	select * into v_inst from public.chapter_template_instantiations
	where chapter_id = p_chapter_id;

	if v_inst.id is null then
		insert into public.chapter_template_instantiations (template_id, chapter_id)
		select ct.id, p_chapter_id
		from public.chapter_templates ct
		where ct.id = p_template_id;
		if not found then
			raise exception 'Modèle introuvable.' using errcode = 'no_data_found';
		end if;
	elsif v_inst.template_id is distinct from p_template_id or v_inst.is_detached then
		raise exception 'Ce chapitre est déjà rattaché à un autre modèle, ou détaché.'
			using errcode = 'check_violation';
	end if;

	insert into public.chapter_sections (chapter_id, source_id)
	select p_chapter_id, s.id from public.chapter_sections s
	where s.template_id = p_template_id
	on conflict do nothing;

	foreach t in array array[
		'chapter_documents', 'chapter_checklist_items', 'chapter_exercises',
		'chapter_worksheets', 'chapter_series', 'chapter_blockly_exercises'
	] loop
		execute format(
			'insert into public.%I (chapter_id, source_id)
			 select $1, e.id from public.%I e
			 where e.template_id = $2 and e.retired_at is null
			 on conflict do nothing',
			t, t
		) using p_chapter_id, p_template_id;
	end loop;
end;
$function$;
