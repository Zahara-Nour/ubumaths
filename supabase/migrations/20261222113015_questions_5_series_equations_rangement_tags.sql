-- ============================================================================
-- Lot 5_series_equations : nœud et tag de 15 modèle(s)
-- ============================================================================
--   de241475 « Cours : équation, inconnue et solution (carte) » (01-C1-carte-equation-inconnue-solution.json) → 5-043, sur « Algèbre > Équations : premier degré »
--   e2df5822 « Cours : vrai ou faux sur l'inconnue et la solution » (02-C2-vrai-faux-inconnue-solution.json) → 5-043, sur « Algèbre > Équations : premier degré »
--   9f471004 « Trouver la solution d'une équation parmi quatre nombres » (03-A1-trouver-la-solution.json) → 5-043, sur « Algèbre > Équations : premier degré »
--   da75c330 « Cours : résoudre x + b = c (carte) » (04-C3-carte-x-plus-b.json) → 5-045, sur « Algèbre > Équations : premier degré > ax + b = c »
--   dcaf2d65 « Cours : vrai ou faux sur x + b = c » (05-C4-vrai-faux-x-plus-b.json) → 5-045, sur « Algèbre > Équations : premier degré > ax + b = c »
--   e140ed66 « Méthode : l'opération inverse pour résoudre x + b = c » (06-M1-methode-operation-inverse-x-plus-b.json) → 5-045, sur « Algèbre > Équations : premier degré > ax + b = c »
--   ebf5f9ed « Cours : résoudre ax = c (carte) » (07-C5-carte-ax-egal-c.json) → 5-126, sur « Algèbre > Équations : premier degré > ax = b »
--   a12a2a11 « Cours : vrai ou faux sur ax = c » (08-C6-vrai-faux-ax-egal-c.json) → 5-126, sur « Algèbre > Équations : premier degré > ax = b »
--   4cefea04 « Méthode : l'opération inverse pour résoudre ax = c » (09-M2-methode-operation-inverse-ax.json) → 5-126, sur « Algèbre > Équations : premier degré > ax = b »
--   31fa04ae « Résoudre ax = c quand la division ne tombe pas juste » (10-A2-ax-egal-c-fraction.json) → 5-126, sur « Algèbre > Équations : premier degré > ax = b »
--   2c9cadb9 « Cours : traduire un problème par une équation (carte) » (11-C7-carte-traduire-un-probleme.json) → 5-044, sur « Algèbre > Équations : premier degré »
--   3031dc6b « Cours : vrai ou faux sur la traduction d'un problème » (12-C8-vrai-faux-traduire.json) → 5-125, sur « Algèbre > Équations : premier degré »
--   a0fad2ef « Méthode : résoudre un problème par une équation, les étapes » (13-M3-methode-etapes-probleme.json) → 5-044, sur « Algèbre > Équations : premier degré »
--   c61092d4 « Problème : une addition à trou mise en équation » (14-P1-addition-a-trou.json) → 5-044, sur « Algèbre > Équations : premier degré »
--   7cda5f38 « Problème : une multiplication à trou mise en équation » (15-P2-multiplication-a-trou.json) → 5-125, sur « Algèbre > Équations : premier degré »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-equations. État relevé en prod le 2026-12-22.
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
--   from (values ('2c9cadb9-f731-4996-b6db-e7d97cb8bb17'::uuid), ('3031dc6b-71bf-483e-8f7e-8586fa93a4c5'::uuid), ('31fa04ae-3503-4b0e-a777-e0aeb65b05a3'::uuid), ('4cefea04-512b-43f9-9181-c46ba5e44ff9'::uuid), ('7cda5f38-6d88-4630-a644-89b9954448b1'::uuid), ('9f471004-f4b9-4a86-a362-1fef56e54eaf'::uuid), ('a0fad2ef-470d-49a0-a8b8-387e24fddf9a'::uuid), ('a12a2a11-b7e6-4dd5-a85c-cf4a4e263efb'::uuid), ('c61092d4-3eb9-4c9f-aaeb-c0395ac10a8d'::uuid), ('da75c330-977d-460b-bb2a-61e71cc79a52'::uuid), ('dcaf2d65-6c42-4b51-bec4-a2a1981ae474'::uuid), ('de241475-4160-4a98-ac49-4bf5bd28fcdb'::uuid), ('e140ed66-7037-4f48-873a-b26b99ce878b'::uuid), ('e2df5822-1f58-40aa-b17f-4203c1ad2f5f'::uuid), ('ebf5f9ed-c9f3-4eea-b436-34cf9d2d57c2'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('de241475-4160-4a98-ac49-4bf5bd28fcdb'::uuid, '5-043'),
-- 	('e2df5822-1f58-40aa-b17f-4203c1ad2f5f'::uuid, '5-043'),
-- 	('9f471004-f4b9-4a86-a362-1fef56e54eaf'::uuid, '5-043'),
-- 	('da75c330-977d-460b-bb2a-61e71cc79a52'::uuid, '5-045'),
-- 	('dcaf2d65-6c42-4b51-bec4-a2a1981ae474'::uuid, '5-045'),
-- 	('e140ed66-7037-4f48-873a-b26b99ce878b'::uuid, '5-045'),
-- 	('ebf5f9ed-c9f3-4eea-b436-34cf9d2d57c2'::uuid, '5-126'),
-- 	('a12a2a11-b7e6-4dd5-a85c-cf4a4e263efb'::uuid, '5-126'),
-- 	('4cefea04-512b-43f9-9181-c46ba5e44ff9'::uuid, '5-126'),
-- 	('31fa04ae-3503-4b0e-a777-e0aeb65b05a3'::uuid, '5-126'),
-- 	('2c9cadb9-f731-4996-b6db-e7d97cb8bb17'::uuid, '5-044'),
-- 	('3031dc6b-71bf-483e-8f7e-8586fa93a4c5'::uuid, '5-125'),
-- 	('a0fad2ef-470d-49a0-a8b8-387e24fddf9a'::uuid, '5-044'),
-- 	('c61092d4-3eb9-4c9f-aaeb-c0395ac10a8d'::uuid, '5-044'),
-- 	('7cda5f38-6d88-4630-a644-89b9954448b1'::uuid, '5-125')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('de241475-4160-4a98-ac49-4bf5bd28fcdb'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('e2df5822-1f58-40aa-b17f-4203c1ad2f5f'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('9f471004-f4b9-4a86-a362-1fef56e54eaf'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('da75c330-977d-460b-bb2a-61e71cc79a52'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = c'::text),
-- 	('dcaf2d65-6c42-4b51-bec4-a2a1981ae474'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = c'::text),
-- 	('e140ed66-7037-4f48-873a-b26b99ce878b'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = c'::text),
-- 	('ebf5f9ed-c9f3-4eea-b436-34cf9d2d57c2'::uuid, 'Algèbre', 'Équations : premier degré', 'ax = b'::text),
-- 	('a12a2a11-b7e6-4dd5-a85c-cf4a4e263efb'::uuid, 'Algèbre', 'Équations : premier degré', 'ax = b'::text),
-- 	('4cefea04-512b-43f9-9181-c46ba5e44ff9'::uuid, 'Algèbre', 'Équations : premier degré', 'ax = b'::text),
-- 	('31fa04ae-3503-4b0e-a777-e0aeb65b05a3'::uuid, 'Algèbre', 'Équations : premier degré', 'ax = b'::text),
-- 	('2c9cadb9-f731-4996-b6db-e7d97cb8bb17'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('3031dc6b-71bf-483e-8f7e-8586fa93a4c5'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('a0fad2ef-470d-49a0-a8b8-387e24fddf9a'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('c61092d4-3eb9-4c9f-aaeb-c0395ac10a8d'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('7cda5f38-6d88-4630-a644-89b9954448b1'::uuid, 'Algèbre', 'Équations : premier degré', null::text)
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
	('de241475-4160-4a98-ac49-4bf5bd28fcdb', 'Algèbre', 'Équations : premier degré', null),
	('e2df5822-1f58-40aa-b17f-4203c1ad2f5f', 'Algèbre', 'Équations : premier degré', null),
	('9f471004-f4b9-4a86-a362-1fef56e54eaf', 'Algèbre', 'Équations : premier degré', null),
	('da75c330-977d-460b-bb2a-61e71cc79a52', 'Algèbre', 'Équations : premier degré', 'ax + b = c'),
	('dcaf2d65-6c42-4b51-bec4-a2a1981ae474', 'Algèbre', 'Équations : premier degré', 'ax + b = c'),
	('e140ed66-7037-4f48-873a-b26b99ce878b', 'Algèbre', 'Équations : premier degré', 'ax + b = c'),
	('ebf5f9ed-c9f3-4eea-b436-34cf9d2d57c2', 'Algèbre', 'Équations : premier degré', 'ax = b'),
	('a12a2a11-b7e6-4dd5-a85c-cf4a4e263efb', 'Algèbre', 'Équations : premier degré', 'ax = b'),
	('4cefea04-512b-43f9-9181-c46ba5e44ff9', 'Algèbre', 'Équations : premier degré', 'ax = b'),
	('31fa04ae-3503-4b0e-a777-e0aeb65b05a3', 'Algèbre', 'Équations : premier degré', 'ax = b'),
	('2c9cadb9-f731-4996-b6db-e7d97cb8bb17', 'Algèbre', 'Équations : premier degré', null),
	('3031dc6b-71bf-483e-8f7e-8586fa93a4c5', 'Algèbre', 'Équations : premier degré', null),
	('a0fad2ef-470d-49a0-a8b8-387e24fddf9a', 'Algèbre', 'Équations : premier degré', null),
	('c61092d4-3eb9-4c9f-aaeb-c0395ac10a8d', 'Algèbre', 'Équations : premier degré', null),
	('7cda5f38-6d88-4630-a644-89b9954448b1', 'Algèbre', 'Équations : premier degré', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('de241475-4160-4a98-ac49-4bf5bd28fcdb', '5-043'),
	('e2df5822-1f58-40aa-b17f-4203c1ad2f5f', '5-043'),
	('9f471004-f4b9-4a86-a362-1fef56e54eaf', '5-043'),
	('da75c330-977d-460b-bb2a-61e71cc79a52', '5-045'),
	('dcaf2d65-6c42-4b51-bec4-a2a1981ae474', '5-045'),
	('e140ed66-7037-4f48-873a-b26b99ce878b', '5-045'),
	('ebf5f9ed-c9f3-4eea-b436-34cf9d2d57c2', '5-126'),
	('a12a2a11-b7e6-4dd5-a85c-cf4a4e263efb', '5-126'),
	('4cefea04-512b-43f9-9181-c46ba5e44ff9', '5-126'),
	('31fa04ae-3503-4b0e-a777-e0aeb65b05a3', '5-126'),
	('2c9cadb9-f731-4996-b6db-e7d97cb8bb17', '5-044'),
	('3031dc6b-71bf-483e-8f7e-8586fa93a4c5', '5-125'),
	('a0fad2ef-470d-49a0-a8b8-387e24fddf9a', '5-044'),
	('c61092d4-3eb9-4c9f-aaeb-c0395ac10a8d', '5-044'),
	('7cda5f38-6d88-4630-a644-89b9954448b1', '5-125');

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
