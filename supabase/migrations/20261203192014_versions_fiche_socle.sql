-- Versions d'une fiche : le socle (historique, ADR 0050)
-- ======================================================
--
-- ADR 0050, chantier versions-fiches, PR 1a (socle invisible).
--
-- Une fiche a des versions successives (v1, v2…), chacune « en préparation » ou « prête ». Ses
-- sections et ses exercices (lignes) appartiennent à une version ; une affectation désigne la
-- sienne. Une ligne et une section portent une RÉFÉRENCE FIXE (`line_id`) qui ne change pas d'une
-- version à l'autre : la copie de l'élève (valeurs tirées, ordre mélangé) est calculée sur elle,
-- et non plus sur l'id de la ligne (ADR 0050, conséquences).
--
-- Reprise : chaque fiche devient sa v1 « prête », chaque section et chaque ligne passe dans la v1
-- avec `line_id` = son id (les copies des élèves restent les mêmes), chaque affectation pointe
-- vers la v1. Rien ne change à l'écran.
--
-- Valeurs par défaut posées par la base (déclencheurs, gardés après la livraison) :
-- - une fiche neuve reçoit sa v1 « prête » ;
-- - une section ou une ligne écrite sans version va dans la version de sa section, sinon dans la
--   dernière version de la fiche (plus grand numéro) ; sans `line_id`, elle prend son id ;
-- - une affectation écrite sans version prend la dernière version PRÊTE (Q1).
-- Le code d'avant cette PR (en prod entre `db:migrate` et `deploy:prod`) continue donc de marcher.
--
-- Question d'accès (« qui pourra lire quoi, qu'il ne pouvait pas lire avant ? »), tranchée par
-- David le 2026-12-03 (Q4) : PERSONNE. L'élève lisait toutes les lignes et sections de la fiche ;
-- il ne lit plus que celles de la version de son affectation. Les versions (numéro, note du prof,
-- qui peut nommer une classe) se lisent par le prof et l'admin qui lisent la fiche, jamais par un
-- élève ni par `anon` ; elles s'écrivent par l'auteur de la fiche ou l'admin.
-- Question en miroir (« qui ne pourra plus lire ce qu'il lisait ? ») : l'élève, les lignes d'une
-- autre version que celle de son affectation ; aujourd'hui chaque fiche n'a qu'une version, donc
-- il ne perd rien de ce qu'il voit.
--
-- Liens de partage (cahier de textes, cours d'une classe) : la dernière version prête (Q7).
--
-- Suppression : une version se supprime en cascade avec sa fiche, et emporte ses sections et ses
-- lignes. La clé (worksheet_id, worksheet_version_id) des affectations est en NO ACTION : une
-- version utilisée par une affectation ne se supprime pas (A11), et elle doit être une version de
-- la MÊME fiche (A13). Une ligne ne peut pas être rangée dans la section d'une autre version.
--
-- Additive (une table, des colonnes, deux policies réécrites plus étroites pour l'élève, trois
-- fonctions réécrites à signature égale). Le total fixé à la main reste sur la fiche jusqu'à la
-- PR 1b, qui le passe sur la version (Q6).
--
-- Rollback : rend les fonctions et les policies d'avant, puis retire colonnes, déclencheurs et
-- table (les versions 2 et plus, créées après la mise en prod, seraient perdues avec leurs lignes :
-- à faire seulement tant qu'il n'y en a pas). Le bloc est joué par
-- tests/integration/versions-fiche-socle.test.ts.
--
-- ROLLBACK:BEGIN
-- CREATE OR REPLACE FUNCTION public.get_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
--  RETURNS jsonb
--  LANGUAGE plpgsql
--  SECURITY DEFINER
--  SET search_path TO 'public', 'pg_temp'
-- AS $function$
-- declare
-- 	v_class_id uuid;
-- 	v_cite boolean;
-- 	v_result jsonb;
-- begin
-- 	-- Garde de forme avant toute lecture.
-- 	if p_token is null or char_length(p_token) not between 16 and 64 then
-- 		return null;
-- 	end if;
-- 	if p_worksheet_id is null then
-- 		return null;
-- 	end if;
--
-- 	select t.class_id into v_class_id
-- 	from public.class_journal_share_tokens t
-- 	join public.classes c on c.id = t.class_id
-- 	where t.token = p_token
-- 		and t.is_active
-- 		and (t.expires_at is null or t.expires_at > now())
-- 		and c.is_active;
--
-- 	if not found then
-- 		return null;
-- 	end if;
--
-- 	-- La fiche est-elle CITÉE dans une séance visible de ce cahier ?
-- 	-- Dans son contenu de cours, OU dans l'un de ses travaux à faire.
-- 	select exists (
-- 		select 1
-- 		from public.class_journal_entries e
-- 		where e.class_id = v_class_id
-- 			and e.is_published
-- 			and e.entry_date <= current_date
-- 			and (
-- 				position('[[worksheet:' || p_worksheet_id::text in coalesce(e.lesson_content, '')) > 0
-- 				or exists (
-- 					select 1
-- 					from public.journal_entry_homework h
-- 					where h.entry_id = e.id
-- 						and position('[[worksheet:' || p_worksheet_id::text in h.content) > 0
-- 				)
-- 			)
-- 	) into v_cite;
--
-- 	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
-- 	-- la fiche à qui essaierait des identifiants au hasard.
-- 	if not v_cite then
-- 		return null;
-- 	end if;
--
-- 	select jsonb_build_object(
-- 		'id', w.id,
-- 		'title', w.title,
-- 		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
-- 		'custom_title', w.custom_title,
-- 		'description', w.description,
-- 		'type', w.type,
-- 		'config', w.config,
-- 		'status', w.status,
-- 		'grades', w.grades,
-- 		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
-- 		'category', w.category,
-- 		'classifications', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'node_id', n.id,
-- 					'name', n.name,
-- 					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
-- 					'translations', n.translations,
-- 					'kind', n.kind,
-- 					'position', wc.position
-- 				) order by wc.position, n.name
-- 			)
-- 			from public.worksheet_classifications wc
-- 			join public.classification_nodes n on n.id = wc.node_id
-- 			where wc.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'translations', w.translations,
-- 		'total_points', w.total_points,
-- 		'estimated_duration_minutes', w.estimated_duration_minutes,
-- 		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
-- 		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
-- 		-- fiche est transmise (jamais celle d'un autre compte).
-- 		'style_id', w.style_id,
-- 		'template', (
-- 			select jsonb_build_object(
-- 				'id', t.id,
-- 				'name', t.name,
-- 				'description', t.description,
-- 				'style_id', t.style_id,
-- 				'template_content', t.template_content
-- 			)
-- 			from public.worksheet_templates t
-- 			join public.worksheet_styles st on st.id = t.style_id
-- 			where t.style_id = w.style_id
-- 				and t.form = 'worksheet'
-- 				and st.owner_id = w.created_by
-- 		),
-- 		'sections', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', s.id,
-- 					'worksheet_id', s.worksheet_id,
-- 					'title', s.title,
-- 					'instructions', s.instructions,
-- 					'position', s.position,
-- 					'points_total', s.points_total,
-- 					'translations', s.translations
-- 				) order by s.position
-- 			)
-- 			from public.worksheet_sections s
-- 			where s.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'exercises', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', we.id,
-- 					'worksheet_id', we.worksheet_id,
-- 					'exercise_id', we.exercise_id,
-- 					'section_id', we.section_id,
-- 					'position', we.position,
-- 					'points', we.points,
-- 					'is_essential', we.is_essential,
-- 					'custom_instructions', we.custom_instructions,
-- 					'variant_mode', we.variant_mode,
-- 					'variant_config', we.variant_config,
-- 					'variation_index', we.variation_index,
-- 					'translations', we.translations,
-- 					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
-- 					-- PDF du lien de partage a les mêmes cadres que celui du prof
-- 					'answer_frame_lines', we.answer_frame_lines,
-- 					'exercise', jsonb_build_object(
-- 						'id', e.id,
-- 						'title', e.title,
-- 						'variables', e.variables,
-- 						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
-- 						'shared', v.shared,
-- 						'variations', v.variations,
-- 						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
-- 						'generic_functions', v.generic_functions
-- 					)
-- 				) order by we.position
-- 			)
-- 			from public.worksheet_exercises we
-- 			join public.exercises e on e.id = we.exercise_id
-- 			join public.exercise_versions v on v.id = we.exercise_version_id
-- 			where we.worksheet_id = w.id
-- 		), '[]'::jsonb)
-- 	) into v_result
-- 	from public.worksheets w
-- 	where w.id = p_worksheet_id;
--
-- 	return v_result; end;
-- $function$;
-- CREATE OR REPLACE FUNCTION public.get_course_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
--  RETURNS jsonb
--  LANGUAGE plpgsql
--  SECURITY DEFINER
--  SET search_path TO 'public', 'pg_temp'
-- AS $function$
-- declare
-- 	v_class_id uuid;
-- 	v_visible boolean;
-- 	v_result jsonb;
-- begin
-- 	-- Garde de forme avant toute lecture.
-- 	if p_token is null or char_length(p_token) not between 16 and 64 then
-- 		return null;
-- 	end if;
-- 	if p_worksheet_id is null then
-- 		return null;
-- 	end if;
--
-- 	select t.class_id into v_class_id
-- 	from public.class_course_share_tokens t
-- 	join public.classes c on c.id = t.class_id
-- 	where t.token = p_token
-- 		and t.is_active
-- 		and (t.expires_at is null or t.expires_at > now())
-- 		and c.is_active;
--
-- 	if not found then
-- 		return null;
-- 	end if;
--
-- 	select exists (
-- 		select 1
-- 		from public.chapter_worksheets cw
-- 		join public.class_chapters ch on ch.id = cw.chapter_id
-- 		where cw.worksheet_id = p_worksheet_id
-- 			and ch.class_id = v_class_id
-- 			and ch.is_visible
-- 			and cw.published_at <= now()
-- 	)
-- 	and exists (
-- 		select 1
-- 		from public.worksheet_assignments wa
-- 		join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
-- 		where wa.worksheet_id = p_worksheet_id
-- 			and wac.class_id = v_class_id
-- 			and wa.status = 'active'
-- 			and (wa.available_from is null or wa.available_from <= now())
-- 	) into v_visible;
--
-- 	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
-- 	-- la fiche à qui essaierait des identifiants au hasard.
-- 	if not v_visible then
-- 		return null;
-- 	end if;
--
-- 	select jsonb_build_object(
-- 		'id', w.id,
-- 		'title', w.title,
-- 		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
-- 		'custom_title', w.custom_title,
-- 		'description', w.description,
-- 		'type', w.type,
-- 		'config', w.config,
-- 		'status', w.status,
-- 		'grades', w.grades,
-- 		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
-- 		'category', w.category,
-- 		'classifications', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'node_id', n.id,
-- 					'name', n.name,
-- 					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
-- 					'translations', n.translations,
-- 					'kind', n.kind,
-- 					'position', wc.position
-- 				) order by wc.position, n.name
-- 			)
-- 			from public.worksheet_classifications wc
-- 			join public.classification_nodes n on n.id = wc.node_id
-- 			where wc.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'translations', w.translations,
-- 		'total_points', w.total_points,
-- 		'estimated_duration_minutes', w.estimated_duration_minutes,
-- 		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
-- 		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
-- 		-- fiche est transmise (jamais celle d'un autre compte).
-- 		'style_id', w.style_id,
-- 		'template', (
-- 			select jsonb_build_object(
-- 				'id', t.id,
-- 				'name', t.name,
-- 				'description', t.description,
-- 				'style_id', t.style_id,
-- 				'template_content', t.template_content
-- 			)
-- 			from public.worksheet_templates t
-- 			join public.worksheet_styles st on st.id = t.style_id
-- 			where t.style_id = w.style_id
-- 				and t.form = 'worksheet'
-- 				and st.owner_id = w.created_by
-- 		),
-- 		'sections', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', s.id,
-- 					'worksheet_id', s.worksheet_id,
-- 					'title', s.title,
-- 					'instructions', s.instructions,
-- 					'position', s.position,
-- 					'points_total', s.points_total,
-- 					'translations', s.translations
-- 				) order by s.position
-- 			)
-- 			from public.worksheet_sections s
-- 			where s.worksheet_id = w.id
-- 		), '[]'::jsonb),
-- 		'exercises', coalesce((
-- 			select jsonb_agg(
-- 				jsonb_build_object(
-- 					'id', we.id,
-- 					'worksheet_id', we.worksheet_id,
-- 					'exercise_id', we.exercise_id,
-- 					'section_id', we.section_id,
-- 					'position', we.position,
-- 					'points', we.points,
-- 					'is_essential', we.is_essential,
-- 					'custom_instructions', we.custom_instructions,
-- 					'variant_mode', we.variant_mode,
-- 					'variant_config', we.variant_config,
-- 					'variation_index', we.variation_index,
-- 					'translations', we.translations,
-- 					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
-- 					-- PDF du lien de partage a les mêmes cadres que celui du prof
-- 					'answer_frame_lines', we.answer_frame_lines,
-- 					'exercise', jsonb_build_object(
-- 						'id', e.id,
-- 						'title', e.title,
-- 						'variables', e.variables,
-- 						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
-- 						'shared', v.shared,
-- 						'variations', v.variations,
-- 						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
-- 						'generic_functions', v.generic_functions
-- 					)
-- 				) order by we.position
-- 			)
-- 			from public.worksheet_exercises we
-- 			join public.exercises e on e.id = we.exercise_id
-- 			join public.exercise_versions v on v.id = we.exercise_version_id
-- 			where we.worksheet_id = w.id
-- 		), '[]'::jsonb)
-- 	) into v_result
-- 	from public.worksheets w
-- 	where w.id = p_worksheet_id;
--
-- 	return v_result; end;
-- $function$;
-- CREATE OR REPLACE FUNCTION public.student_has_exercise_access(p_exercise_id uuid)
--  RETURNS boolean
--  LANGUAGE sql
--  STABLE SECURITY DEFINER
--  SET search_path TO 'public', 'pg_temp'
-- AS $function$
-- 	select
-- 		-- Par une fiche distribuée à l'élève (inchangé)
-- 		exists (
-- 			select 1
-- 			from worksheet_exercises we
-- 			where we.exercise_id = p_exercise_id
-- 				and public.student_has_worksheet_access(we.worksheet_id)
-- 		)
-- 		-- Par une assignation hors fiche, active, à lui ou à sa classe
-- 		or exists (
-- 			select 1
-- 			from exercise_assignments ea
-- 			-- L'assignation ne compte que si elle vient de l'AUTEUR de l'exercice
-- 			join exercises e on e.id = ea.exercise_id and e.created_by = ea.assigned_by
-- 			where ea.exercise_id = p_exercise_id
-- 				and ea.is_active = true
-- 				and (
-- 					(ea.assigned_to_type = 'student' and ea.student_id = auth.uid())
-- 					or (
-- 						ea.assigned_to_type = 'class'
-- 						and ea.class_id in (
-- 							select cm.class_id
-- 							from class_members cm
-- 							where cm.student_id = auth.uid()
-- 								and cm.status = 'active'
-- 						)
-- 					)
-- 				)
-- 		);
-- $function$;
-- drop policy "Users can view worksheet exercises" on public.worksheet_exercises;
-- create policy "Users can view worksheet exercises" on public.worksheet_exercises
-- 	for select to authenticated
-- 	using (
-- 	exists (
-- 		select 1 from public.worksheets
-- 		where worksheets.id = worksheet_exercises.worksheet_id
-- 			and (
-- 				worksheets.created_by = auth.uid()
-- 				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
-- 				or (
-- 					worksheets.status = 'published'
-- 					and exists (
-- 						select 1 from public.profiles p1, public.profiles p2
-- 						where p1.id = auth.uid() and p2.id = worksheets.created_by
-- 							and p1.school_id = p2.school_id and p1.school_id is not null
-- 							and p1.role = 'teacher'::public.user_role
-- 					)
-- 				)
-- 				or public.student_has_worksheet_access(worksheets.id)
-- 			)
-- 	)
-- 	);
--
-- drop policy "Users can view worksheet sections" on public.worksheet_sections;
-- create policy "Users can view worksheet sections" on public.worksheet_sections
-- 	for select to authenticated
-- 	using (
-- 	exists (
-- 		select 1 from public.worksheets
-- 		where worksheets.id = worksheet_sections.worksheet_id
-- 			and (
-- 				worksheets.created_by = auth.uid()
-- 				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
-- 				or (
-- 					worksheets.status = 'published'
-- 					and exists (
-- 						select 1 from public.profiles p1, public.profiles p2
-- 						where p1.id = auth.uid() and p2.id = worksheets.created_by
-- 							and p1.school_id = p2.school_id and p1.school_id is not null
-- 							and p1.role = 'teacher'::public.user_role
-- 					)
-- 				)
-- 				or public.student_has_worksheet_access(worksheets.id)
-- 			)
-- 	)
-- 	);
-- drop function public.student_has_worksheet_version_access(uuid);
-- drop trigger worksheet_assignments_default_version on public.worksheet_assignments;
-- drop trigger worksheet_exercises_default_version on public.worksheet_exercises;
-- drop trigger worksheet_sections_default_version on public.worksheet_sections;
-- drop trigger worksheets_first_version on public.worksheets;
-- drop function public.worksheet_assignment_default_version();
-- drop function public.worksheet_line_default_version();
-- drop function public.worksheet_first_version();
-- drop index public.worksheet_exercises_unique_position_in_version;
-- drop index public.worksheet_sections_unique_position_in_version;
-- create unique index idx_worksheet_exercises_unique_position on public.worksheet_exercises (worksheet_id, coalesce(section_id, '00000000-0000-0000-0000-000000000000'::uuid), position);
-- alter table public.worksheet_sections add constraint worksheet_sections_unique_position unique (worksheet_id, position);
-- alter table public.worksheet_exercises drop constraint worksheet_exercises_section_in_version_fkey;
-- alter table public.worksheet_exercises add constraint worksheet_exercises_section_id_fkey foreign key (section_id) references public.worksheet_sections (id) on delete set null;
-- alter table public.worksheet_assignments drop column worksheet_version_id;
-- alter table public.worksheet_exercises drop column worksheet_version_id, drop column line_id;
-- alter table public.worksheet_sections drop column worksheet_version_id, drop column line_id;
-- drop function public.latest_ready_worksheet_version(uuid);
-- drop table public.worksheet_versions;
-- ROLLBACK:END

