-- ============================================================================
-- Lot 5_series_relatifs : nœud et tag de 17 modèle(s)
-- ============================================================================
--   fb28e868 « Cours : les nombres relatifs » (01-C1-cours-carte-nombres-relatifs.json) → 5-012, sur « Nombres et calculs > Relatifs : sens et écritures > définition »
--   7f60d060 « Cours : vrai ou faux sur l'opposé et la distance à zéro » (02-C2-vrai-faux-oppose-distance.json) → 5-013, sur « Nombres et calculs > Relatifs : sens et écritures > définition »
--   dd471e35 « Problème : que veut dire ce nombre relatif ? » (03-P1-probleme-que-veut-dire-ce-nombre.json) → 5-015, sur « Nombres et calculs > Relatifs : sens et écritures »
--   cce7d1c9 « Cours : la droite graduée et les nombres relatifs » (04-C3-cours-carte-droite-graduee.json) → 5-016, sur « Nombres et calculs > Relatifs : sens et écritures > droite graduée »
--   c875db4e « Cours : vrai ou faux sur la droite graduée et les relatifs » (05-C4-vrai-faux-droite-graduee.json) → 5-016, sur « Nombres et calculs > Relatifs : sens et écritures > droite graduée »
--   3b2ec8f2 « Méthode : lire une abscisse, par quoi commencer » (06-M1-methode-lire-abscisse-par-quoi-commencer.json) → 5-016, sur « Nombres et calculs > Relatifs : sens et écritures > droite graduée »
--   203863f3 « Méthode : entre quels entiers placer un relatif » (07-M2-methode-entre-quels-entiers.json) → 5-121, sur « Nombres et calculs > Relatifs : sens et écritures > droite graduée »
--   48a0e77d « Méthode : les étapes pour placer un relatif » (08-M3-methode-etapes-placer-relatif.json) → 5-121, sur « Nombres et calculs > Relatifs : sens et écritures > droite graduée »
--   9fa2af06 « Cours : comparer deux nombres relatifs » (09-C5-cours-carte-comparer-relatifs.json) → 5-017, sur « Nombres et calculs > Relatifs : sens et écritures > ordre »
--   2ef85a28 « Cours : vrai ou faux sur la comparaison des relatifs » (10-C6-vrai-faux-comparer-relatifs.json) → 5-017, sur « Nombres et calculs > Relatifs : sens et écritures > ordre »
--   90b16cf1 « Méthode : comparer deux nombres négatifs » (11-M4-methode-comparer-negatifs.json) → 5-017, sur « Nombres et calculs > Relatifs : sens et écritures > ordre »
--   a23fa1f5 « Encadrer un relatif entre deux entiers consécutifs » (12-A1-encadrer-relatif-entiers-consecutifs.json) → 5-017, sur « Nombres et calculs > Relatifs : sens et écritures > ordre »
--   05a2bf41 « Problème : comparer des relatifs en contexte » (13-P2-probleme-comparer-en-contexte.json) → 5-122, sur « Nombres et calculs > Relatifs : sens et écritures > ordre »
--   25e4403a « Cours : le repère du plan » (14-C7-cours-carte-repere-plan.json) → 5-047, sur « Géométrie > Repérage et déplacements > coordonnées dans le plan »
--   cc52eca7 « Cours : vrai ou faux sur le repère du plan » (15-C8-vrai-faux-repere-plan.json) → 5-047, sur « Géométrie > Repérage et déplacements > coordonnées dans le plan »
--   5df62587 « Méthode : dans quel sens partir pour placer un point » (16-M5-methode-sens-placer-point.json) → 5-128, sur « Géométrie > Repérage et déplacements > coordonnées dans le plan »
--   dff93d17 « Méthode : les étapes pour lire des coordonnées » (17-M6-methode-etapes-lire-coordonnees.json) → 5-047, sur « Géométrie > Repérage et déplacements > coordonnées dans le plan »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-relatifs. État relevé en prod le 2026-12-18.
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
--   from (values ('05a2bf41-4953-4c77-a73b-0467ad79df57'::uuid), ('203863f3-b751-479d-9b43-3522a8b7f8f1'::uuid), ('25e4403a-0904-4b37-a830-fcd2c13070ec'::uuid), ('2ef85a28-8332-441b-b131-c5a618e57543'::uuid), ('3b2ec8f2-f7bb-4d8a-87d8-65f937c2fbf1'::uuid), ('48a0e77d-6073-448b-9e87-01950f34ee0e'::uuid), ('5df62587-3cac-4623-b1f6-e3fde3b27277'::uuid), ('7f60d060-161c-48a1-8a20-4ee4b3b2e7b3'::uuid), ('90b16cf1-6b23-4d10-ac62-7870c79a5f82'::uuid), ('9fa2af06-fc63-481c-94ed-e97ec715393c'::uuid), ('a23fa1f5-2897-4c8d-a16d-a83ce85e55b6'::uuid), ('c875db4e-1a5c-4d46-8d60-ca8aa471416f'::uuid), ('cc52eca7-442a-4379-befd-914703f2c783'::uuid), ('cce7d1c9-81b2-4660-ab9d-fb11643e8f5c'::uuid), ('dd471e35-cd08-4bfb-b1ba-3f13cb82220d'::uuid), ('dff93d17-7696-42ca-bdde-5a7081ba96e3'::uuid), ('fb28e868-3327-4c67-b3dc-20792bd4da6d'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('fb28e868-3327-4c67-b3dc-20792bd4da6d'::uuid, '5-012'),
-- 	('7f60d060-161c-48a1-8a20-4ee4b3b2e7b3'::uuid, '5-013'),
-- 	('dd471e35-cd08-4bfb-b1ba-3f13cb82220d'::uuid, '5-015'),
-- 	('cce7d1c9-81b2-4660-ab9d-fb11643e8f5c'::uuid, '5-016'),
-- 	('c875db4e-1a5c-4d46-8d60-ca8aa471416f'::uuid, '5-016'),
-- 	('3b2ec8f2-f7bb-4d8a-87d8-65f937c2fbf1'::uuid, '5-016'),
-- 	('203863f3-b751-479d-9b43-3522a8b7f8f1'::uuid, '5-121'),
-- 	('48a0e77d-6073-448b-9e87-01950f34ee0e'::uuid, '5-121'),
-- 	('9fa2af06-fc63-481c-94ed-e97ec715393c'::uuid, '5-017'),
-- 	('2ef85a28-8332-441b-b131-c5a618e57543'::uuid, '5-017'),
-- 	('90b16cf1-6b23-4d10-ac62-7870c79a5f82'::uuid, '5-017'),
-- 	('a23fa1f5-2897-4c8d-a16d-a83ce85e55b6'::uuid, '5-017'),
-- 	('05a2bf41-4953-4c77-a73b-0467ad79df57'::uuid, '5-122'),
-- 	('25e4403a-0904-4b37-a830-fcd2c13070ec'::uuid, '5-047'),
-- 	('cc52eca7-442a-4379-befd-914703f2c783'::uuid, '5-047'),
-- 	('5df62587-3cac-4623-b1f6-e3fde3b27277'::uuid, '5-128'),
-- 	('dff93d17-7696-42ca-bdde-5a7081ba96e3'::uuid, '5-047')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('fb28e868-3327-4c67-b3dc-20792bd4da6d'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'définition'::text),
-- 	('7f60d060-161c-48a1-8a20-4ee4b3b2e7b3'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'définition'::text),
-- 	('dd471e35-cd08-4bfb-b1ba-3f13cb82220d'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', null::text),
-- 	('cce7d1c9-81b2-4660-ab9d-fb11643e8f5c'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'::text),
-- 	('c875db4e-1a5c-4d46-8d60-ca8aa471416f'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'::text),
-- 	('3b2ec8f2-f7bb-4d8a-87d8-65f937c2fbf1'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'::text),
-- 	('203863f3-b751-479d-9b43-3522a8b7f8f1'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'::text),
-- 	('48a0e77d-6073-448b-9e87-01950f34ee0e'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'::text),
-- 	('9fa2af06-fc63-481c-94ed-e97ec715393c'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'::text),
-- 	('2ef85a28-8332-441b-b131-c5a618e57543'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'::text),
-- 	('90b16cf1-6b23-4d10-ac62-7870c79a5f82'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'::text),
-- 	('a23fa1f5-2897-4c8d-a16d-a83ce85e55b6'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'::text),
-- 	('05a2bf41-4953-4c77-a73b-0467ad79df57'::uuid, 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'::text),
-- 	('25e4403a-0904-4b37-a830-fcd2c13070ec'::uuid, 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'::text),
-- 	('cc52eca7-442a-4379-befd-914703f2c783'::uuid, 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'::text),
-- 	('5df62587-3cac-4623-b1f6-e3fde3b27277'::uuid, 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'::text),
-- 	('dff93d17-7696-42ca-bdde-5a7081ba96e3'::uuid, 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'::text)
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
	('fb28e868-3327-4c67-b3dc-20792bd4da6d', 'Nombres et calculs', 'Relatifs : sens et écritures', 'définition'),
	('7f60d060-161c-48a1-8a20-4ee4b3b2e7b3', 'Nombres et calculs', 'Relatifs : sens et écritures', 'définition'),
	('dd471e35-cd08-4bfb-b1ba-3f13cb82220d', 'Nombres et calculs', 'Relatifs : sens et écritures', null),
	('cce7d1c9-81b2-4660-ab9d-fb11643e8f5c', 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'),
	('c875db4e-1a5c-4d46-8d60-ca8aa471416f', 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'),
	('3b2ec8f2-f7bb-4d8a-87d8-65f937c2fbf1', 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'),
	('203863f3-b751-479d-9b43-3522a8b7f8f1', 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'),
	('48a0e77d-6073-448b-9e87-01950f34ee0e', 'Nombres et calculs', 'Relatifs : sens et écritures', 'droite graduée'),
	('9fa2af06-fc63-481c-94ed-e97ec715393c', 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'),
	('2ef85a28-8332-441b-b131-c5a618e57543', 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'),
	('90b16cf1-6b23-4d10-ac62-7870c79a5f82', 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'),
	('a23fa1f5-2897-4c8d-a16d-a83ce85e55b6', 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'),
	('05a2bf41-4953-4c77-a73b-0467ad79df57', 'Nombres et calculs', 'Relatifs : sens et écritures', 'ordre'),
	('25e4403a-0904-4b37-a830-fcd2c13070ec', 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'),
	('cc52eca7-442a-4379-befd-914703f2c783', 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'),
	('5df62587-3cac-4623-b1f6-e3fde3b27277', 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan'),
	('dff93d17-7696-42ca-bdde-5a7081ba96e3', 'Géométrie', 'Repérage et déplacements', 'coordonnées dans le plan');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('fb28e868-3327-4c67-b3dc-20792bd4da6d', '5-012'),
	('7f60d060-161c-48a1-8a20-4ee4b3b2e7b3', '5-013'),
	('dd471e35-cd08-4bfb-b1ba-3f13cb82220d', '5-015'),
	('cce7d1c9-81b2-4660-ab9d-fb11643e8f5c', '5-016'),
	('c875db4e-1a5c-4d46-8d60-ca8aa471416f', '5-016'),
	('3b2ec8f2-f7bb-4d8a-87d8-65f937c2fbf1', '5-016'),
	('203863f3-b751-479d-9b43-3522a8b7f8f1', '5-121'),
	('48a0e77d-6073-448b-9e87-01950f34ee0e', '5-121'),
	('9fa2af06-fc63-481c-94ed-e97ec715393c', '5-017'),
	('2ef85a28-8332-441b-b131-c5a618e57543', '5-017'),
	('90b16cf1-6b23-4d10-ac62-7870c79a5f82', '5-017'),
	('a23fa1f5-2897-4c8d-a16d-a83ce85e55b6', '5-017'),
	('05a2bf41-4953-4c77-a73b-0467ad79df57', '5-122'),
	('25e4403a-0904-4b37-a830-fcd2c13070ec', '5-047'),
	('cc52eca7-442a-4379-befd-914703f2c783', '5-047'),
	('5df62587-3cac-4623-b1f6-e3fde3b27277', '5-128'),
	('dff93d17-7696-42ca-bdde-5a7081ba96e3', '5-047');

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
