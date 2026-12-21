-- ============================================================================
-- Lot 4_series_statistiques : nœud et tag de 15 modèle(s)
-- ============================================================================
--   9dc7c5b6 « Cours : la moyenne pondérée d'une série (carte) » (01-C1-carte-moyenne-ponderee.json) → 4-039, sur « Statistiques > Indicateurs > moyenne »
--   1a2930a0 « Cours : vrai ou faux sur la moyenne pondérée » (02-C2-vrai-faux-moyenne-ponderee.json) → 4-039, sur « Statistiques > Indicateurs > moyenne »
--   b87ddc0a « Méthode : quel calcul pour une moyenne pondérée ? » (03-M1-methode-moyenne-ponderee.json) → 4-039, sur « Statistiques > Indicateurs > moyenne »
--   81861649 « Cours : la médiane d'une petite série (carte) » (04-C3-carte-mediane-petite-serie.json) → 4-040, sur « Statistiques > Indicateurs > médiane »
--   1bbc3600 « Cours : vrai ou faux sur la médiane d'une petite série » (05-C4-vrai-faux-mediane-petite-serie.json) → 4-040, sur « Statistiques > Indicateurs > médiane »
--   8651bc70 « Méthode : trouver la médiane d'une petite série, les étapes » (06-M2-methode-mediane-etapes.json) → 4-040, sur « Statistiques > Indicateurs > médiane »
--   2686d244 « Méthode : la place de la médiane dans une série rangée » (07-M3-methode-place-mediane.json) → 4-040, sur « Statistiques > Indicateurs > médiane »
--   b4c64f82 « Cours : l'étendue d'une série (carte) » (08-C5-carte-etendue.json) → 4-041, sur « Statistiques > Indicateurs > étendue »
--   69d4bd08 « Cours : vrai ou faux sur l'étendue » (09-C6-vrai-faux-etendue.json) → 4-078, sur « Statistiques > Indicateurs > étendue »
--   d1de1135 « Méthode : calculer et interpréter une étendue » (10-M4-methode-etendue.json) → 4-041, sur « Statistiques > Indicateurs > étendue »
--   e8f650ad « Cours : une valeur extrême dans une série (carte) » (11-C7-carte-valeur-extreme.json) → 4-042, sur « Statistiques > Indicateurs »
--   cb06ebad « Cours : vrai ou faux sur une valeur extrême » (12-C8-vrai-faux-valeur-extreme.json) → 4-042, sur « Statistiques > Indicateurs »
--   fc2b95ec « Méthode : quel indicateur pour comparer deux séries ? » (13-M5-methode-quel-indicateur.json) → 4-044, sur « Statistiques > Indicateurs »
--   53455fbb « Problème : comparer les moyennes de deux classes » (14-P1-moyennes-de-deux-classes.json) → 4-044, sur « Statistiques > Indicateurs »
--   9b450250 « Problème : un effectif effacé, puis la moyenne » (15-P2-effectif-efface-puis-moyenne.json) → 4-043, sur « Statistiques > Indicateurs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4-series-statistiques. État relevé en prod le 2026-12-21.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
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
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('1a2930a0-daf0-4b09-a886-8f6bd215ef48'::uuid), ('1bbc3600-b6b1-4b94-bc18-87861507b9dd'::uuid), ('2686d244-33fe-4c26-98ca-71e0c9f98aa0'::uuid), ('53455fbb-d35c-4b9e-bd21-283bb1747c18'::uuid), ('69d4bd08-1038-4d3c-b24e-2f9ca96bae3e'::uuid), ('81861649-3b7e-465d-b9b1-247192212fb7'::uuid), ('8651bc70-2738-4cc8-bc63-455438f133ed'::uuid), ('9b450250-c211-4509-abfe-c1d0bde9a9ce'::uuid), ('9dc7c5b6-312e-441a-9ff6-fe067375c1b4'::uuid), ('b4c64f82-2877-4d9e-aac3-fdc3a7142458'::uuid), ('b87ddc0a-e85d-4451-a494-448abfc5afa6'::uuid), ('cb06ebad-dd06-43a4-bddd-caa70a0427ae'::uuid), ('d1de1135-32f1-40e2-ba00-d8425315d352'::uuid), ('e8f650ad-448d-458b-a914-b44fc8256b6d'::uuid), ('fc2b95ec-9afe-47f6-bc7f-d16e0017babe'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9dc7c5b6-312e-441a-9ff6-fe067375c1b4'::uuid, '4-039'),
-- 	('1a2930a0-daf0-4b09-a886-8f6bd215ef48'::uuid, '4-039'),
-- 	('b87ddc0a-e85d-4451-a494-448abfc5afa6'::uuid, '4-039'),
-- 	('81861649-3b7e-465d-b9b1-247192212fb7'::uuid, '4-040'),
-- 	('1bbc3600-b6b1-4b94-bc18-87861507b9dd'::uuid, '4-040'),
-- 	('8651bc70-2738-4cc8-bc63-455438f133ed'::uuid, '4-040'),
-- 	('2686d244-33fe-4c26-98ca-71e0c9f98aa0'::uuid, '4-040'),
-- 	('b4c64f82-2877-4d9e-aac3-fdc3a7142458'::uuid, '4-041'),
-- 	('69d4bd08-1038-4d3c-b24e-2f9ca96bae3e'::uuid, '4-078'),
-- 	('d1de1135-32f1-40e2-ba00-d8425315d352'::uuid, '4-041'),
-- 	('e8f650ad-448d-458b-a914-b44fc8256b6d'::uuid, '4-042'),
-- 	('cb06ebad-dd06-43a4-bddd-caa70a0427ae'::uuid, '4-042'),
-- 	('fc2b95ec-9afe-47f6-bc7f-d16e0017babe'::uuid, '4-044'),
-- 	('53455fbb-d35c-4b9e-bd21-283bb1747c18'::uuid, '4-044'),
-- 	('9b450250-c211-4509-abfe-c1d0bde9a9ce'::uuid, '4-043')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9dc7c5b6-312e-441a-9ff6-fe067375c1b4'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('1a2930a0-daf0-4b09-a886-8f6bd215ef48'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('b87ddc0a-e85d-4451-a494-448abfc5afa6'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('81861649-3b7e-465d-b9b1-247192212fb7'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('1bbc3600-b6b1-4b94-bc18-87861507b9dd'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('8651bc70-2738-4cc8-bc63-455438f133ed'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('2686d244-33fe-4c26-98ca-71e0c9f98aa0'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('b4c64f82-2877-4d9e-aac3-fdc3a7142458'::uuid, 'Statistiques', 'Indicateurs', 'étendue'::text),
-- 	('69d4bd08-1038-4d3c-b24e-2f9ca96bae3e'::uuid, 'Statistiques', 'Indicateurs', 'étendue'::text),
-- 	('d1de1135-32f1-40e2-ba00-d8425315d352'::uuid, 'Statistiques', 'Indicateurs', 'étendue'::text),
-- 	('e8f650ad-448d-458b-a914-b44fc8256b6d'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('cb06ebad-dd06-43a4-bddd-caa70a0427ae'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('fc2b95ec-9afe-47f6-bc7f-d16e0017babe'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('53455fbb-d35c-4b9e-bd21-283bb1747c18'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('9b450250-c211-4509-abfe-c1d0bde9a9ce'::uuid, 'Statistiques', 'Indicateurs', null::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique (TOUT ou RIEN) et qui borne `set local` et les verrous. Les verrous sont pris ligne
-- par ligne.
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
	('9dc7c5b6-312e-441a-9ff6-fe067375c1b4', 'Statistiques', 'Indicateurs', 'moyenne'),
	('1a2930a0-daf0-4b09-a886-8f6bd215ef48', 'Statistiques', 'Indicateurs', 'moyenne'),
	('b87ddc0a-e85d-4451-a494-448abfc5afa6', 'Statistiques', 'Indicateurs', 'moyenne'),
	('81861649-3b7e-465d-b9b1-247192212fb7', 'Statistiques', 'Indicateurs', 'médiane'),
	('1bbc3600-b6b1-4b94-bc18-87861507b9dd', 'Statistiques', 'Indicateurs', 'médiane'),
	('8651bc70-2738-4cc8-bc63-455438f133ed', 'Statistiques', 'Indicateurs', 'médiane'),
	('2686d244-33fe-4c26-98ca-71e0c9f98aa0', 'Statistiques', 'Indicateurs', 'médiane'),
	('b4c64f82-2877-4d9e-aac3-fdc3a7142458', 'Statistiques', 'Indicateurs', 'étendue'),
	('69d4bd08-1038-4d3c-b24e-2f9ca96bae3e', 'Statistiques', 'Indicateurs', 'étendue'),
	('d1de1135-32f1-40e2-ba00-d8425315d352', 'Statistiques', 'Indicateurs', 'étendue'),
	('e8f650ad-448d-458b-a914-b44fc8256b6d', 'Statistiques', 'Indicateurs', null),
	('cb06ebad-dd06-43a4-bddd-caa70a0427ae', 'Statistiques', 'Indicateurs', null),
	('fc2b95ec-9afe-47f6-bc7f-d16e0017babe', 'Statistiques', 'Indicateurs', null),
	('53455fbb-d35c-4b9e-bd21-283bb1747c18', 'Statistiques', 'Indicateurs', null),
	('9b450250-c211-4509-abfe-c1d0bde9a9ce', 'Statistiques', 'Indicateurs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9dc7c5b6-312e-441a-9ff6-fe067375c1b4', '4-039'),
	('1a2930a0-daf0-4b09-a886-8f6bd215ef48', '4-039'),
	('b87ddc0a-e85d-4451-a494-448abfc5afa6', '4-039'),
	('81861649-3b7e-465d-b9b1-247192212fb7', '4-040'),
	('1bbc3600-b6b1-4b94-bc18-87861507b9dd', '4-040'),
	('8651bc70-2738-4cc8-bc63-455438f133ed', '4-040'),
	('2686d244-33fe-4c26-98ca-71e0c9f98aa0', '4-040'),
	('b4c64f82-2877-4d9e-aac3-fdc3a7142458', '4-041'),
	('69d4bd08-1038-4d3c-b24e-2f9ca96bae3e', '4-078'),
	('d1de1135-32f1-40e2-ba00-d8425315d352', '4-041'),
	('e8f650ad-448d-458b-a914-b44fc8256b6d', '4-042'),
	('cb06ebad-dd06-43a4-bddd-caa70a0427ae', '4-042'),
	('fc2b95ec-9afe-47f6-bc7f-d16e0017babe', '4-044'),
	('53455fbb-d35c-4b9e-bd21-283bb1747c18', '4-044'),
	('9b450250-c211-4509-abfe-c1d0bde9a9ce', '4-043');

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

-- ---- 3. Gardes : présence TOUT ou RIEN, brouillon, sans nœud, sans aucun tag --------------
do $garde$
declare v_presents integer; v_publies integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 15) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 15', v_presents;
	end if;
	-- Publié entre le relevé et db:migrate : les élèves le verraient déjà, le ranger change ce
	-- qu'ils voient. Il se range alors à la main.
	select count(*) into v_publies from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status <> 'draft';
	if v_publies <> 0 then
		raise exception 'modèles plus en brouillon depuis le relevé : %', v_publies;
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