-- ============================================================================
-- 1. LES VERSIONS
-- ============================================================================

create table public.worksheet_versions (
	id uuid primary key default gen_random_uuid(),
	worksheet_id uuid not null references public.worksheets (id) on delete cascade,
	number integer not null check (number >= 1),
	-- Note du prof (« v2 : exercice 4 retiré après la 2de 3 ») : peut nommer une classe, jamais
	-- lue par un élève
	note text check (note is null or char_length(note) <= 500),
	-- Q1 : une version neuve est en préparation ; une affectation prend la dernière prête
	status text not null default 'preparing' check (status in ('preparing', 'ready')),
	created_at timestamptz not null default now(),
	updated_at timestamptz not null default now(),
	constraint worksheet_versions_number_unique unique (worksheet_id, number),
	-- Cible des clés composées : une ligne, une section, une affectation pointent une version de
	-- LEUR fiche
	constraint worksheet_versions_worksheet_id_id_key unique (worksheet_id, id)
);

comment on table public.worksheet_versions is
	'Versions successives d''une fiche (ADR 0050) : ses sections et ses lignes appartiennent à une version ; une affectation désigne la sienne.';

create trigger worksheet_versions_updated_at
	before update on public.worksheet_versions
	for each row execute function public.update_updated_at_column();

