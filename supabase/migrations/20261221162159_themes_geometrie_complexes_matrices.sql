-- ============================================================================
-- Thèmes d'exercice : la géométrie des complexes et des matrices propose
-- « Géométrie avec coordonnées » (chantier annales-bac, décision de David du
-- 2026-12-21)
-- ============================================================================
--
-- Un exercice de complexes ou de matrices qui fait de la géométrie calcule avec
-- des coordonnées (affixes, matrice d'une transformation) : ses notions
-- proposent donc « Géométrie avec coordonnées », et plus jamais « sans
-- coordonnées » (règle du code : `proposeThemes`, `src/lib/exercises/themes.ts`).
--
-- Nœuds concernés, chacun avec sa descendance (8 lignes sur l'arbre du
-- 2026-12-21, le même en local et en prod) :
--   - Nombres complexes › Interprétation géométrique (et ses 5 sous-notions,
--     « racines de l'unité » comprise, choix de David) ;
--   - Matrices › Transformations du plan (et « matrice d'une transformation »).
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
-- Personne : mêmes tables, mêmes droits ; 8 lignes de plus dans une liste de
-- référence déjà lisible par tous.
--
-- Additive (insertions seulement).
--
-- ROLLBACK :
--   delete from public.exercise_theme_nodes etn
--   using public.exercise_themes t
--   where t.id = etn.theme_id
--     and t.key = 'geometrie-avec-coordonnees'
--     and etn.node_id in (
--       select n.id from public.classification_nodes n
--       join public.classification_nodes p on p.id = n.parent_id
--       where p.name in ('Nombres complexes', 'Matrices')
--         and n.name in ('Interprétation géométrique', 'Transformations du plan')
--       union
--       select c.id from public.classification_nodes c
--       join public.classification_nodes n on n.id = c.parent_id
--       join public.classification_nodes p on p.id = n.parent_id
--       where p.name in ('Nombres complexes', 'Matrices')
--         and n.name in ('Interprétation géométrique', 'Transformations du plan')
--     );
-- ============================================================================

do $migration$
declare
	missing text;
	theme uuid;
begin
	select id into theme
	from public.exercise_themes
	where key = 'geometrie-avec-coordonnees';
	if theme is null then
		raise exception 'Thème geometrie-avec-coordonnees introuvable';
	end if;

	create temporary table coordinate_paths as
	with recursive t as (
		select n.id, n.kind, n.name::text as path, array[n.id] as lineage
		from public.classification_nodes n
		where n.parent_id is null and n.archived_at is null
		union all
		select c.id, c.kind, t.path || ' › ' || c.name, t.lineage || c.id
		from public.classification_nodes c
		join t on c.parent_id = t.id
		where c.archived_at is null
	)
	select id, kind, path, lineage from t;

	create temporary table coordinate_roots (path text not null);
	insert into coordinate_roots (path) values
		('Nombres complexes › Interprétation géométrique'),
		('Matrices › Transformations du plan');

	select string_agg(r.path, ' | ') into missing
	from coordinate_roots r
	where (select count(*) from coordinate_paths p where p.path = r.path) <> 1;
	if missing is not null then
		raise exception 'Chemins de l''arbre introuvables ou ambigus : %', missing;
	end if;

	insert into public.exercise_theme_nodes (theme_id, node_id)
	select distinct theme, target.id
	from coordinate_roots r
	join coordinate_paths root on root.path = r.path
	join coordinate_paths target on root.id = any (target.lineage)
	where target.kind in ('notion', 'subnotion')
	on conflict do nothing;

	drop table coordinate_paths;
	drop table coordinate_roots;
end;
$migration$;
