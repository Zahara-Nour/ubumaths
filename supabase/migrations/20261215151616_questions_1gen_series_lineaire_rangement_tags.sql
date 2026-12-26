-- ============================================================================
-- Lot 1gen_series_lineaire : nœud et tag de 12 modèle(s)
-- ============================================================================
--   c7708047 « Seuil d'une fonction affine » (A1-seuil-d-une-fonction-affine.json) → 1GEN-021, sur « Suites > Modèles d'évolution > seuil »
--   51606f52 « Cours : sens de variation d'une fonction affine » (C1-cours-sens-de-variation-fonction-affine.json) → 1GEN-051, sur « Fonctions > Fonctions affines > expression et droite »
--   73f42371 « Cours : phénomène discret ou continu ? » (C2-cours-phenomene-discret-ou-continu.json) → 1GEN-017, sur « Suites > Modèles d'évolution »
--   ea0131d3 « Cours : croissance linéaire, vrai ou faux » (C3-cours-croissance-lineaire-vrai-ou-faux.json) → 1GEN-017, sur « Suites > Modèles d'évolution »
--   c494b6f9 « Méthode : quel calcul pour un terme de rang donné ? » (M1-methode-calcul-terme-de-rang-donne.json) → 1GEN-049, sur « Suites > Suites arithmétiques > terme général »
--   7e52c74a « Méthode : suite arithmétique ou fonction affine ? » (M2-methode-suite-arithmetique-ou-fonction-affine.json) → 1GEN-048, sur « Suites > Modèles d'évolution »
--   f328edd9 « Méthode : un relevé est-il linéaire ? » (M3-methode-un-releve-est-il-lineaire.json) → 1GEN-017, sur « Suites > Modèles d'évolution »
--   b81374bd « Méthode : problème de seuil d'une croissance linéaire » (M4-methode-probleme-de-seuil-ranger-les-etapes.json) → 1GEN-021, sur « Suites > Modèles d'évolution > seuil »
--   0a331b42 « Problème : degrés Celsius et Fahrenheit » (P1-probleme-degres-celsius-et-fahrenheit.json) → 1GEN-048, sur « Suites > Modèles d'évolution »
--   fe19c664 « Problème : niveau moyen des océans » (P2-probleme-niveau-moyen-des-oceans.json) → 1GEN-048, sur « Suites > Modèles d'évolution »
--   c741448b « Problème : offre et demande » (P3-probleme-offre-et-demande.json) → 1GEN-048, sur « Suites > Modèles d'évolution »
--   f745bb2a « Problème : seuil d'une croissance linéaire » (P4-probleme-seuil-croissance-lineaire.json) → 1GEN-021, sur « Suites > Modèles d'évolution > seuil »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1gen-series-lineaire. État relevé en prod le 2026-12-15.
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
--   from (values ('0a331b42-afbc-4137-862b-b5eb58364e50'::uuid), ('51606f52-719f-4804-a7da-aafe812ad029'::uuid), ('73f42371-98a1-4f20-82a3-a814d9c1260f'::uuid), ('7e52c74a-34ab-4df4-a814-ff1ea4fecc3e'::uuid), ('b81374bd-40c5-47c9-873b-b84a114170e7'::uuid), ('c494b6f9-fb6c-4397-a20e-1d769cd70af3'::uuid), ('c741448b-8201-48ba-b0a1-19f6453d6304'::uuid), ('c7708047-e8d9-4662-8e36-1ac1a14aad2b'::uuid), ('ea0131d3-c782-4bba-87d4-1b063de2149b'::uuid), ('f328edd9-5857-43fe-8ab2-8f8fddb4ad22'::uuid), ('f745bb2a-f43b-4c6e-8a61-9097cede4600'::uuid), ('fe19c664-a344-408b-80e2-19ff23129f3f'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('c7708047-e8d9-4662-8e36-1ac1a14aad2b'::uuid, '1GEN-021'),
-- 	('51606f52-719f-4804-a7da-aafe812ad029'::uuid, '1GEN-051'),
-- 	('73f42371-98a1-4f20-82a3-a814d9c1260f'::uuid, '1GEN-017'),
-- 	('ea0131d3-c782-4bba-87d4-1b063de2149b'::uuid, '1GEN-017'),
-- 	('c494b6f9-fb6c-4397-a20e-1d769cd70af3'::uuid, '1GEN-049'),
-- 	('7e52c74a-34ab-4df4-a814-ff1ea4fecc3e'::uuid, '1GEN-048'),
-- 	('f328edd9-5857-43fe-8ab2-8f8fddb4ad22'::uuid, '1GEN-017'),
-- 	('b81374bd-40c5-47c9-873b-b84a114170e7'::uuid, '1GEN-021'),
-- 	('0a331b42-afbc-4137-862b-b5eb58364e50'::uuid, '1GEN-048'),
-- 	('fe19c664-a344-408b-80e2-19ff23129f3f'::uuid, '1GEN-048'),
-- 	('c741448b-8201-48ba-b0a1-19f6453d6304'::uuid, '1GEN-048'),
-- 	('f745bb2a-f43b-4c6e-8a61-9097cede4600'::uuid, '1GEN-021')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('c7708047-e8d9-4662-8e36-1ac1a14aad2b'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text),
-- 	('51606f52-719f-4804-a7da-aafe812ad029'::uuid, 'Fonctions', 'Fonctions affines', 'expression et droite'::text),
-- 	('73f42371-98a1-4f20-82a3-a814d9c1260f'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('ea0131d3-c782-4bba-87d4-1b063de2149b'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('c494b6f9-fb6c-4397-a20e-1d769cd70af3'::uuid, 'Suites', 'Suites arithmétiques', 'terme général'::text),
-- 	('7e52c74a-34ab-4df4-a814-ff1ea4fecc3e'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('f328edd9-5857-43fe-8ab2-8f8fddb4ad22'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('b81374bd-40c5-47c9-873b-b84a114170e7'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text),
-- 	('0a331b42-afbc-4137-862b-b5eb58364e50'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('fe19c664-a344-408b-80e2-19ff23129f3f'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('c741448b-8201-48ba-b0a1-19f6453d6304'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('f745bb2a-f43b-4c6e-8a61-9097cede4600'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text)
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
	('c7708047-e8d9-4662-8e36-1ac1a14aad2b', 'Suites', 'Modèles d''évolution', 'seuil'),
	('51606f52-719f-4804-a7da-aafe812ad029', 'Fonctions', 'Fonctions affines', 'expression et droite'),
	('73f42371-98a1-4f20-82a3-a814d9c1260f', 'Suites', 'Modèles d''évolution', null),
	('ea0131d3-c782-4bba-87d4-1b063de2149b', 'Suites', 'Modèles d''évolution', null),
	('c494b6f9-fb6c-4397-a20e-1d769cd70af3', 'Suites', 'Suites arithmétiques', 'terme général'),
	('7e52c74a-34ab-4df4-a814-ff1ea4fecc3e', 'Suites', 'Modèles d''évolution', null),
	('f328edd9-5857-43fe-8ab2-8f8fddb4ad22', 'Suites', 'Modèles d''évolution', null),
	('b81374bd-40c5-47c9-873b-b84a114170e7', 'Suites', 'Modèles d''évolution', 'seuil'),
	('0a331b42-afbc-4137-862b-b5eb58364e50', 'Suites', 'Modèles d''évolution', null),
	('fe19c664-a344-408b-80e2-19ff23129f3f', 'Suites', 'Modèles d''évolution', null),
	('c741448b-8201-48ba-b0a1-19f6453d6304', 'Suites', 'Modèles d''évolution', null),
	('f745bb2a-f43b-4c6e-8a61-9097cede4600', 'Suites', 'Modèles d''évolution', 'seuil');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c7708047-e8d9-4662-8e36-1ac1a14aad2b', '1GEN-021'),
	('51606f52-719f-4804-a7da-aafe812ad029', '1GEN-051'),
	('73f42371-98a1-4f20-82a3-a814d9c1260f', '1GEN-017'),
	('ea0131d3-c782-4bba-87d4-1b063de2149b', '1GEN-017'),
	('c494b6f9-fb6c-4397-a20e-1d769cd70af3', '1GEN-049'),
	('7e52c74a-34ab-4df4-a814-ff1ea4fecc3e', '1GEN-048'),
	('f328edd9-5857-43fe-8ab2-8f8fddb4ad22', '1GEN-017'),
	('b81374bd-40c5-47c9-873b-b84a114170e7', '1GEN-021'),
	('0a331b42-afbc-4137-862b-b5eb58364e50', '1GEN-048'),
	('fe19c664-a344-408b-80e2-19ff23129f3f', '1GEN-048'),
	('c741448b-8201-48ba-b0a1-19f6453d6304', '1GEN-048'),
	('f745bb2a-f43b-4c6e-8a61-9097cede4600', '1GEN-021');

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