alter table public.worksheet_versions enable row level security;

revoke all on public.worksheet_versions from public, anon, authenticated;
grant select, insert, update, delete on public.worksheet_versions to authenticated;
grant all on public.worksheet_versions to service_role;

-- Lecture : un prof ou l'admin qui lit la fiche (la sous-requête passe par la RLS de
-- `worksheets`). Jamais un élève : la note peut nommer une classe.
create policy "Teachers read versions of readable worksheets" on public.worksheet_versions
	for select to authenticated
	using (
		public.is_teacher_or_admin()
		and exists (select 1 from public.worksheets w where w.id = worksheet_versions.worksheet_id)
	);

-- Écriture : l'auteur de la fiche ou l'admin, comme les policies des lignes.
create policy "Authors manage versions of own worksheets" on public.worksheet_versions
	for all to authenticated
	using (
		exists (
			select 1 from public.worksheets w
			where w.id = worksheet_versions.worksheet_id
				and (w.created_by = (select auth.uid()) or public.is_admin())
		)
	)
	with check (
		exists (
			select 1 from public.worksheets w
			where w.id = worksheet_versions.worksheet_id
				and (w.created_by = (select auth.uid()) or public.is_admin())
		)
	);

-- Reprise : chaque fiche devient sa v1 prête.
insert into public.worksheet_versions (worksheet_id, number, status, created_at)
select w.id, 1, 'ready', w.created_at
from public.worksheets w;

