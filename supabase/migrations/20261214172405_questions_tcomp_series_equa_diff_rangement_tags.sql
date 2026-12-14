-- ============================================================================
-- Lot tcomp-series-equa-diff : nœud et tag de 14 modèle(s)
-- ============================================================================
--   ef817d24 « Carte : primitive d'une fonction » (W1-cours-carte-primitive.json) → TCOMP-246, sur « Équations différentielles > y′ = f > primitives : notion »
--   08c6f887 « Carte : solutions de y′ = ay + b » (W10-cours-carte-solutions-y-prime-egal-ay-plus-b.json) → TCOMP-248, sur « Équations différentielles > y′ = ay + b »
--   91ec014d « Méthode : résoudre y′ = ay + b avec une condition initiale, étapes » (W11-methode-resoudre-y-prime-egal-ay-plus-b-etapes.json) → TCOMP-255, sur « Équations différentielles > y′ = ay + b »
--   325e984a « Méthode : quel type d'équation différentielle, quelle démarche ? » (W12-methode-quel-type-d-equation-differentielle.json) → TCOMP-248, sur « Équations différentielles > y′ = ay + b »
--   a422a3b9 « Méthode d'Euler à la main : deux pas » (W13-methode-euler-a-la-main-deux-pas.json) → TCOMP-258, sur « Équations différentielles > Généralités > méthode d'Euler »
--   2595443d « Problème : modéliser une évolution par une équation différentielle » (W14-probleme-modeliser-une-evolution.json) → TCOMP-255, sur « Équations différentielles > y′ = ay + b »
--   2a4f9a7d « Cours : primitives, vrai ou faux » (W2-cours-primitives-vrai-ou-faux.json) → TCOMP-247, sur « Équations différentielles > y′ = f > primitives : notion »
--   1ba6d957 « Carte : primitives des fonctions de référence » (W3-cours-carte-primitives-de-reference.json) → TCOMP-251, sur « Équations différentielles > y′ = f > primitives des fonctions de référence »
--   28a3d016 « Carte : primitives des formes 2uu′, u′eᵘ, u′/u » (W4-cours-carte-formes-2uu-ueu-u-sur-u.json) → TCOMP-252, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   9a165e2a « Méthode : quelle forme reconnaître pour une primitive ? » (W5-methode-quelle-forme-pour-une-primitive.json) → TCOMP-350, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   7acb2bab « Carte : équation différentielle et solution » (W6-cours-carte-equation-differentielle.json) → TCOMP-245, sur « Équations différentielles > Généralités > notion de solution »
--   233f68c0 « Vérifier qu'une fonction est solution : trouver le paramètre » (W7-application-trouver-le-parametre-solution.json) → TCOMP-250, sur « Équations différentielles > Généralités > notion de solution »
--   d8e0a5e0 « Carte : solutions de y′ = ay » (W8-cours-carte-solutions-y-prime-egal-ay.json) → TCOMP-253, sur « Équations différentielles > y′ = ay »
--   25638771 « Cours : les solutions de y′ = ay » (W9-cours-solutions-y-prime-egal-ay.json) → TCOMP-253, sur « Équations différentielles > y′ = ay »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-equa-diff. État relevé en prod le 2026-12-14.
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
--   from (values ('08c6f887-d584-4b75-b918-7e87eb944ec2'::uuid), ('1ba6d957-a48f-4f78-8592-6609f0d00bee'::uuid), ('233f68c0-f822-4f7b-879f-a9ccb0618ae2'::uuid), ('25638771-3557-4a38-b033-d86bf4cca814'::uuid), ('2595443d-7449-4dd3-984f-ce4b94c187c1'::uuid), ('28a3d016-c2a3-4766-a807-3d1f1fac8aac'::uuid), ('2a4f9a7d-c490-4d87-bcd1-6cc51bbe5f23'::uuid), ('325e984a-44e9-4f5d-866b-162f07877b83'::uuid), ('7acb2bab-15f3-4fbe-b97c-c6042c880a8b'::uuid), ('91ec014d-7be8-410e-8973-d73c99b5692f'::uuid), ('9a165e2a-e0e5-447a-9983-98cef0961d71'::uuid), ('a422a3b9-3c85-4d84-ab7b-e44cb5261496'::uuid), ('d8e0a5e0-d35f-4f65-a73e-27c90b8fd581'::uuid), ('ef817d24-8b34-4c11-9f9b-6222dd66a5a0'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('ef817d24-8b34-4c11-9f9b-6222dd66a5a0'::uuid, 'TCOMP-246'),
-- 	('08c6f887-d584-4b75-b918-7e87eb944ec2'::uuid, 'TCOMP-248'),
-- 	('91ec014d-7be8-410e-8973-d73c99b5692f'::uuid, 'TCOMP-255'),
-- 	('325e984a-44e9-4f5d-866b-162f07877b83'::uuid, 'TCOMP-248'),
-- 	('a422a3b9-3c85-4d84-ab7b-e44cb5261496'::uuid, 'TCOMP-258'),
-- 	('2595443d-7449-4dd3-984f-ce4b94c187c1'::uuid, 'TCOMP-255'),
-- 	('2a4f9a7d-c490-4d87-bcd1-6cc51bbe5f23'::uuid, 'TCOMP-247'),
-- 	('1ba6d957-a48f-4f78-8592-6609f0d00bee'::uuid, 'TCOMP-251'),
-- 	('28a3d016-c2a3-4766-a807-3d1f1fac8aac'::uuid, 'TCOMP-252'),
-- 	('9a165e2a-e0e5-447a-9983-98cef0961d71'::uuid, 'TCOMP-350'),
-- 	('7acb2bab-15f3-4fbe-b97c-c6042c880a8b'::uuid, 'TCOMP-245'),
-- 	('233f68c0-f822-4f7b-879f-a9ccb0618ae2'::uuid, 'TCOMP-250'),
-- 	('d8e0a5e0-d35f-4f65-a73e-27c90b8fd581'::uuid, 'TCOMP-253'),
-- 	('25638771-3557-4a38-b033-d86bf4cca814'::uuid, 'TCOMP-253')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('ef817d24-8b34-4c11-9f9b-6222dd66a5a0'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('08c6f887-d584-4b75-b918-7e87eb944ec2'::uuid, 'Équations différentielles', 'y′ = ay + b', null::text),
-- 	('91ec014d-7be8-410e-8973-d73c99b5692f'::uuid, 'Équations différentielles', 'y′ = ay + b', null::text),
-- 	('325e984a-44e9-4f5d-866b-162f07877b83'::uuid, 'Équations différentielles', 'y′ = ay + b', null::text),
-- 	('a422a3b9-3c85-4d84-ab7b-e44cb5261496'::uuid, 'Équations différentielles', 'Généralités', 'méthode d''Euler'::text),
-- 	('2595443d-7449-4dd3-984f-ce4b94c187c1'::uuid, 'Équations différentielles', 'y′ = ay + b', null::text),
-- 	('2a4f9a7d-c490-4d87-bcd1-6cc51bbe5f23'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('1ba6d957-a48f-4f78-8592-6609f0d00bee'::uuid, 'Équations différentielles', 'y′ = f', 'primitives des fonctions de référence'::text),
-- 	('28a3d016-c2a3-4766-a807-3d1f1fac8aac'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('9a165e2a-e0e5-447a-9983-98cef0961d71'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('7acb2bab-15f3-4fbe-b97c-c6042c880a8b'::uuid, 'Équations différentielles', 'Généralités', 'notion de solution'::text),
-- 	('233f68c0-f822-4f7b-879f-a9ccb0618ae2'::uuid, 'Équations différentielles', 'Généralités', 'notion de solution'::text),
-- 	('d8e0a5e0-d35f-4f65-a73e-27c90b8fd581'::uuid, 'Équations différentielles', 'y′ = ay', null::text),
-- 	('25638771-3557-4a38-b033-d86bf4cca814'::uuid, 'Équations différentielles', 'y′ = ay', null::text)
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
	('ef817d24-8b34-4c11-9f9b-6222dd66a5a0', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('08c6f887-d584-4b75-b918-7e87eb944ec2', 'Équations différentielles', 'y′ = ay + b', null),
	('91ec014d-7be8-410e-8973-d73c99b5692f', 'Équations différentielles', 'y′ = ay + b', null),
	('325e984a-44e9-4f5d-866b-162f07877b83', 'Équations différentielles', 'y′ = ay + b', null),
	('a422a3b9-3c85-4d84-ab7b-e44cb5261496', 'Équations différentielles', 'Généralités', 'méthode d''Euler'),
	('2595443d-7449-4dd3-984f-ce4b94c187c1', 'Équations différentielles', 'y′ = ay + b', null),
	('2a4f9a7d-c490-4d87-bcd1-6cc51bbe5f23', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('1ba6d957-a48f-4f78-8592-6609f0d00bee', 'Équations différentielles', 'y′ = f', 'primitives des fonctions de référence'),
	('28a3d016-c2a3-4766-a807-3d1f1fac8aac', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('9a165e2a-e0e5-447a-9983-98cef0961d71', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('7acb2bab-15f3-4fbe-b97c-c6042c880a8b', 'Équations différentielles', 'Généralités', 'notion de solution'),
	('233f68c0-f822-4f7b-879f-a9ccb0618ae2', 'Équations différentielles', 'Généralités', 'notion de solution'),
	('d8e0a5e0-d35f-4f65-a73e-27c90b8fd581', 'Équations différentielles', 'y′ = ay', null),
	('25638771-3557-4a38-b033-d86bf4cca814', 'Équations différentielles', 'y′ = ay', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('ef817d24-8b34-4c11-9f9b-6222dd66a5a0', 'TCOMP-246'),
	('08c6f887-d584-4b75-b918-7e87eb944ec2', 'TCOMP-248'),
	('91ec014d-7be8-410e-8973-d73c99b5692f', 'TCOMP-255'),
	('325e984a-44e9-4f5d-866b-162f07877b83', 'TCOMP-248'),
	('a422a3b9-3c85-4d84-ab7b-e44cb5261496', 'TCOMP-258'),
	('2595443d-7449-4dd3-984f-ce4b94c187c1', 'TCOMP-255'),
	('2a4f9a7d-c490-4d87-bcd1-6cc51bbe5f23', 'TCOMP-247'),
	('1ba6d957-a48f-4f78-8592-6609f0d00bee', 'TCOMP-251'),
	('28a3d016-c2a3-4766-a807-3d1f1fac8aac', 'TCOMP-252'),
	('9a165e2a-e0e5-447a-9983-98cef0961d71', 'TCOMP-350'),
	('7acb2bab-15f3-4fbe-b97c-c6042c880a8b', 'TCOMP-245'),
	('233f68c0-f822-4f7b-879f-a9ccb0618ae2', 'TCOMP-250'),
	('d8e0a5e0-d35f-4f65-a73e-27c90b8fd581', 'TCOMP-253'),
	('25638771-3557-4a38-b033-d86bf4cca814', 'TCOMP-253');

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
