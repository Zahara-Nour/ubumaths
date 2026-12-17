-- ============================================================================
-- Lot 1gen_series_second_degre : nœud et tag de 12 modèle(s)
-- ============================================================================
--   e1216b74 « Carte : la parabole d'une fonction du second degré (1re G) » (C1-cours-carte-la-parabole.json) → 1GEN-022, sur « Fonctions > Second degré > parabole »
--   e98d0550 « Expression et parabole : vrai ou faux » (C2-cours-expression-et-parabole-vrai-faux.json) → 1GEN-024, sur « Fonctions > Second degré > parabole »
--   177d6bb0 « Axe de symétrie et sommet : vrai ou faux » (C3-cours-axe-et-sommet-vrai-faux.json) → 1GEN-052, sur « Fonctions > Second degré > parabole »
--   a2dd8408 « Carte : racines d'une forme factorisée (1re G) » (C4-cours-carte-racines-forme-factorisee.json) → 1GEN-023, sur « Fonctions > Second degré > racines »
--   6a4a3e74 « Carte : signe d'une forme factorisée (1re G) » (C5-cours-carte-signe-forme-factorisee.json) → 1GEN-055, sur « Fonctions > Second degré > signe »
--   2eb29d88 « Signe d'une forme factorisée : vrai ou faux » (C6-cours-signe-forme-factorisee-vrai-faux.json) → 1GEN-027, sur « Fonctions > Second degré > signe »
--   8f3ef970 « Méthode : trouver l'axe de symétrie, quelle démarche ? » (M1-methode-trouver-l-axe-quelle-demarche.json) → 1GEN-052, sur « Fonctions > Second degré > parabole »
--   266baf84 « Méthode : l'axe de symétrie en résolvant f(x) = c » (M2-methode-axe-en-resolvant-f-x-egal-c.json) → 1GEN-025, sur « Fonctions > Second degré > parabole »
--   e34f863d « Méthode : signe de a(x − x1)(x − x2), les étapes » (M3-methode-signe-forme-factorisee-les-etapes.json) → 1GEN-027, sur « Fonctions > Second degré > signe »
--   22b6f1c9 « Atteindre un maximum : modèle du second degré » (P1-probleme-atteindre-un-maximum.json) → 1GEN-053, sur « Fonctions > Second degré > parabole »
--   a4c277a8 « La parabole d'une arche » (P2-probleme-la-parabole-d-une-arche.json) → 1GEN-024, sur « Fonctions > Second degré > parabole »
--   cf42e634 « Quand la grandeur est-elle positive ? » (P3-probleme-quand-la-grandeur-est-elle-positive.json) → 1GEN-027, sur « Fonctions > Second degré > signe »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1gen-series-second-degre. État relevé en prod le 2026-12-16.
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
--   from (values ('177d6bb0-9001-4335-b305-87c609d043ae'::uuid), ('22b6f1c9-88f8-4489-b8f8-d74943e3ed61'::uuid), ('266baf84-cf62-4545-a799-52f670c7d7f0'::uuid), ('2eb29d88-4999-4906-9ac7-f5c49d92894d'::uuid), ('6a4a3e74-027f-4da1-9028-593cc3f7d918'::uuid), ('8f3ef970-4b7b-49f4-9700-ff22412f21e2'::uuid), ('a2dd8408-e1d5-4df2-85b8-743a187de7d8'::uuid), ('a4c277a8-b553-4e9b-9785-c8bb5a79f8ef'::uuid), ('cf42e634-9fb9-48d9-9ab5-27b1aa5cb5c4'::uuid), ('e1216b74-02eb-4d65-8b93-d5430bcaa545'::uuid), ('e34f863d-35bf-474c-9c7d-20248dc7bfe1'::uuid), ('e98d0550-03e6-4e95-9d00-a8e7f5423f76'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('e1216b74-02eb-4d65-8b93-d5430bcaa545'::uuid, '1GEN-022'),
-- 	('e98d0550-03e6-4e95-9d00-a8e7f5423f76'::uuid, '1GEN-024'),
-- 	('177d6bb0-9001-4335-b305-87c609d043ae'::uuid, '1GEN-052'),
-- 	('a2dd8408-e1d5-4df2-85b8-743a187de7d8'::uuid, '1GEN-023'),
-- 	('6a4a3e74-027f-4da1-9028-593cc3f7d918'::uuid, '1GEN-055'),
-- 	('2eb29d88-4999-4906-9ac7-f5c49d92894d'::uuid, '1GEN-027'),
-- 	('8f3ef970-4b7b-49f4-9700-ff22412f21e2'::uuid, '1GEN-052'),
-- 	('266baf84-cf62-4545-a799-52f670c7d7f0'::uuid, '1GEN-025'),
-- 	('e34f863d-35bf-474c-9c7d-20248dc7bfe1'::uuid, '1GEN-027'),
-- 	('22b6f1c9-88f8-4489-b8f8-d74943e3ed61'::uuid, '1GEN-053'),
-- 	('a4c277a8-b553-4e9b-9785-c8bb5a79f8ef'::uuid, '1GEN-024'),
-- 	('cf42e634-9fb9-48d9-9ab5-27b1aa5cb5c4'::uuid, '1GEN-027')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('e1216b74-02eb-4d65-8b93-d5430bcaa545'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('e98d0550-03e6-4e95-9d00-a8e7f5423f76'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('177d6bb0-9001-4335-b305-87c609d043ae'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('a2dd8408-e1d5-4df2-85b8-743a187de7d8'::uuid, 'Fonctions', 'Second degré', 'racines'::text),
-- 	('6a4a3e74-027f-4da1-9028-593cc3f7d918'::uuid, 'Fonctions', 'Second degré', 'signe'::text),
-- 	('2eb29d88-4999-4906-9ac7-f5c49d92894d'::uuid, 'Fonctions', 'Second degré', 'signe'::text),
-- 	('8f3ef970-4b7b-49f4-9700-ff22412f21e2'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('266baf84-cf62-4545-a799-52f670c7d7f0'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('e34f863d-35bf-474c-9c7d-20248dc7bfe1'::uuid, 'Fonctions', 'Second degré', 'signe'::text),
-- 	('22b6f1c9-88f8-4489-b8f8-d74943e3ed61'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('a4c277a8-b553-4e9b-9785-c8bb5a79f8ef'::uuid, 'Fonctions', 'Second degré', 'parabole'::text),
-- 	('cf42e634-9fb9-48d9-9ab5-27b1aa5cb5c4'::uuid, 'Fonctions', 'Second degré', 'signe'::text)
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
	('e1216b74-02eb-4d65-8b93-d5430bcaa545', 'Fonctions', 'Second degré', 'parabole'),
	('e98d0550-03e6-4e95-9d00-a8e7f5423f76', 'Fonctions', 'Second degré', 'parabole'),
	('177d6bb0-9001-4335-b305-87c609d043ae', 'Fonctions', 'Second degré', 'parabole'),
	('a2dd8408-e1d5-4df2-85b8-743a187de7d8', 'Fonctions', 'Second degré', 'racines'),
	('6a4a3e74-027f-4da1-9028-593cc3f7d918', 'Fonctions', 'Second degré', 'signe'),
	('2eb29d88-4999-4906-9ac7-f5c49d92894d', 'Fonctions', 'Second degré', 'signe'),
	('8f3ef970-4b7b-49f4-9700-ff22412f21e2', 'Fonctions', 'Second degré', 'parabole'),
	('266baf84-cf62-4545-a799-52f670c7d7f0', 'Fonctions', 'Second degré', 'parabole'),
	('e34f863d-35bf-474c-9c7d-20248dc7bfe1', 'Fonctions', 'Second degré', 'signe'),
	('22b6f1c9-88f8-4489-b8f8-d74943e3ed61', 'Fonctions', 'Second degré', 'parabole'),
	('a4c277a8-b553-4e9b-9785-c8bb5a79f8ef', 'Fonctions', 'Second degré', 'parabole'),
	('cf42e634-9fb9-48d9-9ab5-27b1aa5cb5c4', 'Fonctions', 'Second degré', 'signe');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('e1216b74-02eb-4d65-8b93-d5430bcaa545', '1GEN-022'),
	('e98d0550-03e6-4e95-9d00-a8e7f5423f76', '1GEN-024'),
	('177d6bb0-9001-4335-b305-87c609d043ae', '1GEN-052'),
	('a2dd8408-e1d5-4df2-85b8-743a187de7d8', '1GEN-023'),
	('6a4a3e74-027f-4da1-9028-593cc3f7d918', '1GEN-055'),
	('2eb29d88-4999-4906-9ac7-f5c49d92894d', '1GEN-027'),
	('8f3ef970-4b7b-49f4-9700-ff22412f21e2', '1GEN-052'),
	('266baf84-cf62-4545-a799-52f670c7d7f0', '1GEN-025'),
	('e34f863d-35bf-474c-9c7d-20248dc7bfe1', '1GEN-027'),
	('22b6f1c9-88f8-4489-b8f8-d74943e3ed61', '1GEN-053'),
	('a4c277a8-b553-4e9b-9785-c8bb5a79f8ef', '1GEN-024'),
	('cf42e634-9fb9-48d9-9ab5-27b1aa5cb5c4', '1GEN-027');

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
