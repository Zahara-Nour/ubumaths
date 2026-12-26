-- ============================================================================
-- Lot 5_series_multiples : nœud et tag de 17 modèle(s)
-- ============================================================================
--   66a5e797 « Cours : multiple, diviseur, divisible » (01-C1-cours-carte-multiple-diviseur.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   b1d0472c « Cours : vrai ou faux, multiple de ou diviseur de ? » (02-C2-vrai-faux-multiple-ou-diviseur.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   c05f73ee « Méthode : savoir si un nombre en divise un autre » (03-M1-methode-savoir-si-un-nombre-divise.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   4f7df9fc « Méthode : prouver qu'un nombre n'est pas un multiple » (04-M2-methode-prouver-pas-multiple.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   cd896868 « Écrire un multiple comme un produit » (05-A1-ecrire-un-multiple-comme-produit.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   138cc6f8 « Le multiple juste avant, le multiple juste après » (06-A2-multiple-juste-avant-juste-apres.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   8cf8128d « Méthode : les étapes pour écrire tous les diviseurs » (07-M3-methode-etapes-tous-les-diviseurs.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   967a9f5b « Méthode : trouver un multiple commun » (08-M4-methode-trouver-multiple-commun.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   815f1426 « Combien de diviseurs ? » (09-A3-combien-de-diviseurs.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   57519bba « Problème : partager sans reste » (10-P1-probleme-partager-sans-reste.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   80eeb48a « Problème : quand se retrouvent-ils ? » (11-P2-probleme-quand-se-retrouvent-ils.json) → 5-009, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   08b91440 « Cours : critères de divisibilité par 3 et par 9 » (12-C3-cours-carte-criteres-3-et-9.json) → 5-010, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   bf4f020c « Cours : vrai ou faux sur les critères par 3 et par 9 » (13-C4-vrai-faux-criteres-3-et-9.json) → 5-119, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   3dcfdeca « Méthode : quel critère de divisibilité regarder ? » (14-M5-methode-quel-critere-regarder.json) → 5-010, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   ed3523ac « Méthode : les étapes du critère par 3 ou par 9 » (15-M6-methode-etapes-critere-3-ou-9.json) → 5-119, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   895f8f40 « Le chiffre manquant pour être divisible » (16-A4-chiffre-manquant-divisible.json) → 5-119, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   3d0ef077 « Par quels nombres est-il divisible ? » (17-A5-par-quels-nombres-divisible.json) → 5-010, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-multiples. État relevé en prod le 2026-12-19.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore SANS nœud et SANS aucun tag, chaque modèle qui
-- gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé, sinon une retouche faite depuis à la
-- main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent), rend les modèles sans nœud (gardé : seulement s'ils sont
-- encore sur le nœud posé ici), rend les niveaux d'avant (gardé : seulement si les niveaux sont
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration, à
-- jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('08b91440-6996-492b-85e8-1b0907b879ae'::uuid), ('138cc6f8-0e40-41b5-af77-124f25a1895a'::uuid), ('3d0ef077-13a4-4a7e-8f94-43619063317e'::uuid), ('3dcfdeca-abc1-440d-9587-ade09ced94e2'::uuid), ('4f7df9fc-a725-4297-929c-1488fa04b724'::uuid), ('57519bba-20e1-4245-acdb-92d49ea396dd'::uuid), ('66a5e797-1693-4abc-838c-74cc1d4cc80a'::uuid), ('80eeb48a-6d66-479e-b8fe-c6da59baff27'::uuid), ('815f1426-2dd0-43b0-b095-0bbe145eb735'::uuid), ('895f8f40-e30a-4693-85b0-38eba4cc9094'::uuid), ('8cf8128d-56c7-4430-85bf-3a11506cd1a2'::uuid), ('967a9f5b-d319-4b36-bfdc-2a87ea099d2a'::uuid), ('b1d0472c-b4cc-4c07-b379-6db1a48b393a'::uuid), ('bf4f020c-d4d3-4315-9aa4-a4fd1a1abe67'::uuid), ('c05f73ee-4ac2-474c-8014-71db02d37ab6'::uuid), ('cd896868-a7fa-4b15-85fc-55b569de6666'::uuid), ('ed3523ac-d8a3-4f32-bdfd-6920dab08881'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('66a5e797-1693-4abc-838c-74cc1d4cc80a'::uuid, '5-009'),
-- 	('b1d0472c-b4cc-4c07-b379-6db1a48b393a'::uuid, '5-009'),
-- 	('c05f73ee-4ac2-474c-8014-71db02d37ab6'::uuid, '5-009'),
-- 	('4f7df9fc-a725-4297-929c-1488fa04b724'::uuid, '5-009'),
-- 	('cd896868-a7fa-4b15-85fc-55b569de6666'::uuid, '5-009'),
-- 	('138cc6f8-0e40-41b5-af77-124f25a1895a'::uuid, '5-009'),
-- 	('8cf8128d-56c7-4430-85bf-3a11506cd1a2'::uuid, '5-009'),
-- 	('967a9f5b-d319-4b36-bfdc-2a87ea099d2a'::uuid, '5-009'),
-- 	('815f1426-2dd0-43b0-b095-0bbe145eb735'::uuid, '5-009'),
-- 	('57519bba-20e1-4245-acdb-92d49ea396dd'::uuid, '5-009'),
-- 	('80eeb48a-6d66-479e-b8fe-c6da59baff27'::uuid, '5-009'),
-- 	('08b91440-6996-492b-85e8-1b0907b879ae'::uuid, '5-010'),
-- 	('bf4f020c-d4d3-4315-9aa4-a4fd1a1abe67'::uuid, '5-119'),
-- 	('3dcfdeca-abc1-440d-9587-ade09ced94e2'::uuid, '5-010'),
-- 	('ed3523ac-d8a3-4f32-bdfd-6920dab08881'::uuid, '5-119'),
-- 	('895f8f40-e30a-4693-85b0-38eba4cc9094'::uuid, '5-119'),
-- 	('3d0ef077-13a4-4a7e-8f94-43619063317e'::uuid, '5-010')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('66a5e797-1693-4abc-838c-74cc1d4cc80a'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('b1d0472c-b4cc-4c07-b379-6db1a48b393a'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('c05f73ee-4ac2-474c-8014-71db02d37ab6'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('4f7df9fc-a725-4297-929c-1488fa04b724'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('cd896868-a7fa-4b15-85fc-55b569de6666'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('138cc6f8-0e40-41b5-af77-124f25a1895a'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('8cf8128d-56c7-4430-85bf-3a11506cd1a2'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('967a9f5b-d319-4b36-bfdc-2a87ea099d2a'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('815f1426-2dd0-43b0-b095-0bbe145eb735'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('57519bba-20e1-4245-acdb-92d49ea396dd'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('80eeb48a-6d66-479e-b8fe-c6da59baff27'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('08b91440-6996-492b-85e8-1b0907b879ae'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text),
-- 	('bf4f020c-d4d3-4315-9aa4-a4fd1a1abe67'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text),
-- 	('3dcfdeca-abc1-440d-9587-ade09ced94e2'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text),
-- 	('ed3523ac-d8a3-4f32-bdfd-6920dab08881'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text),
-- 	('895f8f40-e30a-4693-85b0-38eba4cc9094'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text),
-- 	('3d0ef077-13a4-4a7e-8f94-43619063317e'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Le lot, en table temporaire ------------------------------------------------
drop table if exists pg_temp._qr_modeles;
create temporary table _qr_modeles (
	id uuid primary key,
	branche text not null,
	notion text not null,
	sous_notion text
);
insert into _qr_modeles values
	('66a5e797-1693-4abc-838c-74cc1d4cc80a', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('b1d0472c-b4cc-4c07-b379-6db1a48b393a', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('c05f73ee-4ac2-474c-8014-71db02d37ab6', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('4f7df9fc-a725-4297-929c-1488fa04b724', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('cd896868-a7fa-4b15-85fc-55b569de6666', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('138cc6f8-0e40-41b5-af77-124f25a1895a', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('8cf8128d-56c7-4430-85bf-3a11506cd1a2', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('967a9f5b-d319-4b36-bfdc-2a87ea099d2a', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('815f1426-2dd0-43b0-b095-0bbe145eb735', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('57519bba-20e1-4245-acdb-92d49ea396dd', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('80eeb48a-6d66-479e-b8fe-c6da59baff27', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('08b91440-6996-492b-85e8-1b0907b879ae', 'Arithmétique', 'Divisibilité', 'critères de divisibilité'),
	('bf4f020c-d4d3-4315-9aa4-a4fd1a1abe67', 'Arithmétique', 'Divisibilité', 'critères de divisibilité'),
	('3dcfdeca-abc1-440d-9587-ade09ced94e2', 'Arithmétique', 'Divisibilité', 'critères de divisibilité'),
	('ed3523ac-d8a3-4f32-bdfd-6920dab08881', 'Arithmétique', 'Divisibilité', 'critères de divisibilité'),
	('895f8f40-e30a-4693-85b0-38eba4cc9094', 'Arithmétique', 'Divisibilité', 'critères de divisibilité'),
	('3d0ef077-13a4-4a7e-8f94-43619063317e', 'Arithmétique', 'Divisibilité', 'critères de divisibilité');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('66a5e797-1693-4abc-838c-74cc1d4cc80a', '5-009'),
	('b1d0472c-b4cc-4c07-b379-6db1a48b393a', '5-009'),
	('c05f73ee-4ac2-474c-8014-71db02d37ab6', '5-009'),
	('4f7df9fc-a725-4297-929c-1488fa04b724', '5-009'),
	('cd896868-a7fa-4b15-85fc-55b569de6666', '5-009'),
	('138cc6f8-0e40-41b5-af77-124f25a1895a', '5-009'),
	('8cf8128d-56c7-4430-85bf-3a11506cd1a2', '5-009'),
	('967a9f5b-d319-4b36-bfdc-2a87ea099d2a', '5-009'),
	('815f1426-2dd0-43b0-b095-0bbe145eb735', '5-009'),
	('57519bba-20e1-4245-acdb-92d49ea396dd', '5-009'),
	('80eeb48a-6d66-479e-b8fe-c6da59baff27', '5-009'),
	('08b91440-6996-492b-85e8-1b0907b879ae', '5-010'),
	('bf4f020c-d4d3-4315-9aa4-a4fd1a1abe67', '5-119'),
	('3dcfdeca-abc1-440d-9587-ade09ced94e2', '5-010'),
	('ed3523ac-d8a3-4f32-bdfd-6920dab08881', '5-119'),
	('895f8f40-e30a-4693-85b0-38eba4cc9094', '5-119'),
	('3d0ef077-13a4-4a7e-8f94-43619063317e', '5-010');

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), et les lignes des modèles.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _qr_modeles order by id;
select 1 from public.question_templates where id in (select id from _qr_modeles) order by id for update;

-- ---- 2. Résolution STRICTE des chemins et des points ------------------------------------
-- Le nœud est la notion (sous_notion nulle) ou la sous-notion désignée ; chaque point est sur ce
-- nœud ou sur sa notion. Un chemin ne peut désigner qu'un nœud : l'index
-- classification_nodes_sibling_name_key rend le nom unique parmi les frères.
alter table _qr_modeles add column noeud uuid;
update _qr_modeles r set noeud = n.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = r.branche
   and n.name = r.notion and r.sous_notion is null;
update _qr_modeles r set noeud = s.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
  join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = r.branche
   and n.name = r.notion and s.name = r.sous_notion;
update _qr_tags t set point_id = p.id
  from _qr_modeles r, public.curriculum_points p, public.classification_nodes x
 where r.id = t.id and x.id = r.noeud
   and p.code = t.code and p.archived_at is null
   and p.node_id in (r.noeud, case when x.kind = 'subnotion' then x.parent_id else x.id end);
do $resolution$
begin
	if exists (select 1 from _qr_modeles where noeud is null)
	   or exists (select 1 from _qr_tags where point_id is null) then
		raise exception 'chemins ou points introuvables : % nœud(s), % point(s)',
			(select count(*) from _qr_modeles where noeud is null),
			(select count(*) from _qr_tags where point_id is null);
	end if;
end $resolution$;

-- ---- 3. Gardes : présence TOUT ou RIEN, sans nœud, sans aucun tag ----------------------
do $garde$
declare v_presents integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 17) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 17', v_presents;
	end if;
	select count(*) into v_ranges from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id is not null;
	if v_ranges <> 0 then
		raise exception 'modèles déjà rangés depuis le relevé : %', v_ranges;
	end if;
	select count(*) into v_tags from public.question_template_points q
	  join _qr_modeles r on r.id = q.template_id;
	if v_tags <> 0 then
		raise exception 'modèles déjà tagués depuis le relevé : % tag(s)', v_tags;
	end if;
end $garde$;

-- ---- 4. Rangement, puis tags ---------------------------------------------------------
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = r.noeud
  from _qr_modeles r
 where q.id = r.id;
alter table public.question_templates enable trigger update_question_templates_updated_at;

insert into public.question_template_points (template_id, point_id)
select t.id, t.point_id
  from _qr_tags t
  join public.question_templates q on q.id = t.id;

-- ---- 5. Vérifications : TOUT ou RIEN ------------------------------------------------
do $check$
declare v_presents integer; v_attendus integer; v_noeuds integer; v_total integer; v_tags integer;
begin
	select count(*) into v_presents
	  from _qr_modeles r join public.question_templates q on q.id = r.id;
	select count(*) into v_attendus
	  from _qr_tags t join public.question_templates q on q.id = t.id;
	select count(*) into v_noeuds from _qr_modeles r
	  join public.question_templates q on q.id = r.id and q.classification_node_id = r.noeud;
	select count(*), count(*) filter (where exists (select 1 from _qr_tags t
	                                                where t.id = q.template_id and t.point_id = q.point_id))
	  into v_total, v_tags
	  from public.question_template_points q
	  join _qr_modeles m on m.id = q.template_id;
	if v_noeuds <> v_presents or v_tags <> v_attendus or v_total <> v_attendus then
		raise exception 'lot incohérent : nœuds %/%, tags du lot %/%, tags en base %',
			v_noeuds, v_presents, v_tags, v_attendus, v_total;
	end if;
end $check$;

drop table _qr_tags;
drop table _qr_modeles;
