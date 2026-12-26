-- ============================================================================
-- Lot 4_series_fractions : nœud et tag de 12 modèle(s)
-- ============================================================================
--   5084cdd6 « Carte : simplifier une fraction » (01-C1-carte-simplifier.json) → 4-005, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   621da6dc « Cours : simplifier une fraction, vrai ou faux » (02-C2-vrai-faux-simplifier.json) → 4-005, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   13f6fed9 « Méthode : simplifier une fraction, que faire ? » (03-M1-methode-simplifier.json) → 4-005, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   75e98bc6 « Carte : nombre rationnel et opposé » (04-C3-carte-rationnel.json) → 4-006, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   542b3062 « Cours : nombre rationnel, vrai ou faux » (05-C4-vrai-faux-rationnel.json) → 4-006, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   6f5df329 « Cours : opposé d'un nombre rationnel, vrai ou faux » (06-C5-vrai-faux-oppose.json) → 4-007, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   30674857 « Carte : multiplier des fractions » (07-C6-carte-multiplier.json) → 4-008, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   38d93fe1 « Cours : produit de fractions, vrai ou faux » (08-C7-vrai-faux-produit.json) → 4-008, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   27a04986 « Méthode : produit de fractions, par quoi commencer ? » (09-M2-methode-produit.json) → 4-008, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   c7e9c401 « Carte : fraction d'une fraction » (10-C8-carte-fraction-fraction.json) → 4-009, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   0cae96ae « Cours : fraction d'une fraction, vrai ou faux » (11-C9-vrai-faux-fraction-fraction.json) → 4-009, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   077c297a « Méthode : fraction d'une fraction, quel calcul ? » (12-M3-methode-fraction-fraction.json) → 4-074, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-fractions. État relevé en prod le 2026-12-18.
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
--   from (values ('077c297a-4f06-4ae4-b754-36a587464ebf'::uuid), ('0cae96ae-f7c1-4a6f-9f5b-5437647c7a44'::uuid), ('13f6fed9-c3ef-422a-9b6c-352954edfd21'::uuid), ('27a04986-3c78-42bc-9e47-2d68f0cc3d6c'::uuid), ('30674857-ca3c-4531-be80-38a3a5ec79b2'::uuid), ('38d93fe1-2a10-48e8-9d1c-8fc7144fb78a'::uuid), ('5084cdd6-b8f2-438c-a516-8d770e20adc1'::uuid), ('542b3062-5c99-4045-8008-48166d3c193d'::uuid), ('621da6dc-6094-40ef-8ec5-ac72e84ddf08'::uuid), ('6f5df329-5f2e-4096-a9af-21723b39445f'::uuid), ('75e98bc6-8964-405f-afce-7be331e31b21'::uuid), ('c7e9c401-66b1-4316-a937-8a4127857502'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('5084cdd6-b8f2-438c-a516-8d770e20adc1'::uuid, '4-005'),
-- 	('621da6dc-6094-40ef-8ec5-ac72e84ddf08'::uuid, '4-005'),
-- 	('13f6fed9-c3ef-422a-9b6c-352954edfd21'::uuid, '4-005'),
-- 	('75e98bc6-8964-405f-afce-7be331e31b21'::uuid, '4-006'),
-- 	('542b3062-5c99-4045-8008-48166d3c193d'::uuid, '4-006'),
-- 	('6f5df329-5f2e-4096-a9af-21723b39445f'::uuid, '4-007'),
-- 	('30674857-ca3c-4531-be80-38a3a5ec79b2'::uuid, '4-008'),
-- 	('38d93fe1-2a10-48e8-9d1c-8fc7144fb78a'::uuid, '4-008'),
-- 	('27a04986-3c78-42bc-9e47-2d68f0cc3d6c'::uuid, '4-008'),
-- 	('c7e9c401-66b1-4316-a937-8a4127857502'::uuid, '4-009'),
-- 	('0cae96ae-f7c1-4a6f-9f5b-5437647c7a44'::uuid, '4-009'),
-- 	('077c297a-4f06-4ae4-b754-36a587464ebf'::uuid, '4-074')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('5084cdd6-b8f2-438c-a516-8d770e20adc1'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('621da6dc-6094-40ef-8ec5-ac72e84ddf08'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('13f6fed9-c3ef-422a-9b6c-352954edfd21'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('75e98bc6-8964-405f-afce-7be331e31b21'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('542b3062-5c99-4045-8008-48166d3c193d'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('6f5df329-5f2e-4096-a9af-21723b39445f'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('30674857-ca3c-4531-be80-38a3a5ec79b2'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('38d93fe1-2a10-48e8-9d1c-8fc7144fb78a'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('27a04986-3c78-42bc-9e47-2d68f0cc3d6c'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('c7e9c401-66b1-4316-a937-8a4127857502'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('0cae96ae-f7c1-4a6f-9f5b-5437647c7a44'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('077c297a-4f06-4ae4-b754-36a587464ebf'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text)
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
	('5084cdd6-b8f2-438c-a516-8d770e20adc1', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('621da6dc-6094-40ef-8ec5-ac72e84ddf08', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('13f6fed9-c3ef-422a-9b6c-352954edfd21', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('75e98bc6-8964-405f-afce-7be331e31b21', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('542b3062-5c99-4045-8008-48166d3c193d', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('6f5df329-5f2e-4096-a9af-21723b39445f', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('30674857-ca3c-4531-be80-38a3a5ec79b2', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('38d93fe1-2a10-48e8-9d1c-8fc7144fb78a', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('27a04986-3c78-42bc-9e47-2d68f0cc3d6c', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('c7e9c401-66b1-4316-a937-8a4127857502', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('0cae96ae-f7c1-4a6f-9f5b-5437647c7a44', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('077c297a-4f06-4ae4-b754-36a587464ebf', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('5084cdd6-b8f2-438c-a516-8d770e20adc1', '4-005'),
	('621da6dc-6094-40ef-8ec5-ac72e84ddf08', '4-005'),
	('13f6fed9-c3ef-422a-9b6c-352954edfd21', '4-005'),
	('75e98bc6-8964-405f-afce-7be331e31b21', '4-006'),
	('542b3062-5c99-4045-8008-48166d3c193d', '4-006'),
	('6f5df329-5f2e-4096-a9af-21723b39445f', '4-007'),
	('30674857-ca3c-4531-be80-38a3a5ec79b2', '4-008'),
	('38d93fe1-2a10-48e8-9d1c-8fc7144fb78a', '4-008'),
	('27a04986-3c78-42bc-9e47-2d68f0cc3d6c', '4-008'),
	('c7e9c401-66b1-4316-a937-8a4127857502', '4-009'),
	('0cae96ae-f7c1-4a6f-9f5b-5437647c7a44', '4-009'),
	('077c297a-4f06-4ae4-b754-36a587464ebf', '4-074');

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
	if v_presents not in (0, 12) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 12', v_presents;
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