-- Une fiche neuve reçoit sa v1 prête.
create function public.worksheet_first_version()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	insert into public.worksheet_versions (worksheet_id, number, status)
	values (new.id, 1, 'ready');
	return new;
end;
$$;

create trigger worksheets_first_version
	after insert on public.worksheets
	for each row execute function public.worksheet_first_version();

-- La dernière version prête d'une fiche (affectation par défaut, liens de partage). Appelée par
-- des fonctions SECURITY DEFINER et par le déclencheur des affectations (prof auteur) : en
-- invoker, elle ne lit que ce que son appelant lit.
create function public.latest_ready_worksheet_version(p_worksheet_id uuid)
returns uuid
language sql
stable
set search_path = public, pg_temp
as $$
	select v.id
	from public.worksheet_versions v
	where v.worksheet_id = p_worksheet_id and v.status = 'ready'
	order by v.number desc
	limit 1;
$$;

revoke all on function public.latest_ready_worksheet_version(uuid) from public, anon;
grant execute on function public.latest_ready_worksheet_version(uuid) to authenticated, service_role;

-- ============================================================================
-- 2. SECTIONS ET LIGNES RATTACHÉES À UNE VERSION, RÉFÉRENCE FIXE
-- ============================================================================

alter table public.worksheet_sections
	add column worksheet_version_id uuid,
	add column line_id uuid;
