-- ============================================================================
-- Lot 4_series_programmes : nœud et tag de 12 modèle(s)
-- ============================================================================
--   b51c5017 « Cours : appliquer un programme de calcul (carte) » (01-C1-carte-appliquer.json) → 4-060, sur « Fonctions > Généralités sur les fonctions »
--   640789d4 « Cours : vrai ou faux sur l'application d'un programme de calcul » (02-C2-vrai-faux-appliquer.json) → 4-081, sur « Fonctions > Généralités sur les fonctions »
--   e75e03f3 « Méthode : traduire un programme de calcul » (03-M1-methode-appliquer.json) → 4-060, sur « Fonctions > Généralités sur les fonctions »
--   df27b508 « Cours : remonter un programme de calcul (carte) » (04-C3-carte-remonter.json) → 4-061, sur « Fonctions > Généralités sur les fonctions »
--   b1fb554f « Cours : vrai ou faux pour remonter un programme de calcul » (05-C4-vrai-faux-remonter.json) → 4-061, sur « Fonctions > Généralités sur les fonctions »
--   3578f8fa « Méthode : quel calcul pour remonter un programme ? » (06-M2-methode-remonter.json) → 4-061, sur « Fonctions > Généralités sur les fonctions »
--   b7d93332 « Cours : une formule qui relie deux grandeurs (carte) » (07-C5-carte-formule.json) → 4-062, sur « Fonctions > Généralités sur les fonctions »
--   3c733c7f « Cours : vrai ou faux sur une formule P(n) » (08-C6-vrai-faux-formule.json) → 4-062, sur « Fonctions > Généralités sur les fonctions »
--   2c7c2bc1 « Méthode : écrire une formule à partir d'une situation » (09-M3-methode-formule.json) → 4-062, sur « Fonctions > Généralités sur les fonctions »
--   2a739ed3 « Cours : formule, tableau et graphique (carte) » (10-C7-carte-formule-tableau-graphique.json) → 4-064, sur « Fonctions > Généralités sur les fonctions »
--   c1f7b7ab « Cours : vrai ou faux sur formule, tableau et graphique » (11-C8-vrai-faux-formule-tableau-graphique.json) → 4-064, sur « Fonctions > Généralités sur les fonctions »
--   7be3e611 « Méthode : passer d'une formule à un tableau ou un graphique » (12-M4-methode-tableau-graphique.json) → 4-063, sur « Fonctions > Généralités sur les fonctions »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-programmes. État relevé en prod le 2026-12-19.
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
--   from (values ('2a739ed3-6723-47bf-bad8-ad191f868a18'::uuid), ('2c7c2bc1-7130-4aa5-8591-4e80c0b1621b'::uuid), ('3578f8fa-448a-4835-8f38-6e20baef2551'::uuid), ('3c733c7f-7515-4e03-9ff9-cbf7a50c926e'::uuid), ('640789d4-3871-4cd3-b640-0d0146d40fbd'::uuid), ('7be3e611-e075-40a9-9347-899d8a29b752'::uuid), ('b1fb554f-ee24-42ba-a9a6-f2f68f324af4'::uuid), ('b51c5017-4ee0-49fd-8613-cb2458902f7f'::uuid), ('b7d93332-8926-448c-9762-bd092c165226'::uuid), ('c1f7b7ab-0def-43f9-9d40-a4aa89e2a4f7'::uuid), ('df27b508-93ac-4866-bb10-edf2455841dd'::uuid), ('e75e03f3-2c1d-4405-a772-24ca601cab18'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('b51c5017-4ee0-49fd-8613-cb2458902f7f'::uuid, '4-060'),
-- 	('640789d4-3871-4cd3-b640-0d0146d40fbd'::uuid, '4-081'),
-- 	('e75e03f3-2c1d-4405-a772-24ca601cab18'::uuid, '4-060'),
-- 	('df27b508-93ac-4866-bb10-edf2455841dd'::uuid, '4-061'),
-- 	('b1fb554f-ee24-42ba-a9a6-f2f68f324af4'::uuid, '4-061'),
-- 	('3578f8fa-448a-4835-8f38-6e20baef2551'::uuid, '4-061'),
-- 	('b7d93332-8926-448c-9762-bd092c165226'::uuid, '4-062'),
-- 	('3c733c7f-7515-4e03-9ff9-cbf7a50c926e'::uuid, '4-062'),
-- 	('2c7c2bc1-7130-4aa5-8591-4e80c0b1621b'::uuid, '4-062'),
-- 	('2a739ed3-6723-47bf-bad8-ad191f868a18'::uuid, '4-064'),
-- 	('c1f7b7ab-0def-43f9-9d40-a4aa89e2a4f7'::uuid, '4-064'),
-- 	('7be3e611-e075-40a9-9347-899d8a29b752'::uuid, '4-063')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('b51c5017-4ee0-49fd-8613-cb2458902f7f'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('640789d4-3871-4cd3-b640-0d0146d40fbd'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('e75e03f3-2c1d-4405-a772-24ca601cab18'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('df27b508-93ac-4866-bb10-edf2455841dd'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('b1fb554f-ee24-42ba-a9a6-f2f68f324af4'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('3578f8fa-448a-4835-8f38-6e20baef2551'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('b7d93332-8926-448c-9762-bd092c165226'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('3c733c7f-7515-4e03-9ff9-cbf7a50c926e'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('2c7c2bc1-7130-4aa5-8591-4e80c0b1621b'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('2a739ed3-6723-47bf-bad8-ad191f868a18'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('c1f7b7ab-0def-43f9-9d40-a4aa89e2a4f7'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('7be3e611-e075-40a9-9347-899d8a29b752'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text)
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
	('b51c5017-4ee0-49fd-8613-cb2458902f7f', 'Fonctions', 'Généralités sur les fonctions', null),
	('640789d4-3871-4cd3-b640-0d0146d40fbd', 'Fonctions', 'Généralités sur les fonctions', null),
	('e75e03f3-2c1d-4405-a772-24ca601cab18', 'Fonctions', 'Généralités sur les fonctions', null),
	('df27b508-93ac-4866-bb10-edf2455841dd', 'Fonctions', 'Généralités sur les fonctions', null),
	('b1fb554f-ee24-42ba-a9a6-f2f68f324af4', 'Fonctions', 'Généralités sur les fonctions', null),
	('3578f8fa-448a-4835-8f38-6e20baef2551', 'Fonctions', 'Généralités sur les fonctions', null),
	('b7d93332-8926-448c-9762-bd092c165226', 'Fonctions', 'Généralités sur les fonctions', null),
	('3c733c7f-7515-4e03-9ff9-cbf7a50c926e', 'Fonctions', 'Généralités sur les fonctions', null),
	('2c7c2bc1-7130-4aa5-8591-4e80c0b1621b', 'Fonctions', 'Généralités sur les fonctions', null),
	('2a739ed3-6723-47bf-bad8-ad191f868a18', 'Fonctions', 'Généralités sur les fonctions', null),
	('c1f7b7ab-0def-43f9-9d40-a4aa89e2a4f7', 'Fonctions', 'Généralités sur les fonctions', null),
	('7be3e611-e075-40a9-9347-899d8a29b752', 'Fonctions', 'Généralités sur les fonctions', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('b51c5017-4ee0-49fd-8613-cb2458902f7f', '4-060'),
	('640789d4-3871-4cd3-b640-0d0146d40fbd', '4-081'),
	('e75e03f3-2c1d-4405-a772-24ca601cab18', '4-060'),
	('df27b508-93ac-4866-bb10-edf2455841dd', '4-061'),
	('b1fb554f-ee24-42ba-a9a6-f2f68f324af4', '4-061'),
	('3578f8fa-448a-4835-8f38-6e20baef2551', '4-061'),
	('b7d93332-8926-448c-9762-bd092c165226', '4-062'),
	('3c733c7f-7515-4e03-9ff9-cbf7a50c926e', '4-062'),
	('2c7c2bc1-7130-4aa5-8591-4e80c0b1621b', '4-062'),
	('2a739ed3-6723-47bf-bad8-ad191f868a18', '4-064'),
	('c1f7b7ab-0def-43f9-9d40-a4aa89e2a4f7', '4-064'),
	('7be3e611-e075-40a9-9347-899d8a29b752', '4-063');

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
	if v_presents not in (0, 12) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 12', v_presents;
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
