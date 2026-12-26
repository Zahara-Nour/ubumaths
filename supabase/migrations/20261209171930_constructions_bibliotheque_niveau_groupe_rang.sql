-- ============================================================================
-- Bibliothèque de constructions : niveau, groupe, rang
-- ============================================================================
-- Chantier constructions-bibliotheque (journal docs/wip/constructions-bibliotheque-progress.md).
--
-- `/constructions` devient une bibliothèque rangée de la plus simple à la plus
-- complexe, filtrée par niveau, les manières d'une même construction côte à côte
-- (« Médiatrice au compas », « Médiatrice à l'équerre »). Chaque construction reçoit :
--   · grade       : premier niveau du programme où elle apparaît (codes de
--                   src/lib/types/grades.ts, du CP à la Seconde) ; NULL = hors
--                   programme (« Pour aller plus loin ») ou pas encore rangée ;
--   · group_label : le groupe des manières (« Médiatrice ») ; NULL = seule ;
--   · rank        : place dans l'ordre simple → complexe ; NULL = à la fin.
--
-- ── QUESTION D'ACCÈS (tranchée par David le 2026-12-09) ─────────────────────
-- « Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? » → personne de plus.
-- Ces trois colonnes se lisent comme le reste d'une construction PUBLIÉE (liste
-- `get_public_constructions`, tout le monde, sans compte) ; les brouillons
-- restent invisibles. Seul le prof les écrit : les policies de la table ne
-- changent pas (écriture réservée au prof, 20261024120100). Aucune donnée d'élève.
--
-- Prouvé par tests/integration/constructions-lecture-publique.test.ts
-- (rouge sans cette migration, 2026-12-09).
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Trois colonnes nullables neuves, sans donnée. `get_public_constructions` change
-- de colonnes rendues : Postgres ne sait pas changer le type de retour par
-- `create or replace`, d'où drop + create dans la même transaction (aucune donnée ;
-- les appelants — liste, sitemap — lisent des champs par leur nom, les colonnes en
-- plus ne les gênent pas). `get_public_construction` (une seule) ne change pas.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- ⚠️ Perd le niveau, le groupe et le rang déjà saisis par le prof (aucune donnée d'élève).
-- drop function if exists public.get_public_constructions();
-- (puis recréer la version de 20261209141211_constructions_lecture_publique.sql)
-- alter table public.constructions
-- 	drop column if exists grade,
-- 	drop column if exists group_label,
-- 	drop column if exists rank;
-- ============================================================================

alter table public.constructions
	add column grade text,
	add column group_label text,
	add column rank integer;

alter table public.constructions
	add constraint constructions_grade_check
		check (grade in ('CP', 'CE1', 'CE2', 'CM1', 'CM2', '6', '5', '4', '3', '2')),
	add constraint constructions_group_label_check
		check (group_label is null or char_length(group_label) between 1 and 80),
	add constraint constructions_rank_check
		check (rank is null or rank between 0 and 100000);

comment on column public.constructions.grade is
	'Premier niveau du programme où la construction apparaît (CP…2) ; NULL = hors programme ou pas encore rangée. Filtre de /constructions.';
comment on column public.constructions.group_label is
	'Groupe des manières d''une même construction (« Médiatrice ») ; NULL = seule. Cartes côte à côte dans /constructions.';
comment on column public.constructions.rank is
	'Place dans l''ordre simple → complexe de /constructions ; NULL = à la fin.';

drop function if exists public.get_public_constructions();

create function public.get_public_constructions()
	returns table (
		id uuid,
		title text,
		description text,
		grade text,
		group_label text,
		rank integer,
		created_at timestamptz,
		updated_at timestamptz
	)
	language sql
	stable
	security definer
	set search_path to 'public', 'pg_temp'
as $function$
	select c.id, c.title, c.description, c.grade, c.group_label, c.rank, c.created_at, c.updated_at
	from public.constructions c
	where c.is_public is true
	order by c.rank asc nulls last, c.title, c.id;
$function$;

comment on function public.get_public_constructions() is
	'Constructions PUBLIÉES (is_public), lisibles sans compte : id, titre, description, niveau, groupe, rang, dates, dans l''ordre du rang. Ni brouillon, ni script (chantiers constructions-publiques et constructions-bibliotheque, 2026-12-09).';

revoke all on function public.get_public_constructions() from public;
grant execute on function public.get_public_constructions() to anon, authenticated;
