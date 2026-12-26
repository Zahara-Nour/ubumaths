-- ============================================================================
-- Lot tcomp-2-limites : nœud et tag de 7 modèle(s)
-- ============================================================================
--   ca158850 « Cours : limites de la fonction carré » (01-limites-fonction-carre.json) → TCOMP-221, sur « Fonctions > Limites de fonctions > limites usuelles »
--   24b93988 « Cours : limites de la fonction cube » (02-limites-fonction-cube.json) → TCOMP-334, sur « Fonctions > Limites de fonctions > limites usuelles »
--   039c778c « Cours : limite de la fonction racine carrée » (03-limite-fonction-racine-carree.json) → TCOMP-335, sur « Fonctions > Limites de fonctions > limites usuelles »
--   07dc200e « Cours : limites de la fonction inverse » (04-limites-fonction-inverse.json) → TCOMP-336, sur « Fonctions > Limites de fonctions > limites usuelles »
--   76e1ecb5 « Cours : limites de la fonction exponentielle » (05-limites-fonction-exponentielle.json) → TCOMP-337, sur « Fonctions > Limites de fonctions > limites usuelles »
--   e49adb14 « Cours : limites de la fonction logarithme népérien » (06-limites-fonction-logarithme.json) → TCOMP-338, sur « Fonctions > Limites de fonctions > limites usuelles »
--   c7aa6bcf « Limites en contexte : le comportement à long terme » (07-limites-en-contexte.json) → TCOMP-378, sur « Fonctions > Limites de fonctions »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-2-limites. État relevé en prod le 2026-12-11.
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
--   from (values ('039c778c-58b7-40a0-a88a-76d9ac37e206'::uuid), ('07dc200e-4bd7-4c40-9863-92da175828c4'::uuid), ('24b93988-18d8-430d-a756-f6f3ac126649'::uuid), ('76e1ecb5-90c4-4e40-ae70-82145a2b66e2'::uuid), ('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c'::uuid), ('ca158850-a018-415a-be2f-46d1bed5c3fc'::uuid), ('e49adb14-031a-4457-b5f4-94e87cfd4092'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('ca158850-a018-415a-be2f-46d1bed5c3fc'::uuid, 'TCOMP-221'),
-- 	('24b93988-18d8-430d-a756-f6f3ac126649'::uuid, 'TCOMP-334'),
-- 	('039c778c-58b7-40a0-a88a-76d9ac37e206'::uuid, 'TCOMP-335'),
-- 	('07dc200e-4bd7-4c40-9863-92da175828c4'::uuid, 'TCOMP-336'),
-- 	('76e1ecb5-90c4-4e40-ae70-82145a2b66e2'::uuid, 'TCOMP-337'),
-- 	('e49adb14-031a-4457-b5f4-94e87cfd4092'::uuid, 'TCOMP-338'),
-- 	('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c'::uuid, 'TCOMP-378')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('ca158850-a018-415a-be2f-46d1bed5c3fc'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('24b93988-18d8-430d-a756-f6f3ac126649'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('039c778c-58b7-40a0-a88a-76d9ac37e206'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('07dc200e-4bd7-4c40-9863-92da175828c4'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('76e1ecb5-90c4-4e40-ae70-82145a2b66e2'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('e49adb14-031a-4457-b5f4-94e87cfd4092'::uuid, 'Fonctions', 'Limites de fonctions', 'limites usuelles'::text),
-- 	('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c'::uuid, 'Fonctions', 'Limites de fonctions', null::text)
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
	('ca158850-a018-415a-be2f-46d1bed5c3fc', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('24b93988-18d8-430d-a756-f6f3ac126649', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('039c778c-58b7-40a0-a88a-76d9ac37e206', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('07dc200e-4bd7-4c40-9863-92da175828c4', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('76e1ecb5-90c4-4e40-ae70-82145a2b66e2', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('e49adb14-031a-4457-b5f4-94e87cfd4092', 'Fonctions', 'Limites de fonctions', 'limites usuelles'),
	('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c', 'Fonctions', 'Limites de fonctions', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('ca158850-a018-415a-be2f-46d1bed5c3fc', 'TCOMP-221'),
	('24b93988-18d8-430d-a756-f6f3ac126649', 'TCOMP-334'),
	('039c778c-58b7-40a0-a88a-76d9ac37e206', 'TCOMP-335'),
	('07dc200e-4bd7-4c40-9863-92da175828c4', 'TCOMP-336'),
	('76e1ecb5-90c4-4e40-ae70-82145a2b66e2', 'TCOMP-337'),
	('e49adb14-031a-4457-b5f4-94e87cfd4092', 'TCOMP-338'),
	('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c', 'TCOMP-378');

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
	if v_presents not in (0, 7) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 7', v_presents;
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
