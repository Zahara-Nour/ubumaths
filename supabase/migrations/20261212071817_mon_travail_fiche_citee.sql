-- =============================================================================
-- « Mon travail » : la fiche citée par un travail à faire (chantier mon-travail, PR 2)
-- =============================================================================
-- Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
--            (révisée le 2026-12-11, « Fiche citée »).
-- Comportements validés : docs/wip/mon-travail-progress.md, PR 2 (points 1 à 15).
--
-- Question d'accès tranchée par David (2026-12-11) :
--   * l'élève apprend seulement quelle distribution de SA classe retient une
--     ligne qu'il voit déjà (la fiche reste derrière les droits d'aujourd'hui) ;
--   * le prof lit les liens ligne → distribution de ses séances, et les écrit,
--     seulement vers une distribution de la classe de la séance ;
--   * personne d'autre (autre classe, lien de consultation, camarade).
--
-- Contenu :
--   1. Table `journal_homework_worksheets` : pour chaque fiche citée par une
--      ligne, la distribution retenue (NULL : fiche pas encore ouverte à la
--      classe) et les exercices désignés (NULL : toute la fiche).
--   2. Garde (trigger) : distribution de la classe de la séance et de la même
--      fiche, fiche citée dans le texte de la ligne, exercices de cette fiche.
--   3. `set_journal_entry_homework` réécrit aussi les liens de chaque ligne.
--   4. `get_my_journal_homework_worksheets` : pour l'élève appelant, les fiches
--      citées par ses lignes visibles et la distribution qui les ouvre.
--
-- Aucune lecture nouvelle d'une fiche : une distribution s'ouvre toujours par
-- `student_assignment_views` et les policies de `worksheet_assignments`.
--
-- ROLLBACK (dans cet ordre) :
--   drop function public.get_my_journal_homework_worksheets(uuid[]);
--   -- set_journal_entry_homework : recréer le corps de
--   -- 20261210150845_mon_travail_coches_cahier.sql § 1, à l'identique.
--   drop trigger journal_homework_worksheets_garde on public.journal_homework_worksheets;
--   drop function public.journal_homework_worksheets_garde();
--   drop table public.journal_homework_worksheets;
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Les fiches citées par une ligne
-- -----------------------------------------------------------------------------
create table public.journal_homework_worksheets (
	homework_id uuid not null references public.journal_entry_homework (id) on delete cascade,
	worksheet_id uuid not null references public.worksheets (id) on delete cascade,
	-- Distribution retenue. NULL : la fiche n'était pas ouverte à la classe quand
	-- la ligne a été écrite ; l'élève prend alors la plus récente de sa classe.
	-- Distribution supprimée : même repli.
	assignment_id uuid references public.worksheet_assignments (id) on delete set null,
	-- Exercices désignés par la sélection `#3,5-7`, résolus à l'enregistrement.
	-- NULL : toute la fiche.
	exercise_ids uuid[],
	created_at timestamptz not null default now(),
	primary key (homework_id, worksheet_id),
	constraint journal_homework_worksheets_exercices_bornes
		check (exercise_ids is null or cardinality(exercise_ids) between 1 and 200)
);

create index journal_homework_worksheets_assignment_idx
	on public.journal_homework_worksheets (assignment_id);

comment on table public.journal_homework_worksheets is
	'Fiche citée par un travail à faire du cahier de texte : distribution retenue (NULL = pas encore ouverte à la classe) et exercices désignés (NULL = toute la fiche). Écrite par set_journal_entry_homework ; lue par le prof, et par l''élève via get_my_journal_homework_worksheets (ADR 0053).';

alter table public.journal_homework_worksheets enable row level security;

-- Le prof (mono-professeur) gère les liens comme les lignes elles-mêmes
-- (« Teachers manage journal entry homework »). Aucune policy élève : une
-- ligne d'une séance non publiée n'est lisible que par la fonction du § 4.
create policy "Teachers manage homework worksheets"
	on public.journal_homework_worksheets for all
	to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

-- -----------------------------------------------------------------------------
-- 2. Garde : un lien ne vise que ce que la ligne cite, dans sa classe
-- -----------------------------------------------------------------------------
-- SECURITY INVOKER : seul le prof écrit (policy ci-dessus), il lit tout ce que
-- la garde consulte. Codes : 42501 (pas prof), 22023 (donnée refusée).
create or replace function public.journal_homework_worksheets_garde()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
declare
	v_class_id uuid;
	v_content text;