alter table public.worksheet_exercises
	add column worksheet_version_id uuid,
	add column line_id uuid;

comment on column public.worksheet_sections.line_id is
	'Référence fixe de la section d''une version de la fiche à l''autre (ADR 0050) : l''ordre mélangé de la copie est calculé sur elle.';
comment on column public.worksheet_exercises.line_id is
	'Référence fixe de la ligne d''une version de la fiche à l''autre (ADR 0050) : la copie de l''élève est calculée sur elle.';

update public.worksheet_sections s
set worksheet_version_id = v.id, line_id = s.id
from public.worksheet_versions v
where v.worksheet_id = s.worksheet_id and v.number = 1;

update public.worksheet_exercises we
set worksheet_version_id = v.id, line_id = we.id
from public.worksheet_versions v
where v.worksheet_id = we.worksheet_id and v.number = 1;

alter table public.worksheet_sections
	alter column worksheet_version_id set not null,
	alter column line_id set not null,
	add constraint worksheet_sections_version_fkey foreign key (worksheet_id, worksheet_version_id)
		references public.worksheet_versions (worksheet_id, id) on delete cascade,
	add constraint worksheet_sections_version_id_key unique (worksheet_version_id, id),
	add constraint worksheet_sections_line_unique unique (worksheet_version_id, line_id);

alter table public.worksheet_exercises
	alter column worksheet_version_id set not null,
	alter column line_id set not null,
	add constraint worksheet_exercises_version_fkey foreign key (worksheet_id, worksheet_version_id)
		references public.worksheet_versions (worksheet_id, id) on delete cascade,
	add constraint worksheet_exercises_line_unique unique (worksheet_version_id, line_id);

