-- ============================================================================
-- Neuf énoncés d'exercices corrigés (annales-bac, écarts des lots 7c et 7d)
-- ============================================================================
--
-- Accord de David le 2026-12-23. Défauts vus à l'écran, au format iPhone :
-- 1. somme de `calcul-2hk6cbfu` commencée à k = 0 alors qu'on divise par k (énoncé et correction) ;
-- 2. renvoi à la « question 2) » au lieu de 1) b) dans `variables-aleatoires-sqxjsphx` ;
-- 3. ligne trop large sur téléphone dans `geometrie-vfujj8dm` ;
-- 4. « ## » affiché à la fin de deux énoncés ; quatre fautes de langue ou d'espace.
-- Chaque texte est corrigé dans toutes ses langues.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Personne : aucune règle ne
-- change, seuls des mots d'un énoncé ou d'une correction existante sont remplacés. Aucune donnée d'élève.
--
-- Un `slug` absent (base locale, CI) est ignoré. Un passage absent ou présent plusieurs fois : tout s'arrête.
-- Prouvée par tests/integration/exercices-enonces-corriges.test.ts.
--
-- Rollback (d'un seul envoi, entre `begin;` et `commit;`) : remet les passages d'avant.
-- ROLLBACK:BEGIN
-- create temp table _rb_enonces (slug text, champ text, avant text, apres text);
-- insert into _rb_enonces values
-- 	('calcul-2hk6cbfu', '{0,statement_md}', $t$\sum_{k=0}^{n} (-1)^{k+1}$t$,
-- 		$t$\sum_{k=1}^{n} (-1)^{k+1}$t$),
-- 	('calcul-2hk6cbfu', '{0,translations,en,statement_md}', $t$\sum_{k=0}^{n} (-1)^{k+1}$t$,
-- 		$t$\sum_{k=1}^{n} (-1)^{k+1}$t$),
-- 	('calcul-2hk6cbfu', '{0,solution_md}', $t$2. Le terme ~k=0~ n'a pas de sens, car on diviserait par ~0~ : la somme commence en fait à ~k=1~. La dérivée de$t$,
-- 		$t$2. La dérivée de$t$),
-- 	('calcul-2hk6cbfu', '{0,translations,en,solution_md}', $t$2. The term ~k=0~ makes no sense, because it would mean dividing by ~0~: the sum actually starts at ~k=1~. The derivative of$t$,
-- 		$t$2. The derivative of$t$),
-- 	('variables-aleatoires-sqxjsphx', '{0,statement_md}', $t$le résultat de la question 2)$t$,
-- 		$t$le résultat de la question 1) b)$t$),
-- 	('variables-aleatoires-sqxjsphx', '{0,translations,en,statement_md}', $t$the result of question 2)$t$,
-- 		$t$the result of question 1) b)$t$),
-- 	('variables-aleatoires-sqxjsphx', '{0,solution_md}', $t$le résultat de la question 2)$t$,
-- 		$t$le résultat de la question 1) b)$t$),
-- 	('variables-aleatoires-sqxjsphx', '{0,translations,en,solution_md}', $t$the result of question 2)$t$,
-- 		$t$the result of question 1) b)$t$),
-- 	('geometrie-vfujj8dm', '{0,statement_md}', $t$   $$B'\left(\dfrac{x_M + \sqrt{3}\,y_M}{4}\,;\dfrac{\sqrt{3}\,x_M + 3y_M}{4}\right) \text{ et }$$
--
--    $$A'\left(\dfrac{x_M - \sqrt{3}\,y_M + 18}{4}\,;\dfrac{-\sqrt{3}\,x_M + 3y_M + 6\sqrt{3}}{4}\right).$$$t$,
-- 		$t$   $$B'\left(\dfrac{x_M + \sqrt{3}\,y_M}{4}\,;\dfrac{\sqrt{3}\,x_M + 3y_M}{4}\right)$$
--
--    et que les coordonnées de $A'$ sont
--
--    $$x_{A'}=\dfrac{x_M - \sqrt{3}\,y_M + 18}{4}$$
--
--    $$y_{A'}=\dfrac{-\sqrt{3}\,x_M + 3y_M + 6\sqrt{3}}{4}.$$$t$),
-- 	('algebre-munwbz9t', '{0,statement_md}', $t$*presque isocèle*lorsque$t$,
-- 		$t$*presque isocèle* lorsque$t$),
-- 	('algebre-munwbz9t', '{0,translations,en,statement_md}', $t$*almost isosceles*when$t$,
-- 		$t$*almost isosceles* when$t$),
-- 	('fonctions-5m4hvrqh', '{0,statement_md}', $t$+2/{(x-2)^2}~
--
-- ##$t$,
-- 		$t$+2/{(x-2)^2}~$t$),
-- 	('fonctions-aawtnexm', '{0,statement_md}', $t$(e^{2x}+e^{-x})^2~
--
-- ##$t$,
-- 		$t$(e^{2x}+e^{-x})^2~$t$),
-- 	('fonctions-tfjsnp3d', '{0,statement_md}', $t$une primitives des$t$,
-- 		$t$une primitive des$t$),
-- 	('fonctions-76b52cqf', '{0,statement_md}', $t$les intégrale suivantes$t$,
-- 		$t$les intégrales suivantes$t$),
-- 	('fonctions-98hrspae', '{0,statement_md}', $t$un repère orthonormée$t$,
-- 		$t$un repère orthonormé$t$);
-- do $maj$
-- declare r record;
-- begin
-- 	for r in select * from _rb_enonces loop
-- 		update public.exercise_versions v
-- 		   set variations = jsonb_set(v.variations, r.champ::text[],
-- 			to_jsonb(replace(v.variations #>> r.champ::text[], r.apres, r.avant)))
-- 		  from public.exercises e
-- 		 where e.id = v.exercise_id and e.slug = r.slug and v.number = 1
-- 		   and position(r.avant in v.variations #>> r.champ::text[]) = 0;
-- 	end loop;
-- end
-- $maj$;
-- drop table _rb_enonces;
-- ROLLBACK:END

create temp table _enonces (slug text, champ text, avant text, apres text, primary key (slug, champ));
insert into _enonces values
	('calcul-2hk6cbfu', '{0,statement_md}', $t$\sum_{k=0}^{n} (-1)^{k+1}$t$,
		$t$\sum_{k=1}^{n} (-1)^{k+1}$t$),
	('calcul-2hk6cbfu', '{0,translations,en,statement_md}', $t$\sum_{k=0}^{n} (-1)^{k+1}$t$,
		$t$\sum_{k=1}^{n} (-1)^{k+1}$t$),
	('calcul-2hk6cbfu', '{0,solution_md}', $t$2. Le terme ~k=0~ n'a pas de sens, car on diviserait par ~0~ : la somme commence en fait à ~k=1~. La dérivée de$t$,
		$t$2. La dérivée de$t$),
	('calcul-2hk6cbfu', '{0,translations,en,solution_md}', $t$2. The term ~k=0~ makes no sense, because it would mean dividing by ~0~: the sum actually starts at ~k=1~. The derivative of$t$,
		$t$2. The derivative of$t$),
	('variables-aleatoires-sqxjsphx', '{0,statement_md}', $t$le résultat de la question 2)$t$,
		$t$le résultat de la question 1) b)$t$),
	('variables-aleatoires-sqxjsphx', '{0,translations,en,statement_md}', $t$the result of question 2)$t$,
		$t$the result of question 1) b)$t$),
	('variables-aleatoires-sqxjsphx', '{0,solution_md}', $t$le résultat de la question 2)$t$,
		$t$le résultat de la question 1) b)$t$),
	('variables-aleatoires-sqxjsphx', '{0,translations,en,solution_md}', $t$the result of question 2)$t$,
		$t$the result of question 1) b)$t$),
	('geometrie-vfujj8dm', '{0,statement_md}', $t$   $$B'\left(\dfrac{x_M + \sqrt{3}\,y_M}{4}\,;\dfrac{\sqrt{3}\,x_M + 3y_M}{4}\right) \text{ et }$$

   $$A'\left(\dfrac{x_M - \sqrt{3}\,y_M + 18}{4}\,;\dfrac{-\sqrt{3}\,x_M + 3y_M + 6\sqrt{3}}{4}\right).$$$t$,
		$t$   $$B'\left(\dfrac{x_M + \sqrt{3}\,y_M}{4}\,;\dfrac{\sqrt{3}\,x_M + 3y_M}{4}\right)$$

   et que les coordonnées de $A'$ sont

   $$x_{A'}=\dfrac{x_M - \sqrt{3}\,y_M + 18}{4}$$

   $$y_{A'}=\dfrac{-\sqrt{3}\,x_M + 3y_M + 6\sqrt{3}}{4}.$$$t$),
	('algebre-munwbz9t', '{0,statement_md}', $t$*presque isocèle*lorsque$t$,
		$t$*presque isocèle* lorsque$t$),
	('algebre-munwbz9t', '{0,translations,en,statement_md}', $t$*almost isosceles*when$t$,
		$t$*almost isosceles* when$t$),
	('fonctions-5m4hvrqh', '{0,statement_md}', $t$+2/{(x-2)^2}~

##$t$,
		$t$+2/{(x-2)^2}~$t$),
	('fonctions-aawtnexm', '{0,statement_md}', $t$(e^{2x}+e^{-x})^2~

##$t$,
		$t$(e^{2x}+e^{-x})^2~$t$),
	('fonctions-tfjsnp3d', '{0,statement_md}', $t$une primitives des$t$,
		$t$une primitive des$t$),
	('fonctions-76b52cqf', '{0,statement_md}', $t$les intégrale suivantes$t$,
		$t$les intégrales suivantes$t$),
	('fonctions-98hrspae', '{0,statement_md}', $t$un repère orthonormée$t$,
		$t$un repère orthonormé$t$);

do $check$
declare v_liste text;
begin
	select string_agg(t.slug || ' ' || t.champ, ', ') into v_liste
	  from _enonces t join public.exercises e on e.slug = t.slug
	  left join public.exercise_versions v on v.exercise_id = e.id and v.number = 1
	 where coalesce(array_length(string_to_array(v.variations #>> t.champ::text[], t.avant), 1), 0) <> 2;
	if v_liste is not null then raise exception 'textes changes depuis le releve : %', v_liste; end if;
end
$check$;

do $maj$
declare r record;
begin
	for r in select * from _enonces loop
		update public.exercise_versions v
		   set variations = jsonb_set(v.variations, r.champ::text[],
			to_jsonb(replace(v.variations #>> r.champ::text[], r.avant, r.apres)))
		  from public.exercises e
		 where e.id = v.exercise_id and e.slug = r.slug and v.number = 1
		   and position(r.avant in v.variations #>> r.champ::text[]) > 0;
	end loop;
end
$maj$;

drop table _enonces;