begin
	-- Avant tout : un compte connecté qui n'est pas prof est refusé (la policy
	-- le dit aussi, mais elle ne juge qu'APRÈS ce trigger, qui ne verrait pas
	-- la séance d'un élève). Sans compte (client service, migrations) : les
	-- gardes suivantes s'appliquent, et la policy refuse un anonyme.
	if auth.uid() is not null and not public.is_teacher_or_admin() then
		raise exception 'Acces reserve aux professeurs' using errcode = '42501';
	end if;

	select e.class_id, h.content into v_class_id, v_content
	from public.journal_entry_homework h
	join public.class_journal_entries e on e.id = h.entry_id
	where h.id = new.homework_id;

	if v_class_id is null then
		raise exception 'Travail introuvable' using errcode = '22023';
	end if;

	-- La fiche est citée par le texte de la ligne. Expression recopiée de
	-- `cited_worksheet_ids` (20261209000829), que le prof ne peut pas exécuter
	-- (révoquée) : cette garde tourne avec ses droits.
	if not exists (
		select 1
		from regexp_matches(
			coalesce(v_content, ''),
			'\[\[worksheet:([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})',
			'gi'
		) m
		where lower(m[1])::uuid = new.worksheet_id
	) then
		raise exception 'Fiche non citee par ce travail' using errcode = '22023';
	end if;

	-- La distribution est une distribution de CETTE fiche à la classe de la séance
	if new.assignment_id is not null and not exists (
		select 1
		from public.worksheet_assignments wa
		join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
		where wa.id = new.assignment_id
			and wa.worksheet_id = new.worksheet_id
			and wac.class_id = v_class_id
	) then
		raise exception 'Distribution etrangere a la classe ou a la fiche' using errcode = '22023';
	end if;

	-- Les exercices désignés sont des exercices de cette fiche
	if new.exercise_ids is not null and exists (
		select 1
		from unnest(new.exercise_ids) as x (exercise_id)
		where not exists (
			select 1
			from public.worksheet_exercises we
			where we.worksheet_id = new.worksheet_id
				and we.exercise_id = x.exercise_id
		)
	) then
		raise exception 'Exercice etranger a la fiche' using errcode = '22023';
	end if;

	return new;
end;
$$;

create trigger journal_homework_worksheets_garde
	before insert or update on public.journal_homework_worksheets
	for each row execute function public.journal_homework_worksheets_garde();

-- -----------------------------------------------------------------------------
-- 3. Enregistrer une séance : lignes ET fiches citées, en une transaction
-- -----------------------------------------------------------------------------
-- Corps de 20261210150845 § 1, plus : chaque élément peut porter
-- `worksheets: [{ worksheet_id, assignment_id, exercise_ids }]` (20 au plus).
-- Les liens de chaque ligne enregistrée sont réécrits : supprimés puis
-- recréés (la ligne, elle, garde son identifiant et ses coches). La garde du
-- § 2 refuse un lien faux, et la transaction entière avec.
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

	-- Fiches citées : un tableau de 20 éléments au plus par ligne
	if exists (
		select 1
		from jsonb_array_elements(p_items) item
		where item ? 'worksheets'
			and (
				jsonb_typeof(item->'worksheets') <> 'array'
				or jsonb_array_length(item->'worksheets') > 20
			)
	) then
		raise exception 'Fiches citees invalides'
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

	-- Lignes retirées par le prof (et leurs coches, leurs fiches, par cascade).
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

	-- Fiches citées : réécrites pour toutes les lignes de la séance. Chaque
	-- élément retrouve sa ligne par sa place (`display_order`, unique après
	-- les écritures ci-dessus).
	delete from public.journal_homework_worksheets l
	using public.journal_entry_homework h
	where l.homework_id = h.id
		and h.entry_id = p_entry_id;

	insert into public.journal_homework_worksheets (homework_id, worksheet_id, assignment_id, exercise_ids)
	select h.id, w.worksheet_id, w.assignment_id, w.exercise_ids
	from jsonb_array_elements(p_items) with ordinality as t(item, ord)
	join public.journal_entry_homework h
		on h.entry_id = p_entry_id
		and h.display_order = (t.ord - 1)::integer
	cross join lateral jsonb_to_recordset(coalesce(t.item->'worksheets', '[]'::jsonb))
		as w(worksheet_id uuid, assignment_id uuid, exercise_ids uuid[]);

	return query
	select h.*
	from public.journal_entry_homework h
	where h.entry_id = p_entry_id
	order by h.display_order, h.created_at;