-- Une ligne est rangée dans une section de SA version (la clé simple d'avant ne le vérifiait pas).
alter table public.worksheet_exercises drop constraint worksheet_exercises_section_id_fkey;
alter table public.worksheet_exercises
	add constraint worksheet_exercises_section_in_version_fkey
		foreign key (worksheet_version_id, section_id)
		references public.worksheet_sections (worksheet_version_id, id)
		on delete set null (section_id);

-- Les positions sont uniques dans une version, plus dans la fiche.
alter table public.worksheet_sections drop constraint worksheet_sections_unique_position;
create unique index worksheet_sections_unique_position_in_version
	on public.worksheet_sections (worksheet_version_id, position);
drop index public.idx_worksheet_exercises_unique_position;
create unique index worksheet_exercises_unique_position_in_version
	on public.worksheet_exercises (
		worksheet_version_id,
		coalesce(section_id, '00000000-0000-0000-0000-000000000000'::uuid),
		position
	);

-- Valeurs par défaut : la version de la section, sinon la dernière de la fiche ; la référence
-- fixe d'une ligne neuve est son id.
create function public.worksheet_line_default_version()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	-- IF imbriqués : `new.section_id` n'existe que sur une ligne, plpgsql ne l'évalue que là
	if new.worksheet_version_id is null and tg_table_name = 'worksheet_exercises' then
		if new.section_id is not null then
			select s.worksheet_version_id into new.worksheet_version_id
			from public.worksheet_sections s
			where s.id = new.section_id;
		end if;
	end if;
	if new.worksheet_version_id is null then
		select v.id into new.worksheet_version_id
		from public.worksheet_versions v
		where v.worksheet_id = new.worksheet_id
		order by v.number desc
		limit 1;
	end if;
	new.line_id := coalesce(new.line_id, new.id);
	return new;
end;
$$;

create trigger worksheet_sections_default_version
	before insert on public.worksheet_sections
	for each row execute function public.worksheet_line_default_version();
create trigger worksheet_exercises_default_version
	before insert on public.worksheet_exercises
	for each row execute function public.worksheet_line_default_version();

-- ============================================================================
-- 3. UNE AFFECTATION DÉSIGNE SA VERSION
-- ============================================================================

alter table public.worksheet_assignments add column worksheet_version_id uuid;

update public.worksheet_assignments wa
set worksheet_version_id = v.id
from public.worksheet_versions v
where v.worksheet_id = wa.worksheet_id and v.number = 1;

-- NO ACTION (vérifiée en fin d'instruction) : une version utilisée ne se supprime pas, mais
-- supprimer la fiche emporte versions et affectations ensemble.
alter table public.worksheet_assignments
	alter column worksheet_version_id set not null,
	add constraint worksheet_assignments_version_fkey foreign key (worksheet_id, worksheet_version_id)
		references public.worksheet_versions (worksheet_id, id);

create index worksheet_assignments_version_idx on public.worksheet_assignments (worksheet_version_id);
create index worksheet_exercises_version_idx on public.worksheet_exercises (worksheet_version_id);
create index worksheet_sections_version_idx on public.worksheet_sections (worksheet_version_id);

create function public.worksheet_assignment_default_version()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	if new.worksheet_version_id is null then
		new.worksheet_version_id := public.latest_ready_worksheet_version(new.worksheet_id);
	end if;
	return new;
end;
$$;

create trigger worksheet_assignments_default_version
	before insert on public.worksheet_assignments
	for each row execute function public.worksheet_assignment_default_version();

-- ============================================================================
-- 4. ACCÈS DE L'ÉLÈVE À UNE VERSION
-- ============================================================================

-- Miroir de student_has_worksheet_access, restreint aux affectations qui désignent CETTE version.
create function public.student_has_worksheet_version_access(p_version_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from worksheet_assignments wa
		where wa.worksheet_version_id = p_version_id
			and wa.status = 'active'
			and (wa.available_from is null or wa.available_from <= now())
			and (
				exists (
					select 1
					from worksheet_assignment_classes wac
					join class_members cm on cm.class_id = wac.class_id
					join classes c on c.id = wac.class_id
					where wac.assignment_id = wa.id
						and cm.student_id = auth.uid()
						and cm.status = 'active'
						and c.is_active
				)
				or exists (
					select 1
					from worksheet_assignment_students was
					where was.assignment_id = wa.id
						and was.student_id = auth.uid()
				)
				-- Lecture seule rétroactive de l'ancien membre, comme pour la fiche
				or public.had_class_access_to_assignment(wa.id)
			)
	);
$$;

revoke all on function public.student_has_worksheet_version_access(uuid) from public, anon;
grant execute on function public.student_has_worksheet_version_access(uuid) to authenticated, service_role;

-- ============================================================================
-- 5. CONTRÔLE DE LA REPRISE
-- ============================================================================

do $$
begin
	if exists (select 1 from public.worksheets w
		where not exists (select 1 from public.worksheet_versions v where v.worksheet_id = w.id)) then
		raise exception 'reprise : une fiche sans version';
	end if;
	if exists (select 1 from public.worksheet_exercises where line_id <> id)
		or exists (select 1 from public.worksheet_sections where line_id <> id) then
		raise exception 'reprise : une référence fixe différente de l''id';
	end if;
end;
$$;

-- ============================================================================
-- 6. L'ÉLÈVE NE LIT QUE LA VERSION DE SON AFFECTATION (Q4)
-- ============================================================================

drop policy "Users can view worksheet exercises" on public.worksheet_exercises;
create policy "Users can view worksheet exercises" on public.worksheet_exercises
	for select to authenticated
	using (
	exists (
		select 1 from public.worksheets
		where worksheets.id = worksheet_exercises.worksheet_id
			and (
				worksheets.created_by = auth.uid()
				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
				or (
					worksheets.status = 'published'
					and exists (
						select 1 from public.profiles p1, public.profiles p2
						where p1.id = auth.uid() and p2.id = worksheets.created_by
							and p1.school_id = p2.school_id and p1.school_id is not null
							and p1.role = 'teacher'::public.user_role
					)
				)
				-- L'élève : la version de SON affectation, aucune autre (ADR 0050, Q4)
				or public.student_has_worksheet_version_access(worksheet_exercises.worksheet_version_id)
			)
	)
	);

drop policy "Users can view worksheet sections" on public.worksheet_sections;
create policy "Users can view worksheet sections" on public.worksheet_sections
	for select to authenticated
	using (
	exists (
		select 1 from public.worksheets
		where worksheets.id = worksheet_sections.worksheet_id
			and (
				worksheets.created_by = auth.uid()
				or exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'admin'::public.user_role)
				or (
					worksheets.status = 'published'
					and exists (
						select 1 from public.profiles p1, public.profiles p2
						where p1.id = auth.uid() and p2.id = worksheets.created_by
							and p1.school_id = p2.school_id and p1.school_id is not null
							and p1.role = 'teacher'::public.user_role
					)
				)
				-- L'élève : la version de SON affectation, aucune autre (ADR 0050, Q4)
				or public.student_has_worksheet_version_access(worksheet_sections.worksheet_version_id)
			)
	)
	);

CREATE OR REPLACE FUNCTION public.student_has_exercise_access(p_exercise_id uuid)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
	select
		-- Par une fiche distribuée à l'élève (inchangé)
		exists (
			select 1
			from worksheet_exercises we
			where we.exercise_id = p_exercise_id
				and public.student_has_worksheet_version_access(we.worksheet_version_id)
		)
		-- Par une assignation hors fiche, active, à lui ou à sa classe
		or exists (
			select 1
			from exercise_assignments ea
			-- L'assignation ne compte que si elle vient de l'AUTEUR de l'exercice
			join exercises e on e.id = ea.exercise_id and e.created_by = ea.assigned_by
			where ea.exercise_id = p_exercise_id
				and ea.is_active = true
				and (
					(ea.assigned_to_type = 'student' and ea.student_id = auth.uid())
					or (
						ea.assigned_to_type = 'class'
						and ea.class_id in (
							select cm.class_id
							from class_members cm
							where cm.student_id = auth.uid()
								and cm.status = 'active'
						)
					)
				)
		);
$function$;

-- ============================================================================
-- 7. LIENS DE PARTAGE : LA DERNIÈRE VERSION PRÊTE (Q7)
-- ============================================================================

CREATE OR REPLACE FUNCTION public.get_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
declare
	v_class_id uuid;
	v_cite boolean;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;
	if p_worksheet_id is null then
		return null;
	end if;

	select t.class_id into v_class_id
	from public.class_journal_share_tokens t
	join public.classes c on c.id = t.class_id
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now())
		and c.is_active;

	if not found then
		return null;
	end if;

	-- La fiche est-elle CITÉE dans une séance visible de ce cahier ?
	-- Dans son contenu de cours, OU dans l'un de ses travaux à faire.
	select exists (
		select 1
		from public.class_journal_entries e
		where e.class_id = v_class_id
			and e.is_published
			and e.entry_date <= current_date
			and (
				position('[[worksheet:' || p_worksheet_id::text in coalesce(e.lesson_content, '')) > 0
				or exists (
					select 1
					from public.journal_entry_homework h
					where h.entry_id = e.id
						and position('[[worksheet:' || p_worksheet_id::text in h.content) > 0
				)
			)
	) into v_cite;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_cite then
		return null;
	end if;

	select jsonb_build_object(
		'id', w.id,
		'title', w.title,
		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
		'custom_title', w.custom_title,
		'description', w.description,
		'type', w.type,
		'config', w.config,
		'status', w.status,
		'grades', w.grades,
		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
		'category', w.category,
		'classifications', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'node_id', n.id,
					'name', n.name,
					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
					'translations', n.translations,
					'kind', n.kind,
					'position', wc.position
				) order by wc.position, n.name
			)
			from public.worksheet_classifications wc
			join public.classification_nodes n on n.id = wc.node_id
			where wc.worksheet_id = w.id
		), '[]'::jsonb),
		'translations', w.translations,
		'total_points', w.total_points,
		'estimated_duration_minutes', w.estimated_duration_minutes,
		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
		-- fiche est transmise (jamais celle d'un autre compte).
		'style_id', w.style_id,
		'template', (
			select jsonb_build_object(
				'id', t.id,
				'name', t.name,
				'description', t.description,
				'style_id', t.style_id,
				'template_content', t.template_content
			)
			from public.worksheet_templates t
			join public.worksheet_styles st on st.id = t.style_id
			where t.style_id = w.style_id
				and t.form = 'worksheet'
				and st.owner_id = w.created_by
		),
		'sections', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', s.id,
					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
					'line_id', s.line_id,
					'worksheet_id', s.worksheet_id,
					'title', s.title,
					'instructions', s.instructions,
					'position', s.position,
					'points_total', s.points_total,
					'translations', s.translations
				) order by s.position
			)
			from public.worksheet_sections s
			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb),
		'exercises', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', we.id,
					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
					'line_id', we.line_id,
					'worksheet_id', we.worksheet_id,
					'exercise_id', we.exercise_id,
					'section_id', we.section_id,
					'position', we.position,
					'points', we.points,
					'is_essential', we.is_essential,
					'custom_instructions', we.custom_instructions,
					'variant_mode', we.variant_mode,
					'variant_config', we.variant_config,
					'variation_index', we.variation_index,
					'translations', we.translations,
					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
					-- PDF du lien de partage a les mêmes cadres que celui du prof
					'answer_frame_lines', we.answer_frame_lines,
					'exercise', jsonb_build_object(
						'id', e.id,
						'title', e.title,
						'variables', e.variables,
						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
						'shared', v.shared,
						'variations', v.variations,
						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
						'generic_functions', v.generic_functions
					)
				) order by we.position
			)
			from public.worksheet_exercises we
			join public.exercises e on e.id = we.exercise_id
			join public.exercise_versions v on v.id = we.exercise_version_id
			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb)
	) into v_result
	from public.worksheets w
	where w.id = p_worksheet_id;

	return v_result;
