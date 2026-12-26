-- ============================================================================
-- « Le pari du chevalier de Méré » : Méré « homme de lettres », et non « grand joueur »
-- ============================================================================
--
-- Le portrait de Méré en joueur est contesté (Bellhouse et Genest, Statistical Science 39(3), 2024).
-- Énoncés français et anglais, versions guidée et autonome. Accord de David le 2026-12-25.
-- Mêmes textes dans data/fiches/classiques-1spe-probabilites/classiques/ (md/ et en/).
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Personne : aucune règle ne
-- change, seuls quelques mots d'énoncé sont remplacés. Aucune donnée d'élève.
--
-- Un `slug` absent (base locale, CI) est ignoré. Un texte changé depuis le relevé : tout s'arrête.
-- Prouvée par tests/integration/exercices-phrase-mere.test.ts.
--
-- Rollback (d'un seul envoi, entre `begin;` et `commit;`).
-- ROLLBACK:BEGIN
-- create temp table _phrases (champ text primary key, avant text, apres text);
-- insert into _phrases values
-- 	('{0,statement_md}',
-- 	 'le chevalier de Méré, grand joueur, interroge',
-- 	 'le chevalier de Méré, homme de lettres, interroge'),
-- 	('{0,translations,en,statement_md}',
-- 	 'the Chevalier de Méré, a keen gambler, asks',
-- 	 'the Chevalier de Méré, a man of letters, asks'),
-- 	('{1,statement_md}',
-- 	 'le chevalier de Méré, grand joueur, interroge',
-- 	 'le chevalier de Méré, homme de lettres, interroge'),
-- 	('{1,translations,en,statement_md}',
-- 	 'the Chevalier de Méré, a keen gambler, asks',
-- 	 'the Chevalier de Méré, a man of letters, asks');
-- do $maj$
-- declare r record;
-- begin
-- 	for r in select * from _phrases loop
-- 		update public.exercise_versions v
-- 		   set variations = jsonb_set(v.variations, r.champ::text[],
-- 			to_jsonb(replace(v.variations #>> r.champ::text[], r.apres, r.avant)))
-- 		  from public.exercises e
-- 		 where e.id = v.exercise_id and e.slug = 'le-pari-du-chevalier-de-mere-s7mm6g2z' and v.number = 1
-- 		   and v.variations #>> r.champ::text[] is not null;
-- 	end loop;
-- end
-- $maj$;
-- drop table _phrases;
-- ROLLBACK:END

create temp table _phrases (champ text primary key, avant text, apres text);
insert into _phrases values
	('{0,statement_md}',
	 'le chevalier de Méré, grand joueur, interroge',
	 'le chevalier de Méré, homme de lettres, interroge'),
	('{0,translations,en,statement_md}',
	 'the Chevalier de Méré, a keen gambler, asks',
	 'the Chevalier de Méré, a man of letters, asks'),
	('{1,statement_md}',
	 'le chevalier de Méré, grand joueur, interroge',
	 'le chevalier de Méré, homme de lettres, interroge'),
	('{1,translations,en,statement_md}',
	 'the Chevalier de Méré, a keen gambler, asks',
	 'the Chevalier de Méré, a man of letters, asks');

do $check$
declare v_liste text;
begin
	select string_agg(t.champ, ', ') into v_liste
	  from _phrases t join public.exercises e on e.slug = 'le-pari-du-chevalier-de-mere-s7mm6g2z'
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
		 where e.id = v.exercise_id and e.slug = 'le-pari-du-chevalier-de-mere-s7mm6g2z' and v.number = 1;
	end loop;
end
$maj$;

drop table _phrases;
