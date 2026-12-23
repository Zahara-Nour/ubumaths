-- ============================================================================
-- Reponses de David sur le lot 7a (annales-bac, 2026-12-23)
-- ============================================================================
--
-- 1. Loi géométrique (16 exercices) : réservés à la Tle complémentaires, points de Tle spé retirés.
-- 2. Deux exercices à trois épreuves : 1re spé (« Pour n ⩽ 4, répétition de n épreuves de Bernoulli »),
--    « schéma de Bernoulli » (terme de Terminale) retiré du titre et des textes, français et anglais.
-- 3. Tag `python` sur « Algorithme de dichotomie » (`continuite-fghns62g`).
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Personne : classement et texte seulement, aucune règle changée. Aucune donnée d'élève.
--
-- Points, nœuds et thèmes de ces 18 exercices sont REFAITS (posés par 20261223065731, le même jour) ;
-- un classement, un titre ou un texte retouché depuis arrête tout. Exercice absent : ignoré.
-- Prouvée par tests/integration/exercices-reponses-7a.test.ts.
--
-- Rollback : le même traitement en sens inverse (d'un seul envoi, entre `begin;` et `commit;`).
-- ROLLBACK:BEGIN
-- create temp table _rb_exercices (
-- 	slug text primary key, avant text[] not null, points text[] not null, themes_avant text[] not null, themes text[] not null
-- );
-- insert into _rb_exercices (slug, avant, points, themes_avant, themes) values
-- 	('loi-geometrique-2suf8cmc', '{TCOMP-368,TCOMP-365,TCOMP-298,TCOMP-301,TCOMP-239}', '{TCOMP-368,TCOMP-365,TCOMP-298,TCOMP-301,TCOMP-239,TSPE-516,TSPE-596}', '{loi-geometrique,logarithme}', '{loi-geometrique,logarithme}'),
-- 	('loi-geometrique-46mz83rm', '{TCOMP-301,TCOMP-302}', '{TCOMP-301,TCOMP-302,TSPE-516,TSPE-616}', '{loi-geometrique,probabilites-conditionnelles}', '{loi-geometrique,probabilites-conditionnelles}'),
-- 	('loi-geometrique-5tnkn4s2', '{TCOMP-365,TCOMP-368}', '{TCOMP-365,TCOMP-368,TSPE-516}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-bbcg66ab', '{TCOMP-298,TCOMP-239,TCOMP-365}', '{TCOMP-298,TCOMP-239,TCOMP-365,TSPE-516,TSPE-596}', '{loi-geometrique,logarithme}', '{loi-geometrique,logarithme}'),
-- 	('loi-geometrique-bf8mfrm8', '{TCOMP-368,TCOMP-298,TCOMP-301,TCOMP-302,TCOMP-365}', '{TCOMP-368,TCOMP-298,TCOMP-301,TCOMP-302,TCOMP-365,TSPE-516,TSPE-616}', '{loi-geometrique,probabilites-conditionnelles}', '{loi-geometrique,probabilites-conditionnelles}'),
-- 	('loi-geometrique-bja33fsy', '{TCOMP-298}', '{TCOMP-298,TSPE-516}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-d2qc6bwx', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TCOMP-239}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TCOMP-239,TSPE-516,TSPE-526,TSPE-596}', '{loi-geometrique,logarithme}', '{loi-geometrique,logarithme}'),
-- 	('loi-geometrique-dq8ru3g9', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TSPE-516,TSPE-526}', '{loi-geometrique,variables-aleatoires}', '{loi-geometrique,variables-aleatoires}'),
-- 	('loi-geometrique-en6ttg74', '{TCOMP-298,TCOMP-365}', '{TCOMP-298,TCOMP-365,TSPE-516}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-hy2ug5eq', '{TCOMP-298}', '{TCOMP-298,TSPE-516}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-mk28ufes', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-357,1SPE-356}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-357,TSPE-516,1SPE-356}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-nyd3pgah', '{TCOMP-294,TCOMP-307,TCOMP-302}', '{TCOMP-294,TCOMP-307,TCOMP-302,TSPE-516,TSPE-616}', '{loi-geometrique,probabilites-conditionnelles}', '{loi-geometrique,probabilites-conditionnelles}'),
-- 	('loi-geometrique-pe3uyjvg', '{TCOMP-368,TCOMP-367}', '{TCOMP-368,TCOMP-367,TSPE-516,TSPE-618}', '{loi-geometrique,loi-binomiale}', '{loi-geometrique,loi-binomiale}'),
-- 	('loi-geometrique-uvzqgszm', '{TCOMP-293,TCOMP-364,TCOMP-303}', '{TCOMP-293,TCOMP-364,TCOMP-303,TSPE-516,TSPE-506}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-vj23a5cr', '{TCOMP-298,TCOMP-366,TCOMP-210}', '{TCOMP-298,TCOMP-366,TCOMP-210,TSPE-516,TSPE-383}', '{loi-geometrique}', '{loi-geometrique}'),
-- 	('loi-geometrique-yqzab22q', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-367,TCOMP-291,TCOMP-297}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-367,TCOMP-291,TCOMP-297,TSPE-516,TSPE-618,TSPE-522,TSPE-619}', '{loi-geometrique,loi-binomiale}', '{loi-geometrique,loi-binomiale}'),
-- 	('loi-binomiale-2gbw7s2y', '{1SPE-343,1SPE-426,1SPE-339,1SPE-355,1SPE-354}', '{TCOMP-287,TCOMP-360,TCOMP-303,TSPE-503,TSPE-506,TSPE-501}', '{probabilites-conditionnelles,variables-aleatoires}', '{loi-binomiale,variables-aleatoires}'),
-- 	('loi-binomiale-tq2vwx8r', '{1SPE-426,1SPE-339}', '{TCOMP-287,TCOMP-303,TSPE-503,TSPE-501}', '{probabilites-conditionnelles}', '{loi-binomiale}');
--
-- create temp table _rb_textes (slug text, chemin text[], avant text, apres text);
-- insert into _rb_textes (slug, chemin, avant, apres) values
-- 	('loi-binomiale-2gbw7s2y', '{0,statement_md}', 'représente ces trois épreuves.', 'représente ce schéma de Bernoulli.'),
-- 	('loi-binomiale-2gbw7s2y', '{0,solution_md}', 'On répète', 'Dans un schéma de Bernoulli, on répète'),
-- 	('loi-binomiale-2gbw7s2y', '{0,translations,en,statement_md}', 'representing these three trials.', 'representing this Bernoulli process.'),
-- 	('loi-binomiale-2gbw7s2y', '{0,translations,en,solution_md}', 'The same', 'In a Bernoulli process, the same'),
-- 	('loi-binomiale-tq2vwx8r', '{0,solution_md}', 'Dans l''arbre d''une répétition d''épreuves de Bernoulli identiques et indépendantes,', 'Dans l''arbre d''un schéma de Bernoulli,'),
-- 	('loi-binomiale-tq2vwx8r', '{0,translations,en,solution_md}', 'In the tree of repeated, identical and independent Bernoulli trials,', 'In the tree of a Bernoulli process,');
--
-- -- ---- 1. Gardes : classement, titre et textes tels qu'au releve, sinon tout s'arrete -----------
-- do $garde$
-- declare v_liste text;
-- begin
-- 	select string_agg(c.code, ', ') into v_liste
-- 	  from (select distinct unnest(points) as code from _rb_exercices) c
-- 	 where not exists (select 1 from public.curriculum_points p
-- 		 where p.code = c.code and p.archived_at is null and p.node_id is not null);
-- 	if v_liste is not null then
-- 		raise exception 'points introuvables, archives ou sans noeud : %', v_liste;
-- 	end if;
--
-- 	select string_agg(c.slug, ', ') into v_liste
-- 	  from _rb_exercices c join public.exercises e on e.slug = c.slug
-- 	 where array(select p.code from public.exercise_curriculum_points x join public.curriculum_points p on p.id = x.point_id
-- 	              where x.exercise_id = e.id order by p.code collate "C")
-- 	       is distinct from array(select u from unnest(c.avant) u order by u collate "C")
-- 	    or array(select t.key from public.exercise_theme_links l join public.exercise_themes t on t.id = l.theme_id
-- 	              where l.exercise_id = e.id order by t.key collate "C")
-- 	       is distinct from array(select u from unnest(c.themes_avant) u order by u collate "C")
-- 	    or exists (select 1 from public.exercise_classifications k
-- 	                where k.exercise_id = e.id and k.node_id not in (
-- 	                  select p.node_id from public.curriculum_points p where p.code = any (c.avant) and p.node_id is not null));
-- 	if v_liste is not null then
-- 		raise exception 'classement retouche depuis le releve : %', v_liste;
-- 	end if;
--
-- 	select string_agg(c.slug, ', ') into v_liste
-- 	  from _rb_textes c
-- 	  join public.exercises e on e.slug = c.slug
-- 	  join public.exercise_versions v on v.exercise_id = e.id and v.number = 1
-- 	 where length(v.variations #>> c.chemin) - length(replace(v.variations #>> c.chemin, c.avant, ''))
-- 	       is distinct from length(c.avant);
-- 	if v_liste is not null then
-- 		raise exception 'texte retouche depuis le releve : %', v_liste;
-- 	end if;
--
-- 	if exists (select 1 from public.exercises where slug = 'loi-binomiale-2gbw7s2y' and title <> 'Arbre de trois épreuves de Bernoulli') then
-- 		raise exception 'titre retouche depuis le releve : loi-binomiale-2gbw7s2y';
-- 	end if;
-- end $garde$;
--
-- -- ---- 2. Points, noeuds et themes ---------------------------------------------------------------
-- -- Tous les noeuds de ces exercices viennent de leurs points : on les refait avec les nouveaux.
-- delete from public.exercise_curriculum_points x using public.exercises e, _rb_exercices c
--  where e.slug = c.slug and x.exercise_id = e.id;
-- delete from public.exercise_classifications x using public.exercises e, _rb_exercices c
--  where e.slug = c.slug and x.exercise_id = e.id;
-- delete from public.exercise_theme_links x using public.exercises e, _rb_exercices c
--  where e.slug = c.slug and x.exercise_id = e.id;
--
-- with voulus as (
-- 	select e.id as exercise_id, p.node_id, min(u.rang) as rang
-- 	  from _rb_exercices c
-- 	  join public.exercises e on e.slug = c.slug
-- 	 cross join lateral unnest(c.points) with ordinality as u(code, rang)
-- 	  join public.curriculum_points p on p.code = u.code
-- 	 group by e.id, p.node_id
-- ), ranges as (
-- 	-- Une notion dont une sous-notion est posee ne s'ajoute pas.
-- 	select v.*, row_number() over (partition by v.exercise_id order by v.rang) as n from voulus v
-- 	 where not exists (select 1 from voulus x join public.classification_nodes n on n.id = x.node_id
-- 		 where x.exercise_id = v.exercise_id and n.parent_id = v.node_id)
-- )
-- insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
-- select exercise_id, node_id, n = 1, n - 1 from ranges;
--
-- insert into public.exercise_curriculum_points (exercise_id, point_id)
-- select e.id, p.id from _rb_exercices c
--   join public.exercises e on e.slug = c.slug
--   join public.curriculum_points p on p.code = any (c.points);
--
-- insert into public.exercise_theme_links (exercise_id, theme_id)
-- select e.id, t.id from _rb_exercices c
--   join public.exercises e on e.slug = c.slug
--   join public.exercise_themes t on t.key = any (c.themes);
--
-- -- ---- 3. Textes, titre et tag -------------------------------------------------------------------
-- do $textes$
-- declare c record;
-- begin
-- 	for c in select * from _rb_textes loop
-- 		update public.exercise_versions v
-- 		   set variations = jsonb_set(v.variations, c.chemin, to_jsonb(replace(v.variations #>> c.chemin, c.avant, c.apres)))
-- 		  from public.exercises e
-- 		 where e.id = v.exercise_id and e.slug = c.slug and v.number = 1;
-- 	end loop;
-- end $textes$;
--
-- update public.exercises set title = 'Arbre d''un schéma de Bernoulli' where slug = 'loi-binomiale-2gbw7s2y';
--
-- delete from public.resource_tags r
--  using public.exercises e, public.tags t
--  where r.resource_kind = 'exercise' and r.resource_id = e.id and r.tag_id = t.id
--    and e.slug = 'continuite-fghns62g' and t.slug = 'python';
--
-- -- ---- 4. Verification ---------------------------------------------------------------------------
-- do $check$
-- declare v_liste text;
-- begin
-- 	select string_agg(c.slug, ', ') into v_liste
-- 	  from _rb_exercices c join public.exercises e on e.slug = c.slug
-- 	  join public.exercise_levels l on l.exercise_id = e.id
-- 	 where cardinality(l.computed_grades) = 0 or l.basis is distinct from 'points'
-- 	    or (select count(*) from public.exercise_curriculum_points p where p.exercise_id = e.id) <> cardinality(c.points)
-- 	    or (select count(*) from public.exercise_theme_links t where t.exercise_id = e.id) <> cardinality(c.themes);
-- 	if v_liste is not null then
-- 		raise exception 'classement incomplet : %', v_liste;
-- 	end if;
-- end $check$;
--
-- drop table _rb_exercices, _rb_textes;
-- ROLLBACK:END

create temp table _rp_exercices (
	slug text primary key, avant text[] not null, points text[] not null, themes_avant text[] not null, themes text[] not null
);
insert into _rp_exercices (slug, avant, points, themes_avant, themes) values
	('loi-geometrique-2suf8cmc', '{TCOMP-368,TCOMP-365,TCOMP-298,TCOMP-301,TCOMP-239,TSPE-516,TSPE-596}', '{TCOMP-368,TCOMP-365,TCOMP-298,TCOMP-301,TCOMP-239}', '{loi-geometrique,logarithme}', '{loi-geometrique,logarithme}'),
	('loi-geometrique-46mz83rm', '{TCOMP-301,TCOMP-302,TSPE-516,TSPE-616}', '{TCOMP-301,TCOMP-302}', '{loi-geometrique,probabilites-conditionnelles}', '{loi-geometrique,probabilites-conditionnelles}'),
	('loi-geometrique-5tnkn4s2', '{TCOMP-365,TCOMP-368,TSPE-516}', '{TCOMP-365,TCOMP-368}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-bbcg66ab', '{TCOMP-298,TCOMP-239,TCOMP-365,TSPE-516,TSPE-596}', '{TCOMP-298,TCOMP-239,TCOMP-365}', '{loi-geometrique,logarithme}', '{loi-geometrique,logarithme}'),
	('loi-geometrique-bf8mfrm8', '{TCOMP-368,TCOMP-298,TCOMP-301,TCOMP-302,TCOMP-365,TSPE-516,TSPE-616}', '{TCOMP-368,TCOMP-298,TCOMP-301,TCOMP-302,TCOMP-365}', '{loi-geometrique,probabilites-conditionnelles}', '{loi-geometrique,probabilites-conditionnelles}'),
	('loi-geometrique-bja33fsy', '{TCOMP-298,TSPE-516}', '{TCOMP-298}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-d2qc6bwx', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TCOMP-239,TSPE-516,TSPE-526,TSPE-596}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TCOMP-239}', '{loi-geometrique,logarithme}', '{loi-geometrique,logarithme}'),
	('loi-geometrique-dq8ru3g9', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TSPE-516,TSPE-526}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300}', '{loi-geometrique,variables-aleatoires}', '{loi-geometrique,variables-aleatoires}'),
	('loi-geometrique-en6ttg74', '{TCOMP-298,TCOMP-365,TSPE-516}', '{TCOMP-298,TCOMP-365}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-hy2ug5eq', '{TCOMP-298,TSPE-516}', '{TCOMP-298}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-mk28ufes', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-357,TSPE-516,1SPE-356}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-357,1SPE-356}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-nyd3pgah', '{TCOMP-294,TCOMP-307,TCOMP-302,TSPE-516,TSPE-616}', '{TCOMP-294,TCOMP-307,TCOMP-302}', '{loi-geometrique,probabilites-conditionnelles}', '{loi-geometrique,probabilites-conditionnelles}'),
	('loi-geometrique-pe3uyjvg', '{TCOMP-368,TCOMP-367,TSPE-516,TSPE-618}', '{TCOMP-368,TCOMP-367}', '{loi-geometrique,loi-binomiale}', '{loi-geometrique,loi-binomiale}'),
	('loi-geometrique-uvzqgszm', '{TCOMP-293,TCOMP-364,TCOMP-303,TSPE-516,TSPE-506}', '{TCOMP-293,TCOMP-364,TCOMP-303}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-vj23a5cr', '{TCOMP-298,TCOMP-366,TCOMP-210,TSPE-516,TSPE-383}', '{TCOMP-298,TCOMP-366,TCOMP-210}', '{loi-geometrique}', '{loi-geometrique}'),
	('loi-geometrique-yqzab22q', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-367,TCOMP-291,TCOMP-297,TSPE-516,TSPE-618,TSPE-522,TSPE-619}', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-367,TCOMP-291,TCOMP-297}', '{loi-geometrique,loi-binomiale}', '{loi-geometrique,loi-binomiale}'),
	('loi-binomiale-2gbw7s2y', '{TCOMP-287,TCOMP-360,TCOMP-303,TSPE-503,TSPE-506,TSPE-501}', '{1SPE-343,1SPE-426,1SPE-339,1SPE-355,1SPE-354}', '{loi-binomiale,variables-aleatoires}', '{probabilites-conditionnelles,variables-aleatoires}'),
	('loi-binomiale-tq2vwx8r', '{TCOMP-287,TCOMP-303,TSPE-503,TSPE-501}', '{1SPE-426,1SPE-339}', '{loi-binomiale}', '{probabilites-conditionnelles}');

