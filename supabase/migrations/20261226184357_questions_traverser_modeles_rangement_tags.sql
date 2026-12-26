-- ============================================================================
-- Lot traverser-modeles : nœud et tag de 6 modèle(s)
-- ============================================================================
--   c2e161e2 « Grille à traverser : additions et soustractions de relatifs (petite grille) » (01-traverser-sommes-petite.json) → 5-023, sur « Nombres et calculs > Relatifs : calculs > sommes algébriques »
--   05d35423 « Grille à traverser : additions, soustractions et comparaisons (grande grille) » (02-traverser-sommes-grande.json) → 5-023, sur « Nombres et calculs > Relatifs : calculs > sommes algébriques »
--   ec2ce455 « Grille à traverser : enchaîner des opérations avec des relatifs (petite grille) » (03-traverser-produits-petite.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   89976d42 « Grille à traverser : enchaîner des opérations et comparer (grande grille) » (04-traverser-produits-grande.json) → 4-003, sur « Nombres et calculs > Relatifs : calculs »
--   2eb98afd « Grille à traverser : la valeur absolue comme distance (petite grille) » (05-traverser-distances-petite.json) → 2-246, sur « Fonctions > Fonction valeur absolue > équations et inéquations »
--   65185b4f « Grille à traverser : la valeur absolue comme distance, avec des carrés (grande grille) » (06-traverser-distances-grande.json) → 2-246, sur « Fonctions > Fonction valeur absolue > équations et inéquations »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/traverser-modeles. État relevé en prod le 2026-12-26.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé (et, dans les deux cas, le statut du relevé), sinon une retouche
-- faite depuis à la main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent) et rend les modèles sans nœud (gardé :
-- un modèle rangé ici puis déplacé à la main garde son nœud ET ses tags), rend les niveaux
-- d'avant (gardé : seulement si les niveaux sont encore ceux posés ici). Un modèle dont le statut
-- a changé depuis (publié : les élèves le voient) n'est PAS touché : le défaire à la main. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('05d35423-e9ad-4d27-8c8f-e705e0c93f61'::uuid), ('2eb98afd-51fe-4e39-88fb-60b5c0cba6ce'::uuid), ('65185b4f-4689-4d4a-9e13-d04bf8a91a02'::uuid), ('89976d42-d276-4c0a-ad17-d51afc8b5d3f'::uuid), ('c2e161e2-ca4b-4cec-af73-59905aee051c'::uuid), ('ec2ce455-092c-443a-ba41-f14bfdabcea4'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('05d35423-e9ad-4d27-8c8f-e705e0c93f61', '2eb98afd-51fe-4e39-88fb-60b5c0cba6ce', '65185b4f-4689-4d4a-9e13-d04bf8a91a02', '89976d42-d276-4c0a-ad17-d51afc8b5d3f', 'c2e161e2-ca4b-4cec-af73-59905aee051c', 'ec2ce455-092c-443a-ba41-f14bfdabcea4') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('c2e161e2-ca4b-4cec-af73-59905aee051c'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes algébriques'::text, '5-023'),
-- 	('05d35423-e9ad-4d27-8c8f-e705e0c93f61'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes algébriques'::text, '5-023'),
-- 	('ec2ce455-092c-443a-ba41-f14bfdabcea4'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text, '4-003'),
-- 	('89976d42-d276-4c0a-ad17-d51afc8b5d3f'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text, '4-003'),
-- 	('2eb98afd-51fe-4e39-88fb-60b5c0cba6ce'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text, '2-246'),
-- 	('65185b4f-4689-4d4a-9e13-d04bf8a91a02'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text, '2-246')
--  ) as r(id, branche, notion, sous_notion, code)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = 'draft'
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('c2e161e2-ca4b-4cec-af73-59905aee051c'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes algébriques'::text),
-- 	('05d35423-e9ad-4d27-8c8f-e705e0c93f61'::uuid, 'Nombres et calculs', 'Relatifs : calculs', 'sommes algébriques'::text),
-- 	('ec2ce455-092c-443a-ba41-f14bfdabcea4'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('89976d42-d276-4c0a-ad17-d51afc8b5d3f'::uuid, 'Nombres et calculs', 'Relatifs : calculs', null::text),
-- 	('2eb98afd-51fe-4e39-88fb-60b5c0cba6ce'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text),
-- 	('65185b4f-4689-4d4a-9e13-d04bf8a91a02'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.status = 'draft'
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
	('c2e161e2-ca4b-4cec-af73-59905aee051c', 'Nombres et calculs', 'Relatifs : calculs', 'sommes algébriques'),
	('05d35423-e9ad-4d27-8c8f-e705e0c93f61', 'Nombres et calculs', 'Relatifs : calculs', 'sommes algébriques'),
	('ec2ce455-092c-443a-ba41-f14bfdabcea4', 'Nombres et calculs', 'Relatifs : calculs', null),
	('89976d42-d276-4c0a-ad17-d51afc8b5d3f', 'Nombres et calculs', 'Relatifs : calculs', null),
	('2eb98afd-51fe-4e39-88fb-60b5c0cba6ce', 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'),
	('65185b4f-4689-4d4a-9e13-d04bf8a91a02', 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c2e161e2-ca4b-4cec-af73-59905aee051c', '5-023'),
	('05d35423-e9ad-4d27-8c8f-e705e0c93f61', '5-023'),
	('ec2ce455-092c-443a-ba41-f14bfdabcea4', '4-003'),
	('89976d42-d276-4c0a-ad17-d51afc8b5d3f', '4-003'),
	('2eb98afd-51fe-4e39-88fb-60b5c0cba6ce', '2-246'),
	('65185b4f-4689-4d4a-9e13-d04bf8a91a02', '2-246');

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
	if v_presents not in (0, 6) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 6', v_presents;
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
