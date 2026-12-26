-- ============================================================================
-- Lot 5_series_puissances : nœud et tag de 17 modèle(s)
-- ============================================================================
--   ed1ad4f9 « Carte : carré et cube d’un nombre » (01-C1-cours-carte-carre-et-cube.json) → 5-028, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   3ddf76b6 « Cours : vrai ou faux sur le carré et le cube » (02-C2-vrai-faux-carre-et-cube.json) → 5-028, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   76411fad « Méthode : calculer un carré ou un cube » (03-M1-methode-calculer-carre-ou-cube.json) → 5-028, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   278d19c9 « Méthode : écrire un nombre comme un carré ou un cube » (04-M2-methode-ecrire-comme-carre-ou-cube.json) → 5-031, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   dd7cb7b8 « Calculer le cube d’un nombre » (05-A1-calculer-le-cube.json) → 5-028, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   2505b389 « Écrire un nombre comme un carré ou un cube » (06-A2-ecrire-comme-carre-ou-cube.json) → 5-031, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   83478022 « Problème : un cube de petits cubes » (07-P1-probleme-cube-de-petits-cubes.json) → 5-028, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   f3f33732 « Carte : les carrés de 0 à 12 » (08-C3-cours-carte-carres-0-a-12.json) → 5-029, sur « Nombres et calculs > Entiers : multiplication > carrés »
--   813b973e « Cours : vrai ou faux sur les carrés de 0 à 12 » (09-C4-vrai-faux-carres-0-a-12.json) → 5-029, sur « Nombres et calculs > Entiers : multiplication > carrés »
--   510cf90a « Problème : un carré de carreaux » (10-P2-probleme-carre-de-carreaux.json) → 5-029, sur « Nombres et calculs > Entiers : multiplication > carrés »
--   08c5fddb « Carte : calculer avec des carrés et des cubes » (11-C5-cours-carte-calculer-carres-cubes.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   876b21ab « Cours : vrai ou faux sur les calculs avec des carrés et des cubes » (12-C6-vrai-faux-calculs-carres-cubes.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   ccc34e00 « Méthode : par où commencer un calcul avec un carré ou un cube » (13-M3-methode-par-ou-commencer.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   a399cfd4 « Méthode : les étapes d’un calcul avec un cube » (14-M4-methode-etapes-calcul-avec-cube.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   5f997db2 « Calculer une somme ou une différence de carrés et de cubes » (15-A3-calculer-somme-difference-carres-cubes.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   502bbf6d « Problème : carrés et cubes en situation » (16-P3-probleme-carres-cubes-en-situation.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   8dc65371 « Problème : quelle expression donne l’aire ? » (17-P4-probleme-quelle-expression-aire.json) → 5-032, sur « Nombres et calculs > Puissances : calculs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-puissances. État relevé en prod le 2026-12-20.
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
--   from (values ('08c5fddb-1de9-44e0-8273-a1f180df7482'::uuid), ('2505b389-c834-4f25-9ede-b409eb7ab8fa'::uuid), ('278d19c9-130b-43ca-ab50-0bf9ec0f5c23'::uuid), ('3ddf76b6-4a83-4299-8159-da71ffee0bda'::uuid), ('502bbf6d-ef24-4be4-8cc2-1fc1c4e5651c'::uuid), ('510cf90a-b5c2-44ac-bee3-81d61db64fff'::uuid), ('5f997db2-19ce-4f17-b5fc-23baf2df000f'::uuid), ('76411fad-38dd-4ec9-81a6-313d82854b0a'::uuid), ('813b973e-eda8-474b-a319-855f58192223'::uuid), ('83478022-a426-410d-ad9a-0d00eced28e9'::uuid), ('876b21ab-14c5-465b-8132-a638bf6fcf32'::uuid), ('8dc65371-f404-40b1-974b-d7448f0c27a0'::uuid), ('a399cfd4-c815-41f5-915b-b54416bbb821'::uuid), ('ccc34e00-80cc-4ca5-aa2c-91be411c6d20'::uuid), ('dd7cb7b8-92cd-4846-925d-45928557cffc'::uuid), ('ed1ad4f9-d0cd-494e-8da7-6c0c8e7e9a12'::uuid), ('f3f33732-5060-4bd8-b85e-a1fe0b542840'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('ed1ad4f9-d0cd-494e-8da7-6c0c8e7e9a12'::uuid, '5-028'),
-- 	('3ddf76b6-4a83-4299-8159-da71ffee0bda'::uuid, '5-028'),
-- 	('76411fad-38dd-4ec9-81a6-313d82854b0a'::uuid, '5-028'),
-- 	('278d19c9-130b-43ca-ab50-0bf9ec0f5c23'::uuid, '5-031'),
-- 	('dd7cb7b8-92cd-4846-925d-45928557cffc'::uuid, '5-028'),
-- 	('2505b389-c834-4f25-9ede-b409eb7ab8fa'::uuid, '5-031'),
-- 	('83478022-a426-410d-ad9a-0d00eced28e9'::uuid, '5-028'),
-- 	('f3f33732-5060-4bd8-b85e-a1fe0b542840'::uuid, '5-029'),
-- 	('813b973e-eda8-474b-a319-855f58192223'::uuid, '5-029'),
-- 	('510cf90a-b5c2-44ac-bee3-81d61db64fff'::uuid, '5-029'),
-- 	('08c5fddb-1de9-44e0-8273-a1f180df7482'::uuid, '5-032'),
-- 	('876b21ab-14c5-465b-8132-a638bf6fcf32'::uuid, '5-032'),
-- 	('ccc34e00-80cc-4ca5-aa2c-91be411c6d20'::uuid, '5-032'),
-- 	('a399cfd4-c815-41f5-915b-b54416bbb821'::uuid, '5-032'),
-- 	('5f997db2-19ce-4f17-b5fc-23baf2df000f'::uuid, '5-032'),
-- 	('502bbf6d-ef24-4be4-8cc2-1fc1c4e5651c'::uuid, '5-032'),
-- 	('8dc65371-f404-40b1-974b-d7448f0c27a0'::uuid, '5-032')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('ed1ad4f9-d0cd-494e-8da7-6c0c8e7e9a12'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('3ddf76b6-4a83-4299-8159-da71ffee0bda'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('76411fad-38dd-4ec9-81a6-313d82854b0a'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('278d19c9-130b-43ca-ab50-0bf9ec0f5c23'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('dd7cb7b8-92cd-4846-925d-45928557cffc'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('2505b389-c834-4f25-9ede-b409eb7ab8fa'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('83478022-a426-410d-ad9a-0d00eced28e9'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('f3f33732-5060-4bd8-b85e-a1fe0b542840'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'carrés'::text),
-- 	('813b973e-eda8-474b-a319-855f58192223'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'carrés'::text),
-- 	('510cf90a-b5c2-44ac-bee3-81d61db64fff'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'carrés'::text),
-- 	('08c5fddb-1de9-44e0-8273-a1f180df7482'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('876b21ab-14c5-465b-8132-a638bf6fcf32'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('ccc34e00-80cc-4ca5-aa2c-91be411c6d20'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('a399cfd4-c815-41f5-915b-b54416bbb821'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('5f997db2-19ce-4f17-b5fc-23baf2df000f'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('502bbf6d-ef24-4be4-8cc2-1fc1c4e5651c'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('8dc65371-f404-40b1-974b-d7448f0c27a0'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text)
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
	('ed1ad4f9-d0cd-494e-8da7-6c0c8e7e9a12', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('3ddf76b6-4a83-4299-8159-da71ffee0bda', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('76411fad-38dd-4ec9-81a6-313d82854b0a', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('278d19c9-130b-43ca-ab50-0bf9ec0f5c23', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('dd7cb7b8-92cd-4846-925d-45928557cffc', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('2505b389-c834-4f25-9ede-b409eb7ab8fa', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('83478022-a426-410d-ad9a-0d00eced28e9', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('f3f33732-5060-4bd8-b85e-a1fe0b542840', 'Nombres et calculs', 'Entiers : multiplication', 'carrés'),
	('813b973e-eda8-474b-a319-855f58192223', 'Nombres et calculs', 'Entiers : multiplication', 'carrés'),
	('510cf90a-b5c2-44ac-bee3-81d61db64fff', 'Nombres et calculs', 'Entiers : multiplication', 'carrés'),
	('08c5fddb-1de9-44e0-8273-a1f180df7482', 'Nombres et calculs', 'Puissances : calculs', null),
	('876b21ab-14c5-465b-8132-a638bf6fcf32', 'Nombres et calculs', 'Puissances : calculs', null),
	('ccc34e00-80cc-4ca5-aa2c-91be411c6d20', 'Nombres et calculs', 'Puissances : calculs', null),
	('a399cfd4-c815-41f5-915b-b54416bbb821', 'Nombres et calculs', 'Puissances : calculs', null),
	('5f997db2-19ce-4f17-b5fc-23baf2df000f', 'Nombres et calculs', 'Puissances : calculs', null),
	('502bbf6d-ef24-4be4-8cc2-1fc1c4e5651c', 'Nombres et calculs', 'Puissances : calculs', null),
	('8dc65371-f404-40b1-974b-d7448f0c27a0', 'Nombres et calculs', 'Puissances : calculs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('ed1ad4f9-d0cd-494e-8da7-6c0c8e7e9a12', '5-028'),
	('3ddf76b6-4a83-4299-8159-da71ffee0bda', '5-028'),
	('76411fad-38dd-4ec9-81a6-313d82854b0a', '5-028'),
	('278d19c9-130b-43ca-ab50-0bf9ec0f5c23', '5-031'),
	('dd7cb7b8-92cd-4846-925d-45928557cffc', '5-028'),
	('2505b389-c834-4f25-9ede-b409eb7ab8fa', '5-031'),
	('83478022-a426-410d-ad9a-0d00eced28e9', '5-028'),
	('f3f33732-5060-4bd8-b85e-a1fe0b542840', '5-029'),
	('813b973e-eda8-474b-a319-855f58192223', '5-029'),
	('510cf90a-b5c2-44ac-bee3-81d61db64fff', '5-029'),
	('08c5fddb-1de9-44e0-8273-a1f180df7482', '5-032'),
	('876b21ab-14c5-465b-8132-a638bf6fcf32', '5-032'),
	('ccc34e00-80cc-4ca5-aa2c-91be411c6d20', '5-032'),
	('a399cfd4-c815-41f5-915b-b54416bbb821', '5-032'),
	('5f997db2-19ce-4f17-b5fc-23baf2df000f', '5-032'),
	('502bbf6d-ef24-4be4-8cc2-1fc1c4e5651c', '5-032'),
	('8dc65371-f404-40b1-974b-d7448f0c27a0', '5-032');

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
	if v_presents not in (0, 17) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 17', v_presents;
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
