-- ============================================================================
-- Classement des 98 exercices de Terminale (ADR 0058, annales-bac, PR 7, lot 7a)
-- ============================================================================
--
-- Pose, par exercice (désigné par son `slug`) : ses points du programme, ses thèmes et les nœuds
-- de l'arbre qui lui manquent ; le format « Vrai ou faux » de deux exercices ; le titre, le sujet
-- d'examen ou la source des 8 annales (réponses de David Q1 à Q4, journal docs/wip/annales-bac-progress.md).
--
-- Points (Q2) : ceux de TOUS les programmes qui couvrent tout l'exercice (Tle spé et Tle
-- complémentaires), plus un point de 1re spé quand une question entière en relève.
-- Nœuds : la règle en base veut chaque point sur un nœud de l'exercice ou sur la notion de ce nœud ;
-- le nœud du point est donc ajouté quand aucun nœud ne le couvre. Aucun nœud existant retiré.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Aucune règle ne change ; thèmes, nœuds et points se lisent quand on lit l'exercice
--   (validé par David, PR 2 et 4). Aucune donnée d'élève. Énoncés, corrections, `slug`, catégorie,
--   `topic` et `grades` inchangés.
--
-- Les exercices n'existent qu'en production (une copie partielle en base locale) : un `slug` absent
-- est ignoré. Gardes : un exercice qui a déjà un point ou un thème, un titre ou une source d'annale
-- retouchés depuis le relevé, un code, un thème ou un sujet introuvable arrêtent tout.
--
-- Prouvée par tests/integration/exercices-classement-terminale.test.ts.
--
-- Rollback (tout le bloc d'un seul envoi, entre `begin;` et `commit;`) : retire TOUS les points et
-- thèmes de ces exercices et les nœuds absents du relevé, y compris ceux ajoutés depuis à la main.
-- Tardif : comparer d'abord les nœuds actuels à la liste (un nœud renommé n'y serait plus reconnu).
-- Après `db:migrate` : compter 98 exercices avec points ET thèmes (un `slug` absent passe en silence).
-- ROLLBACK:BEGIN
-- create temp table _rb_slugs as select unnest(array[
-- 	'loi-binomiale-22t3gx3b', 'loi-binomiale-2d4w6wun', 'loi-binomiale-2gbw7s2y', 'loi-binomiale-2m8w7eqm', 'loi-binomiale-35pd8d3x',
-- 	'loi-binomiale-3xe7b6x9', 'loi-binomiale-4s79bc83', 'loi-binomiale-58k45yu7', 'loi-binomiale-5bzytwyv', 'loi-binomiale-9tjzv8su',
-- 	'loi-binomiale-bhr2tb3m', 'loi-binomiale-byqd7sz4', 'loi-binomiale-ffh9wegv', 'loi-binomiale-k7ajv6x8', 'loi-binomiale-krk768g3',
-- 	'loi-binomiale-ng4hvba9', 'loi-binomiale-pr6ycxbw', 'loi-binomiale-s6xy62sd', 'loi-binomiale-tq2vwx8r', 'loi-binomiale-ugra727z',
-- 	'loi-binomiale-uyvrqrvc', 'loi-binomiale-va67ukyk', 'loi-binomiale-y3fcyx3x', 'loi-geometrique-2suf8cmc', 'loi-geometrique-46mz83rm',
-- 	'loi-geometrique-5tnkn4s2', 'loi-geometrique-bbcg66ab', 'loi-geometrique-bf8mfrm8', 'loi-geometrique-bja33fsy', 'loi-geometrique-d2qc6bwx',
-- 	'loi-geometrique-dq8ru3g9', 'loi-geometrique-en6ttg74', 'loi-geometrique-hy2ug5eq', 'loi-geometrique-mk28ufes', 'loi-geometrique-nyd3pgah',
-- 	'loi-geometrique-pe3uyjvg', 'loi-geometrique-uvzqgszm', 'loi-geometrique-vj23a5cr', 'loi-geometrique-yqzab22q', 'continuite-2v6nqwg6',
-- 	'continuite-548ce358', 'continuite-55s9ebxb', 'continuite-6zy6meg4', 'continuite-745vn9hj', 'continuite-9dmd9xfw',
-- 	'continuite-akujxsnk', 'continuite-cbu3ebg6', 'continuite-deedz3qt', 'continuite-eczzcqyc', 'continuite-fghns62g',
-- 	'continuite-h79k4ktv', 'continuite-ha4tx7by', 'continuite-k7aaf2uh', 'continuite-kxf6uf39', 'continuite-uptnenjm',
-- 	'continuite-ykfbuh8p', 'continuite-z3vd9cas', 'convexite-462gmke4', 'convexite-6mzyvmbg', 'convexite-7tkyjdhu',
-- 	'convexite-968gcrxv', 'convexite-au3yq8cb', 'convexite-d298gu24', 'convexite-duvskp4x', 'convexite-ebepph54',
-- 	'convexite-fj237wck', 'convexite-hmt34es9', 'convexite-jdfk7tv7', 'convexite-kfbwyxdb', 'convexite-mverk8ks',
-- 	'convexite-szjmbajs', 'fonctions-5m4hvrqh', 'fonctions-6r4ujp37', 'fonctions-76b52cqf', 'fonctions-7arvph38',
-- 	'fonctions-98hrspae', 'fonctions-aawtnexm', 'fonctions-ccz4g2ee', 'fonctions-cdjmrrbn', 'fonctions-cmfdmm28',
-- 	'fonctions-dfp6qavp', 'fonctions-gr59tu9a', 'fonctions-kbuu57d8', 'fonctions-qsy9aecf', 'fonctions-tfjsnp3d',
-- 	'fonctions-tfv3pbkx', 'fonctions-vfny77mj', 'geometrie-vfujj8dm', 'inegalites-msadytda', 'suites-22j6ufa5',
-- 	'bac-2vufdae2', 'bac-4brapqpg', 'bac-bqsrzwav', 'bac-kjd4ypz6', 'bac-ry32qua5',
-- 	'bac-sgwsgy5r', 'fonctions-bepaa898', 'concours-general-accqmnrt'
-- ]) as slug;
-- create temp table _rb_avant (slug text, chemin text);
-- insert into _rb_avant (slug, chemin) values
-- 	('continuite-2v6nqwg6', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('continuite-745vn9hj', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('continuite-ha4tx7by', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('continuite-kxf6uf39', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('continuite-ykfbuh8p', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('continuite-548ce358', 'Fonctions › Continuité'),
-- 	('continuite-cbu3ebg6', 'Fonctions › Continuité'),
-- 	('continuite-h79k4ktv', 'Fonctions › Continuité'),
-- 	('continuite-55s9ebxb', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-6zy6meg4', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-akujxsnk', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-deedz3qt', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-k7aaf2uh', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-uptnenjm', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-z3vd9cas', 'Fonctions › Continuité › continuité en un point'),
-- 	('continuite-9dmd9xfw', 'Fonctions › Continuité › encadrement d''une solution'),
-- 	('continuite-eczzcqyc', 'Fonctions › Continuité › encadrement d''une solution'),
-- 	('continuite-fghns62g', 'Fonctions › Continuité › encadrement d''une solution'),
-- 	('convexite-462gmke4', 'Fonctions › Convexité › point d''inflexion'),
-- 	('convexite-6mzyvmbg', 'Fonctions › Convexité › point d''inflexion'),
-- 	('convexite-d298gu24', 'Fonctions › Convexité › point d''inflexion'),
-- 	('convexite-duvskp4x', 'Fonctions › Convexité › point d''inflexion'),
-- 	('convexite-ebepph54', 'Fonctions › Convexité › point d''inflexion'),
-- 	('convexite-hmt34es9', 'Fonctions › Convexité › point d''inflexion'),
-- 	('convexite-7tkyjdhu', 'Fonctions › Convexité › dérivée seconde'),
-- 	('convexite-968gcrxv', 'Fonctions › Convexité › dérivée seconde'),
-- 	('convexite-fj237wck', 'Fonctions › Convexité › dérivée seconde'),
-- 	('convexite-jdfk7tv7', 'Fonctions › Convexité › dérivée seconde'),
-- 	('convexite-kfbwyxdb', 'Fonctions › Convexité › dérivée seconde'),
-- 	('convexite-mverk8ks', 'Fonctions › Convexité › dérivée seconde'),
-- 	('convexite-au3yq8cb', 'Fonctions › Convexité'),
-- 	('convexite-szjmbajs', 'Fonctions › Convexité'),
-- 	('fonctions-5m4hvrqh', 'Équations différentielles › y′ = f › forme (v′∘u)×u′'),
-- 	('fonctions-7arvph38', 'Équations différentielles › y′ = f › forme (v′∘u)×u′'),
-- 	('fonctions-aawtnexm', 'Équations différentielles › y′ = f › forme (v′∘u)×u′'),
-- 	('fonctions-cdjmrrbn', 'Équations différentielles › y′ = f › forme (v′∘u)×u′'),
-- 	('fonctions-tfjsnp3d', 'Équations différentielles › y′ = f › forme (v′∘u)×u′'),
-- 	('fonctions-vfny77mj', 'Équations différentielles › y′ = f › forme (v′∘u)×u′'),
-- 	('fonctions-qsy9aecf', 'Équations différentielles › y′ = f › primitives des fonctions de référence'),
-- 	('fonctions-6r4ujp37', 'Intégration › Intégrale et aire › aire entre deux courbes'),
-- 	('fonctions-gr59tu9a', 'Intégration › Intégrale et aire › aire algébrique'),
-- 	('fonctions-76b52cqf', 'Intégration › Calcul d''intégrales › intégration par parties'),
-- 	('fonctions-dfp6qavp', 'Intégration › Calcul d''intégrales › intégration par parties'),
-- 	('fonctions-98hrspae', 'Intégration › Calcul d''intégrales › par une primitive'),
-- 	('fonctions-kbuu57d8', 'Intégration › Calcul d''intégrales › par une primitive'),
-- 	('fonctions-tfv3pbkx', 'Intégration › Calcul d''intégrales › par une primitive'),
-- 	('fonctions-ccz4g2ee', 'Intégration › Fonction intégrale'),
-- 	('fonctions-ccz4g2ee', 'Intégration › Calcul d''intégrales'),
-- 	('fonctions-cmfdmm28', 'Intégration › Fonction intégrale › dérivée d''une fonction intégrale'),
-- 	('geometrie-vfujj8dm', 'Géométrie › Produit scalaire'),
-- 	('geometrie-vfujj8dm', 'Géométrie › Géométrie repérée › équations de droites'),
-- 	('inegalites-msadytda', 'Intégration › Calcul d''intégrales › positivité et inégalités'),
-- 	('suites-22j6ufa5', 'Intégration › Calcul d''intégrales › suites d''intégrales'),
-- 	('suites-22j6ufa5', 'Suites › Limites de suites › comparaison et encadrement'),
-- 	('bac-2vufdae2', 'Fonctions › Dérivation › variations et extremums'),
-- 	('bac-2vufdae2', 'Fonctions › Convexité'),
-- 	('bac-2vufdae2', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('bac-2vufdae2', 'Fonctions › Dérivation › tangente'),
-- 	('bac-4brapqpg', 'Suites › Suites arithmético-géométriques'),
-- 	('bac-4brapqpg', 'Suites › Modèles d''évolution'),
-- 	('bac-bqsrzwav', 'Fonctions › Logarithmes'),
-- 	('bac-bqsrzwav', 'Fonctions › Convexité'),
-- 	('bac-bqsrzwav', 'Intégration › Intégrale et aire › aire entre deux courbes'),
-- 	('bac-kjd4ypz6', 'Suites › Modèles d''évolution'),
-- 	('bac-kjd4ypz6', 'Suites › Raisonnement par récurrence'),
-- 	('bac-ry32qua5', 'Suites › Raisonnement par récurrence › structure d''une récurrence'),
-- 	('bac-ry32qua5', 'Suites › Limites de suites'),
-- 	('bac-ry32qua5', 'Matrices › Suites et matrices › suites couplées'),
-- 	('bac-sgwsgy5r', 'Suites › Suites arithmético-géométriques'),
-- 	('bac-sgwsgy5r', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('fonctions-bepaa898', 'Fonctions › Dérivation › variations et extremums'),
-- 	('fonctions-bepaa898', 'Fonctions › Convexité'),
-- 	('fonctions-bepaa898', 'Intégration › Intégrale et aire'),
-- 	('fonctions-bepaa898', 'Fonctions › Limites de fonctions › croissances comparées'),
-- 	('fonctions-bepaa898', 'Fonctions › Continuité › valeurs intermédiaires'),
-- 	('concours-general-accqmnrt', 'Suites › Raisonnement par récurrence › structure d''une récurrence'),
-- 	('concours-general-accqmnrt', 'Suites › Limites de suites'),
-- 	('concours-general-accqmnrt', 'Suites › Suites récurrentes');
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
-- update public.exercises set format = 'classic' where slug in ('continuite-z3vd9cas', 'convexite-7tkyjdhu');
-- update public.exercises e
--    set title = r.titre, source = r.source, exam_paper_id = null, exam_exercise_number = null
--   from (values
-- 	('bac-ry32qua5', 'BAC Mars 2021 sujet2 Ex 2', 'BAC Mars 2021 sujet2'),
-- 	('bac-kjd4ypz6', 'BAC Mai 2021 Amérique du Nord Ex 2', 'BAC Mai 2021 Amérique du Nord'),
-- 	('bac-2vufdae2', 'BAC Juin 2024 Centres étrangers J2 Ex 2', 'BAC Juin 2024 Centres étrangers J2'),
-- 	('bac-4brapqpg', 'BAC Juin 2025 Asie J1 Ex 3', 'BAC Juin 2025 Asie J1'),
-- 	('fonctions-bepaa898', 'BAC Juin 2025 Asie J1 Ex 4', 'BAC Juin 2025 Asie J1'),
-- 	('bac-bqsrzwav', 'BAC Juin 2025 Métropole J1 Ex 2', 'BAC Juin 2025 Métropole J1'),
-- 	('bac-sgwsgy5r', 'BAC Juin 2024 suede J1 Ex 2 (modifié)', 'BAC Juin 2024 suede J1'),
-- 	('concours-general-accqmnrt', 'Concours général 2024 Problème 1', 'Concours général 2024')
--   ) as r(slug, titre, source)
--  where e.slug = r.slug;
-- delete from public.exam_papers p using public.source_types st, (values
-- 	(2021, 3, null, 2::int),
-- 	(2021, 5, 'Amérique du Nord', null::int),
-- 	(2024, 6, 'Centres étrangers', 2::int),
-- 	(2025, 6, 'Asie', 1::int),
-- 	(2025, 6, 'Métropole', 1::int)
--   ) as r(annee, mois, centre, jour)
--  where st.id = p.source_type_id and st.name = 'Bac' and p.year = r.annee and p.month = r.mois
--    and p.centre is not distinct from r.centre and p.day is not distinct from r.jour and p.variant is null
--    and not exists (select 1 from public.exercises e where e.exam_paper_id = p.id);
-- drop table _rb_slugs, _rb_avant;
-- ROLLBACK:END
-- ============================================================================

create temp table _cl_exercices (slug text primary key, points text[] not null, themes text[] not null);
insert into _cl_exercices (slug, points, themes) values
	('loi-binomiale-22t3gx3b', '{TCOMP-286,TCOMP-295,TCOMP-358,TSPE-502,1SPE-356}', '{loi-binomiale,variables-aleatoires}'),
	('loi-binomiale-2d4w6wun', '{TCOMP-367,TCOMP-291,TCOMP-297,TSPE-618,TSPE-522,TSPE-619,TSPE-509}', '{loi-binomiale}'),
	('loi-binomiale-2gbw7s2y', '{TCOMP-287,TCOMP-360,TCOMP-303,TSPE-503,TSPE-506,TSPE-501}', '{loi-binomiale,variables-aleatoires}'),
	('loi-binomiale-2m8w7eqm', '{TCOMP-367,TCOMP-290,TCOMP-239,TSPE-618,TSPE-614,TSPE-509,TSPE-596}', '{loi-binomiale,logarithme}'),
	('loi-binomiale-35pd8d3x', '{TCOMP-291,TCOMP-363,TSPE-522,TSPE-621}', '{loi-binomiale}'),
	('loi-binomiale-3xe7b6x9', '{TCOMP-297,TSPE-510,TSPE-619,TSPE-620}', '{loi-binomiale}'),
	('loi-binomiale-4s79bc83', '{TCOMP-290,TCOMP-292,TCOMP-296,TCOMP-362,TSPE-614,TSPE-547,TSPE-315}', '{loi-binomiale}'),
	('loi-binomiale-58k45yu7', '{TCOMP-291,TCOMP-363,TSPE-522,TSPE-621}', '{loi-binomiale}'),
	('loi-binomiale-5bzytwyv', '{TCOMP-290,TSPE-614}', '{loi-binomiale}'),
	('loi-binomiale-9tjzv8su', '{TCOMP-288,TCOMP-296,TCOMP-361,TSPE-546,TSPE-316,TSPE-547}', '{denombrement,loi-binomiale}'),
	('loi-binomiale-bhr2tb3m', '{TCOMP-367,TCOMP-291,TCOMP-363,TCOMP-299,TSPE-618,TSPE-522,TSPE-621,TSPE-511}', '{loi-binomiale,echantillonnage}'),
	('loi-binomiale-byqd7sz4', '{TCOMP-367,TCOMP-290,TCOMP-291,TCOMP-300,TSPE-618,TSPE-614,TSPE-522,TSPE-526}', '{loi-binomiale,variables-aleatoires}'),
	('loi-binomiale-ffh9wegv', '{TCOMP-367,TCOMP-360,TCOMP-290,TCOMP-291,TSPE-618,TSPE-506,TSPE-614,TSPE-522}', '{loi-binomiale}'),
	('loi-binomiale-k7ajv6x8', '{TCOMP-367,TCOMP-290,TCOMP-291,TCOMP-297,TSPE-618,TSPE-614,TSPE-522,TSPE-619}', '{loi-binomiale}'),
	('loi-binomiale-krk768g3', '{TCOMP-299,TCOMP-291,TCOMP-363,TSPE-511,TSPE-522,TSPE-621}', '{loi-binomiale,echantillonnage}'),
	('loi-binomiale-ng4hvba9', '{TCOMP-367,TSPE-618}', '{loi-binomiale}'),
	('loi-binomiale-pr6ycxbw', '{TCOMP-288,TCOMP-361,TCOMP-362,TSPE-546,TSPE-314,TSPE-315,TSPE-316}', '{denombrement,loi-binomiale}'),
	('loi-binomiale-s6xy62sd', '{TCOMP-367,TCOMP-290,TCOMP-291,TCOMP-297,TCOMP-300,TSPE-618,TSPE-614,TSPE-522,TSPE-619,TSPE-526}', '{loi-binomiale,variables-aleatoires}'),
	('loi-binomiale-tq2vwx8r', '{TCOMP-287,TCOMP-303,TSPE-503,TSPE-501}', '{loi-binomiale}'),
	('loi-binomiale-ugra727z', '{TCOMP-297,TSPE-619,TSPE-620}', '{loi-binomiale}'),
	('loi-binomiale-uyvrqrvc', '{TCOMP-286,TCOMP-358,TCOMP-359,TSPE-502,1SPE-356,1SPE-357}', '{loi-binomiale,variables-aleatoires}'),
	('loi-binomiale-va67ukyk', '{TCOMP-367,TCOMP-291,TCOMP-299,TSPE-618,TSPE-522,TSPE-511}', '{loi-binomiale,echantillonnage}'),
	('loi-binomiale-y3fcyx3x', '{TCOMP-367,TCOMP-290,TCOMP-291,TCOMP-363,TCOMP-297,TSPE-618,TSPE-614,TSPE-522,TSPE-621,TSPE-619,TSPE-620,TSPE-509}', '{loi-binomiale}'),
	('loi-geometrique-2suf8cmc', '{TCOMP-368,TCOMP-365,TCOMP-298,TCOMP-301,TCOMP-239,TSPE-516,TSPE-596}', '{loi-geometrique,logarithme}'),
	('loi-geometrique-46mz83rm', '{TCOMP-301,TCOMP-302,TSPE-516,TSPE-616}', '{loi-geometrique,probabilites-conditionnelles}'),
	('loi-geometrique-5tnkn4s2', '{TCOMP-365,TCOMP-368,TSPE-516}', '{loi-geometrique}'),
	('loi-geometrique-bbcg66ab', '{TCOMP-298,TCOMP-239,TCOMP-365,TSPE-516,TSPE-596}', '{loi-geometrique,logarithme}'),
	('loi-geometrique-bf8mfrm8', '{TCOMP-368,TCOMP-298,TCOMP-301,TCOMP-302,TCOMP-365,TSPE-516,TSPE-616}', '{loi-geometrique,probabilites-conditionnelles}'),
	('loi-geometrique-bja33fsy', '{TCOMP-298,TSPE-516}', '{loi-geometrique}'),
	('loi-geometrique-d2qc6bwx', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TCOMP-239,TSPE-516,TSPE-526,TSPE-596}', '{loi-geometrique,logarithme}'),
	('loi-geometrique-dq8ru3g9', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-300,TSPE-516,TSPE-526}', '{loi-geometrique,variables-aleatoires}'),
	('loi-geometrique-en6ttg74', '{TCOMP-298,TCOMP-365,TSPE-516}', '{loi-geometrique}'),
	('loi-geometrique-hy2ug5eq', '{TCOMP-298,TSPE-516}', '{loi-geometrique}'),
	('loi-geometrique-mk28ufes', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-357,TSPE-516,1SPE-356}', '{loi-geometrique}'),
	('loi-geometrique-nyd3pgah', '{TCOMP-294,TCOMP-307,TCOMP-302,TSPE-516,TSPE-616}', '{loi-geometrique,probabilites-conditionnelles}'),
	('loi-geometrique-pe3uyjvg', '{TCOMP-368,TCOMP-367,TSPE-516,TSPE-618}', '{loi-geometrique,loi-binomiale}'),
	('loi-geometrique-uvzqgszm', '{TCOMP-293,TCOMP-364,TCOMP-303,TSPE-516,TSPE-506}', '{loi-geometrique}'),
	('loi-geometrique-vj23a5cr', '{TCOMP-298,TCOMP-366,TCOMP-210,TSPE-516,TSPE-383}', '{loi-geometrique}'),
	('loi-geometrique-yqzab22q', '{TCOMP-368,TCOMP-298,TCOMP-365,TCOMP-367,TCOMP-291,TCOMP-297,TSPE-516,TSPE-618,TSPE-522,TSPE-619}', '{loi-geometrique,loi-binomiale}'),
	('continuite-2v6nqwg6', '{TSPE-429,TSPE-430,TCOMP-233,TCOMP-339}', '{continuite-tvi}'),
	('continuite-548ce358', '{TSPE-427}', '{continuite-tvi,limites-suites}'),
	('continuite-55s9ebxb', '{TSPE-425}', '{continuite-tvi}'),
	('continuite-6zy6meg4', '{TSPE-425,TSPE-437,TSPE-403}', '{continuite-tvi,limites-fonctions}'),
	('continuite-745vn9hj', '{TSPE-416,TSPE-581,TSPE-430,TSPE-431,TCOMP-230,TCOMP-231,TCOMP-233,TCOMP-235}', '{continuite-tvi,derivation,exponentielle}'),
	('continuite-9dmd9xfw', '{TSPE-416,TSPE-430,TSPE-431,TCOMP-231,TCOMP-233,TCOMP-235}', '{continuite-tvi,derivation}'),
	('continuite-akujxsnk', '{TSPE-425,1SPE-267}', '{continuite-tvi,derivation}'),
	('continuite-cbu3ebg6', '{TSPE-427}', '{continuite-tvi,limites-suites}'),
	('continuite-deedz3qt', '{TSPE-425,TCOMP-220}', '{continuite-tvi}'),
	('continuite-eczzcqyc', '{TSPE-431,TCOMP-235,TCOMP-243}', '{continuite-tvi}'),
	('continuite-fghns62g', '{TSPE-430,TSPE-431,TSPE-433,TCOMP-339,TCOMP-235,TCOMP-348}', '{continuite-tvi}'),
	('continuite-h79k4ktv', '{TSPE-384,TSPE-386,TSPE-427,TSPE-432}', '{suites,recurrence,limites-suites,continuite-tvi}'),
	('continuite-ha4tx7by', '{TSPE-429,TSPE-430,TSPE-581,TCOMP-230,TCOMP-231,TCOMP-339}', '{continuite-tvi}'),
	('continuite-k7aaf2uh', '{TSPE-425}', '{continuite-tvi}'),
	('continuite-kxf6uf39', '{TSPE-428,TSPE-430,TCOMP-222}', '{continuite-tvi}'),
	('continuite-uptnenjm', '{TSPE-425}', '{continuite-tvi}'),
	('continuite-ykfbuh8p', '{TSPE-425,TSPE-428,TCOMP-220,TCOMP-222}', '{continuite-tvi}'),
	('continuite-z3vd9cas', '{TSPE-425,TSPE-426,1SPE-276}', '{continuite-tvi,derivation}'),
	('convexite-462gmke4', '{TSPE-588,TSPE-589,TSPE-412,1SPE-401,TCOMP-262,TCOMP-263}', '{convexite,derivation}'),
	('convexite-6mzyvmbg', '{TSPE-412,TSPE-586,1SPE-401,TCOMP-263,TCOMP-352}', '{convexite,derivation}'),
	('convexite-7tkyjdhu', '{TSPE-412,TSPE-585,TSPE-586,1SPE-401,TCOMP-262,TCOMP-263,TCOMP-352}', '{convexite,derivation}'),
	('convexite-968gcrxv', '{TSPE-419,TSPE-585,1SPE-281,TCOMP-262,TCOMP-264}', '{convexite,derivation}'),
	('convexite-au3yq8cb', '{TSPE-419,TSPE-420,TSPE-587,1SPE-269,TCOMP-264,TCOMP-353}', '{convexite,derivation}'),
	('convexite-d298gu24', '{TSPE-588,TSPE-589,1SPE-401,TCOMP-262,TCOMP-263}', '{convexite,derivation}'),
	('convexite-duvskp4x', '{TSPE-590,TSPE-591,TCOMP-352,TCOMP-263}', '{convexite}'),
	('convexite-ebepph54', '{TSPE-418,TSPE-412,TSPE-585}', '{convexite,derivation}'),
	('convexite-fj237wck', '{TSPE-412,TSPE-585,TSPE-586,1SPE-281,TCOMP-262,TCOMP-263,TCOMP-352}', '{convexite,derivation}'),
	('convexite-hmt34es9', '{TSPE-418,TSPE-412,TSPE-586}', '{convexite}'),
	('convexite-jdfk7tv7', '{TSPE-412,TSPE-585,TSPE-586,1SPE-281,1SPE-401,TCOMP-262,TCOMP-263,TCOMP-352}', '{convexite,derivation}'),
	('convexite-kfbwyxdb', '{1SPE-281}', '{derivation}'),
	('convexite-mverk8ks', '{TSPE-409,TSPE-419,TSPE-587,1SPE-281,TCOMP-259,TCOMP-264,TCOMP-353}', '{convexite,derivation}'),
	('convexite-szjmbajs', '{TSPE-420,TSPE-588,TSPE-589,1SPE-269,TCOMP-262,TCOMP-263}', '{convexite,derivation}'),
	('fonctions-5m4hvrqh', '{TSPE-468}', '{primitives}'),
	('fonctions-6r4ujp37', '{TSPE-487,TSPE-490,TCOMP-276,TCOMP-279}', '{calcul-integral}'),
	('fonctions-76b52cqf', '{TSPE-488}', '{calcul-integral}'),
	('fonctions-7arvph38', '{TSPE-408,TSPE-468}', '{primitives}'),
	('fonctions-98hrspae', '{TSPE-416,TSPE-468,TSPE-487,TSPE-581,TCOMP-230,TCOMP-231,TCOMP-276,TCOMP-351}', '{calcul-integral,limites-fonctions}'),
	('fonctions-aawtnexm', '{TSPE-468}', '{primitives}'),
	('fonctions-ccz4g2ee', '{TSPE-468,TSPE-476,TSPE-487,TCOMP-272,TCOMP-276,TCOMP-351}', '{calcul-integral}'),
	('fonctions-cdjmrrbn', '{TSPE-468}', '{primitives}'),
	('fonctions-cmfdmm28', '{TSPE-476,1SPE-283,TCOMP-272}', '{calcul-integral}'),
	('fonctions-dfp6qavp', '{TSPE-480,TSPE-488}', '{calcul-integral}'),
	('fonctions-gr59tu9a', '{TSPE-475,TSPE-482,TSPE-487,TCOMP-267,TCOMP-276,TCOMP-278}', '{calcul-integral}'),
	('fonctions-kbuu57d8', '{TSPE-468,TSPE-487}', '{calcul-integral,primitives}'),
	('fonctions-qsy9aecf', '{TSPE-467,TCOMP-251}', '{primitives}'),
	('fonctions-tfjsnp3d', '{TSPE-468}', '{primitives}'),
	('fonctions-tfv3pbkx', '{TSPE-487,TSPE-488}', '{calcul-integral}'),
	('fonctions-vfny77mj', '{TSPE-468}', '{primitives}'),
	('geometrie-vfujj8dm', '{1SPE-331,1SPE-436}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-mesures}'),
	('inegalites-msadytda', '{TSPE-481,TSPE-605,TSPE-606}', '{calcul-integral,fonctions-trigonometriques}'),
	('suites-22j6ufa5', '{TSPE-385,TSPE-489,TSPE-491,TSPE-578}', '{calcul-integral,suites,limites-suites}'),
	('bac-2vufdae2', '{TSPE-398,TSPE-416,TSPE-417,TSPE-420,TSPE-430,TSPE-431,TSPE-581,1SPE-272}', '{derivation,exponentielle,convexite,limites-fonctions,continuite-tvi}'),
	('bac-4brapqpg', '{TSPE-383,TSPE-386,TSPE-387,TSPE-392,TSPE-577,TSPE-596,1SPE-227}', '{suites,recurrence,limites-suites}'),
	('bac-bqsrzwav', '{TSPE-417,TSPE-419,TSPE-420,TSPE-447,TSPE-488,TSPE-490,TSPE-581,1SPE-270,1SPE-272}', '{logarithme,convexite,derivation,calcul-integral}'),
	('bac-kjd4ypz6', '{TSPE-384,TSPE-386,TSPE-387,TSPE-392,TSPE-432,1SPE-283}', '{suites,recurrence,limites-suites}'),
	('bac-ry32qua5', '{TSPE-386,TSPE-393,TSPE-577,TSPE-578}', '{suites,recurrence,limites-suites}'),
	('bac-sgwsgy5r', '{TSPE-383,TSPE-387,TSPE-615,TSPE-616,TSPE-617,TSPE-618,1SPE-355,1SPE-356,TCOMP-209,TCOMP-214,TCOMP-302,TCOMP-303,TCOMP-367}', '{probabilites-conditionnelles,suites,variables-aleatoires}'),
	('fonctions-bepaa898', '{TSPE-398,TSPE-413,TSPE-416,TSPE-420,TSPE-430,TSPE-431,TSPE-475,TSPE-487,TSPE-580}', '{derivation,exponentielle,convexite,limites-fonctions,continuite-tvi,calcul-integral}'),
	('concours-general-accqmnrt', '{TSPE-384,TSPE-385,TSPE-386,TSPE-432,TSPE-578}', '{suites,recurrence,limites-suites}');

create temp table _cl_annales (
	slug text primary key, titre text not null, titre_avant text not null, source_avant text not null, source_libre text,
	annee smallint, mois smallint, centre text, jour smallint, numero smallint
);
insert into _cl_annales (slug, titre, titre_avant, source_avant, source_libre, annee, mois, centre, jour, numero) values
	('bac-ry32qua5', 'Deux suites pour approcher √2', 'BAC Mars 2021 sujet2 Ex 2', 'BAC Mars 2021 sujet2', null, 2021, 3, null, 2, 2),
	('bac-kjd4ypz6', 'Une espèce menacée sur une île', 'BAC Mai 2021 Amérique du Nord Ex 2', 'BAC Mai 2021 Amérique du Nord', null, 2021, 5, 'Amérique du Nord', null, 2),
	('bac-2vufdae2', 'Une exponentielle sur x − 1', 'BAC Juin 2024 Centres étrangers J2 Ex 2', 'BAC Juin 2024 Centres étrangers J2', null, 2024, 6, 'Centres étrangers', 2, 2),
	('bac-4brapqpg', 'Une dose de médicament toutes les heures', 'BAC Juin 2025 Asie J1 Ex 3', 'BAC Juin 2025 Asie J1', null, 2025, 6, 'Asie', 1, 3),
	('fonctions-bepaa898', 'Une exponentielle de racine carrée', 'BAC Juin 2025 Asie J1 Ex 4', 'BAC Juin 2025 Asie J1', null, 2025, 6, 'Asie', 1, 4),
	('bac-bqsrzwav', 'Une courbe et ses deux tangentes', 'BAC Juin 2025 Métropole J1 Ex 2', 'BAC Juin 2025 Métropole J1', null, 2025, 6, 'Métropole', 1, 2),
	('bac-sgwsgy5r', 'Services au volley-ball', 'BAC Juin 2024 suede J1 Ex 2 (modifié)', 'BAC Juin 2024 suede J1', 'Bac 2024 Suède juin J1 · exercice 2 (modifié)', null, null, null, null, null),
	('concours-general-accqmnrt', 'Une suite avec racine carrée', 'Concours général 2024 Problème 1', 'Concours général 2024', 'Concours général 2024 · problème 1', null, null, null, null, null);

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
	  from _cl_annales a join public.exercises e on e.slug = a.slug
	 where e.title is distinct from a.titre_avant or e.source is distinct from a.source_avant
	    or e.exam_paper_id is not null;
	if v_liste is not null then
		raise exception 'annales retouchees depuis le releve : %', v_liste;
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
 where slug in ('continuite-z3vd9cas', 'convexite-7tkyjdhu');

-- ---- 4. Annales : sujets, titres, sources ----------------------------------
insert into public.exam_papers (source_type_id, year, month, centre, day)
select distinct st.id, a.annee, a.mois, a.centre, a.jour
  from _cl_annales a
  join public.exercises e on e.slug = a.slug
  join public.source_types st on st.name = 'Bac'
 where a.annee is not null
on conflict do nothing;

-- Le texte de `source` d'un exercice relié à un sujet est écrit par le trigger `exercises_exam_source`.
update public.exercises e
   set title = a.titre,
       source = coalesce(a.source_libre, e.source),
       exam_paper_id = p.id,
       exam_exercise_number = case when p.id is null then null else a.numero end
  from _cl_annales a
  left join (public.exam_papers p join public.source_types st on st.id = p.source_type_id and st.name = 'Bac')
    on p.year = a.annee and p.month = a.mois and p.variant is null
   and lower(coalesce(p.centre, '')) = lower(coalesce(a.centre, ''))
   and p.day is not distinct from a.jour
 where e.slug = a.slug;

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

	select string_agg(e.slug, ', ') into v_liste
	  from _cl_annales a join public.exercises e on e.slug = a.slug
	 where (a.annee is not null) <> (e.exam_paper_id is not null);
	if v_liste is not null then
		raise exception 'annales sans leur sujet : %', v_liste;
	end if;
end $check$;

drop table _cl_annales;
drop table _cl_exercices;
