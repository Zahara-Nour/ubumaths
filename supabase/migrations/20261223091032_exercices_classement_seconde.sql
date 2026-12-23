-- ============================================================================
-- Classement des 93 exercices de 2nde et de 3e (ADR 0058, annales-bac, PR 7, lot 7b)
-- ============================================================================
--
-- Même méthode que le lot 7a (`20261223065731`) : pose, par exercice (désigné par son `slug`), ses
-- points du programme, ses thèmes et les nœuds de l'arbre qui lui manquent ; le format « Vrai ou
-- faux » de quatre exercices ; « possible aussi en 1re spé » pour les 8 séries d'automatismes
-- cochées 2nde ET 1re spé (un point de 1re spé les ôterait de la 2nde).
--
-- Un exercice dont tout le contenu se voit en 3e ne reçoit que des points de collège : son niveau
-- calculé devient 3e (7 exercices, liste dans docs/wip/annales-bac-progress.md).
-- Nœuds : le nœud d'un point est ajouté quand aucun nœud ne le couvre. Aucun nœud existant retiré.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Aucune règle ne change ; thèmes, nœuds et points se lisent quand on lit l'exercice
--   (validé par David, PR 2 et 4). Aucune donnée d'élève. Titres, énoncés, corrections, `slug`,
--   catégorie, `topic` et `grades` inchangés.
--
-- Les exercices n'existent qu'en production (une copie partielle en base locale) : un `slug` absent
-- est ignoré. Gardes : un exercice qui a déjà un point, un thème ou un « possible aussi en… », un
-- format changé à la main, un code ou un thème introuvable arrêtent tout.
--
-- Prouvée par tests/integration/exercices-classement-seconde.test.ts.
--
-- Rollback (tout le bloc d'un seul envoi, entre `begin;` et `commit;`) : retire TOUS les points et
-- thèmes de ces exercices et les nœuds absents du relevé, y compris ceux ajoutés depuis à la main.
-- Tardif : comparer d'abord les nœuds actuels à la liste (un nœud renommé n'y serait plus reconnu).
-- Après `db:migrate` : compter 93 exercices avec points ET thèmes (un `slug` absent passe en silence).
-- ROLLBACK:BEGIN
-- create temp table _rb_slugs as select unnest(array[
-- 	'algebre-47quwm6p', 'algebre-53uxqfck', 'algebre-5wneqx5n', 'algebre-6hp8zggm', 'algebre-8ebuzgj4',
-- 	'algebre-8hecuwhx', 'algebre-a4daahm8', 'algebre-auwazn7v', 'algebre-bw8t97ns', 'algebre-dd9rkjap',
-- 	'algebre-gtkruc9z', 'algebre-h3t6sd9m', 'algebre-k6vxn2sn', 'algebre-krppjatv', 'algebre-mp6edf35',
-- 	'algebre-mrtw776c', 'algebre-munwbz9t', 'algebre-ncamrvc8', 'algebre-patzg43c', 'algebre-rwb4wkdh',
-- 	'algebre-sbc3uxmt', 'algebre-tb72ap4c', 'algebre-wafe6fg6', 'algebre-wn2yy8vx', 'algebre-x3g99bb6',
-- 	'automatismes-5epdvw5r', 'automatismes-77hvgt8m', 'automatismes-bvxhh56n', 'automatismes-eega8ype', 'automatismes-eze24zrh',
-- 	'automatismes-mkbx6tts', 'automatismes-rtzpgmyb', 'automatismes-zrtzd67q', 'calcul-2dtgsfcp', 'calcul-3md2j4x4',
-- 	'calcul-7mpmn8s3', 'calcul-9s3pvhyw', 'calcul-mdrban9w', 'calcul-qc4uxbng', 'fonctions-4bx8gr7d',
-- 	'fonctions-vc2zgpd4', 'fonctions-7m54n94d', 'fonctions-59wvgthf', 'fonctions-6cgcfd8z', 'fonctions-8bvr3y9c',
-- 	'fonctions-8dwf3bfr', 'fonctions-8p9jkbcm', 'fonctions-but4b3h2', 'fonctions-cu6wwhjy', 'fonctions-gerq2hq3',
-- 	'fonctions-hcf7hhkp', 'fonctions-jearx9kb', 'fonctions-jqfhrjk5', 'fonctions-s3hxj3tg', 'fonctions-qekaqcfq',
-- 	'fonctions-rjw3kqhr', 'fonctions-x4ysk7gp', 'fonctions-affines-347shga2', 'fonctions-affines-4c9v66w7', 'fonctions-affines-9e2272sw',
-- 	'fonctions-affines-5784trte', 'fonctions-affines-669v54rd', 'fonctions-affines-8yr3eejg', 'fonctions-affines-94scke8p', 'fonctions-affines-9krvnzpa',
-- 	'fonctions-affines-ajtm6h6r', 'fonctions-affines-wead6aar', 'fonctions-affines-ma4jj39e', 'fonctions-affines-cqab5vb6', 'fonctions-affines-egr968aq',
-- 	'fonctions-affines-f5spp7kr', 'fonctions-affines-y6qn69qc', 'fonctions-affines-fd4us85z', 'fonctions-affines-fsmprk4p', 'fonctions-affines-g34tsw5a',
-- 	'fonctions-affines-j4m7uhp3', 'fonctions-affines-j6ytq77h', 'fonctions-affines-jcsjzyrb', 'fonctions-affines-k92w55n6', 'fonctions-affines-m5f5wdkh',
-- 	'fonctions-affines-n24f4vh3', 'fonctions-affines-n7ra3c2f', 'fonctions-affines-nhu9hwcv', 'fonctions-affines-pf3jngx7', 'fonctions-affines-xfbtdu66',
-- 	'fonctions-affines-pyq8d26m', 'fonctions-affines-tusnegep', 'fonctions-affines-qkfuef4f', 'fonctions-affines-su7vhgzh', 'fonctions-affines-vptgercv',
-- 	'fonctions-affines-vvzdyuzh', 'fonctions-affines-wqqkg37t', 'fonctions-affines-zkfpny8h'
-- ]) as slug;
-- create temp table _rb_avant (slug text, chemin text);
-- insert into _rb_avant (slug, chemin) values
-- 	('algebre-47quwm6p', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-47quwm6p', 'Logique › Raisonnements › contre-exemple'),
-- 	('algebre-53uxqfck', 'Nombres et calculs › Racines carrées : calculs › techniques de calcul'),
-- 	('algebre-5wneqx5n', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-6hp8zggm', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-6hp8zggm', 'Logique › Raisonnements › contre-exemple'),
-- 	('algebre-8ebuzgj4', 'Ensembles › Ensembles de nombres › intervalles'),
-- 	('algebre-8ebuzgj4', 'Géométrie › Géométrie repérée'),
-- 	('algebre-8hecuwhx', 'Ensembles › Ensembles de nombres › intervalles'),
-- 	('algebre-a4daahm8', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-a4daahm8', 'Logique › Raisonnements › par l''absurde'),
-- 	('algebre-auwazn7v', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-bw8t97ns', 'Algèbre › Inéquations : produit et quotient › tableau de signes'),
-- 	('algebre-bw8t97ns', 'Fonctions › Fonctions affines › variations et signe'),
-- 	('algebre-dd9rkjap', 'Ensembles › Ensembles de nombres › intervalles'),
-- 	('algebre-gtkruc9z', 'Ensembles › Ensembles de nombres › appartenance et inclusion'),
-- 	('algebre-h3t6sd9m', 'Fonctions › Fonction carré › variations'),
-- 	('algebre-k6vxn2sn', 'Algèbre › Calcul littéral › développement'),
-- 	('algebre-k6vxn2sn', 'Algèbre › Calcul littéral › identités remarquables'),
-- 	('algebre-krppjatv', 'Algèbre › Équations : produit et quotient › x² = a'),
-- 	('algebre-krppjatv', 'Fonctions › Fonction carré › x² = k, x² < k'),
-- 	('algebre-mp6edf35', 'Algèbre › Calcul littéral › factorisation'),
-- 	('algebre-mp6edf35', 'Algèbre › Calcul littéral › identités remarquables'),
-- 	('algebre-mrtw776c', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-munwbz9t', 'Algorithmique › Boucles › boucle bornée'),
-- 	('algebre-munwbz9t', 'Géométrie › Théorème de Pythagore › réciproque'),
-- 	('algebre-ncamrvc8', 'Algèbre › Calcul littéral › opposé d''une expression'),
-- 	('algebre-ncamrvc8', 'Algèbre › Calcul littéral › substitution'),
-- 	('algebre-patzg43c', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-rwb4wkdh', 'Algèbre › Équations : produit et quotient › produit nul'),
-- 	('algebre-rwb4wkdh', 'Algèbre › Équations : produit et quotient › x² = a'),
-- 	('algebre-sbc3uxmt', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-sbc3uxmt', 'Logique › Raisonnements › contre-exemple'),
-- 	('algebre-tb72ap4c', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-wafe6fg6', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-wn2yy8vx', 'Ensembles › Ensembles de nombres › intervalles'),
-- 	('algebre-x3g99bb6', 'Ensembles › Ensembles de nombres › ℕ, ℤ, 𝔻, ℚ, ℝ'),
-- 	('algebre-x3g99bb6', 'Logique › Raisonnements › contre-exemple'),
-- 	('calcul-2dtgsfcp', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('calcul-3md2j4x4', 'Algèbre › Inéquations : premier degré'),
-- 	('calcul-7mpmn8s3', 'Nombres et calculs › Racines carrées : calculs › techniques de calcul'),
-- 	('calcul-9s3pvhyw', 'Algèbre › Calcul littéral › factorisation'),
-- 	('calcul-9s3pvhyw', 'Nombres et calculs › Fractions : sens et écritures › simplification'),
-- 	('calcul-mdrban9w', 'Nombres et calculs › Entiers : priorités opératoires'),
-- 	('calcul-mdrban9w', 'Nombres et calculs › Fractions : calculs'),
-- 	('calcul-qc4uxbng', 'Nombres et calculs › Fractions : sens et écritures › simplification'),
-- 	('calcul-qc4uxbng', 'Nombres et calculs › Puissances : calculs'),
-- 	('fonctions-7m54n94d', 'Fonctions › Généralités sur les fonctions'),
-- 	('fonctions-59wvgthf', 'Fonctions › Généralités sur les fonctions › extremums'),
-- 	('fonctions-6cgcfd8z', 'Fonctions › Généralités sur les fonctions › variations'),
-- 	('fonctions-8bvr3y9c', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('fonctions-8dwf3bfr', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('fonctions-8p9jkbcm', 'Fonctions › Généralités sur les fonctions › équations et inéquations f(x) = k'),
-- 	('fonctions-but4b3h2', 'Fonctions › Généralités sur les fonctions › signe'),
-- 	('fonctions-cu6wwhjy', 'Fonctions › Généralités sur les fonctions › équations et inéquations f(x) = k'),
-- 	('fonctions-gerq2hq3', 'Fonctions › Fonctions affines › équations'),
-- 	('fonctions-gerq2hq3', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('fonctions-hcf7hhkp', 'Fonctions › Généralités sur les fonctions › appartenance à une courbe'),
-- 	('fonctions-jearx9kb', 'Algèbre › Équations : produit et quotient › produit nul'),
-- 	('fonctions-jearx9kb', 'Fonctions › Fonction carré › x² = k, x² < k'),
-- 	('fonctions-jearx9kb', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('fonctions-qekaqcfq', 'Algèbre › Calcul littéral › développement'),
-- 	('fonctions-qekaqcfq', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('fonctions-rjw3kqhr', 'Fonctions › Généralités sur les fonctions › ensemble de définition'),
-- 	('fonctions-rjw3kqhr', 'Fonctions › Généralités sur les fonctions › images et antécédents'),
-- 	('fonctions-x4ysk7gp', 'Fonctions › Généralités sur les fonctions › images et antécédents');
-- delete from public.exercise_curriculum_points c using public.exercises e, _rb_slugs s
--  where e.slug = s.slug and c.exercise_id = e.id;
-- delete from public.exercise_theme_links l using public.exercises e, _rb_slugs s
--  where e.slug = s.slug and l.exercise_id = e.id;
-- delete from public.exercise_classifications c using public.exercises e, _rb_slugs s
--  where e.slug = s.slug and c.exercise_id = e.id
--    and not exists (
-- 	select 1 from _rb_avant a
-- 	  join public.classification_nodes n on n.id = c.node_id
-- 	  left join public.classification_nodes p on p.id = n.parent_id
-- 	  left join public.classification_nodes g on g.id = p.parent_id
-- 	 where a.slug = s.slug and a.chemin = concat_ws(' › ', g.name, p.name, n.name));
-- update public.exercises set format = 'classic'
--  where slug in ('algebre-47quwm6p', 'algebre-6hp8zggm', 'algebre-ncamrvc8', 'algebre-sbc3uxmt');
-- update public.exercises set extra_grades = '{}' where slug in (
-- 	'automatismes-5epdvw5r', 'automatismes-77hvgt8m', 'automatismes-bvxhh56n', 'automatismes-eega8ype',
-- 	'automatismes-eze24zrh', 'automatismes-mkbx6tts', 'automatismes-rtzpgmyb', 'automatismes-zrtzd67q'
-- );
-- drop table _rb_slugs, _rb_avant;
-- ROLLBACK:END
-- ============================================================================

create temp table _cl_exercices (slug text primary key, points text[] not null, themes text[] not null);
insert into _cl_exercices (slug, points, themes) values
	('algebre-47quwm6p', '{2-247,2-235}', '{reels-intervalles,logique-raisonnement}'),
	('algebre-53uxqfck', '{2-271,2-261}', '{calcul-numerique}'),
	('algebre-5wneqx5n', '{2-249,2-250}', '{reels-intervalles}'),
	('algebre-6hp8zggm', '{2-212,2-235,2-247,2-248}', '{reels-intervalles,logique-raisonnement}'),
	('algebre-8ebuzgj4', '{2-324,2-266}', '{geometrie-plane,geometrie-avec-coordonnees,equations-inequations}'),
	('algebre-8hecuwhx', '{2-252}', '{reels-intervalles}'),
	('algebre-a4daahm8', '{2-217,2-248,2-422}', '{reels-intervalles,logique-raisonnement}'),
	('algebre-auwazn7v', '{2-247}', '{reels-intervalles}'),
	('algebre-bw8t97ns', '{2-328,2-268,2-476}', '{equations-inequations,fonctions-affines}'),
	('algebre-dd9rkjap', '{2-244,2-251,2-407}', '{reels-intervalles}'),
	('algebre-gtkruc9z', '{2-201,2-235,2-248,2-422}', '{reels-intervalles}'),
	('algebre-h3t6sd9m', '{2-355}', '{fonctions-reference}'),
	('algebre-k6vxn2sn', '{3-016,4-022}', '{calcul-litteral}'),
	('algebre-krppjatv', '{2-281,2-461,2-463}', '{equations-inequations,fonctions-reference}'),
	('algebre-mp6edf35', '{3-058}', '{calcul-litteral}'),
	('algebre-mrtw776c', '{2-235,2-272}', '{reels-intervalles,calcul-numerique}'),
	('algebre-munwbz9t', '{4-072,2-226}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-configurations}'),
	('algebre-ncamrvc8', '{2-215,3-011,5-036}', '{calcul-litteral,logique-raisonnement}'),
	('algebre-patzg43c', '{2-422}', '{reels-intervalles}'),
	('algebre-rwb4wkdh', '{2-281,2-267,3-058}', '{equations-inequations}'),
	('algebre-sbc3uxmt', '{2-212,2-215,2-235,2-248}', '{reels-intervalles,logique-raisonnement}'),
	('algebre-tb72ap4c', '{2-235,2-247,2-422}', '{reels-intervalles}'),
	('algebre-wafe6fg6', '{2-422}', '{reels-intervalles}'),
	('algebre-wn2yy8vx', '{2-244,2-409,2-424}', '{reels-intervalles,logique-raisonnement,equations-inequations}'),
	('algebre-x3g99bb6', '{2-212,2-215,2-422}', '{reels-intervalles,logique-raisonnement}'),
	('automatismes-5epdvw5r', '{5-086,2-376,4-009,2-501,2-500}', '{pourcentages-evolutions,probabilites-simples}'),
	('automatismes-77hvgt8m', '{2-276,5-025,4-013,2-260,2-270,2-501,2-502}', '{calcul-numerique}'),
	('automatismes-bvxhh56n', '{2-489,3-011,5-022,5-035,2-273,2-274,2-496}', '{calcul-litteral}'),
	('automatismes-eega8ype', '{2-279,2-429,2-281,2-464,2-269,2-431,2-266,2-280}', '{equations-inequations}'),
	('automatismes-eze24zrh', '{5-140,4-009,2-376,2-490}', '{pourcentages-evolutions}'),
	('automatismes-mkbx6tts', '{2-401,6-147,5-061,5-052,5-053,4-029,4-076,3-021}', '{geometrie-mesures,geometrie-plane,geometrie-espace}'),
	('automatismes-rtzpgmyb', '{2-427,2-277,5-025,2-260,6-150,5-129,6-159,4-052}', '{calcul-numerique}'),
	('automatismes-zrtzd67q', '{2-249,2-250,5-047,5-128,4-034,3-060,3-023,3-061}', '{geometrie-plane,geometrie-mesures,geometrie-configurations,reels-intervalles}'),
	('calcul-2dtgsfcp', '{3-040,2-271,2-272}', '{generalites-fonctions,calcul-numerique}'),
	('calcul-3md2j4x4', '{2-280,2-431}', '{equations-inequations}'),
	('calcul-7mpmn8s3', '{2-271,2-261}', '{calcul-numerique}'),
	('calcul-9s3pvhyw', '{2-272,2-262}', '{calcul-litteral}'),
	('calcul-mdrban9w', '{3-001,4-013,5-007,4-003}', '{calcul-numerique}'),
	('calcul-qc4uxbng', '{2-270,2-260,2-238}', '{calcul-numerique}'),
	('fonctions-4bx8gr7d', '{2-326,2-491,2-492,2-336,2-448,2-349,2-473,2-350}', '{generalites-fonctions}'),
	('fonctions-vc2zgpd4', '{2-326,2-491,2-492,2-336,2-448,2-349,2-473,2-350}', '{generalites-fonctions}'),
	('fonctions-7m54n94d', '{2-326,2-491,2-492,2-336,2-448,2-349,2-473,2-350}', '{generalites-fonctions}'),
	('fonctions-59wvgthf', '{2-346,2-350}', '{generalites-fonctions}'),
	('fonctions-6cgcfd8z', '{2-345,2-349,2-473,2-491}', '{generalites-fonctions}'),
	('fonctions-8bvr3y9c', '{2-491,2-492}', '{generalites-fonctions}'),
	('fonctions-8dwf3bfr', '{3-040,3-039}', '{generalites-fonctions}'),
	('fonctions-8p9jkbcm', '{2-336,2-338}', '{generalites-fonctions,equations-inequations}'),
	('fonctions-but4b3h2', '{2-336,2-448}', '{generalites-fonctions}'),
	('fonctions-cu6wwhjy', '{2-448,2-453}', '{generalites-fonctions,equations-inequations}'),
	('fonctions-gerq2hq3', '{2-455,3-040}', '{generalites-fonctions,fonctions-affines}'),
	('fonctions-hcf7hhkp', '{2-331,2-447,2-267}', '{generalites-fonctions}'),
	('fonctions-jearx9kb', '{2-461,2-464,2-267,3-040}', '{fonctions-reference,equations-inequations}'),
	('fonctions-jqfhrjk5', '{2-326,3-040,2-269}', '{generalites-fonctions,equations-inequations}'),
	('fonctions-s3hxj3tg', '{2-326,3-040,2-269}', '{generalites-fonctions,equations-inequations}'),
	('fonctions-qekaqcfq', '{4-060,4-081,3-040,2-281}', '{generalites-fonctions,equations-inequations}'),
	('fonctions-rjw3kqhr', '{2-326,3-040}', '{generalites-fonctions}'),
	('fonctions-x4ysk7gp', '{3-040,2-271,3-016,2-346}', '{generalites-fonctions,calcul-litteral}'),
	('fonctions-affines-347shga2', '{3-043,3-044,2-495,2-278,2-279,2-280}', '{fonctions-affines,equations-inequations}'),
	('fonctions-affines-4c9v66w7', '{2-348,2-347,3-044}', '{fonctions-affines}'),
	('fonctions-affines-9e2272sw', '{2-348,2-347,3-044}', '{fonctions-affines}'),
	('fonctions-affines-5784trte', '{2-474,2-495,2-338,2-453,2-279,2-280}', '{fonctions-affines,equations-inequations}'),
	('fonctions-affines-669v54rd', '{3-066,2-455}', '{fonctions-affines}'),
	('fonctions-affines-8yr3eejg', '{2-347,3-043,3-044}', '{fonctions-affines}'),
	('fonctions-affines-94scke8p', '{2-347,2-474,2-348,2-455,2-279}', '{fonctions-affines}'),
	('fonctions-affines-9krvnzpa', '{2-338,2-453,2-279,2-280}', '{fonctions-affines,equations-inequations}'),
	('fonctions-affines-ajtm6h6r', '{2-347,2-474,2-495,2-455,2-457,2-278}', '{fonctions-affines}'),
	('fonctions-affines-wead6aar', '{2-347,2-474,2-495,2-455,2-457,2-278}', '{fonctions-affines}'),
	('fonctions-affines-ma4jj39e', '{2-347,2-474,2-495,2-455,2-457,2-278}', '{fonctions-affines}'),
	('fonctions-affines-cqab5vb6', '{2-455,2-457}', '{fonctions-affines,equations-inequations}'),
	('fonctions-affines-egr968aq', '{3-066,2-316,2-447}', '{fonctions-affines}'),
	('fonctions-affines-f5spp7kr', '{2-347,2-474}', '{fonctions-affines}'),
	('fonctions-affines-y6qn69qc', '{2-347,2-474}', '{fonctions-affines}'),
	('fonctions-affines-fd4us85z', '{2-347,2-474}', '{fonctions-affines}'),
	('fonctions-affines-fsmprk4p', '{3-044,3-041,3-013,3-016}', '{fonctions-affines,calcul-litteral}'),
	('fonctions-affines-g34tsw5a', '{2-347,2-474,2-348,2-328,2-352}', '{fonctions-affines}'),
	('fonctions-affines-j4m7uhp3', '{2-357,2-348,2-347}', '{fonctions-affines,logique-raisonnement}'),
	('fonctions-affines-j6ytq77h', '{3-066}', '{fonctions-affines}'),
	('fonctions-affines-jcsjzyrb', '{3-045,3-067}', '{fonctions-affines}'),
	('fonctions-affines-k92w55n6', '{2-474,2-441,3-041}', '{fonctions-affines}'),
	('fonctions-affines-m5f5wdkh', '{2-348,2-473}', '{fonctions-affines}'),
	('fonctions-affines-n24f4vh3', '{2-347,2-474,2-348,2-328,2-455,2-457,2-338,2-279,2-316}', '{fonctions-affines}'),
	('fonctions-affines-n7ra3c2f', '{2-347,2-474,2-348,2-328,2-455,2-457,2-338,2-279,2-316}', '{fonctions-affines}'),
	('fonctions-affines-nhu9hwcv', '{2-347,2-474,2-348,2-495,2-455}', '{fonctions-affines}'),
	('fonctions-affines-pf3jngx7', '{2-474}', '{fonctions-affines}'),
	('fonctions-affines-xfbtdu66', '{2-347}', '{fonctions-affines}'),
	('fonctions-affines-pyq8d26m', '{3-066,2-455,2-316}', '{fonctions-affines}'),
	('fonctions-affines-tusnegep', '{3-066,2-455,2-316}', '{fonctions-affines}'),
	('fonctions-affines-qkfuef4f', '{2-328}', '{fonctions-affines}'),
	('fonctions-affines-su7vhgzh', '{2-331,2-447,2-455}', '{fonctions-affines}'),
	('fonctions-affines-vptgercv', '{2-266,2-280}', '{equations-inequations}'),
	('fonctions-affines-vvzdyuzh', '{2-348,2-347}', '{fonctions-affines}'),
	('fonctions-affines-wqqkg37t', '{3-044,3-041,2-347,2-474}', '{fonctions-affines}'),
	('fonctions-affines-zkfpny8h', '{2-377,2-378,3-043,3-041}', '{fonctions-affines,pourcentages-evolutions}');

-- ---- 1. Gardes -------------------------------------------------------------
do $garde$
declare v_liste text;
begin
	select string_agg(c.code, ', ') into v_liste
	  from (select distinct unnest(points) as code from _cl_exercices) c
	 where not exists (
		select 1 from public.curriculum_points p
		 where p.code = c.code and p.archived_at is null and p.node_id is not null);
	if v_liste is not null then
		raise exception 'points introuvables, archives ou sans noeud : %', v_liste;
	end if;

	select string_agg(t.cle, ', ') into v_liste
	  from (select distinct unnest(themes) as cle from _cl_exercices) t
	 where not exists (select 1 from public.exercise_themes x where x.key = t.cle and x.archived_at is null);
	if v_liste is not null then
		raise exception 'themes introuvables ou archives : %', v_liste;
	end if;

	select string_agg(e.slug, ', ') into v_liste
	  from _cl_exercices c join public.exercises e on e.slug = c.slug
	 where exists (select 1 from public.exercise_curriculum_points p where p.exercise_id = e.id)
	    or exists (select 1 from public.exercise_theme_links l where l.exercise_id = e.id);
	if v_liste is not null then
		raise exception 'exercices deja classes depuis le releve : %', v_liste;
	end if;

	select string_agg(e.slug, ', ') into v_liste
	  from _cl_exercices c join public.exercises e on e.slug = c.slug
	 where cardinality(e.extra_grades) > 0;
	if v_liste is not null then
		raise exception 'niveaux ajoutes a la main depuis le releve : %', v_liste;
	end if;

	select string_agg(slug, ', ') into v_liste from public.exercises
	 where slug in ('algebre-47quwm6p', 'algebre-6hp8zggm', 'algebre-ncamrvc8', 'algebre-sbc3uxmt')
	   and format <> 'classic';
	if v_liste is not null then
		raise exception 'formats changes a la main depuis le releve : %', v_liste;
	end if;
end $garde$;

-- ---- 2. Nœuds manquants, puis points et thèmes -----------------------------
with voulus as (
	select e.id as exercise_id, p.node_id, min(u.rang) as rang
	  from _cl_exercices c
	  join public.exercises e on e.slug = c.slug
	 cross join lateral unnest(c.points) with ordinality as u(code, rang)
	  join public.curriculum_points p on p.code = u.code
	 group by e.id, p.node_id
), poses as (
	select exercise_id, node_id from public.exercise_classifications
	union
	select exercise_id, node_id from voulus
), manquants as (
	-- Un nœud déjà posé, ou une notion dont une sous-notion est (ou sera) posée, ne s'ajoute pas.
	select v.* from voulus v
	 where not exists (
		select 1 from public.exercise_classifications c
		 where c.exercise_id = v.exercise_id and c.node_id = v.node_id)
	   and not exists (
		select 1 from poses x join public.classification_nodes n on n.id = x.node_id
		 where x.exercise_id = v.exercise_id and n.parent_id = v.node_id)
), avant as (
	select exercise_id, max(position) as derniere, bool_or(is_primary) as principal
	  from public.exercise_classifications group by exercise_id
), ranges as (
	select m.*, row_number() over (partition by m.exercise_id order by m.rang) as n from manquants m
)
insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
select r.exercise_id, r.node_id, r.n = 1 and not coalesce(a.principal, false), coalesce(a.derniere, -1) + r.n
  from ranges r left join avant a on a.exercise_id = r.exercise_id;

insert into public.exercise_curriculum_points (exercise_id, point_id)
select e.id, p.id
  from _cl_exercices c
  join public.exercises e on e.slug = c.slug
  join public.curriculum_points p on p.code = any (c.points);

insert into public.exercise_theme_links (exercise_id, theme_id)
select e.id, t.id
  from _cl_exercices c
  join public.exercises e on e.slug = c.slug
  join public.exercise_themes t on t.key = any (c.themes);

-- ---- 3. Format -------------------------------------------------------------
update public.exercises set format = 'true_false'
 where slug in ('algebre-47quwm6p', 'algebre-6hp8zggm', 'algebre-ncamrvc8', 'algebre-sbc3uxmt');

-- ---- 4. Automatismes : possibles aussi en 1re spé --------------------------
update public.exercises set extra_grades = '{1_SPE}' where slug in (
	'automatismes-5epdvw5r', 'automatismes-77hvgt8m', 'automatismes-bvxhh56n', 'automatismes-eega8ype',
	'automatismes-eze24zrh', 'automatismes-mkbx6tts', 'automatismes-rtzpgmyb', 'automatismes-zrtzd67q'
);

-- ---- 5. Vérifications ------------------------------------------------------
do $check$
declare v_liste text;
begin
	select string_agg(e.slug, ', ') into v_liste
	  from _cl_exercices c join public.exercises e on e.slug = c.slug
	  join public.exercise_levels l on l.exercise_id = e.id
	 where cardinality(l.computed_grades) = 0 or l.basis is distinct from 'points'
	    or (select count(*) from public.exercise_curriculum_points p where p.exercise_id = e.id)
	       <> cardinality(c.points)
	    or (select count(*) from public.exercise_theme_links t where t.exercise_id = e.id)
	       <> cardinality(c.themes);
	if v_liste is not null then
		raise exception 'classement incomplet : %', v_liste;
	end if;
end $check$;

drop table _cl_exercices;
