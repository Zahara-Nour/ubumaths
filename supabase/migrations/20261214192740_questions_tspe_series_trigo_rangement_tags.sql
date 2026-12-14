-- ============================================================================
-- Lot tspe-series-trigo : nœud et tag de 14 modèle(s)
-- ============================================================================
--   afcd7307 « Carte : les fonctions sinus et cosinus » (N01-cours-carte-fonctions-sinus-cosinus.json) → TSPE-453, sur « Fonctions > Fonctions trigonométriques »
--   607676a3 « Cours : vrai ou faux sur les fonctions sinus et cosinus » (N02-cours-vrai-faux-fonctions-sinus-cosinus.json) → TSPE-599, sur « Fonctions > Fonctions trigonométriques »
--   470692f2 « Carte : parité et périodicité de sinus et cosinus » (N03-cours-carte-parite-periodicite.json) → TSPE-597, sur « Fonctions > Fonctions trigonométriques > parité et périodicité »
--   ead812f4 « Cours : vrai ou faux sur la parité et la périodicité de sinus et cosinus » (N04-cours-vrai-faux-parite-periodicite.json) → TSPE-456, sur « Fonctions > Fonctions trigonométriques > parité et périodicité »
--   9b071956 « Méthode : parité ou périodicité, quelle démarche ? » (N05-methode-parite-periodicite.json) → TSPE-598, sur « Fonctions > Fonctions trigonométriques > parité et périodicité »
--   fa9e2ffc « Carte : dérivées et variations de sinus et cosinus » (N06-cours-carte-derivees-variations.json) → TSPE-454, sur « Fonctions > Fonctions trigonométriques > dérivées et variations »
--   d0c8bbd0 « Cours : vrai ou faux sur les dérivées et variations de sinus et cosinus » (N07-cours-vrai-faux-derivees-variations.json) → TSPE-600, sur « Fonctions > Fonctions trigonométriques > dérivées et variations »
--   0a20accf « Méthode : étudier une fonction trigonométrique, quelle démarche ? » (N08-methode-etudier-fonction-trigonometrique.json) → TSPE-459, sur « Fonctions > Fonctions trigonométriques > dérivées et variations »
--   9e76b2de « Carte : équations et inéquations trigonométriques » (N09-cours-carte-equations-inequations.json) → TSPE-457, sur « Fonctions > Fonctions trigonométriques > équations »
--   cb5b9507 « Cours : vrai ou faux sur les équations cos x = a et sin x = a » (N10-cours-vrai-faux-equations-trigonometriques.json) → TSPE-457, sur « Fonctions > Fonctions trigonométriques > équations »
--   e1f0eaa6 « Méthode : résoudre cos x = a ou sin x = a sur le cercle » (N11-methode-etapes-equation-trigonometrique.json) → TSPE-457, sur « Fonctions > Fonctions trigonométriques > équations »
--   00b50ada « Méthode : résoudre une inéquation trigonométrique sur le cercle » (N12-methode-etapes-inequation-trigonometrique.json) → TSPE-458, sur « Fonctions > Fonctions trigonométriques > inéquations »
--   3633f315 « Problème : trapèze d'aire maximale dans un demi-cercle » (N13-probleme-trapeze-aire-maximale.json) → TSPE-459, sur « Fonctions > Fonctions trigonométriques > dérivées et variations »
--   139d80f0 « Problème : modéliser un phénomène périodique » (N14-probleme-phenomene-periodique.json) → TSPE-459, sur « Fonctions > Fonctions trigonométriques > dérivées et variations »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-trigo. État relevé en prod le 2026-12-14.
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
--   from (values ('00b50ada-9be6-4bf6-b816-2ddde0e1db5b'::uuid), ('0a20accf-94bd-4879-aac9-c612df28147a'::uuid), ('139d80f0-18e5-463d-8cfd-11aa698162d1'::uuid), ('3633f315-c671-4648-8539-c8cfe32ed385'::uuid), ('470692f2-f803-4155-8e8c-d927f8bb7c2e'::uuid), ('607676a3-a6b6-4bdf-b8fb-8ff28c5089ff'::uuid), ('9b071956-f47a-4c5d-935a-8224ecf40b18'::uuid), ('9e76b2de-e823-4d6f-8b70-8dd43398ba77'::uuid), ('afcd7307-a371-4a2c-9b21-0c5c66860adf'::uuid), ('cb5b9507-9f8e-4da9-a4bd-9f95d849048b'::uuid), ('d0c8bbd0-d5d7-44fc-9148-37a4e7e2ebf9'::uuid), ('e1f0eaa6-e6a4-4196-8d10-0ec9e2f26589'::uuid), ('ead812f4-3814-4577-81d1-0b3600fbb904'::uuid), ('fa9e2ffc-90b2-4f8f-9473-5172b09da829'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('afcd7307-a371-4a2c-9b21-0c5c66860adf'::uuid, 'TSPE-453'),
-- 	('607676a3-a6b6-4bdf-b8fb-8ff28c5089ff'::uuid, 'TSPE-599'),
-- 	('470692f2-f803-4155-8e8c-d927f8bb7c2e'::uuid, 'TSPE-597'),
-- 	('ead812f4-3814-4577-81d1-0b3600fbb904'::uuid, 'TSPE-456'),
-- 	('9b071956-f47a-4c5d-935a-8224ecf40b18'::uuid, 'TSPE-598'),
-- 	('fa9e2ffc-90b2-4f8f-9473-5172b09da829'::uuid, 'TSPE-454'),
-- 	('d0c8bbd0-d5d7-44fc-9148-37a4e7e2ebf9'::uuid, 'TSPE-600'),
-- 	('0a20accf-94bd-4879-aac9-c612df28147a'::uuid, 'TSPE-459'),
-- 	('9e76b2de-e823-4d6f-8b70-8dd43398ba77'::uuid, 'TSPE-457'),
-- 	('cb5b9507-9f8e-4da9-a4bd-9f95d849048b'::uuid, 'TSPE-457'),
-- 	('e1f0eaa6-e6a4-4196-8d10-0ec9e2f26589'::uuid, 'TSPE-457'),
-- 	('00b50ada-9be6-4bf6-b816-2ddde0e1db5b'::uuid, 'TSPE-458'),
-- 	('3633f315-c671-4648-8539-c8cfe32ed385'::uuid, 'TSPE-459'),
-- 	('139d80f0-18e5-463d-8cfd-11aa698162d1'::uuid, 'TSPE-459')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('afcd7307-a371-4a2c-9b21-0c5c66860adf'::uuid, 'Fonctions', 'Fonctions trigonométriques', null::text),
-- 	('607676a3-a6b6-4bdf-b8fb-8ff28c5089ff'::uuid, 'Fonctions', 'Fonctions trigonométriques', null::text),
-- 	('470692f2-f803-4155-8e8c-d927f8bb7c2e'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'parité et périodicité'::text),
-- 	('ead812f4-3814-4577-81d1-0b3600fbb904'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'parité et périodicité'::text),
-- 	('9b071956-f47a-4c5d-935a-8224ecf40b18'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'parité et périodicité'::text),
-- 	('fa9e2ffc-90b2-4f8f-9473-5172b09da829'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'::text),
-- 	('d0c8bbd0-d5d7-44fc-9148-37a4e7e2ebf9'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'::text),
-- 	('0a20accf-94bd-4879-aac9-c612df28147a'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'::text),
-- 	('9e76b2de-e823-4d6f-8b70-8dd43398ba77'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'équations'::text),
-- 	('cb5b9507-9f8e-4da9-a4bd-9f95d849048b'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'équations'::text),
-- 	('e1f0eaa6-e6a4-4196-8d10-0ec9e2f26589'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'équations'::text),
-- 	('00b50ada-9be6-4bf6-b816-2ddde0e1db5b'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'inéquations'::text),
-- 	('3633f315-c671-4648-8539-c8cfe32ed385'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'::text),
-- 	('139d80f0-18e5-463d-8cfd-11aa698162d1'::uuid, 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'::text)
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
	('afcd7307-a371-4a2c-9b21-0c5c66860adf', 'Fonctions', 'Fonctions trigonométriques', null),
	('607676a3-a6b6-4bdf-b8fb-8ff28c5089ff', 'Fonctions', 'Fonctions trigonométriques', null),
	('470692f2-f803-4155-8e8c-d927f8bb7c2e', 'Fonctions', 'Fonctions trigonométriques', 'parité et périodicité'),
	('ead812f4-3814-4577-81d1-0b3600fbb904', 'Fonctions', 'Fonctions trigonométriques', 'parité et périodicité'),
	('9b071956-f47a-4c5d-935a-8224ecf40b18', 'Fonctions', 'Fonctions trigonométriques', 'parité et périodicité'),
	('fa9e2ffc-90b2-4f8f-9473-5172b09da829', 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'),
	('d0c8bbd0-d5d7-44fc-9148-37a4e7e2ebf9', 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'),
	('0a20accf-94bd-4879-aac9-c612df28147a', 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'),
	('9e76b2de-e823-4d6f-8b70-8dd43398ba77', 'Fonctions', 'Fonctions trigonométriques', 'équations'),
	('cb5b9507-9f8e-4da9-a4bd-9f95d849048b', 'Fonctions', 'Fonctions trigonométriques', 'équations'),
	('e1f0eaa6-e6a4-4196-8d10-0ec9e2f26589', 'Fonctions', 'Fonctions trigonométriques', 'équations'),
	('00b50ada-9be6-4bf6-b816-2ddde0e1db5b', 'Fonctions', 'Fonctions trigonométriques', 'inéquations'),
	('3633f315-c671-4648-8539-c8cfe32ed385', 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations'),
	('139d80f0-18e5-463d-8cfd-11aa698162d1', 'Fonctions', 'Fonctions trigonométriques', 'dérivées et variations');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('afcd7307-a371-4a2c-9b21-0c5c66860adf', 'TSPE-453'),
	('607676a3-a6b6-4bdf-b8fb-8ff28c5089ff', 'TSPE-599'),
	('470692f2-f803-4155-8e8c-d927f8bb7c2e', 'TSPE-597'),
	('ead812f4-3814-4577-81d1-0b3600fbb904', 'TSPE-456'),
	('9b071956-f47a-4c5d-935a-8224ecf40b18', 'TSPE-598'),
	('fa9e2ffc-90b2-4f8f-9473-5172b09da829', 'TSPE-454'),
	('d0c8bbd0-d5d7-44fc-9148-37a4e7e2ebf9', 'TSPE-600'),
	('0a20accf-94bd-4879-aac9-c612df28147a', 'TSPE-459'),
	('9e76b2de-e823-4d6f-8b70-8dd43398ba77', 'TSPE-457'),
	('cb5b9507-9f8e-4da9-a4bd-9f95d849048b', 'TSPE-457'),
	('e1f0eaa6-e6a4-4196-8d10-0ec9e2f26589', 'TSPE-457'),
	('00b50ada-9be6-4bf6-b816-2ddde0e1db5b', 'TSPE-458'),
	('3633f315-c671-4648-8539-c8cfe32ed385', 'TSPE-459'),
	('139d80f0-18e5-463d-8cfd-11aa698162d1', 'TSPE-459');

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