end;
$function$;

CREATE OR REPLACE FUNCTION public.get_course_worksheet_by_share_token(p_token text, p_worksheet_id uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'pg_temp'
AS $function$
declare
	v_class_id uuid;
	v_visible boolean;
	v_result jsonb;
begin
	-- Garde de forme avant toute lecture.
	if p_token is null or char_length(p_token) not between 16 and 64 then
		return null;
	end if;
	if p_worksheet_id is null then
		return null;
	end if;

	select t.class_id into v_class_id
	from public.class_course_share_tokens t
	join public.classes c on c.id = t.class_id
	where t.token = p_token
		and t.is_active
		and (t.expires_at is null or t.expires_at > now())
		and c.is_active;

	if not found then
		return null;
	end if;

	select exists (
		select 1
		from public.chapter_worksheets cw
		join public.class_chapters ch on ch.id = cw.chapter_id
		where cw.worksheet_id = p_worksheet_id
			and ch.class_id = v_class_id
			and ch.is_visible
			and cw.published_at <= now()
	)
	and exists (
		select 1
		from public.worksheet_assignments wa
		join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
		where wa.worksheet_id = p_worksheet_id
			and wac.class_id = v_class_id
			and wa.status = 'active'
			and (wa.available_from is null or wa.available_from <= now())
	) into v_visible;

	-- Même réponse qu'un jeton invalide : ne rien apprendre sur l'existence de
	-- la fiche à qui essaierait des identifiants au hasard.
	if not v_visible then
		return null;
	end if;

	select jsonb_build_object(
		'id', w.id,
		'title', w.title,
		-- Titre libre ou titre composé (ADR 0041) : le PDF en dépend.
		'custom_title', w.custom_title,
		'description', w.description,
		'type', w.type,
		'config', w.config,
		'status', w.status,
		'grades', w.grades,
		-- Catégorie et notions de la fiche (ADR 0041) : imprimées sur le PDF.
		'category', w.category,
		'classifications', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'node_id', n.id,
					'name', n.name,
					-- Nom anglais du nœud (ADR 0043) : le PDF anglais l'imprime.
					'translations', n.translations,
					'kind', n.kind,
					'position', wc.position
				) order by wc.position, n.name
			)
			from public.worksheet_classifications wc
			join public.classification_nodes n on n.id = wc.node_id
			where wc.worksheet_id = w.id
		), '[]'::jsonb),
		'translations', w.translations,
		'total_points', w.total_points,
		'estimated_duration_minutes', w.estimated_duration_minutes,
		-- Le style de la fiche (ADR 0028, lot 4a, D11) : le PDF le suit. Un style
		-- de Chiphre est dans le code ; seule la fiche d'un style de l'AUTEUR de la
		-- fiche est transmise (jamais celle d'un autre compte).
		'style_id', w.style_id,
		'template', (
			select jsonb_build_object(
				'id', t.id,
				'name', t.name,
				'description', t.description,
				'style_id', t.style_id,
				'template_content', t.template_content
			)
			from public.worksheet_templates t
			join public.worksheet_styles st on st.id = t.style_id
			where t.style_id = w.style_id
				and t.form = 'worksheet'
				and st.owner_id = w.created_by
		),
		'sections', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', s.id,
					-- Référence fixe de la section d'une version à l'autre (ADR 0050)
					'line_id', s.line_id,
					'worksheet_id', s.worksheet_id,
					'title', s.title,
					'instructions', s.instructions,
					'position', s.position,
					'points_total', s.points_total,
					'translations', s.translations
				) order by s.position
			)
			from public.worksheet_sections s
			where s.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb),
		'exercises', coalesce((
			select jsonb_agg(
				jsonb_build_object(
					'id', we.id,
					-- Référence fixe de la ligne d'une version à l'autre (ADR 0050) : la copie en dépend
					'line_id', we.line_id,
					'worksheet_id', we.worksheet_id,
					'exercise_id', we.exercise_id,
					'section_id', we.section_id,
					'position', we.position,
					'points', we.points,
					'is_essential', we.is_essential,
					'custom_instructions', we.custom_instructions,
					'variant_mode', we.variant_mode,
					'variant_config', we.variant_config,
					'variation_index', we.variation_index,
					'translations', we.translations,
					-- Lignes des cadres de réponse réglées par le prof (ADR 0030, lot 4) : le
					-- PDF du lien de partage a les mêmes cadres que celui du prof
					'answer_frame_lines', we.answer_frame_lines,
					'exercise', jsonb_build_object(
						'id', e.id,
						'title', e.title,
						'variables', e.variables,
						-- Contenu de la VERSION choisie par la fiche (ADR 0044), pas la dernière
						'shared', v.shared,
						'variations', v.variations,
						-- Lettres déclarées comme fonctions (C'(x) dans le PDF)
						'generic_functions', v.generic_functions
					)
				) order by we.position
			)
			from public.worksheet_exercises we
			join public.exercises e on e.id = we.exercise_id
			join public.exercise_versions v on v.id = we.exercise_version_id
			where we.worksheet_version_id = public.latest_ready_worksheet_version(w.id)
		), '[]'::jsonb)
	) into v_result
	from public.worksheets w
	where w.id = p_worksheet_id;

	return v_result;
end;
$function$;
