-- ============================================================================
-- Constructions publiées : lisibles sans compte
-- ============================================================================
-- Chantier constructions-publiques (journal docs/wip/constructions-publiques-progress.md).
--
-- ── QUESTION D'ACCÈS (tranchée par David le 2026-12-09) ─────────────────────
-- « Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? » → tout le monde,
-- même sans compte (anon), pourra lire les constructions que le prof a PUBLIÉES
-- (is_public = true) : titre, description, script DSL, dates. Rien d'autre :
--   · ni brouillon (is_public = false) ;
--   · ni colonne hors de cette liste (format, script jsonb hérité, is_public,
--     ni aucune colonne ajoutée plus tard : chaque fonction PROJETTE les siennes) ;
--   · ni écriture : les policies de la table ne changent pas.
-- Aucune donnée d'élève : seul le prof écrit une construction (20261024120100),
-- et la table n'a plus d'auteur (author_id supprimé, 20261024183700).
--
-- SECURITY DEFINER parce que la RLS de `constructions` refuse anon (décision Q4 :
-- pas de policy `anon using (is_public)`, qui ouvrirait toutes les colonnes).
-- `search_path` avec `pg_temp` (garde CI des DEFINER).
--
-- Prouvé par tests/integration/constructions-lecture-publique.test.ts
-- (rouge sans cette migration, 2026-12-09).
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Deux fonctions neuves ; aucune table, aucune policy, aucune donnée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- drop function if exists public.get_public_constructions();
-- drop function if exists public.get_public_construction(uuid);
-- ============================================================================

create or replace function public.get_public_constructions()
	returns table (
		id uuid,
		title text,
		description text,
		created_at timestamptz,
		updated_at timestamptz
	)
	language sql
	stable
	security definer
	set search_path to 'public', 'pg_temp'
as $function$
	select c.id, c.title, c.description, c.created_at, c.updated_at
	from public.constructions c
	where c.is_public is true
	order by c.created_at desc nulls last, c.id;
$function$;

comment on function public.get_public_constructions() is
	'Constructions PUBLIÉES (is_public), lisibles sans compte : id, titre, description, dates. Ni brouillon, ni script (chantier constructions-publiques, 2026-12-09).';

revoke all on function public.get_public_constructions() from public;
grant execute on function public.get_public_constructions() to anon, authenticated;

create or replace function public.get_public_construction(p_id uuid)
	returns table (
		id uuid,
		title text,
		description text,
		dsl_script text,
		created_at timestamptz,
		updated_at timestamptz
	)
	language sql
	stable
	security definer
	set search_path to 'public', 'pg_temp'
as $function$
	select c.id, c.title, c.description, c.dsl_script, c.created_at, c.updated_at
	from public.constructions c
	where c.id = p_id
		and c.is_public is true;
$function$;

comment on function public.get_public_construction(uuid) is
	'UNE construction PUBLIÉE par son identifiant, lisible sans compte : id, titre, description, script DSL, dates. Brouillon ou inconnue → aucune ligne (chantier constructions-publiques, 2026-12-09).';

revoke all on function public.get_public_construction(uuid) from public;
grant execute on function public.get_public_construction(uuid) to anon, authenticated;
