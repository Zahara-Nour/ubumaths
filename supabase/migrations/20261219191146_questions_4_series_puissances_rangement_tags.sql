-- ============================================================================
-- Lot 4_series_puissances : nœud et tag de 9 modèle(s)
-- ============================================================================
--   7f0b4870 « Carte : la définition d'une puissance » (01-C1-carte-definition.json) → 4-015, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   42101394 « Cours : la définition d'une puissance, vrai ou faux » (02-C2-vrai-faux-definition.json) → 4-015, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   9a5c9d14 « Méthode : calculer une puissance, par où commencer ? » (03-M1-methode-calculer.json) → 4-015, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   745b874b « Valeur et signe d'une puissance » (04-A1-valeur-signe.json) → 4-015, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   26faa0a5 « Carte : les puissances de 10 » (05-C3-carte-puissances-de-10.json) → 4-015, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   0139ff9d « Cours : les puissances de 10, vrai ou faux » (06-C4-vrai-faux-puissances-de-10.json) → 4-015, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   383a034e « Carte : multiplier des puissances » (07-C5-carte-multiplier.json) → 4-016, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   9d851d5d « Méthode : multiplier des puissances, que faire ? » (08-M2-methode-multiplier.json) → 4-016, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   138995d7 « Écrire un produit de puissances sous une seule puissance » (09-A2-une-seule-puissance.json) → 4-016, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-puissances. État relevé en prod le 2026-12-19.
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
--   from (values ('0139ff9d-22b8-444c-ac2e-9bbd3aed630b'::uuid), ('138995d7-cf57-45e8-8f16-d11dc2d45a2b'::uuid), ('26faa0a5-18d1-485c-bd31-c2f95065b6a3'::uuid), ('383a034e-e2eb-4122-a70d-d4970d28d914'::uuid), ('42101394-336a-4d4d-801a-33199ff38c33'::uuid), ('745b874b-7e47-4fde-b53a-5e4540d7d3ea'::uuid), ('7f0b4870-0309-40b9-8bf1-e47190d70733'::uuid), ('9a5c9d14-acc0-4fbf-9533-c0c600eca042'::uuid), ('9d851d5d-92c4-4d31-8fbf-679109fcc044'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('7f0b4870-0309-40b9-8bf1-e47190d70733'::uuid, '4-015'),
-- 	('42101394-336a-4d4d-801a-33199ff38c33'::uuid, '4-015'),
-- 	('9a5c9d14-acc0-4fbf-9533-c0c600eca042'::uuid, '4-015'),
-- 	('745b874b-7e47-4fde-b53a-5e4540d7d3ea'::uuid, '4-015'),
-- 	('26faa0a5-18d1-485c-bd31-c2f95065b6a3'::uuid, '4-015'),
-- 	('0139ff9d-22b8-444c-ac2e-9bbd3aed630b'::uuid, '4-015'),
-- 	('383a034e-e2eb-4122-a70d-d4970d28d914'::uuid, '4-016'),
-- 	('9d851d5d-92c4-4d31-8fbf-679109fcc044'::uuid, '4-016'),
-- 	('138995d7-cf57-45e8-8f16-d11dc2d45a2b'::uuid, '4-016')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('7f0b4870-0309-40b9-8bf1-e47190d70733'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('42101394-336a-4d4d-801a-33199ff38c33'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('9a5c9d14-acc0-4fbf-9533-c0c600eca042'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('745b874b-7e47-4fde-b53a-5e4540d7d3ea'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('26faa0a5-18d1-485c-bd31-c2f95065b6a3'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('0139ff9d-22b8-444c-ac2e-9bbd3aed630b'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('383a034e-e2eb-4122-a70d-d4970d28d914'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text),
-- 	('9d851d5d-92c4-4d31-8fbf-679109fcc044'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text),
-- 	('138995d7-cf57-45e8-8f16-d11dc2d45a2b'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text)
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
	('7f0b4870-0309-40b9-8bf1-e47190d70733', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('42101394-336a-4d4d-801a-33199ff38c33', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('9a5c9d14-acc0-4fbf-9533-c0c600eca042', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('745b874b-7e47-4fde-b53a-5e4540d7d3ea', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('26faa0a5-18d1-485c-bd31-c2f95065b6a3', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('0139ff9d-22b8-444c-ac2e-9bbd3aed630b', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('383a034e-e2eb-4122-a70d-d4970d28d914', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'),
	('9d851d5d-92c4-4d31-8fbf-679109fcc044', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'),
	('138995d7-cf57-45e8-8f16-d11dc2d45a2b', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('7f0b4870-0309-40b9-8bf1-e47190d70733', '4-015'),
	('42101394-336a-4d4d-801a-33199ff38c33', '4-015'),
	('9a5c9d14-acc0-4fbf-9533-c0c600eca042', '4-015'),
	('745b874b-7e47-4fde-b53a-5e4540d7d3ea', '4-015'),
	('26faa0a5-18d1-485c-bd31-c2f95065b6a3', '4-015'),
	('0139ff9d-22b8-444c-ac2e-9bbd3aed630b', '4-015'),
	('383a034e-e2eb-4122-a70d-d4970d28d914', '4-016'),
	('9d851d5d-92c4-4d31-8fbf-679109fcc044', '4-016'),
	('138995d7-cf57-45e8-8f16-d11dc2d45a2b', '4-016');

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
	if v_presents not in (0, 9) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 9', v_presents;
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
