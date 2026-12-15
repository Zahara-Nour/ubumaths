-- ============================================================================
-- Lot 3-series-fractions : nœud et tag de 17 modèle(s)
-- ============================================================================
--   c8b439d7 « Calculer avec des fractions et donner un résultat irréductible » (A1-calculer-puis-rendre-irreductible.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   2a76a576 « Cours : qu'est-ce qu'un nombre premier ? » (C1-cours-carte-nombre-premier.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   50d8ef8d « Cours : la décomposition en produit de facteurs premiers » (C2-cours-carte-decomposition-facteurs-premiers.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   5ea75b83 « Cours : vrai ou faux sur les nombres premiers » (C3-cours-vrai-faux-nombre-premier.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   17511ccd « Cours : reconnaître une décomposition en facteurs premiers » (C4-cours-vrai-faux-decomposition.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   2e1902bf « Cours : simplifier une fraction, fraction irréductible » (C5-cours-carte-fraction-irreductible.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   37ffa268 « Cours : cette fraction est-elle irréductible ? » (C6-cours-vrai-faux-fraction-irreductible.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   47e9210d « Cours : la bonne façon de simplifier une fraction » (C7-cours-comment-simplifier.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   2539c3fc « Méthode : jusqu'où chercher un diviseur pour savoir si un nombre est premier » (M1-methode-jusqu-ou-chercher-un-diviseur.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   afe95ea0 « Méthode : par quoi commencer une décomposition en facteurs premiers » (M2-methode-commencer-une-decomposition.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   6458af89 « Méthode : décomposer 360 par divisions successives » (M3-methode-ranger-decomposition-360.json) → 3-010, sur « Arithmétique > Nombres premiers > décomposition en facteurs premiers »
--   cd02a2c3 « Méthode : rendre une fraction irréductible avec les décompositions » (M4-methode-irreductible-avec-les-decompositions.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   f15363a0 « Méthode : vérifier qu'une fraction est irréductible » (M5-methode-verifier-qu-une-fraction-est-irreductible.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   9ffa1a39 « Méthode : rendre 84/126 irréductible, étape par étape » (M6-methode-ranger-rendre-84-126-irreductible.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   13c81b90 « Méthode : quelle opération pour un problème de fractions » (M7-methode-quelle-operation-avec-une-fraction.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   845e4c44 « Méthode : prendre une fraction du reste » (M8-methode-une-fraction-du-reste.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   92d75bb7 « Méthode : la fraction qui reste pour « les autres » » (M9-methode-la-part-des-autres.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-fractions. État relevé en prod le 2026-12-12.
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
--   from (values ('13c81b90-0035-4fa5-9160-76acd583e991'::uuid), ('17511ccd-b412-4ca3-b266-530c71d7b208'::uuid), ('2539c3fc-d6ec-4130-8f36-adff5447cb39'::uuid), ('2a76a576-97d9-4c58-af41-1f05705f17e4'::uuid), ('2e1902bf-18a8-4c6b-8a1c-922fc165b9fc'::uuid), ('37ffa268-c00c-4c29-b8c1-1fd52f01ebfd'::uuid), ('47e9210d-d7b4-4ba2-8e41-dfe7d2924086'::uuid), ('50d8ef8d-6dd3-457c-9b33-5a10727380aa'::uuid), ('5ea75b83-a3d7-45de-b700-c20a705b519c'::uuid), ('6458af89-eee0-494c-bcc7-25bbd267aaaf'::uuid), ('845e4c44-55cf-441e-8ebb-c68eee11846d'::uuid), ('92d75bb7-6025-46bf-bc75-77cf5b933c18'::uuid), ('9ffa1a39-edda-44a7-9fa7-08912c1e8303'::uuid), ('afe95ea0-f236-4a46-b0fe-c385e2633233'::uuid), ('c8b439d7-795f-42d0-adb4-6418d92cfae1'::uuid), ('cd02a2c3-d737-4cfa-a32e-558c2f08e6f7'::uuid), ('f15363a0-4a14-4e49-99e0-b4b68c8878bf'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('c8b439d7-795f-42d0-adb4-6418d92cfae1'::uuid, '3-001'),
-- 	('2a76a576-97d9-4c58-af41-1f05705f17e4'::uuid, '3-010'),
-- 	('50d8ef8d-6dd3-457c-9b33-5a10727380aa'::uuid, '3-010'),
-- 	('5ea75b83-a3d7-45de-b700-c20a705b519c'::uuid, '3-010'),
-- 	('17511ccd-b412-4ca3-b266-530c71d7b208'::uuid, '3-010'),
-- 	('2e1902bf-18a8-4c6b-8a1c-922fc165b9fc'::uuid, '3-001'),
-- 	('37ffa268-c00c-4c29-b8c1-1fd52f01ebfd'::uuid, '3-001'),
-- 	('47e9210d-d7b4-4ba2-8e41-dfe7d2924086'::uuid, '3-001'),
-- 	('2539c3fc-d6ec-4130-8f36-adff5447cb39'::uuid, '3-010'),
-- 	('afe95ea0-f236-4a46-b0fe-c385e2633233'::uuid, '3-010'),
-- 	('6458af89-eee0-494c-bcc7-25bbd267aaaf'::uuid, '3-010'),
-- 	('cd02a2c3-d737-4cfa-a32e-558c2f08e6f7'::uuid, '3-001'),
-- 	('f15363a0-4a14-4e49-99e0-b4b68c8878bf'::uuid, '3-001'),
-- 	('9ffa1a39-edda-44a7-9fa7-08912c1e8303'::uuid, '3-001'),
-- 	('13c81b90-0035-4fa5-9160-76acd583e991'::uuid, '3-003'),
-- 	('845e4c44-55cf-441e-8ebb-c68eee11846d'::uuid, '3-003'),
-- 	('92d75bb7-6025-46bf-bc75-77cf5b933c18'::uuid, '3-003')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('c8b439d7-795f-42d0-adb4-6418d92cfae1'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('2a76a576-97d9-4c58-af41-1f05705f17e4'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('50d8ef8d-6dd3-457c-9b33-5a10727380aa'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('5ea75b83-a3d7-45de-b700-c20a705b519c'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('17511ccd-b412-4ca3-b266-530c71d7b208'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('2e1902bf-18a8-4c6b-8a1c-922fc165b9fc'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('37ffa268-c00c-4c29-b8c1-1fd52f01ebfd'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('47e9210d-d7b4-4ba2-8e41-dfe7d2924086'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('2539c3fc-d6ec-4130-8f36-adff5447cb39'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('afe95ea0-f236-4a46-b0fe-c385e2633233'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('6458af89-eee0-494c-bcc7-25bbd267aaaf'::uuid, 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'::text),
-- 	('cd02a2c3-d737-4cfa-a32e-558c2f08e6f7'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('f15363a0-4a14-4e49-99e0-b4b68c8878bf'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('9ffa1a39-edda-44a7-9fa7-08912c1e8303'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('13c81b90-0035-4fa5-9160-76acd583e991'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('845e4c44-55cf-441e-8ebb-c68eee11846d'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('92d75bb7-6025-46bf-bc75-77cf5b933c18'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text)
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
	('c8b439d7-795f-42d0-adb4-6418d92cfae1', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('2a76a576-97d9-4c58-af41-1f05705f17e4', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('50d8ef8d-6dd3-457c-9b33-5a10727380aa', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('5ea75b83-a3d7-45de-b700-c20a705b519c', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('17511ccd-b412-4ca3-b266-530c71d7b208', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('2e1902bf-18a8-4c6b-8a1c-922fc165b9fc', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('37ffa268-c00c-4c29-b8c1-1fd52f01ebfd', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('47e9210d-d7b4-4ba2-8e41-dfe7d2924086', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('2539c3fc-d6ec-4130-8f36-adff5447cb39', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('afe95ea0-f236-4a46-b0fe-c385e2633233', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('6458af89-eee0-494c-bcc7-25bbd267aaaf', 'Arithmétique', 'Nombres premiers', 'décomposition en facteurs premiers'),
	('cd02a2c3-d737-4cfa-a32e-558c2f08e6f7', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('f15363a0-4a14-4e49-99e0-b4b68c8878bf', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('9ffa1a39-edda-44a7-9fa7-08912c1e8303', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('13c81b90-0035-4fa5-9160-76acd583e991', 'Nombres et calculs', 'Fractions : calculs', null),
	('845e4c44-55cf-441e-8ebb-c68eee11846d', 'Nombres et calculs', 'Fractions : calculs', null),
	('92d75bb7-6025-46bf-bc75-77cf5b933c18', 'Nombres et calculs', 'Fractions : calculs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c8b439d7-795f-42d0-adb4-6418d92cfae1', '3-001'),
	('2a76a576-97d9-4c58-af41-1f05705f17e4', '3-010'),
	('50d8ef8d-6dd3-457c-9b33-5a10727380aa', '3-010'),
	('5ea75b83-a3d7-45de-b700-c20a705b519c', '3-010'),
	('17511ccd-b412-4ca3-b266-530c71d7b208', '3-010'),
	('2e1902bf-18a8-4c6b-8a1c-922fc165b9fc', '3-001'),
	('37ffa268-c00c-4c29-b8c1-1fd52f01ebfd', '3-001'),
	('47e9210d-d7b4-4ba2-8e41-dfe7d2924086', '3-001'),
	('2539c3fc-d6ec-4130-8f36-adff5447cb39', '3-010'),
	('afe95ea0-f236-4a46-b0fe-c385e2633233', '3-010'),
	('6458af89-eee0-494c-bcc7-25bbd267aaaf', '3-010'),
	('cd02a2c3-d737-4cfa-a32e-558c2f08e6f7', '3-001'),
	('f15363a0-4a14-4e49-99e0-b4b68c8878bf', '3-001'),
	('9ffa1a39-edda-44a7-9fa7-08912c1e8303', '3-001'),
	('13c81b90-0035-4fa5-9160-76acd583e991', '3-003'),
	('845e4c44-55cf-441e-8ebb-c68eee11846d', '3-003'),
	('92d75bb7-6025-46bf-bc75-77cf5b933c18', '3-003');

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
