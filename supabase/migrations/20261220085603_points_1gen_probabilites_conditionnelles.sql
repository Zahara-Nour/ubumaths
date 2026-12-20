-- ============================================================================
-- 1re générale : trois points pour la probabilité conditionnelle (écart D56)
-- ============================================================================
--
-- Le BO de 1re générale (« Phénomènes aléatoires ») a pour contenu « Probabilité
-- conditionnelle » et pour capacité « Calculer des probabilités conditionnelles à
-- l'aide d'un tableau croisé d'effectifs ou d'un arbre pondéré ». Le seed du
-- 2026-10-08 les traitait comme un entretien de la 2de (renvois vers 2-390, 2-396,
-- 2-397, aucun point). Décision de David du 2026-12-20 (lot `ecarts-programmes-1gen`) :
-- exception pour ce cas, trois points `1_GEN`, la capacité coupée en deux comme
-- 2-396 et 2-397 :
--   1GEN-065  Probabilité conditionnelle (connaissance) ... Probabilités conditionnelles
--   1GEN-066  … à l'aide d'un tableau croisé d'effectifs .. › tableaux croisés
--   1GEN-067  … à l'aide d'un arbre pondéré ............... › arbres pondérés
-- Les renvois d'entretien et d'automatismes vers 2-390, 2-396 et 2-397 restent.
--
-- Ordre d'affichage : 065 avant 1GEN-009 (connaissances), 066 et 067 avant 1GEN-011
-- (savoir-faire) ; les points suivants du niveau glissent de 1 ou de 3.
--
-- Modèle de chapitre « Répéter une expérience : l'indépendance » (2410d7cc, créé à la
-- main en prod) : il reçoit les trois points, comme toute la rubrique en
-- 20261215113912_chapter_template_points_1gen.sql. En local et sur la pile de test il
-- n'existe pas : cette partie ne fait rien.
--
-- Gardes : les trois codes absents ; les 64 points `1_GEN` actifs aux places 1 à 64,
-- de la 13e à la 18e exactement 009, 010, 011, 046, 012, 047 ; les trois nœuds résolus
-- strictement. Sinon : exception, rien n'est écrit.
--
-- Accès (David, 2026-12-20) : aucune règle (policy) ne change ; personne ne gagne de
-- lecture. Trois points du programme de plus, lisibles comme les autres ; les liens
-- du modèle de chapitre se lisent par son auteur et l'admin, comme avant. Données
-- d'élèves : aucune.
--
-- Additive. Rollback (refuse si un point neuf est déjà utilisé : tag, exercice, suivi,
-- Bête d'un élève, ou lien d'un autre modèle de chapitre que 2410d7cc), à jouer dans
-- UNE transaction :
-- ROLLBACK:BEGIN
-- do $rollback$
-- begin
-- 	if exists (
-- 		select 1 from public.curriculum_points p
-- 		 where p.code in ('1GEN-065', '1GEN-066', '1GEN-067')
-- 		   and public.curriculum_point_reference_counts(p.id) - 'chapter_templates' <> '{}'::jsonb
-- 	) or exists (
-- 		select 1 from public.chapter_template_points t
-- 		  join public.curriculum_points p on p.id = t.point_id
-- 		 where p.code in ('1GEN-065', '1GEN-066', '1GEN-067')
-- 		   and t.template_id <> '2410d7cc-4c64-4937-b38f-fce28f6cb667'
-- 	) or exists (
-- 		select 1 from public.student_beasts b
-- 		  join public.curriculum_points p on p.id = b.point_id
-- 		 where p.code in ('1GEN-065', '1GEN-066', '1GEN-067')
-- 	) then
-- 		raise exception 'rollback : un point neuf est déjà utilisé';
-- 	end if;
-- end $rollback$;
-- delete from public.chapter_template_points t
--  using public.curriculum_points p
--  where p.id = t.point_id and p.code in ('1GEN-065', '1GEN-066', '1GEN-067');
-- delete from public.curriculum_points where code in ('1GEN-065', '1GEN-066', '1GEN-067');
-- update public.curriculum_points set display_order = display_order - 1
--  where grade = '1_GEN' and code in ('1GEN-009', '1GEN-010');
-- update public.curriculum_points set display_order = display_order - 3
--  where grade = '1_GEN' and display_order >= 18;
-- ROLLBACK:END
-- ============================================================================

