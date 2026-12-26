-- ============================================================================
-- Points de suspension de quatre exercices : \dots devient \cdots (écart V363)
-- ============================================================================
--
-- MathLive ne connaît pas \dots : l'élève voyait la commande en code brut sur fond rose. Les 15 sont dans
-- une somme (« +\dots+ »), donc \cdots, règle déjà appliquée aux modèles de questions le 2026-11-29.
-- Accord de David le 2026-12-24. Chaque texte est corrigé dans toutes ses langues.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Personne : aucune règle ne
-- change, seule une commande d'affichage est remplacée. Aucune donnée d'élève.
--
-- Un `slug` absent (base locale, CI) est ignoré. Un texte changé depuis le relevé : tout s'arrête.
-- Prouvée par tests/integration/exercices-points-de-suspension.test.ts.
--
-- Rollback (d'un seul envoi, entre `begin;` et `commit;`) ; aucun de ces textes ne portait \cdots avant.
-- ROLLBACK:BEGIN
-- create temp table _points (slug text, champ text, fois int, primary key (slug, champ));
-- insert into _points values
-- 	('automatismes-6zgdcjw7', '{0,solution_md}', 1),
-- 	('loi-geometrique-vj23a5cr', '{0,statement_md}', 2),
-- 	('loi-geometrique-vj23a5cr', '{0,solution_md}', 2),
-- 	('loi-geometrique-vj23a5cr', '{0,translations,en,statement_md}', 2),
-- 	('loi-geometrique-vj23a5cr', '{0,translations,en,solution_md}', 2),
-- 	('variables-aleatoires-85peyr4q', '{0,solution_md}', 1),
-- 	('variables-aleatoires-85peyr4q', '{0,translations,en,solution_md}', 1),
-- 	('variables-aleatoires-wbxd6cp3', '{0,solution_md}', 2),
-- 	('variables-aleatoires-wbxd6cp3', '{0,translations,en,solution_md}', 2);
-- do $maj$
-- declare r record;
-- begin
-- 	for r in select * from _points loop
-- 		update public.exercise_versions v
-- 		   set variations = jsonb_set(v.variations, r.champ::text[],
-- 			to_jsonb(replace(v.variations #>> r.champ::text[], '+\cdots+', '+\dots+')))
-- 		  from public.exercises e
-- 		 where e.id = v.exercise_id and e.slug = r.slug and v.number = 1
-- 		   and v.variations #>> r.champ::text[] is not null;
-- 	end loop;
-- end
-- $maj$;
-- drop table _points;
-- ROLLBACK:END

create temp table _points (slug text, champ text, fois int, primary key (slug, champ));
insert into _points values
	('automatismes-6zgdcjw7', '{0,solution_md}', 1),
	('loi-geometrique-vj23a5cr', '{0,statement_md}', 2),
	('loi-geometrique-vj23a5cr', '{0,solution_md}', 2),
	('loi-geometrique-vj23a5cr', '{0,translations,en,statement_md}', 2),
	('loi-geometrique-vj23a5cr', '{0,translations,en,solution_md}', 2),
	('variables-aleatoires-85peyr4q', '{0,solution_md}', 1),
	('variables-aleatoires-85peyr4q', '{0,translations,en,solution_md}', 1),
	('variables-aleatoires-wbxd6cp3', '{0,solution_md}', 2),
	('variables-aleatoires-wbxd6cp3', '{0,translations,en,solution_md}', 2);

do $check$
declare v_liste text;
begin
	select string_agg(t.slug || ' ' || t.champ, ', ') into v_liste
	  from _points t join public.exercises e on e.slug = t.slug
	  left join public.exercise_versions v on v.exercise_id = e.id and v.number = 1
	 where coalesce(array_length(string_to_array(v.variations #>> t.champ::text[], '+\dots+'), 1), 0) <> t.fois + 1
	    or position('\cdots' in v.variations #>> t.champ::text[]) > 0;
	if v_liste is not null then raise exception 'textes changes depuis le releve : %', v_liste; end if;
end
$check$;

do $maj$
declare r record;
begin
	for r in select * from _points loop
		update public.exercise_versions v
		   set variations = jsonb_set(v.variations, r.champ::text[],
			to_jsonb(replace(v.variations #>> r.champ::text[], '+\dots+', '+\cdots+')))
		  from public.exercises e
		 where e.id = v.exercise_id and e.slug = r.slug and v.number = 1;
	end loop;
end
$maj$;

drop table _points;
