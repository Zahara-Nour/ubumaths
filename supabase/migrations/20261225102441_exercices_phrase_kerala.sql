-- ============================================================================
-- « Approcher le sinus par un polynôme » : la phrase sur l'école du Kerala, précisée
-- ============================================================================
--
-- Les sommes sont attribuées à Madhava (vers 1400), plus de deux siècles avant Newton. Énoncé français et
-- anglais. Accord de David le 2026-12-25. Sources dans docs/archive/wip/classiques-1spe-trigonometrie-progress.md.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Personne : aucune règle ne
-- change, seule une phrase d'énoncé est remplacée. Aucune donnée d'élève.
--
-- Un `slug` absent (base locale, CI) est ignoré. Un texte changé depuis le relevé : tout s'arrête.
-- Prouvée par tests/integration/exercices-phrase-kerala.test.ts.
--
-- Rollback (d'un seul envoi, entre `begin;` et `commit;`).
-- ROLLBACK:BEGIN
-- create temp table _phrases (champ text primary key, avant text, apres text);
-- insert into _phrases values
-- 	('{0,statement_md}',
-- 	 'connaissait déjà ces sommes avant les mathématiciens européens.',
-- 	 'connaissait déjà ces sommes, attribuées à Madhava (vers 1400), plus de deux siècles avant Newton.'),
-- 	('{0,translations,en,statement_md}',
-- 	 'already knew these sums before European mathematicians.',
-- 	 'already knew these sums, attributed to Madhava (around 1400), more than two centuries before Newton.');
-- do $maj$
-- declare r record;
-- begin
-- 	for r in select * from _phrases loop
-- 		update public.exercise_versions v
-- 		   set variations = jsonb_set(v.variations, r.champ::text[],
-- 			to_jsonb(replace(v.variations #>> r.champ::text[], r.apres, r.avant)))
-- 		  from public.exercises e
-- 		 where e.id = v.exercise_id and e.slug = 'approcher-le-sinus-par-un-polynome-smyfvwy4' and v.number = 1
-- 		   and v.variations #>> r.champ::text[] is not null;
-- 	end loop;
-- end
-- $maj$;
-- drop table _phrases;
-- ROLLBACK:END

create temp table _phrases (champ text primary key, avant text, apres text);
insert into _phrases values
	('{0,statement_md}',
	 'connaissait déjà ces sommes avant les mathématiciens européens.',
	 'connaissait déjà ces sommes, attribuées à Madhava (vers 1400), plus de deux siècles avant Newton.'),
	('{0,translations,en,statement_md}',
	 'already knew these sums before European mathematicians.',
	 'already knew these sums, attributed to Madhava (around 1400), more than two centuries before Newton.');

do $check$
declare v_liste text;
begin
	select string_agg(t.champ, ', ') into v_liste
	  from _phrases t join public.exercises e on e.slug = 'approcher-le-sinus-par-un-polynome-smyfvwy4'
	  left join public.exercise_versions v on v.exercise_id = e.id and v.number = 1
	 where coalesce(array_length(string_to_array(v.variations #>> t.champ::text[], t.avant), 1), 0) <> 2;
	if v_liste is not null then raise exception 'textes changes depuis le releve : %', v_liste; end if;
end
$check$;

do $maj$
declare r record;
begin
	for r in select * from _phrases loop
		update public.exercise_versions v
		   set variations = jsonb_set(v.variations, r.champ::text[],
			to_jsonb(replace(v.variations #>> r.champ::text[], r.avant, r.apres)))
		  from public.exercises e
		 where e.id = v.exercise_id and e.slug = 'approcher-le-sinus-par-un-polynome-smyfvwy4' and v.number = 1;
	end loop;
end
$maj$;

drop table _phrases;
