-- ============================================================================
-- Lot 6e_series_operations : nœud et tag de 14 modèle(s)
-- ============================================================================
--   e5f7989a « Cours : poser une addition ou une soustraction de nombres décimaux » (C1-cours-carte-poser-addition-soustraction.json) → 6-114, sur « Nombres et calculs > Décimaux : calculs > addition »
--   a8565b30 « Cours : vrai ou faux sur l'addition et la soustraction de décimaux » (C2-cours-vrai-faux-addition-soustraction.json) → 6-198, sur « Nombres et calculs > Décimaux : calculs > soustraction »
--   7446db43 « Cours : multiplier par 0,1 ; 0,01 ; 0,001 » (C3-cours-carte-multiplier-par-0-1.json) → 6-116, sur « Nombres et calculs > Décimaux : calculs »
--   17784023 « Cours : vrai ou faux sur la multiplication par 0,1 ; 0,01 ; 0,001 » (C4-cours-vrai-faux-multiplier-par-0-1.json) → 6-115, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   7c3e1d5d « Cours : multiplier deux nombres décimaux » (C5-cours-carte-produit-de-decimaux.json) → 6-118, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   74d1d892 « Cours : vrai ou faux sur le produit de deux décimaux » (C6-cours-vrai-faux-produit-de-decimaux.json) → 6-117, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   61ecc488 « Méthode : choisir les termes à regrouper dans une somme de décimaux » (M1-methode-regrouper-somme-entiere.json) → 6-114, sur « Nombres et calculs > Décimaux : calculs > addition »
--   d1f8ef29 « Méthode : ajouter ou soustraire 1,9 de tête en compensant » (M2-methode-compenser-1-9.json) → 6-198, sur « Nombres et calculs > Décimaux : calculs > soustraction »
--   f2b6a2bc « Méthode : multiplier un décimal par 0,01 ou par 0,001 » (M3-methode-multiplier-par-0-01.json) → 6-115, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   a77e20d1 « Méthode : les étapes du calcul d'un produit de deux décimaux » (M4-methode-etapes-produit-de-decimaux.json) → 6-118, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   77948f7d « Méthode : choisir les facteurs à regrouper dans un produit » (M5-methode-regrouper-facteurs.json) → 6-118, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   6b62535b « Méthode : choisir le calcul qui donne un ordre de grandeur » (M6-methode-calcul-de-controle.json) → 6-119, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   33305f4f « Méthode : juger un résultat avec un ordre de grandeur » (M7-methode-resultat-vraisemblable.json) → 6-119, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   607ad9c5 « Méthode : choisir l'opération dans un problème de produit de décimaux » (M8-methode-choisir-l-operation.json) → 6-120, sur « Nombres et calculs > Décimaux : calculs > multiplication »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-operations. État relevé en prod le 2026-12-13.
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
--   from (values ('17784023-3d76-4e28-9f08-2619831b0e7a'::uuid), ('33305f4f-7e84-4cdc-a8a5-7f054dc1e83b'::uuid), ('607ad9c5-049e-402e-ad26-4dc2a8c05c31'::uuid), ('61ecc488-87ec-475e-a045-6585b73d8d59'::uuid), ('6b62535b-3849-4751-8107-59e558169d85'::uuid), ('7446db43-3bf0-409f-a5b5-7ef75a413a9c'::uuid), ('74d1d892-074d-43a2-8b76-bc428a181f9d'::uuid), ('77948f7d-1c1b-4be7-baf9-b170d922906d'::uuid), ('7c3e1d5d-5dcd-4951-a44b-acf526d8fad2'::uuid), ('a77e20d1-e1c7-4bde-a5ae-c3f03ebb3a31'::uuid), ('a8565b30-2fa4-46ee-aa8a-93a639c7c159'::uuid), ('d1f8ef29-6946-423f-a885-7365b39cac3c'::uuid), ('e5f7989a-08db-4d8f-b208-a450001f0d53'::uuid), ('f2b6a2bc-1a43-4d78-aeaf-658d43f447f1'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('e5f7989a-08db-4d8f-b208-a450001f0d53'::uuid, '6-114'),
-- 	('a8565b30-2fa4-46ee-aa8a-93a639c7c159'::uuid, '6-198'),
-- 	('7446db43-3bf0-409f-a5b5-7ef75a413a9c'::uuid, '6-116'),
-- 	('17784023-3d76-4e28-9f08-2619831b0e7a'::uuid, '6-115'),
-- 	('7c3e1d5d-5dcd-4951-a44b-acf526d8fad2'::uuid, '6-118'),
-- 	('74d1d892-074d-43a2-8b76-bc428a181f9d'::uuid, '6-117'),
-- 	('61ecc488-87ec-475e-a045-6585b73d8d59'::uuid, '6-114'),
-- 	('d1f8ef29-6946-423f-a885-7365b39cac3c'::uuid, '6-198'),
-- 	('f2b6a2bc-1a43-4d78-aeaf-658d43f447f1'::uuid, '6-115'),
-- 	('a77e20d1-e1c7-4bde-a5ae-c3f03ebb3a31'::uuid, '6-118'),
-- 	('77948f7d-1c1b-4be7-baf9-b170d922906d'::uuid, '6-118'),
-- 	('6b62535b-3849-4751-8107-59e558169d85'::uuid, '6-119'),
-- 	('33305f4f-7e84-4cdc-a8a5-7f054dc1e83b'::uuid, '6-119'),
-- 	('607ad9c5-049e-402e-ad26-4dc2a8c05c31'::uuid, '6-120')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('e5f7989a-08db-4d8f-b208-a450001f0d53'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'addition'::text),
-- 	('a8565b30-2fa4-46ee-aa8a-93a639c7c159'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'::text),
-- 	('7446db43-3bf0-409f-a5b5-7ef75a413a9c'::uuid, 'Nombres et calculs', 'Décimaux : calculs', null::text),
-- 	('17784023-3d76-4e28-9f08-2619831b0e7a'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text),
-- 	('7c3e1d5d-5dcd-4951-a44b-acf526d8fad2'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text),
-- 	('74d1d892-074d-43a2-8b76-bc428a181f9d'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text),
-- 	('61ecc488-87ec-475e-a045-6585b73d8d59'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'addition'::text),
-- 	('d1f8ef29-6946-423f-a885-7365b39cac3c'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'::text),
-- 	('f2b6a2bc-1a43-4d78-aeaf-658d43f447f1'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text),
-- 	('a77e20d1-e1c7-4bde-a5ae-c3f03ebb3a31'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text),
-- 	('77948f7d-1c1b-4be7-baf9-b170d922906d'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text),
-- 	('6b62535b-3849-4751-8107-59e558169d85'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('33305f4f-7e84-4cdc-a8a5-7f054dc1e83b'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('607ad9c5-049e-402e-ad26-4dc2a8c05c31'::uuid, 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'::text)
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
	('e5f7989a-08db-4d8f-b208-a450001f0d53', 'Nombres et calculs', 'Décimaux : calculs', 'addition'),
	('a8565b30-2fa4-46ee-aa8a-93a639c7c159', 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'),
	('7446db43-3bf0-409f-a5b5-7ef75a413a9c', 'Nombres et calculs', 'Décimaux : calculs', null),
	('17784023-3d76-4e28-9f08-2619831b0e7a', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'),
	('7c3e1d5d-5dcd-4951-a44b-acf526d8fad2', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'),
	('74d1d892-074d-43a2-8b76-bc428a181f9d', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'),
	('61ecc488-87ec-475e-a045-6585b73d8d59', 'Nombres et calculs', 'Décimaux : calculs', 'addition'),
	('d1f8ef29-6946-423f-a885-7365b39cac3c', 'Nombres et calculs', 'Décimaux : calculs', 'soustraction'),
	('f2b6a2bc-1a43-4d78-aeaf-658d43f447f1', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'),
	('a77e20d1-e1c7-4bde-a5ae-c3f03ebb3a31', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'),
	('77948f7d-1c1b-4be7-baf9-b170d922906d', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication'),
	('6b62535b-3849-4751-8107-59e558169d85', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('33305f4f-7e84-4cdc-a8a5-7f054dc1e83b', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('607ad9c5-049e-402e-ad26-4dc2a8c05c31', 'Nombres et calculs', 'Décimaux : calculs', 'multiplication');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('e5f7989a-08db-4d8f-b208-a450001f0d53', '6-114'),
	('a8565b30-2fa4-46ee-aa8a-93a639c7c159', '6-198'),
	('7446db43-3bf0-409f-a5b5-7ef75a413a9c', '6-116'),
	('17784023-3d76-4e28-9f08-2619831b0e7a', '6-115'),
	('7c3e1d5d-5dcd-4951-a44b-acf526d8fad2', '6-118'),
	('74d1d892-074d-43a2-8b76-bc428a181f9d', '6-117'),
	('61ecc488-87ec-475e-a045-6585b73d8d59', '6-114'),
	('d1f8ef29-6946-423f-a885-7365b39cac3c', '6-198'),
	('f2b6a2bc-1a43-4d78-aeaf-658d43f447f1', '6-115'),
	('a77e20d1-e1c7-4bde-a5ae-c3f03ebb3a31', '6-118'),
	('77948f7d-1c1b-4be7-baf9-b170d922906d', '6-118'),
	('6b62535b-3849-4751-8107-59e558169d85', '6-119'),
	('33305f4f-7e84-4cdc-a8a5-7f054dc1e83b', '6-119'),
	('607ad9c5-049e-402e-ad26-4dc2a8c05c31', '6-120');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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
