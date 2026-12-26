-- ============================================================================
-- Lot 6e_cercle : nœud et tag de 13 modèle(s)
-- ============================================================================
--   11f55c05 « Cours : la distance entre deux points » (C1-cours-carte-distance-deux-points.json) → 6-160, sur « Géométrie > Figures planes > cercle »
--   5f9478ab « Cours : vrai ou faux sur la distance entre deux points » (C2-cours-vrai-faux-distance.json) → 6-160, sur « Géométrie > Figures planes > cercle »
--   7b64a012 « Cours : le milieu d'un segment » (C3-cours-carte-milieu-segment.json) → 6-161, sur « Géométrie > Figures planes > cercle »
--   2f445b16 « Cours : vrai ou faux sur le milieu d'un segment » (C4-cours-vrai-faux-milieu.json) → 6-161, sur « Géométrie > Figures planes > cercle »
--   337668b5 « Cours : centre, rayon, diamètre, corde, disque » (C5-cours-carte-vocabulaire-cercle.json) → 6-162, sur « Géométrie > Figures planes > cercle »
--   d0bedad1 « Cours : vrai ou faux sur le vocabulaire du cercle » (C6-cours-vrai-faux-vocabulaire-cercle.json) → 6-162, sur « Géométrie > Figures planes > cercle »
--   37d17590 « Cours : le cercle et le disque, des ensembles de points » (C7-cours-carte-cercle-disque-ensembles.json) → 6-163, sur « Géométrie > Figures planes > cercle »
--   bdad4a19 « Méthode : savoir si un point est sur un segment d'après trois longueurs » (M1-methode-point-sur-segment.json) → 6-160, sur « Géométrie > Figures planes > cercle »
--   2a37e79d « Méthode : ce qu'il faut vérifier pour prouver qu'un point est un milieu » (M2-methode-prouver-milieu.json) → 6-161, sur « Géométrie > Figures planes > cercle »
--   30122acc « Méthode : placer le milieu d'un segment à la règle graduée » (M3-methode-placer-milieu.json) → 6-161, sur « Géométrie > Figures planes > cercle »
--   2ba9aca2 « Méthode : tracer le cercle de diamètre [AB] » (M4-methode-cercle-de-diametre.json) → 6-162, sur « Géométrie > Figures planes > cercle »
--   40b6689d « Méthode : choisir l'ouverture du compas pour un diamètre donné » (M5-methode-ouverture-compas-diametre.json) → 6-162, sur « Géométrie > Figures planes > cercle »
--   7fe66b05 « Méthode : que tracer pour trouver des points à des distances données de deux points » (M6-methode-points-a-distance-de-deux-points.json) → 6-164, sur « Géométrie > Figures planes > cercle »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-cercle. État relevé en prod le 2026-12-13.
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
--   from (values ('11f55c05-267f-4db2-9623-6ffd3e14185d'::uuid), ('2a37e79d-e9f7-4989-ac10-291b5385cec0'::uuid), ('2ba9aca2-f657-4ac1-987f-ec8a5b825178'::uuid), ('2f445b16-b4d4-4f14-9c5c-c2915369b126'::uuid), ('30122acc-1b30-4182-8810-59904e412743'::uuid), ('337668b5-812a-46d8-8e81-20f9ee7d195a'::uuid), ('37d17590-ce6b-4285-b667-e0b9bdef9210'::uuid), ('40b6689d-7a38-4913-b51f-d083390d80c8'::uuid), ('5f9478ab-56bb-4b5c-9fee-5a595b1f3271'::uuid), ('7b64a012-8fa8-4a3b-b737-79f5d43ead66'::uuid), ('7fe66b05-4e09-40e3-b2cc-eb18e9386e2a'::uuid), ('bdad4a19-2a44-473d-a4e0-8ccd26831e83'::uuid), ('d0bedad1-4f1d-4674-9ece-d878ee61c348'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('11f55c05-267f-4db2-9623-6ffd3e14185d'::uuid, '6-160'),
-- 	('5f9478ab-56bb-4b5c-9fee-5a595b1f3271'::uuid, '6-160'),
-- 	('7b64a012-8fa8-4a3b-b737-79f5d43ead66'::uuid, '6-161'),
-- 	('2f445b16-b4d4-4f14-9c5c-c2915369b126'::uuid, '6-161'),
-- 	('337668b5-812a-46d8-8e81-20f9ee7d195a'::uuid, '6-162'),
-- 	('d0bedad1-4f1d-4674-9ece-d878ee61c348'::uuid, '6-162'),
-- 	('37d17590-ce6b-4285-b667-e0b9bdef9210'::uuid, '6-163'),
-- 	('bdad4a19-2a44-473d-a4e0-8ccd26831e83'::uuid, '6-160'),
-- 	('2a37e79d-e9f7-4989-ac10-291b5385cec0'::uuid, '6-161'),
-- 	('30122acc-1b30-4182-8810-59904e412743'::uuid, '6-161'),
-- 	('2ba9aca2-f657-4ac1-987f-ec8a5b825178'::uuid, '6-162'),
-- 	('40b6689d-7a38-4913-b51f-d083390d80c8'::uuid, '6-162'),
-- 	('7fe66b05-4e09-40e3-b2cc-eb18e9386e2a'::uuid, '6-164')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('11f55c05-267f-4db2-9623-6ffd3e14185d'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('5f9478ab-56bb-4b5c-9fee-5a595b1f3271'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('7b64a012-8fa8-4a3b-b737-79f5d43ead66'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('2f445b16-b4d4-4f14-9c5c-c2915369b126'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('337668b5-812a-46d8-8e81-20f9ee7d195a'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('d0bedad1-4f1d-4674-9ece-d878ee61c348'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('37d17590-ce6b-4285-b667-e0b9bdef9210'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('bdad4a19-2a44-473d-a4e0-8ccd26831e83'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('2a37e79d-e9f7-4989-ac10-291b5385cec0'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('30122acc-1b30-4182-8810-59904e412743'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('2ba9aca2-f657-4ac1-987f-ec8a5b825178'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('40b6689d-7a38-4913-b51f-d083390d80c8'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text),
-- 	('7fe66b05-4e09-40e3-b2cc-eb18e9386e2a'::uuid, 'Géométrie', 'Figures planes', 'cercle'::text)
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
	('11f55c05-267f-4db2-9623-6ffd3e14185d', 'Géométrie', 'Figures planes', 'cercle'),
	('5f9478ab-56bb-4b5c-9fee-5a595b1f3271', 'Géométrie', 'Figures planes', 'cercle'),
	('7b64a012-8fa8-4a3b-b737-79f5d43ead66', 'Géométrie', 'Figures planes', 'cercle'),
	('2f445b16-b4d4-4f14-9c5c-c2915369b126', 'Géométrie', 'Figures planes', 'cercle'),
	('337668b5-812a-46d8-8e81-20f9ee7d195a', 'Géométrie', 'Figures planes', 'cercle'),
	('d0bedad1-4f1d-4674-9ece-d878ee61c348', 'Géométrie', 'Figures planes', 'cercle'),
	('37d17590-ce6b-4285-b667-e0b9bdef9210', 'Géométrie', 'Figures planes', 'cercle'),
	('bdad4a19-2a44-473d-a4e0-8ccd26831e83', 'Géométrie', 'Figures planes', 'cercle'),
	('2a37e79d-e9f7-4989-ac10-291b5385cec0', 'Géométrie', 'Figures planes', 'cercle'),
	('30122acc-1b30-4182-8810-59904e412743', 'Géométrie', 'Figures planes', 'cercle'),
	('2ba9aca2-f657-4ac1-987f-ec8a5b825178', 'Géométrie', 'Figures planes', 'cercle'),
	('40b6689d-7a38-4913-b51f-d083390d80c8', 'Géométrie', 'Figures planes', 'cercle'),
	('7fe66b05-4e09-40e3-b2cc-eb18e9386e2a', 'Géométrie', 'Figures planes', 'cercle');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('11f55c05-267f-4db2-9623-6ffd3e14185d', '6-160'),
	('5f9478ab-56bb-4b5c-9fee-5a595b1f3271', '6-160'),
	('7b64a012-8fa8-4a3b-b737-79f5d43ead66', '6-161'),
	('2f445b16-b4d4-4f14-9c5c-c2915369b126', '6-161'),
	('337668b5-812a-46d8-8e81-20f9ee7d195a', '6-162'),
	('d0bedad1-4f1d-4674-9ece-d878ee61c348', '6-162'),
	('37d17590-ce6b-4285-b667-e0b9bdef9210', '6-163'),
	('bdad4a19-2a44-473d-a4e0-8ccd26831e83', '6-160'),
	('2a37e79d-e9f7-4989-ac10-291b5385cec0', '6-161'),
	('30122acc-1b30-4182-8810-59904e412743', '6-161'),
	('2ba9aca2-f657-4ac1-987f-ec8a5b825178', '6-162'),
	('40b6689d-7a38-4913-b51f-d083390d80c8', '6-162'),
	('7fe66b05-4e09-40e3-b2cc-eb18e9386e2a', '6-164');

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
	if v_presents not in (0, 13) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 13', v_presents;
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
