-- ============================================================================
-- Lot 4e-series-calcul-litteral : nœud et tag de 14 modèle(s)
-- ============================================================================
--   45382e22 « Cours : développer avec la distributivité (carte) » (01-C1-carte-developper.json) → 4-022, sur « Algèbre > Calcul littéral > développement »
--   635ec7ab « Cours : vrai ou faux sur le développement » (02-C2-vrai-faux-developper.json) → 4-022, sur « Algèbre > Calcul littéral > développement »
--   76045c26 « Méthode : développer une expression » (03-M1-methode-developper.json) → 4-022, sur « Algèbre > Calcul littéral > développement »
--   a8f699f8 « Cours : factoriser avec un facteur commun (carte) » (04-C3-carte-factoriser.json) → 4-070, sur « Algèbre > Calcul littéral > factorisation »
--   9deafb19 « Cours : vrai ou faux sur le facteur commun » (05-C4-vrai-faux-facteur-commun.json) → 4-070, sur « Algèbre > Calcul littéral > factorisation »
--   27dd6f35 « Méthode : factoriser une expression » (06-M2-methode-factoriser.json) → 4-070, sur « Algèbre > Calcul littéral > factorisation »
--   7e9edd05 « Problème : calculer vite en développant » (07-P1-calculer-vite-developpant.json) → 4-022, sur « Algèbre > Calcul littéral > développement »
--   b51fa512 « Problème : calculer vite en factorisant » (08-P2-calculer-vite-factorisant.json) → 4-070, sur « Algèbre > Calcul littéral > factorisation »
--   e7a258ed « Cours : écrire une formule avec des lettres (carte) » (09-C5-carte-formules.json) → 4-021, sur « Algèbre > Calcul littéral »
--   9ee4452f « Méthode : écrire et tester une formule » (10-M3-methode-formule.json) → 4-075, sur « Algèbre > Calcul littéral »
--   fc5c8b70 « Cours : démontrer avec des lettres (carte) » (11-C6-carte-demontrer.json) → 4-023, sur « Algèbre > Calcul littéral »
--   48ca376a « Cours : vrai ou faux sur exemple et démonstration » (12-C7-vrai-faux-demonstration.json) → 4-023, sur « Algèbre > Calcul littéral »
--   62a3ba98 « Méthode : écrire ce qu'on veut démontrer » (13-M4-methode-demontrer.json) → 4-023, sur « Algèbre > Calcul littéral »
--   df27bab0 « Démontrer avec des lettres : étapes à ranger » (14-D1-demontrer-etapes.json) → 4-023, sur « Algèbre > Calcul littéral »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-calcul-litteral. État relevé en prod le 2026-12-20.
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
--   from (values ('27dd6f35-ac9b-42fa-b0ad-83bfebdb16b8'::uuid), ('45382e22-c75f-4494-a392-f4d02ba15a39'::uuid), ('48ca376a-f9e4-45fb-9f74-15d70b881588'::uuid), ('62a3ba98-d148-4e7f-b364-94992f49c39d'::uuid), ('635ec7ab-fa68-4429-b821-3365264c69cb'::uuid), ('76045c26-6398-4d0a-ac52-7847d3e32dc0'::uuid), ('7e9edd05-1de1-458a-a7e5-86979b4cbdd0'::uuid), ('9deafb19-aed3-4c4a-b02b-90097fd6550b'::uuid), ('9ee4452f-b775-41a4-845d-e6a269f3cb5f'::uuid), ('a8f699f8-294a-4984-8868-349dbf4de0ef'::uuid), ('b51fa512-82ba-4ede-901f-316d5856d6e7'::uuid), ('df27bab0-3ae6-48c0-94c6-7c9cbdec858d'::uuid), ('e7a258ed-a5a0-48d3-b540-b4ee440d3942'::uuid), ('fc5c8b70-47bb-435d-a433-8b379b31c6b4'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('45382e22-c75f-4494-a392-f4d02ba15a39'::uuid, '4-022'),
-- 	('635ec7ab-fa68-4429-b821-3365264c69cb'::uuid, '4-022'),
-- 	('76045c26-6398-4d0a-ac52-7847d3e32dc0'::uuid, '4-022'),
-- 	('a8f699f8-294a-4984-8868-349dbf4de0ef'::uuid, '4-070'),
-- 	('9deafb19-aed3-4c4a-b02b-90097fd6550b'::uuid, '4-070'),
-- 	('27dd6f35-ac9b-42fa-b0ad-83bfebdb16b8'::uuid, '4-070'),
-- 	('7e9edd05-1de1-458a-a7e5-86979b4cbdd0'::uuid, '4-022'),
-- 	('b51fa512-82ba-4ede-901f-316d5856d6e7'::uuid, '4-070'),
-- 	('e7a258ed-a5a0-48d3-b540-b4ee440d3942'::uuid, '4-021'),
-- 	('9ee4452f-b775-41a4-845d-e6a269f3cb5f'::uuid, '4-075'),
-- 	('fc5c8b70-47bb-435d-a433-8b379b31c6b4'::uuid, '4-023'),
-- 	('48ca376a-f9e4-45fb-9f74-15d70b881588'::uuid, '4-023'),
-- 	('62a3ba98-d148-4e7f-b364-94992f49c39d'::uuid, '4-023'),
-- 	('df27bab0-3ae6-48c0-94c6-7c9cbdec858d'::uuid, '4-023')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('45382e22-c75f-4494-a392-f4d02ba15a39'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('635ec7ab-fa68-4429-b821-3365264c69cb'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('76045c26-6398-4d0a-ac52-7847d3e32dc0'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('a8f699f8-294a-4984-8868-349dbf4de0ef'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('9deafb19-aed3-4c4a-b02b-90097fd6550b'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('27dd6f35-ac9b-42fa-b0ad-83bfebdb16b8'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('7e9edd05-1de1-458a-a7e5-86979b4cbdd0'::uuid, 'Algèbre', 'Calcul littéral', 'développement'::text),
-- 	('b51fa512-82ba-4ede-901f-316d5856d6e7'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('e7a258ed-a5a0-48d3-b540-b4ee440d3942'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('9ee4452f-b775-41a4-845d-e6a269f3cb5f'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('fc5c8b70-47bb-435d-a433-8b379b31c6b4'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('48ca376a-f9e4-45fb-9f74-15d70b881588'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('62a3ba98-d148-4e7f-b364-94992f49c39d'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('df27bab0-3ae6-48c0-94c6-7c9cbdec858d'::uuid, 'Algèbre', 'Calcul littéral', null::text)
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
	('45382e22-c75f-4494-a392-f4d02ba15a39', 'Algèbre', 'Calcul littéral', 'développement'),
	('635ec7ab-fa68-4429-b821-3365264c69cb', 'Algèbre', 'Calcul littéral', 'développement'),
	('76045c26-6398-4d0a-ac52-7847d3e32dc0', 'Algèbre', 'Calcul littéral', 'développement'),
	('a8f699f8-294a-4984-8868-349dbf4de0ef', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('9deafb19-aed3-4c4a-b02b-90097fd6550b', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('27dd6f35-ac9b-42fa-b0ad-83bfebdb16b8', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('7e9edd05-1de1-458a-a7e5-86979b4cbdd0', 'Algèbre', 'Calcul littéral', 'développement'),
	('b51fa512-82ba-4ede-901f-316d5856d6e7', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('e7a258ed-a5a0-48d3-b540-b4ee440d3942', 'Algèbre', 'Calcul littéral', null),
	('9ee4452f-b775-41a4-845d-e6a269f3cb5f', 'Algèbre', 'Calcul littéral', null),
	('fc5c8b70-47bb-435d-a433-8b379b31c6b4', 'Algèbre', 'Calcul littéral', null),
	('48ca376a-f9e4-45fb-9f74-15d70b881588', 'Algèbre', 'Calcul littéral', null),
	('62a3ba98-d148-4e7f-b364-94992f49c39d', 'Algèbre', 'Calcul littéral', null),
	('df27bab0-3ae6-48c0-94c6-7c9cbdec858d', 'Algèbre', 'Calcul littéral', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('45382e22-c75f-4494-a392-f4d02ba15a39', '4-022'),
	('635ec7ab-fa68-4429-b821-3365264c69cb', '4-022'),
	('76045c26-6398-4d0a-ac52-7847d3e32dc0', '4-022'),
	('a8f699f8-294a-4984-8868-349dbf4de0ef', '4-070'),
	('9deafb19-aed3-4c4a-b02b-90097fd6550b', '4-070'),
	('27dd6f35-ac9b-42fa-b0ad-83bfebdb16b8', '4-070'),
	('7e9edd05-1de1-458a-a7e5-86979b4cbdd0', '4-022'),
	('b51fa512-82ba-4ede-901f-316d5856d6e7', '4-070'),
	('e7a258ed-a5a0-48d3-b540-b4ee440d3942', '4-021'),
	('9ee4452f-b775-41a4-845d-e6a269f3cb5f', '4-075'),
	('fc5c8b70-47bb-435d-a433-8b379b31c6b4', '4-023'),
	('48ca376a-f9e4-45fb-9f74-15d70b881588', '4-023'),
	('62a3ba98-d148-4e7f-b364-94992f49c39d', '4-023'),
	('df27bab0-3ae6-48c0-94c6-7c9cbdec858d', '4-023');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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