end;
$$;

comment on function public.set_journal_entry_homework(uuid, jsonb) is
	'Enregistre la liste des travaux d''une séance en une transaction : met à jour les lignes dont l''id est donné (coches gardées), insère les neuves, supprime les absentes, réécrit les fiches citées de chaque ligne (journal_homework_worksheets, garde en trigger). SECURITY INVOKER : la RLS s''applique. L''ordre du tableau devient display_order.';

revoke all on function public.set_journal_entry_homework(uuid, jsonb) from public, anon;
grant execute on function public.set_journal_entry_homework(uuid, jsonb) to authenticated;

-- -----------------------------------------------------------------------------
-- 4. Ce que l'élève apprend des fiches citées par ses lignes
-- -----------------------------------------------------------------------------
-- Pour chacune des lignes données que l'appelant voit (même règle que la
-- coche : `student_can_check_journal_homework`), chaque fiche citée par son
-- texte — sauf un
-- sujet d'évaluation encore caché — avec la distribution qui l'ouvre :
--   * la distribution retenue par la ligne ;
--   * à défaut (NULL), la plus récente distribution ACTIVE de la fiche à la
--     classe de la séance (fiche ouverte après l'écriture de la ligne).
-- Ouverte à l'élève ou non : l'appelant le demande à `student_assignment_views`.
-- SECURITY DEFINER : les liens d'une séance non publiée sont illisibles à l'élève.
create or replace function public.get_my_journal_homework_worksheets(p_homework_ids uuid[])
returns table (
	homework_id uuid,
	worksheet_id uuid,
	assignment_id uuid,
	exercise_ids uuid[]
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
	if coalesce(cardinality(p_homework_ids), 0) > 500 then
		raise exception 'trop de travaux demandes' using errcode = '22023';
	end if;

	-- Les fiches citées viennent du TEXTE de la ligne (une ligne écrite avant
	-- cette migration n'a pas de lien) ; le lien enregistré ne fait que choisir
	-- la distribution et les exercices.
	return query
	select
		h.id,
		c.worksheet_id,
		-- Retenue : seulement si elle vise encore la classe de la séance (le
		-- trigger ne le vérifie qu'à l'écriture). Repli : la plus récente déjà
		-- ouverte à la classe, jamais une distribution future.
		coalesce(
			(
				select wa.id
				from public.worksheet_assignments wa
				join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
				where wa.id = l.assignment_id
					and wac.class_id = e.class_id
			),
			(
				select wa.id
				from public.worksheet_assignments wa
				join public.worksheet_assignment_classes wac on wac.assignment_id = wa.id
				where wa.worksheet_id = c.worksheet_id
					and wac.class_id = e.class_id
					and wa.status = 'active'
					and (wa.available_from is null or wa.available_from <= now())
				order by wa.available_from desc nulls last, wa.assigned_at desc
				limit 1
			)
		),
		l.exercise_ids
	from public.journal_entry_homework h
	join public.class_journal_entries e on e.id = h.entry_id
	cross join lateral unnest(public.cited_worksheet_ids(h.content)) as c (worksheet_id)
	left join public.journal_homework_worksheets l
		on l.homework_id = h.id
		and l.worksheet_id = c.worksheet_id
	where h.id = any (p_homework_ids)
		and public.student_can_check_journal_homework(h.id)
		and not (c.worksheet_id = any (public.unreleased_assessment_worksheets(array[c.worksheet_id])));
end;
$$;

comment on function public.get_my_journal_homework_worksheets(uuid[]) is
	'Fiches citées par les travaux à faire donnés, pour l''élève appelant (lignes qu''il voit seulement, sujets d''évaluation cachés exclus) : distribution retenue, à défaut la plus récente active de la classe, et exercices désignés. SECURITY DEFINER : les séances non publiées sont illisibles à l''élève. N''ouvre aucune fiche.';

revoke all on function public.get_my_journal_homework_worksheets(uuid[]) from public, anon;
grant execute on function public.get_my_journal_homework_worksheets(uuid[]) to authenticated;
