-- ============================================================================
-- Lot tspe-series-convexite : nœud et tag de 16 modèle(s)
-- ============================================================================
--   6bae4a03 « Cours : composée de deux fonctions et sa dérivée » (A1-cours-carte-composee.json) → TSPE-408, sur « Fonctions > Dérivation > fonctions composées »
--   958cc990 « Cours : écrire une fonction comme une composée » (A2-cours-ecrire-une-composee.json) → TSPE-407, sur « Fonctions > Dérivation > fonctions composées »
--   e2d6f4c3 « Méthode : produit, quotient ou composée pour dériver ? » (A3-methode-quelle-formule-pour-deriver.json) → TSPE-413, sur « Fonctions > Dérivation > fonctions composées »
--   9d8e3dd1 « Méthode : les étapes pour dériver une composée » (A4-methode-etapes-deriver-une-composee.json) → TSPE-408, sur « Fonctions > Dérivation > fonctions composées »
--   04493ccf « Méthode : de quoi dépend le signe de la dérivée d'une composée ? » (B1-methode-signe-de-la-derivee-d-une-composee.json) → TSPE-416, sur « Fonctions > Dérivation > variations et extremums »
--   b7d181d7 « Cours : la dérivée seconde » (C1-cours-carte-derivee-seconde.json) → TSPE-409, sur « Fonctions > Convexité > dérivée seconde »
--   ddf2124e « Cours : dérivée seconde de x³, de e^(kx), d'un trinôme » (C2-cours-calculer-une-derivee-seconde.json) → TSPE-409, sur « Fonctions > Convexité > dérivée seconde »
--   07c21a6f « Cours : fonction convexe, fonction concave » (D1-cours-carte-convexite.json) → TSPE-410, sur « Fonctions > Convexité > caractérisations »
--   bf866011 « Méthode : que regarder pour étudier la convexité ? » (D2-methode-que-regarder-pour-la-convexite.json) → TSPE-586, sur « Fonctions > Convexité > caractérisations »
--   11c4907f « Méthode : les étapes pour étudier la convexité » (D3-methode-etapes-etudier-la-convexite.json) → TSPE-586, sur « Fonctions > Convexité > caractérisations »
--   05e4d81e « Cours : point d'inflexion » (E1-cours-carte-point-d-inflexion.json) → TSPE-412, sur « Fonctions > Convexité > point d'inflexion »
--   ec3e3311 « Cours : vrai ou faux sur les points d'inflexion » (E2-cours-vrai-faux-point-d-inflexion.json) → TSPE-412, sur « Fonctions > Convexité > point d'inflexion »
--   0dedd3de « Méthode : quelle propriété pour démontrer une inégalité de convexité ? » (F1-methode-quelle-tangente-pour-une-inegalite.json) → TSPE-417, sur « Fonctions > Convexité > inégalités de convexité »
--   84fa055a « Méthode : les étapes d'une inégalité de convexité » (F2-methode-etapes-inegalite-de-convexite.json) → TSPE-417, sur « Fonctions > Convexité > inégalités de convexité »
--   08a60264 « Convexité en situation : le point d'inflexion d'une propagation » (G1-convexite-point-d-inflexion-en-situation.json) → TSPE-420, sur « Fonctions > Convexité »
--   7b5a733c « Convexité en situation : coût de production et coût marginal » (G2-convexite-cout-de-production.json) → TSPE-420, sur « Fonctions > Convexité »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-convexite. État relevé en prod le 2026-12-13.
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
--   from (values ('04493ccf-8595-4f73-94ac-f13eecb95fe3'::uuid), ('05e4d81e-fa66-4a92-8715-4cfe39b30abf'::uuid), ('07c21a6f-3b25-4b8c-9bfd-17f229878ae5'::uuid), ('08a60264-bc14-40df-a10f-406c8c578a14'::uuid), ('0dedd3de-b8a1-4849-bee1-d0b9db75a10e'::uuid), ('11c4907f-f86b-4fad-b5eb-0354568f9814'::uuid), ('6bae4a03-4252-4e0c-b34b-45c3ad351b20'::uuid), ('7b5a733c-eeca-400b-bfef-350e2a1810fa'::uuid), ('84fa055a-e096-40e1-9f68-14ac4e887e80'::uuid), ('958cc990-704d-4a91-8a4d-6361b37a92ec'::uuid), ('9d8e3dd1-9d67-4d03-8a68-95645051c405'::uuid), ('b7d181d7-3526-4819-90ae-8359240c520e'::uuid), ('bf866011-2684-4a39-8c12-d9d127afbee4'::uuid), ('ddf2124e-66fe-46ed-a25b-a38557bd28a3'::uuid), ('e2d6f4c3-12b4-4eed-989c-ef110c9464b0'::uuid), ('ec3e3311-403f-4e88-aa8c-f0fbb174eae0'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('6bae4a03-4252-4e0c-b34b-45c3ad351b20'::uuid, 'TSPE-408'),
-- 	('958cc990-704d-4a91-8a4d-6361b37a92ec'::uuid, 'TSPE-407'),
-- 	('e2d6f4c3-12b4-4eed-989c-ef110c9464b0'::uuid, 'TSPE-413'),
-- 	('9d8e3dd1-9d67-4d03-8a68-95645051c405'::uuid, 'TSPE-408'),
-- 	('04493ccf-8595-4f73-94ac-f13eecb95fe3'::uuid, 'TSPE-416'),
-- 	('b7d181d7-3526-4819-90ae-8359240c520e'::uuid, 'TSPE-409'),
-- 	('ddf2124e-66fe-46ed-a25b-a38557bd28a3'::uuid, 'TSPE-409'),
-- 	('07c21a6f-3b25-4b8c-9bfd-17f229878ae5'::uuid, 'TSPE-410'),
-- 	('bf866011-2684-4a39-8c12-d9d127afbee4'::uuid, 'TSPE-586'),
-- 	('11c4907f-f86b-4fad-b5eb-0354568f9814'::uuid, 'TSPE-586'),
-- 	('05e4d81e-fa66-4a92-8715-4cfe39b30abf'::uuid, 'TSPE-412'),
-- 	('ec3e3311-403f-4e88-aa8c-f0fbb174eae0'::uuid, 'TSPE-412'),
-- 	('0dedd3de-b8a1-4849-bee1-d0b9db75a10e'::uuid, 'TSPE-417'),
-- 	('84fa055a-e096-40e1-9f68-14ac4e887e80'::uuid, 'TSPE-417'),
-- 	('08a60264-bc14-40df-a10f-406c8c578a14'::uuid, 'TSPE-420'),
-- 	('7b5a733c-eeca-400b-bfef-350e2a1810fa'::uuid, 'TSPE-420')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('6bae4a03-4252-4e0c-b34b-45c3ad351b20'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('958cc990-704d-4a91-8a4d-6361b37a92ec'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('e2d6f4c3-12b4-4eed-989c-ef110c9464b0'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('9d8e3dd1-9d67-4d03-8a68-95645051c405'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('04493ccf-8595-4f73-94ac-f13eecb95fe3'::uuid, 'Fonctions', 'Dérivation', 'variations et extremums'::text),
-- 	('b7d181d7-3526-4819-90ae-8359240c520e'::uuid, 'Fonctions', 'Convexité', 'dérivée seconde'::text),
-- 	('ddf2124e-66fe-46ed-a25b-a38557bd28a3'::uuid, 'Fonctions', 'Convexité', 'dérivée seconde'::text),
-- 	('07c21a6f-3b25-4b8c-9bfd-17f229878ae5'::uuid, 'Fonctions', 'Convexité', 'caractérisations'::text),
-- 	('bf866011-2684-4a39-8c12-d9d127afbee4'::uuid, 'Fonctions', 'Convexité', 'caractérisations'::text),
-- 	('11c4907f-f86b-4fad-b5eb-0354568f9814'::uuid, 'Fonctions', 'Convexité', 'caractérisations'::text),
-- 	('05e4d81e-fa66-4a92-8715-4cfe39b30abf'::uuid, 'Fonctions', 'Convexité', 'point d''inflexion'::text),
-- 	('ec3e3311-403f-4e88-aa8c-f0fbb174eae0'::uuid, 'Fonctions', 'Convexité', 'point d''inflexion'::text),
-- 	('0dedd3de-b8a1-4849-bee1-d0b9db75a10e'::uuid, 'Fonctions', 'Convexité', 'inégalités de convexité'::text),
-- 	('84fa055a-e096-40e1-9f68-14ac4e887e80'::uuid, 'Fonctions', 'Convexité', 'inégalités de convexité'::text),
-- 	('08a60264-bc14-40df-a10f-406c8c578a14'::uuid, 'Fonctions', 'Convexité', null::text),
-- 	('7b5a733c-eeca-400b-bfef-350e2a1810fa'::uuid, 'Fonctions', 'Convexité', null::text)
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
	('6bae4a03-4252-4e0c-b34b-45c3ad351b20', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('958cc990-704d-4a91-8a4d-6361b37a92ec', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('e2d6f4c3-12b4-4eed-989c-ef110c9464b0', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('9d8e3dd1-9d67-4d03-8a68-95645051c405', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('04493ccf-8595-4f73-94ac-f13eecb95fe3', 'Fonctions', 'Dérivation', 'variations et extremums'),
	('b7d181d7-3526-4819-90ae-8359240c520e', 'Fonctions', 'Convexité', 'dérivée seconde'),
	('ddf2124e-66fe-46ed-a25b-a38557bd28a3', 'Fonctions', 'Convexité', 'dérivée seconde'),
	('07c21a6f-3b25-4b8c-9bfd-17f229878ae5', 'Fonctions', 'Convexité', 'caractérisations'),
	('bf866011-2684-4a39-8c12-d9d127afbee4', 'Fonctions', 'Convexité', 'caractérisations'),
	('11c4907f-f86b-4fad-b5eb-0354568f9814', 'Fonctions', 'Convexité', 'caractérisations'),
	('05e4d81e-fa66-4a92-8715-4cfe39b30abf', 'Fonctions', 'Convexité', 'point d''inflexion'),
	('ec3e3311-403f-4e88-aa8c-f0fbb174eae0', 'Fonctions', 'Convexité', 'point d''inflexion'),
	('0dedd3de-b8a1-4849-bee1-d0b9db75a10e', 'Fonctions', 'Convexité', 'inégalités de convexité'),
	('84fa055a-e096-40e1-9f68-14ac4e887e80', 'Fonctions', 'Convexité', 'inégalités de convexité'),
	('08a60264-bc14-40df-a10f-406c8c578a14', 'Fonctions', 'Convexité', null),
	('7b5a733c-eeca-400b-bfef-350e2a1810fa', 'Fonctions', 'Convexité', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('6bae4a03-4252-4e0c-b34b-45c3ad351b20', 'TSPE-408'),
	('958cc990-704d-4a91-8a4d-6361b37a92ec', 'TSPE-407'),
	('e2d6f4c3-12b4-4eed-989c-ef110c9464b0', 'TSPE-413'),
	('9d8e3dd1-9d67-4d03-8a68-95645051c405', 'TSPE-408'),
	('04493ccf-8595-4f73-94ac-f13eecb95fe3', 'TSPE-416'),
	('b7d181d7-3526-4819-90ae-8359240c520e', 'TSPE-409'),
	('ddf2124e-66fe-46ed-a25b-a38557bd28a3', 'TSPE-409'),
	('07c21a6f-3b25-4b8c-9bfd-17f229878ae5', 'TSPE-410'),
	('bf866011-2684-4a39-8c12-d9d127afbee4', 'TSPE-586'),
	('11c4907f-f86b-4fad-b5eb-0354568f9814', 'TSPE-586'),
	('05e4d81e-fa66-4a92-8715-4cfe39b30abf', 'TSPE-412'),
	('ec3e3311-403f-4e88-aa8c-f0fbb174eae0', 'TSPE-412'),
	('0dedd3de-b8a1-4849-bee1-d0b9db75a10e', 'TSPE-417'),
	('84fa055a-e096-40e1-9f68-14ac4e887e80', 'TSPE-417'),
	('08a60264-bc14-40df-a10f-406c8c578a14', 'TSPE-420'),
	('7b5a733c-eeca-400b-bfef-350e2a1810fa', 'TSPE-420');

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
	if v_presents not in (0, 16) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 16', v_presents;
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