create temp table _rp_textes (slug text, chemin text[], avant text, apres text);
insert into _rp_textes (slug, chemin, avant, apres) values
	('loi-binomiale-2gbw7s2y', '{0,statement_md}', 'représente ce schéma de Bernoulli.', 'représente ces trois épreuves.'),
	('loi-binomiale-2gbw7s2y', '{0,solution_md}', 'Dans un schéma de Bernoulli, on répète', 'On répète'),
	('loi-binomiale-2gbw7s2y', '{0,translations,en,statement_md}', 'representing this Bernoulli process.', 'representing these three trials.'),
	('loi-binomiale-2gbw7s2y', '{0,translations,en,solution_md}', 'In a Bernoulli process, the same', 'The same'),
	('loi-binomiale-tq2vwx8r', '{0,solution_md}', 'Dans l''arbre d''un schéma de Bernoulli,', 'Dans l''arbre d''une répétition d''épreuves de Bernoulli identiques et indépendantes,'),
	('loi-binomiale-tq2vwx8r', '{0,translations,en,solution_md}', 'In the tree of a Bernoulli process,', 'In the tree of repeated, identical and independent Bernoulli trials,');

-- ---- 1. Gardes : classement, titre et textes tels qu'au releve, sinon tout s'arrete -----------
do $garde$
declare v_liste text;
begin
	select string_agg(c.code, ', ') into v_liste
	  from (select distinct unnest(points) as code from _rp_exercices) c
	 where not exists (select 1 from public.curriculum_points p
		 where p.code = c.code and p.archived_at is null and p.node_id is not null);
	if v_liste is not null then
		raise exception 'points introuvables, archives ou sans noeud : %', v_liste;
	end if;

	select string_agg(c.slug, ', ') into v_liste
	  from _rp_exercices c join public.exercises e on e.slug = c.slug
	 where array(select p.code from public.exercise_curriculum_points x join public.curriculum_points p on p.id = x.point_id
	              where x.exercise_id = e.id order by p.code collate "C")
	       is distinct from array(select u from unnest(c.avant) u order by u collate "C")
	    or array(select t.key from public.exercise_theme_links l join public.exercise_themes t on t.id = l.theme_id
	              where l.exercise_id = e.id order by t.key collate "C")
	       is distinct from array(select u from unnest(c.themes_avant) u order by u collate "C")
	    or exists (select 1 from public.exercise_classifications k
	                where k.exercise_id = e.id and k.node_id not in (
	                  select p.node_id from public.curriculum_points p where p.code = any (c.avant) and p.node_id is not null));
	if v_liste is not null then
		raise exception 'classement retouche depuis le releve : %', v_liste;
	end if;

	select string_agg(c.slug, ', ') into v_liste
	  from _rp_textes c
	  join public.exercises e on e.slug = c.slug
	  join public.exercise_versions v on v.exercise_id = e.id and v.number = 1
	 where length(v.variations #>> c.chemin) - length(replace(v.variations #>> c.chemin, c.avant, ''))
	       is distinct from length(c.avant);
	if v_liste is not null then
		raise exception 'texte retouche depuis le releve : %', v_liste;
	end if;

	if exists (select 1 from public.exercises where slug = 'loi-binomiale-2gbw7s2y' and title <> 'Arbre d''un schéma de Bernoulli') then
		raise exception 'titre retouche depuis le releve : loi-binomiale-2gbw7s2y';
	end if;
end $garde$;

-- ---- 2. Points, noeuds et themes ---------------------------------------------------------------
-- Tous les noeuds de ces exercices viennent de leurs points : on les refait avec les nouveaux.
delete from public.exercise_curriculum_points x using public.exercises e, _rp_exercices c
 where e.slug = c.slug and x.exercise_id = e.id;
delete from public.exercise_classifications x using public.exercises e, _rp_exercices c
 where e.slug = c.slug and x.exercise_id = e.id;
delete from public.exercise_theme_links x using public.exercises e, _rp_exercices c
 where e.slug = c.slug and x.exercise_id = e.id;

with voulus as (
	select e.id as exercise_id, p.node_id, min(u.rang) as rang
	  from _rp_exercices c
	  join public.exercises e on e.slug = c.slug
	 cross join lateral unnest(c.points) with ordinality as u(code, rang)
	  join public.curriculum_points p on p.code = u.code
	 group by e.id, p.node_id
), ranges as (
	-- Une notion dont une sous-notion est posee ne s'ajoute pas.
	select v.*, row_number() over (partition by v.exercise_id order by v.rang) as n from voulus v
	 where not exists (select 1 from voulus x join public.classification_nodes n on n.id = x.node_id
		 where x.exercise_id = v.exercise_id and n.parent_id = v.node_id)
)
insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
select exercise_id, node_id, n = 1, n - 1 from ranges;

insert into public.exercise_curriculum_points (exercise_id, point_id)
select e.id, p.id from _rp_exercices c
  join public.exercises e on e.slug = c.slug
  join public.curriculum_points p on p.code = any (c.points);

insert into public.exercise_theme_links (exercise_id, theme_id)
select e.id, t.id from _rp_exercices c
  join public.exercises e on e.slug = c.slug
  join public.exercise_themes t on t.key = any (c.themes);

-- ---- 3. Textes, titre et tag -------------------------------------------------------------------
do $textes$
declare c record;
begin
	for c in select * from _rp_textes loop
		update public.exercise_versions v
		   set variations = jsonb_set(v.variations, c.chemin, to_jsonb(replace(v.variations #>> c.chemin, c.avant, c.apres)))
		  from public.exercises e
		 where e.id = v.exercise_id and e.slug = c.slug and v.number = 1;
	end loop;
end $textes$;

update public.exercises set title = 'Arbre de trois épreuves de Bernoulli' where slug = 'loi-binomiale-2gbw7s2y';

insert into public.resource_tags (resource_kind, resource_id, tag_id)
select 'exercise', e.id, t.id
  from public.exercises e join public.tags t on t.slug = 'python'
 where e.slug = 'continuite-fghns62g'
on conflict do nothing;

-- ---- 4. Verification ---------------------------------------------------------------------------
do $check$
declare v_liste text;
begin
	select string_agg(c.slug, ', ') into v_liste
	  from _rp_exercices c join public.exercises e on e.slug = c.slug
	  join public.exercise_levels l on l.exercise_id = e.id
	 where cardinality(l.computed_grades) = 0 or l.basis is distinct from 'points'
	    or (select count(*) from public.exercise_curriculum_points p where p.exercise_id = e.id) <> cardinality(c.points)
	    or (select count(*) from public.exercise_theme_links t where t.exercise_id = e.id) <> cardinality(c.themes);
	if v_liste is not null then
		raise exception 'classement incomplet : %', v_liste;
	end if;
end $check$;

drop table _rp_exercices, _rp_textes;
