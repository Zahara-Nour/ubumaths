-- ============================================================================
-- Lot 1spe_series_produit_scalaire : nœud et tag de 18 modèle(s)
-- ============================================================================
--   0ebecd18 « Carte : produit scalaire par la projection et par le cosinus » (A1-carte-projection-et-cosinus.json) → 1SPE-310, sur « Géométrie > Produit scalaire > expressions du produit scalaire »
--   2459c177 « Cours : le signe du produit scalaire » (A2-cours-signe-du-produit-scalaire.json) → 1SPE-412, sur « Géométrie > Produit scalaire > expressions du produit scalaire »
--   22a2d052 « Carte : produit scalaire en base orthonormée » (B1-carte-produit-scalaire-en-base-orthonormee.json) → 1SPE-313, sur « Géométrie > Produit scalaire > expressions du produit scalaire »
--   f89bd36f « Cours : règles de calcul du produit scalaire » (C1-cours-regles-de-calcul.json) → 1SPE-312, sur « Géométrie > Produit scalaire > propriétés »
--   697cb2b9 « Carte : symétrie et bilinéarité du produit scalaire » (C2-carte-symetrie-et-bilinearite.json) → 1SPE-413, sur « Géométrie > Produit scalaire > propriétés »
--   5e286aae « Carte : orthogonalité et produit scalaire » (D1-carte-orthogonalite.json) → 1SPE-311, sur « Géométrie > Produit scalaire > propriétés »
--   042b5afc « Méthode : démontrer une perpendicularité » (D2-methode-demontrer-une-perpendicularite.json) → 1SPE-318, sur « Géométrie > Produit scalaire > propriétés »
--   31af88ed « Méthode : triangle rectangle par les coordonnées » (D3-methode-triangle-rectangle-par-les-coordonnees.json) → 1SPE-318, sur « Géométrie > Produit scalaire > propriétés »
--   a8ea6500 « Cours : produit scalaire à partir des normes » (E1-cours-produit-scalaire-a-partir-des-normes.json) → 1SPE-416, sur « Géométrie > Produit scalaire > angles et longueurs »
--   11218e79 « Carte : carré d'une somme de vecteurs, produit scalaire et normes » (E2-carte-carre-scalaire-et-normes.json) → 1SPE-315, sur « Géométrie > Produit scalaire > angles et longueurs »
--   99cc647a « Méthode : choisir l'expression du produit scalaire » (F1-methode-choisir-l-expression-du-produit-scalaire.json) → 1SPE-321, sur « Géométrie > Produit scalaire > expressions du produit scalaire »
--   008c9e6d « Carte : formule d'Al-Kashi et angle de deux vecteurs » (G1-carte-al-kashi-et-angle-de-deux-vecteurs.json) → 1SPE-316, sur « Géométrie > Produit scalaire > angles et longueurs »
--   78573563 « Méthode : que calculer dans un triangle, et avec quoi ? » (G2-methode-que-calculer-dans-un-triangle.json) → 1SPE-319, sur « Géométrie > Produit scalaire > angles et longueurs »
--   4ef1f870 « Méthode : mesurer un angle à partir des coordonnées » (G3-methode-mesurer-un-angle-par-les-coordonnees.json) → 1SPE-319, sur « Géométrie > Produit scalaire > angles et longueurs »
--   1a9dabc1 « Cours : transformation de MA·MB et cercle de diamètre [AB] » (H1-cours-transformation-de-ma-mb.json) → 1SPE-317, sur « Géométrie > Produit scalaire > lieux de points »
--   d61b12bb « Carte : MA·MB et cercle de diamètre [AB] » (H2-carte-cercle-de-diametre-ab.json) → 1SPE-317, sur « Géométrie > Produit scalaire > lieux de points »
--   04fd3737 « Problème : le travail d'une force » (J1-probleme-travail-d-une-force.json) → 1SPE-436, sur « Géométrie > Produit scalaire »
--   4df68d0d « Problème : l'angle d'une charpente » (J2-probleme-angle-d-une-charpente.json) → 1SPE-436, sur « Géométrie > Produit scalaire »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1spe-series-produit-scalaire. État relevé en prod le 2026-12-13.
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
--   from (values ('008c9e6d-67c0-4188-8d77-c07dd4a484f4'::uuid), ('042b5afc-b8fe-41ab-acd9-41d4a6f51f4b'::uuid), ('04fd3737-eade-4815-852a-e4c91158ef3c'::uuid), ('0ebecd18-cb12-4c00-a855-7f834fc1a254'::uuid), ('11218e79-7d10-45c9-b2bc-cf75f02791f2'::uuid), ('1a9dabc1-a0d9-495a-8e97-95163eba5f9e'::uuid), ('22a2d052-2950-476b-ae12-eebc4a742170'::uuid), ('2459c177-aa53-4f92-9fab-33e3f4d46f05'::uuid), ('31af88ed-8603-47fe-bf20-527fdcca6d6d'::uuid), ('4df68d0d-5e90-44aa-9730-21de33f336da'::uuid), ('4ef1f870-7da7-4b8f-91ae-fd184df25707'::uuid), ('5e286aae-842c-4922-91e9-d3955eb656fc'::uuid), ('697cb2b9-7a3a-4497-a47b-1cb5952f414f'::uuid), ('78573563-7bb4-40c8-81c0-066990b35308'::uuid), ('99cc647a-0d0c-4f85-9f20-dff3f81955f0'::uuid), ('a8ea6500-593a-4791-a058-723756adba20'::uuid), ('d61b12bb-7f0a-4080-a985-701ddf009f1a'::uuid), ('f89bd36f-092c-4293-9eda-c41253b06c02'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('0ebecd18-cb12-4c00-a855-7f834fc1a254'::uuid, '1SPE-310'),
-- 	('2459c177-aa53-4f92-9fab-33e3f4d46f05'::uuid, '1SPE-412'),
-- 	('22a2d052-2950-476b-ae12-eebc4a742170'::uuid, '1SPE-313'),
-- 	('f89bd36f-092c-4293-9eda-c41253b06c02'::uuid, '1SPE-312'),
-- 	('697cb2b9-7a3a-4497-a47b-1cb5952f414f'::uuid, '1SPE-413'),
-- 	('5e286aae-842c-4922-91e9-d3955eb656fc'::uuid, '1SPE-311'),
-- 	('042b5afc-b8fe-41ab-acd9-41d4a6f51f4b'::uuid, '1SPE-318'),
-- 	('31af88ed-8603-47fe-bf20-527fdcca6d6d'::uuid, '1SPE-318'),
-- 	('a8ea6500-593a-4791-a058-723756adba20'::uuid, '1SPE-416'),
-- 	('11218e79-7d10-45c9-b2bc-cf75f02791f2'::uuid, '1SPE-315'),
-- 	('99cc647a-0d0c-4f85-9f20-dff3f81955f0'::uuid, '1SPE-321'),
-- 	('008c9e6d-67c0-4188-8d77-c07dd4a484f4'::uuid, '1SPE-316'),
-- 	('78573563-7bb4-40c8-81c0-066990b35308'::uuid, '1SPE-319'),
-- 	('4ef1f870-7da7-4b8f-91ae-fd184df25707'::uuid, '1SPE-319'),
-- 	('1a9dabc1-a0d9-495a-8e97-95163eba5f9e'::uuid, '1SPE-317'),
-- 	('d61b12bb-7f0a-4080-a985-701ddf009f1a'::uuid, '1SPE-317'),
-- 	('04fd3737-eade-4815-852a-e4c91158ef3c'::uuid, '1SPE-436'),
-- 	('4df68d0d-5e90-44aa-9730-21de33f336da'::uuid, '1SPE-436')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('0ebecd18-cb12-4c00-a855-7f834fc1a254'::uuid, 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'::text),
-- 	('2459c177-aa53-4f92-9fab-33e3f4d46f05'::uuid, 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'::text),
-- 	('22a2d052-2950-476b-ae12-eebc4a742170'::uuid, 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'::text),
-- 	('f89bd36f-092c-4293-9eda-c41253b06c02'::uuid, 'Géométrie', 'Produit scalaire', 'propriétés'::text),
-- 	('697cb2b9-7a3a-4497-a47b-1cb5952f414f'::uuid, 'Géométrie', 'Produit scalaire', 'propriétés'::text),
-- 	('5e286aae-842c-4922-91e9-d3955eb656fc'::uuid, 'Géométrie', 'Produit scalaire', 'propriétés'::text),
-- 	('042b5afc-b8fe-41ab-acd9-41d4a6f51f4b'::uuid, 'Géométrie', 'Produit scalaire', 'propriétés'::text),
-- 	('31af88ed-8603-47fe-bf20-527fdcca6d6d'::uuid, 'Géométrie', 'Produit scalaire', 'propriétés'::text),
-- 	('a8ea6500-593a-4791-a058-723756adba20'::uuid, 'Géométrie', 'Produit scalaire', 'angles et longueurs'::text),
-- 	('11218e79-7d10-45c9-b2bc-cf75f02791f2'::uuid, 'Géométrie', 'Produit scalaire', 'angles et longueurs'::text),
-- 	('99cc647a-0d0c-4f85-9f20-dff3f81955f0'::uuid, 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'::text),
-- 	('008c9e6d-67c0-4188-8d77-c07dd4a484f4'::uuid, 'Géométrie', 'Produit scalaire', 'angles et longueurs'::text),
-- 	('78573563-7bb4-40c8-81c0-066990b35308'::uuid, 'Géométrie', 'Produit scalaire', 'angles et longueurs'::text),
-- 	('4ef1f870-7da7-4b8f-91ae-fd184df25707'::uuid, 'Géométrie', 'Produit scalaire', 'angles et longueurs'::text),
-- 	('1a9dabc1-a0d9-495a-8e97-95163eba5f9e'::uuid, 'Géométrie', 'Produit scalaire', 'lieux de points'::text),
-- 	('d61b12bb-7f0a-4080-a985-701ddf009f1a'::uuid, 'Géométrie', 'Produit scalaire', 'lieux de points'::text),
-- 	('04fd3737-eade-4815-852a-e4c91158ef3c'::uuid, 'Géométrie', 'Produit scalaire', null::text),
-- 	('4df68d0d-5e90-44aa-9730-21de33f336da'::uuid, 'Géométrie', 'Produit scalaire', null::text)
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
	('0ebecd18-cb12-4c00-a855-7f834fc1a254', 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'),
	('2459c177-aa53-4f92-9fab-33e3f4d46f05', 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'),
	('22a2d052-2950-476b-ae12-eebc4a742170', 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'),
	('f89bd36f-092c-4293-9eda-c41253b06c02', 'Géométrie', 'Produit scalaire', 'propriétés'),
	('697cb2b9-7a3a-4497-a47b-1cb5952f414f', 'Géométrie', 'Produit scalaire', 'propriétés'),
	('5e286aae-842c-4922-91e9-d3955eb656fc', 'Géométrie', 'Produit scalaire', 'propriétés'),
	('042b5afc-b8fe-41ab-acd9-41d4a6f51f4b', 'Géométrie', 'Produit scalaire', 'propriétés'),
	('31af88ed-8603-47fe-bf20-527fdcca6d6d', 'Géométrie', 'Produit scalaire', 'propriétés'),
	('a8ea6500-593a-4791-a058-723756adba20', 'Géométrie', 'Produit scalaire', 'angles et longueurs'),
	('11218e79-7d10-45c9-b2bc-cf75f02791f2', 'Géométrie', 'Produit scalaire', 'angles et longueurs'),
	('99cc647a-0d0c-4f85-9f20-dff3f81955f0', 'Géométrie', 'Produit scalaire', 'expressions du produit scalaire'),
	('008c9e6d-67c0-4188-8d77-c07dd4a484f4', 'Géométrie', 'Produit scalaire', 'angles et longueurs'),
	('78573563-7bb4-40c8-81c0-066990b35308', 'Géométrie', 'Produit scalaire', 'angles et longueurs'),
	('4ef1f870-7da7-4b8f-91ae-fd184df25707', 'Géométrie', 'Produit scalaire', 'angles et longueurs'),
	('1a9dabc1-a0d9-495a-8e97-95163eba5f9e', 'Géométrie', 'Produit scalaire', 'lieux de points'),
	('d61b12bb-7f0a-4080-a985-701ddf009f1a', 'Géométrie', 'Produit scalaire', 'lieux de points'),
	('04fd3737-eade-4815-852a-e4c91158ef3c', 'Géométrie', 'Produit scalaire', null),
	('4df68d0d-5e90-44aa-9730-21de33f336da', 'Géométrie', 'Produit scalaire', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('0ebecd18-cb12-4c00-a855-7f834fc1a254', '1SPE-310'),
	('2459c177-aa53-4f92-9fab-33e3f4d46f05', '1SPE-412'),
	('22a2d052-2950-476b-ae12-eebc4a742170', '1SPE-313'),
	('f89bd36f-092c-4293-9eda-c41253b06c02', '1SPE-312'),
	('697cb2b9-7a3a-4497-a47b-1cb5952f414f', '1SPE-413'),
	('5e286aae-842c-4922-91e9-d3955eb656fc', '1SPE-311'),
	('042b5afc-b8fe-41ab-acd9-41d4a6f51f4b', '1SPE-318'),
	('31af88ed-8603-47fe-bf20-527fdcca6d6d', '1SPE-318'),
	('a8ea6500-593a-4791-a058-723756adba20', '1SPE-416'),
	('11218e79-7d10-45c9-b2bc-cf75f02791f2', '1SPE-315'),
	('99cc647a-0d0c-4f85-9f20-dff3f81955f0', '1SPE-321'),
	('008c9e6d-67c0-4188-8d77-c07dd4a484f4', '1SPE-316'),
	('78573563-7bb4-40c8-81c0-066990b35308', '1SPE-319'),
	('4ef1f870-7da7-4b8f-91ae-fd184df25707', '1SPE-319'),
	('1a9dabc1-a0d9-495a-8e97-95163eba5f9e', '1SPE-317'),
	('d61b12bb-7f0a-4080-a985-701ddf009f1a', '1SPE-317'),
	('04fd3737-eade-4815-852a-e4c91158ef3c', '1SPE-436'),
	('4df68d0d-5e90-44aa-9730-21de33f336da', '1SPE-436');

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
	if v_presents not in (0, 18) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 18', v_presents;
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