set local lock_timeout = '5s';

do $migration$
declare
	v_notion uuid;
	v_tableaux uuid;
	v_arbres uuid;
	v_actifs int;
	v_ordres int;
	v_modele uuid := '2410d7cc-4c64-4937-b38f-fce28f6cb667';
	v_liens int;
begin
	-- ---- 1. Gardes ------------------------------------------------------------------
	perform 1 from public.curriculum_points where grade = '1_GEN' for update;

	if exists (select 1 from public.curriculum_points
	            where code in ('1GEN-065', '1GEN-066', '1GEN-067')) then
		raise exception 'points 1GEN-065 à 067 déjà présents';
	end if;

	select count(*), count(distinct display_order) filter (where display_order between 1 and 64)
	  into v_actifs, v_ordres
	  from public.curriculum_points where grade = '1_GEN' and archived_at is null;
	if v_actifs <> 64 or v_ordres <> 64
	   or (select array_agg(code order by display_order) from public.curriculum_points
	        where grade = '1_GEN' and archived_at is null and display_order between 13 and 18)
	      is distinct from array['1GEN-009', '1GEN-010', '1GEN-011', '1GEN-046', '1GEN-012', '1GEN-047'] then
		raise exception 'ordre des points 1_GEN inattendu (% actifs, % places de 1 à 64)', v_actifs, v_ordres;
	end if;

	select n.id into strict v_notion
	  from public.classification_nodes b
	  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
	 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null
	   and b.name = 'Probabilités' and n.name = 'Probabilités conditionnelles';
	select id into strict v_tableaux from public.classification_nodes
	 where parent_id = v_notion and kind = 'subnotion' and archived_at is null and name = 'tableaux croisés';
	select id into strict v_arbres from public.classification_nodes
	 where parent_id = v_notion and kind = 'subnotion' and archived_at is null and name = 'arbres pondérés';

	-- ---- 2. Places libérées, puis les trois points -------------------------------------
	update public.curriculum_points set display_order = display_order + 3
	 where grade = '1_GEN' and display_order >= 15;
	update public.curriculum_points set display_order = display_order + 1
	 where grade = '1_GEN' and code in ('1GEN-009', '1GEN-010');

	insert into public.curriculum_points
		(code, name, kind, exigence, regime_acquisition, rubrique, grade, display_order, node_id)
	values
		('1GEN-065', 'Probabilité conditionnelle',
		 'connaissance', 'attendu', 'diversite', 'Phénomènes aléatoires', '1_GEN', 13, v_notion),
		('1GEN-066', 'Calculer des probabilités conditionnelles à l''aide d''un tableau croisé d''effectifs',
		 'savoir_faire', 'attendu', 'diversite', 'Phénomènes aléatoires', '1_GEN', 16, v_tableaux),
		('1GEN-067', 'Calculer des probabilités conditionnelles à l''aide d''un arbre pondéré',
		 'savoir_faire', 'attendu', 'diversite', 'Phénomènes aléatoires', '1_GEN', 17, v_arbres);

	-- ---- 3. Le modèle de chapitre, s'il existe ----------------------------------------
	if not exists (select 1 from public.chapter_templates where id = v_modele) then
		raise notice 'Modèle de chapitre 2410d7cc absent (base locale ou de test) : rien à relier.';
		return;
	end if;

	insert into public.chapter_template_points (template_id, point_id)
	select v_modele, p.id
	  from public.curriculum_points p
	 where p.code in ('1GEN-065', '1GEN-066', '1GEN-067');

	select count(*) into v_liens
	  from public.chapter_template_points t
	  join public.curriculum_points p on p.id = t.point_id
	 where t.template_id = v_modele and p.code in ('1GEN-065', '1GEN-066', '1GEN-067');
	if v_liens <> 3 then
		raise exception 'modèle de chapitre : % lien(s) sur 3', v_liens;
	end if;
end $migration$;
