-- =============================================================================
-- Mon travail, PR 1 : les travaux du cahier de texte et la coche « Fait »
-- =============================================================================
--
-- Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
-- Comportements validés par David le 2026-12-10 : docs/wip/mon-travail-progress.md § 5.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-10) — qui lit quoi, qu'il ne
-- lisait pas avant :
--   * les élèves ACTIFS d'une classe lisent les travaux à faire des séances
--     NON publiées de leur classe, du jour ou passées — pas le contenu de ces
--     séances (`class_journal_entries` reste fermée aux séances non publiées) ;
--   * chaque élève lit, pose et retire SA seule coche ;
--   * le prof lit le NOMBRE de coches d'une ligne, sans les noms ;
--   * personne d'autre : ni un élève d'une autre classe, ni un camarade, ni le
--     lien de consultation (`get_class_journal_by_share_token`, inchangée :
--     séances publiées seulement).
--
-- Pourquoi la date reste et la publication part : une séance préparée d'avance
-- est un BROUILLON qui peut changer ; le travail n'apparaît qu'à partir de la
-- date de sa séance. Ce n'est pas la protection d'un contrôle : les sujets
-- d'évaluation sont masqués ailleurs, quelle que soit la date
-- (20261209000829_cahier_sujets_evaluation.sql).
--
-- Ce que fait la migration :
--   1. `set_journal_entry_homework` GARDE les identifiants des lignes (elle
--      effaçait puis recréait toute la liste : les coches auraient été perdues
--      à chaque enregistrement de la séance) ;
--   2. table `journal_homework_completions` (la coche), RLS, droits ;
--   3. la policy élève de `journal_entry_homework` ne demande plus la
--      publication ;
--   4. `get_my_journal_homework` : les travaux visibles de l'élève appelant ;
--   5. `get_journal_homework_completion_counts` : le compte du prof.
--
-- ADDITIVE : une table neuve, des fonctions neuves, une fonction remplacée
-- (même signature, accepte en plus un `id` par ligne), une policy élargie.
--
-- ROLLBACK (dans cet ordre) :
--   drop function if exists public.get_journal_homework_completion_counts(uuid);
--   drop function if exists public.get_my_journal_homework(date);
--   alter policy "Students read homework of visible entries" on public.journal_entry_homework
--   using (
--   	exists (
--   		select 1
--   		from public.class_journal_entries e
--   		join public.class_members m on m.class_id = e.class_id
--   		where e.id = journal_entry_homework.entry_id
--   			and e.is_published
--   			and e.entry_date <= current_date
--   			and m.student_id = auth.uid()
--   			and m.status = 'active'
--   	)
--   );
--   drop table if exists public.journal_homework_completions;
--   drop function if exists public.student_can_check_journal_homework(uuid);
--   drop function if exists public.student_reads_journal_entry_homework(uuid);
--   -- puis restaurer set_journal_entry_homework(uuid, jsonb) telle qu'écrite
--   -- dans 20260910110000_journal_entry_homework.sql (§ 6).
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Enregistrer la liste des travaux en gardant les identifiants
-- -----------------------------------------------------------------------------
-- Chaque ligne envoyée peut porter son `id` :
--   * `id` d'une ligne de CETTE séance → mise à jour (texte, échéance, ordre) ;
--     ses coches restent ;
--   * sans `id`, ou `id` inconnu de cette séance (d'une autre séance compris)
--     → ligne neuve, identifiant neuf : un `id` étranger ne touche RIEN ;
--   * ligne de la séance absente de la liste → supprimée, ses coches avec
--     (on delete cascade).
--
-- SECURITY INVOKER, comme avant : la RLS de `journal_entry_homework`
-- s'applique (seul le prof écrit).
create or replace function public.set_journal_entry_homework(p_entry_id uuid, p_items jsonb)
returns setof public.journal_entry_homework
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_ids uuid[];
begin
	if p_items is null or jsonb_typeof(p_items) <> 'array' then
		raise exception 'La liste des travaux doit être un tableau JSON'
			using errcode = '22023';
	end if;

	if jsonb_array_length(p_items) > 50 then
		raise exception 'Trop de travaux pour une séance (maximum 50)'
			using errcode = '22023';
	end if;

	-- Un identifiant mal formé est refusé plutôt que pris pour une ligne neuve :
	-- l'éditeur n'en envoie que de bons, une erreur ici est un bug à voir.
	if exists (
		select 1
		from jsonb_array_elements(p_items) item
		where coalesce(item->>'id', '') <> ''
			and item->>'id' !~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
	) then
		raise exception 'Identifiant de travail invalide'
			using errcode = '22023';
	end if;

	-- Identifiants envoyés qui sont DÉJÀ des lignes de cette séance.
	select coalesce(array_agg(h.id), '{}'::uuid[]) into v_ids
	from public.journal_entry_homework h
	where h.entry_id = p_entry_id
		and h.id in (
			select (item->>'id')::uuid
			from jsonb_array_elements(p_items) item
			where coalesce(item->>'id', '') <> ''
		);

	-- Deux lignes envoyées avec le même identifiant : laquelle garder ? Refus.
	if (
		select count(*) from jsonb_array_elements(p_items) item
		where coalesce(item->>'id', '') <> '' and (item->>'id')::uuid = any (v_ids)
	) <> cardinality(v_ids) then
		raise exception 'Le même travail apparaît deux fois'
			using errcode = '22023';
	end if;

	-- Lignes retirées par le prof (et leurs coches, par cascade).
	delete from public.journal_entry_homework h
	where h.entry_id = p_entry_id
		and not (h.id = any (v_ids));

	-- Lignes gardées : texte, échéance et place mis à jour.
	update public.journal_entry_homework h
	set content = t.item->>'content',
		due_date = nullif(t.item->>'due_date', '')::date,
		display_order = (t.ord - 1)::integer
	from jsonb_array_elements(p_items) with ordinality as t(item, ord)
	where h.entry_id = p_entry_id
		and coalesce(t.item->>'id', '') <> ''
		and h.id = (t.item->>'id')::uuid
		and h.id = any (v_ids);

	-- Lignes neuves (sans identifiant, ou identifiant étranger à la séance).
	insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
	select
		p_entry_id,
		t.item->>'content',
		nullif(t.item->>'due_date', '')::date,
		(t.ord - 1)::integer
	from jsonb_array_elements(p_items) with ordinality as t(item, ord)
	where coalesce(t.item->>'id', '') = ''
		or not ((t.item->>'id')::uuid = any (v_ids));

	return query
	select h.*
	from public.journal_entry_homework h
	where h.entry_id = p_entry_id
	order by h.display_order, h.created_at;
end;
$$;

comment on function public.set_journal_entry_homework(uuid, jsonb) is
	'Enregistre la liste des travaux d''une séance en une transaction : met à jour les lignes dont l''id est donné (coches gardées), insère les neuves, supprime les absentes. SECURITY INVOKER : la RLS de journal_entry_homework s''applique. L''ordre du tableau devient display_order.';

revoke all on function public.set_journal_entry_homework(uuid, jsonb) from public, anon;
grant execute on function public.set_journal_entry_homework(uuid, jsonb) to authenticated;

-- -----------------------------------------------------------------------------
-- 2. Prédicats de policy (SECURITY DEFINER)
-- -----------------------------------------------------------------------------
-- La sous-requête d'une policy s'exécute sous la RLS de l'appelant : un élève
-- ne lit pas une séance non publiée, donc une policy qui la joindrait ne la
-- trouverait jamais (refus silencieux). D'où ces deux prédicats, qui ne
-- répondent que sur l'appelant (`auth.uid()`) et ne rendent qu'un booléen.

-- Lecture d'un travail : séance du jour ou passée d'une classe dont l'appelant
-- est membre ACTIF. Même portée qu'avant, publication en moins.
create or replace function public.student_reads_journal_entry_homework(p_entry_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from public.class_journal_entries e
		join public.class_members m on m.class_id = e.class_id
		where e.id = p_entry_id
			and e.entry_date <= current_date
			and m.student_id = auth.uid()
			and m.status = 'active'
	);
$$;

-- Coche d'un travail : la ligne est dans « Mon travail » de l'appelant — même
-- règle que `get_my_journal_homework` (classe active, membre actif, séance du
-- jour ou passée, ligne due — ou à défaut séance — à partir de son arrivée).
create or replace function public.student_can_check_journal_homework(p_homework_id uuid)
returns boolean
language sql
stable
security definer
set search_path = public, pg_temp
as $$
	select exists (
		select 1
		from public.journal_entry_homework h
		join public.class_journal_entries e on e.id = h.entry_id
		join public.classes c on c.id = e.class_id
		join public.class_members m on m.class_id = e.class_id
		where h.id = p_homework_id
			and c.is_active
			and e.entry_date <= current_date
			and m.student_id = auth.uid()
			and m.status = 'active'
			and coalesce(h.due_date, e.entry_date) >= m.joined_at::date
	);
$$;

revoke all on function public.student_reads_journal_entry_homework(uuid) from public, anon;
grant execute on function public.student_reads_journal_entry_homework(uuid) to authenticated;
revoke all on function public.student_can_check_journal_homework(uuid) from public, anon;
grant execute on function public.student_can_check_journal_homework(uuid) to authenticated;

-- -----------------------------------------------------------------------------
-- 3. La policy élève des travaux : sans la publication
-- -----------------------------------------------------------------------------
-- La date protège le BROUILLON d'une séance préparée d'avance (qui peut
-- encore changer) ; les sujets d'évaluation sont masqués ailleurs, quelle que
-- soit la date (20261209000829). Le contenu de la séance non publiée reste
-- illisible : seule cette table s'ouvre.
alter policy "Students read homework of visible entries" on public.journal_entry_homework
using (public.student_reads_journal_entry_homework(entry_id));

-- -----------------------------------------------------------------------------
-- 4. La coche « Fait »
-- -----------------------------------------------------------------------------
create table if not exists public.journal_homework_completions (
	homework_id uuid not null references public.journal_entry_homework (id) on delete cascade,
	student_id uuid not null references public.profiles (id) on delete cascade,
	completed_at timestamptz not null default now(),
	primary key (homework_id, student_id)
);

comment on table public.journal_homework_completions is
	'Coche « Fait » d''un élève sur un travail à faire du cahier de texte. Chaque élève lit et écrit la sienne ; le prof n''en lit que le nombre (get_journal_homework_completion_counts).';

-- « Mon travail » de l'élève : ses coches.
create index if not exists idx_journal_homework_completions_student
	on public.journal_homework_completions (student_id);

alter table public.journal_homework_completions enable row level security;

-- Pas de policy prof : il n'a que le compte, par la fonction DEFINER.
drop policy if exists "Students read own homework completions" on public.journal_homework_completions;
create policy "Students read own homework completions"
	on public.journal_homework_completions for select
	to authenticated
	using (student_id = auth.uid());

drop policy if exists "Students check visible homework" on public.journal_homework_completions;
create policy "Students check visible homework"
	on public.journal_homework_completions for insert
	to authenticated
	with check (
		student_id = auth.uid()
		and public.student_can_check_journal_homework(homework_id)
	);

drop policy if exists "Students uncheck visible homework" on public.journal_homework_completions;
create policy "Students uncheck visible homework"
	on public.journal_homework_completions for delete
	to authenticated
	using (
		student_id = auth.uid()
		and public.student_can_check_journal_homework(homework_id)
	);

-- Le baseline accorde tout aux tables neuves (anon compris, TRUNCATE compris,
-- qui ignore la RLS) : on retire tout, puis on rend le strict nécessaire.
-- INSERT limité à deux colonnes : `completed_at` est posé par la base, l'élève
-- ne choisit pas la date de sa coche. Pas d'UPDATE : décocher = supprimer.
revoke all on public.journal_homework_completions from public, anon, authenticated;
grant select, delete on public.journal_homework_completions to authenticated;
grant insert (homework_id, student_id) on public.journal_homework_completions to authenticated;

-- -----------------------------------------------------------------------------
-- 5. Les travaux visibles de l'élève appelant
-- -----------------------------------------------------------------------------
-- Les séances non publiées sont illisibles à l'élève : une jointure
-- `!inner` sur elles ferait disparaître leurs travaux en silence. Cette
-- fonction rend, pour l'appelant SEUL (`auth.uid()`, aucun paramètre
-- d'identité) :
--   * classes ACTIVES dont il est membre ACTIF ;
--   * séances du jour ou passées, publiées ou non ;
--   * lignes dues (à défaut : séance) à partir de son arrivée dans la classe —
--     pas de « en retard » pour un travail donné avant lui ;
--   * lignes dues (à défaut : séance) depuis `p_since` (borné à un an) ;
--   * texte SANS les sujets d'évaluation encore cachés, retirés ici même :
--     `hidden_assessment_worksheets` ne regarde que les séances publiées.
-- Jamais le contenu de la séance.
create or replace function public.get_my_journal_homework(p_since date)
returns table (
	homework_id uuid,
	entry_id uuid,
	class_id uuid,
	class_name text,
	class_grade text,
	entry_date date,
	entry_published boolean,
	content text,
	due_date date,
	display_order integer,
	done_at timestamptz
)
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
begin
	if auth.uid() is null then
		return;
	end if;
	if p_since is null then
		raise exception 'get_my_journal_homework: date de debut requise'
			using errcode = '22023';
	end if;

	return query
	select
		h.id,
		e.id,
		c.id,
		c.name,
		c.grade,
		e.entry_date,
		e.is_published,
		public.strip_worksheet_references(
			h.content,
			public.unreleased_assessment_worksheets(public.cited_worksheet_ids(h.content))
		),
		h.due_date,
		h.display_order,
		hc.completed_at
	from public.class_members m
	join public.classes c on c.id = m.class_id and c.is_active
	join public.class_journal_entries e on e.class_id = m.class_id
	join public.journal_entry_homework h on h.entry_id = e.id
	left join public.journal_homework_completions hc
		on hc.homework_id = h.id and hc.student_id = m.student_id
	where m.student_id = auth.uid()
		and m.status = 'active'
		and e.entry_date <= current_date
		and coalesce(h.due_date, e.entry_date) >= m.joined_at::date
		and coalesce(h.due_date, e.entry_date) >= greatest(p_since, current_date - 366)
	order by h.due_date nulls last, e.entry_date, h.display_order;
end;
$$;

comment on function public.get_my_journal_homework(date) is
	'Travaux à faire visibles de l''élève appelant (classes actives, membre actif, séances du jour ou passées publiées ou non, dus depuis son arrivée et depuis p_since), avec sa coche. Sujets d''évaluation cachés retirés du texte. SECURITY DEFINER : les séances non publiées sont illisibles à l''élève.';

revoke all on function public.get_my_journal_homework(date) from public, anon;
grant execute on function public.get_my_journal_homework(date) to authenticated;

-- -----------------------------------------------------------------------------
-- 6. Le compte du prof : « 18 / 27 »
-- -----------------------------------------------------------------------------
-- Par ligne d'une séance : nombre d'élèves ACTIFS de la classe qui l'ont
-- cochée, et nombre d'élèves actifs. Jamais les noms.
create or replace function public.get_journal_homework_completion_counts(p_entry_id uuid)
returns table (
	homework_id uuid,
	done_count integer,
	student_count integer
)
language plpgsql
stable
security definer
set search_path = public, pg_temp
as $$
begin
	if not public.is_teacher_or_admin() then
		raise exception 'Acces reserve aux professeurs'
			using errcode = '42501';
	end if;

	return query
	select
		h.id,
		(
			select count(*)::integer
			from public.journal_homework_completions hc
			join public.class_members m
				on m.student_id = hc.student_id
				and m.class_id = e.class_id
				and m.status = 'active'
			where hc.homework_id = h.id
		),
		(
			select count(*)::integer
			from public.class_members m
			where m.class_id = e.class_id
				and m.status = 'active'
		)
	from public.journal_entry_homework h
	join public.class_journal_entries e on e.id = h.entry_id
	where h.entry_id = p_entry_id
	order by h.display_order, h.created_at;
end;
$$;

comment on function public.get_journal_homework_completion_counts(uuid) is
	'Par travail d''une séance : nombre d''élèves actifs de la classe qui l''ont coché, et nombre d''élèves actifs. Réservée prof/admin (is_teacher_or_admin). Aucun nom.';

revoke all on function public.get_journal_homework_completion_counts(uuid) from public, anon;
grant execute on function public.get_journal_homework_completion_counts(uuid) to authenticated;
