-- ============================================================================
-- Lot 2de_series_variations : nœud et tag de 16 modèle(s)
-- ============================================================================
--   69330e26 « Conjecturer les variations avec la calculatrice » (A1-conjecturer-les-variations-avec-la-calculatrice.json) → 2-351, sur « Fonctions > Généralités sur les fonctions > variations »
--   ddb2bf4e « Coefficient directeur et taux d'accroissement » (A2-coefficient-directeur-et-taux-d-accroissement.json) → 2-347, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   7dfd22d7 « Cours : sens de variation d'une fonction » (C1-cours-carte-sens-de-variation.json) → 2-345, sur « Fonctions > Généralités sur les fonctions > variations »
--   6fa04745 « Cours : sens de variation, vrai ou faux » (C2-cours-vrai-faux-sens-de-variation.json) → 2-473, sur « Fonctions > Généralités sur les fonctions > variations »
--   068042c2 « Cours : maximum et minimum d'une fonction » (C3-cours-carte-maximum-et-minimum.json) → 2-346, sur « Fonctions > Généralités sur les fonctions > extremums »
--   738121bb « Cours : maximum et minimum, vrai ou faux » (C4-cours-vrai-faux-maximum-et-minimum.json) → 2-346, sur « Fonctions > Généralités sur les fonctions > extremums »
--   3d2b0f2b « Cours : fonction affine, coefficient directeur et ordonnée à l'origine » (C5-cours-carte-fonction-affine-m-et-p.json) → 2-347, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   84509189 « Cours : coefficient directeur et ordonnée à l'origine, vrai ou faux » (C6-cours-vrai-faux-coefficient-directeur-et-ordonnee.json) → 2-474, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   a29a6928 « Cours : variations et signe d'une fonction affine » (C7-cours-carte-variations-et-signe-affine.json) → 2-348, sur « Fonctions > Fonctions affines > variations et signe »
--   eacf071e « Cours : variations et signe d'une fonction affine, vrai ou faux » (C8-cours-vrai-faux-variations-et-signe-affine.json) → 2-352, sur « Fonctions > Fonctions affines > variations et signe »
--   b14cc8c5 « Méthode : comment décrire les variations ? » (M1-methode-decrire-les-variations.json) → 2-349, sur « Fonctions > Généralités sur les fonctions > variations »
--   92214a6b « Méthode : dresser un tableau de variations, ranger les étapes » (M2-methode-tableau-de-variations-ranger-les-etapes.json) → 2-349, sur « Fonctions > Généralités sur les fonctions > variations »
--   cbc8cae2 « Méthode : où chercher le maximum ? » (M3-methode-ou-chercher-le-maximum.json) → 2-350, sur « Fonctions > Généralités sur les fonctions > extremums »
--   912d267f « Méthode : comment trouver m ou p ? » (M4-methode-trouver-m-ou-p.json) → 2-347, sur « Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine »
--   0046a051 « Méthode : fonction affine, que regarder pour le sens et le signe ? » (M5-methode-affine-que-regarder.json) → 2-352, sur « Fonctions > Fonctions affines > variations et signe »
--   1f0e009d « Problème d'optimisation : lire un maximum » (P1-probleme-optimisation-lire-un-maximum.json) → 2-353, sur « Fonctions > Généralités sur les fonctions > extremums »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-variations. État relevé en prod le 2026-12-14.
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
--   from (values ('0046a051-fdd4-480d-bed2-38a0fb0b09ca'::uuid), ('068042c2-dc8b-4887-ac0b-17a42730b57b'::uuid), ('1f0e009d-4859-4bd5-87f2-d3dbd51c6721'::uuid), ('3d2b0f2b-bc86-43e3-ad35-e19d846d4ce6'::uuid), ('69330e26-526e-4c7a-9aee-9eb937506e46'::uuid), ('6fa04745-58c9-4755-bf4e-ffb7e75beb51'::uuid), ('738121bb-6e52-4f20-805e-32bb088ca70a'::uuid), ('7dfd22d7-d253-4ad1-b152-e7d39b98e1b8'::uuid), ('84509189-a3be-40d0-9790-3b0658c9ccb6'::uuid), ('912d267f-4bbf-4f33-9812-1da3f077f3b4'::uuid), ('92214a6b-a611-4287-947a-51441984b81e'::uuid), ('a29a6928-3a0a-4bcc-b6cf-c27b49bf6750'::uuid), ('b14cc8c5-3303-4879-bbb8-d91526cd380b'::uuid), ('cbc8cae2-4511-4084-9b2f-4eb4003ffe57'::uuid), ('ddb2bf4e-114c-4e84-9f46-4ac275755a38'::uuid), ('eacf071e-24d8-4e47-b122-fe7add7a09d0'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('69330e26-526e-4c7a-9aee-9eb937506e46'::uuid, '2-351'),
-- 	('ddb2bf4e-114c-4e84-9f46-4ac275755a38'::uuid, '2-347'),
-- 	('7dfd22d7-d253-4ad1-b152-e7d39b98e1b8'::uuid, '2-345'),
-- 	('6fa04745-58c9-4755-bf4e-ffb7e75beb51'::uuid, '2-473'),
-- 	('068042c2-dc8b-4887-ac0b-17a42730b57b'::uuid, '2-346'),
-- 	('738121bb-6e52-4f20-805e-32bb088ca70a'::uuid, '2-346'),
-- 	('3d2b0f2b-bc86-43e3-ad35-e19d846d4ce6'::uuid, '2-347'),
-- 	('84509189-a3be-40d0-9790-3b0658c9ccb6'::uuid, '2-474'),
-- 	('a29a6928-3a0a-4bcc-b6cf-c27b49bf6750'::uuid, '2-348'),
-- 	('eacf071e-24d8-4e47-b122-fe7add7a09d0'::uuid, '2-352'),
-- 	('b14cc8c5-3303-4879-bbb8-d91526cd380b'::uuid, '2-349'),
-- 	('92214a6b-a611-4287-947a-51441984b81e'::uuid, '2-349'),
-- 	('cbc8cae2-4511-4084-9b2f-4eb4003ffe57'::uuid, '2-350'),
-- 	('912d267f-4bbf-4f33-9812-1da3f077f3b4'::uuid, '2-347'),
-- 	('0046a051-fdd4-480d-bed2-38a0fb0b09ca'::uuid, '2-352'),
-- 	('1f0e009d-4859-4bd5-87f2-d3dbd51c6721'::uuid, '2-353')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('69330e26-526e-4c7a-9aee-9eb937506e46'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('ddb2bf4e-114c-4e84-9f46-4ac275755a38'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('7dfd22d7-d253-4ad1-b152-e7d39b98e1b8'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('6fa04745-58c9-4755-bf4e-ffb7e75beb51'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('068042c2-dc8b-4887-ac0b-17a42730b57b'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'extremums'::text),
-- 	('738121bb-6e52-4f20-805e-32bb088ca70a'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'extremums'::text),
-- 	('3d2b0f2b-bc86-43e3-ad35-e19d846d4ce6'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('84509189-a3be-40d0-9790-3b0658c9ccb6'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('a29a6928-3a0a-4bcc-b6cf-c27b49bf6750'::uuid, 'Fonctions', 'Fonctions affines', 'variations et signe'::text),
-- 	('eacf071e-24d8-4e47-b122-fe7add7a09d0'::uuid, 'Fonctions', 'Fonctions affines', 'variations et signe'::text),
-- 	('b14cc8c5-3303-4879-bbb8-d91526cd380b'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('92214a6b-a611-4287-947a-51441984b81e'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('cbc8cae2-4511-4084-9b2f-4eb4003ffe57'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'extremums'::text),
-- 	('912d267f-4bbf-4f33-9812-1da3f077f3b4'::uuid, 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'::text),
-- 	('0046a051-fdd4-480d-bed2-38a0fb0b09ca'::uuid, 'Fonctions', 'Fonctions affines', 'variations et signe'::text),
-- 	('1f0e009d-4859-4bd5-87f2-d3dbd51c6721'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'extremums'::text)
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
	('69330e26-526e-4c7a-9aee-9eb937506e46', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('ddb2bf4e-114c-4e84-9f46-4ac275755a38', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('7dfd22d7-d253-4ad1-b152-e7d39b98e1b8', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('6fa04745-58c9-4755-bf4e-ffb7e75beb51', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('068042c2-dc8b-4887-ac0b-17a42730b57b', 'Fonctions', 'Généralités sur les fonctions', 'extremums'),
	('738121bb-6e52-4f20-805e-32bb088ca70a', 'Fonctions', 'Généralités sur les fonctions', 'extremums'),
	('3d2b0f2b-bc86-43e3-ad35-e19d846d4ce6', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('84509189-a3be-40d0-9790-3b0658c9ccb6', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('a29a6928-3a0a-4bcc-b6cf-c27b49bf6750', 'Fonctions', 'Fonctions affines', 'variations et signe'),
	('eacf071e-24d8-4e47-b122-fe7add7a09d0', 'Fonctions', 'Fonctions affines', 'variations et signe'),
	('b14cc8c5-3303-4879-bbb8-d91526cd380b', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('92214a6b-a611-4287-947a-51441984b81e', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('cbc8cae2-4511-4084-9b2f-4eb4003ffe57', 'Fonctions', 'Généralités sur les fonctions', 'extremums'),
	('912d267f-4bbf-4f33-9812-1da3f077f3b4', 'Fonctions', 'Fonctions affines', 'coefficient directeur et ordonnée à l''origine'),
	('0046a051-fdd4-480d-bed2-38a0fb0b09ca', 'Fonctions', 'Fonctions affines', 'variations et signe'),
	('1f0e009d-4859-4bd5-87f2-d3dbd51c6721', 'Fonctions', 'Généralités sur les fonctions', 'extremums');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('69330e26-526e-4c7a-9aee-9eb937506e46', '2-351'),
	('ddb2bf4e-114c-4e84-9f46-4ac275755a38', '2-347'),
	('7dfd22d7-d253-4ad1-b152-e7d39b98e1b8', '2-345'),
	('6fa04745-58c9-4755-bf4e-ffb7e75beb51', '2-473'),
	('068042c2-dc8b-4887-ac0b-17a42730b57b', '2-346'),
	('738121bb-6e52-4f20-805e-32bb088ca70a', '2-346'),
	('3d2b0f2b-bc86-43e3-ad35-e19d846d4ce6', '2-347'),
	('84509189-a3be-40d0-9790-3b0658c9ccb6', '2-474'),
	('a29a6928-3a0a-4bcc-b6cf-c27b49bf6750', '2-348'),
	('eacf071e-24d8-4e47-b122-fe7add7a09d0', '2-352'),
	('b14cc8c5-3303-4879-bbb8-d91526cd380b', '2-349'),
	('92214a6b-a611-4287-947a-51441984b81e', '2-349'),
	('cbc8cae2-4511-4084-9b2f-4eb4003ffe57', '2-350'),
	('912d267f-4bbf-4f33-9812-1da3f077f3b4', '2-347'),
	('0046a051-fdd4-480d-bed2-38a0fb0b09ca', '2-352'),
	('1f0e009d-4859-4bd5-87f2-d3dbd51c6721', '2-353');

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
