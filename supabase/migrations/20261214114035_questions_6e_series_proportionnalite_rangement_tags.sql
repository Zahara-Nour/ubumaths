-- ============================================================================
-- Lot 6e_series_proportionnalite : nœud et tag de 18 modèle(s)
-- ============================================================================
--   e39bbc4f « Cours : deux grandeurs proportionnelles » (C1-cours-carte-grandeurs-proportionnelles.json) → 6-189, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   6755bb84 « Vrai ou faux : les procédures de la proportionnalité » (C10-cours-vrai-faux-procedures.json) → 6-191, sur « Proportionnalité > Situations de proportionnalité »
--   2a976308 « Cours : l'échelle d'un plan ou d'une carte » (C11-cours-carte-echelle.json) → 6-193, sur « Proportionnalité > Échelle d'une carte »
--   7ca80535 « Vrai ou faux : l'échelle d'une carte » (C12-cours-vrai-faux-echelle.json) → 6-193, sur « Proportionnalité > Échelle d'une carte »
--   1843ccd9 « Cours : « prix au kilo », « par minute », « par personne » » (C2-cours-carte-prix-au-kilo.json) → 6-189, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   223de1d8 « Vrai ou faux : la définition de la proportionnalité » (C3-cours-vrai-faux-proportionnalite.json) → 6-189, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   73f8782c « Cours : reconnaître une situation de proportionnalité » (C4-cours-carte-reconnaitre.json) → 6-190, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   e289a547 « Vrai ou faux : reconnaître une situation de proportionnalité » (C5-cours-vrai-faux-reconnaitre.json) → 6-190, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   fdbadfda « Cours : double, triple, moitié, tiers, quart » (C6-cours-carte-double-tiers-quart.json) → 6-211, sur « Nombres et calculs > Entiers : multiplication > triple et tiers »
--   5465dec6 « Cours : le tableau de proportionnalité » (C7-cours-carte-tableau.json) → 6-192, sur « Proportionnalité > Situations de proportionnalité »
--   2a8958d3 « Vrai ou faux : le tableau de proportionnalité » (C8-cours-vrai-faux-tableau.json) → 6-192, sur « Proportionnalité > Situations de proportionnalité »
--   dabfc4a5 « Cours : trois procédures pour la proportionnalité » (C9-cours-carte-trois-procedures.json) → 6-191, sur « Proportionnalité > Situations de proportionnalité »
--   c1ff646a « Méthode : savoir si un tableau est un tableau de proportionnalité » (M1-methode-tableau-proportionnel-ou-pas.json) → 6-190, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   521bb830 « Méthode : montrer qu'une situation n'est pas de proportionnalité » (M2-methode-un-contre-exemple-suffit.json) → 6-190, sur « Proportionnalité > Situations de proportionnalité > caractérisation »
--   d1aac3e8 « Méthode : choisir une procédure de proportionnalité d'après les nombres » (M3-methode-quelle-procedure.json) → 6-191, sur « Proportionnalité > Situations de proportionnalité »
--   17eefe40 « Méthode : les étapes du retour à l'unité » (M4-methode-etapes-retour-unite.json) → 6-191, sur « Proportionnalité > Situations de proportionnalité »
--   0875dd5f « Méthode : multiplier ou diviser avec l'échelle d'une carte » (M5-methode-multiplier-ou-diviser.json) → 6-193, sur « Proportionnalité > Échelle d'une carte »
--   c4c39f2c « Méthode : écrire les longueurs dans la même unité avec une échelle » (M6-methode-meme-unite.json) → 6-193, sur « Proportionnalité > Échelle d'une carte »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-proportionnalite. État relevé en prod le 2026-12-14.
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
--   from (values ('0875dd5f-5b54-44ab-afc7-f29bfba7e6f0'::uuid), ('17eefe40-52ff-435d-8bae-c60cdf72d539'::uuid), ('1843ccd9-0469-4e52-873a-da7cf5c0e52c'::uuid), ('223de1d8-014a-468c-84e5-9f88c303f094'::uuid), ('2a8958d3-b5d7-4909-9c9a-30c5f7661074'::uuid), ('2a976308-5e11-4d85-9c27-93433fc64217'::uuid), ('521bb830-e068-4ec8-8116-54344551a8c5'::uuid), ('5465dec6-d0a8-4b09-9a81-3d3ca3cd9905'::uuid), ('6755bb84-6e38-4532-b7cf-212ad2d546de'::uuid), ('73f8782c-16ff-4252-9a31-fa1fe35a3f43'::uuid), ('7ca80535-4b54-42ca-a93a-303cbe8d9d72'::uuid), ('c1ff646a-30be-49f4-9165-ed48a36f3995'::uuid), ('c4c39f2c-6d90-4764-bc72-cc5f5a5d730d'::uuid), ('d1aac3e8-66aa-4f29-b366-15efebfd4688'::uuid), ('dabfc4a5-3ce0-4bba-b21d-00e84f130062'::uuid), ('e289a547-cf8e-4c24-95d3-5fdef24c2dc2'::uuid), ('e39bbc4f-e688-4c8a-a9b8-611df16966cd'::uuid), ('fdbadfda-16d4-41e9-8605-8651752ef58f'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('e39bbc4f-e688-4c8a-a9b8-611df16966cd'::uuid, '6-189'),
-- 	('6755bb84-6e38-4532-b7cf-212ad2d546de'::uuid, '6-191'),
-- 	('2a976308-5e11-4d85-9c27-93433fc64217'::uuid, '6-193'),
-- 	('7ca80535-4b54-42ca-a93a-303cbe8d9d72'::uuid, '6-193'),
-- 	('1843ccd9-0469-4e52-873a-da7cf5c0e52c'::uuid, '6-189'),
-- 	('223de1d8-014a-468c-84e5-9f88c303f094'::uuid, '6-189'),
-- 	('73f8782c-16ff-4252-9a31-fa1fe35a3f43'::uuid, '6-190'),
-- 	('e289a547-cf8e-4c24-95d3-5fdef24c2dc2'::uuid, '6-190'),
-- 	('fdbadfda-16d4-41e9-8605-8651752ef58f'::uuid, '6-211'),
-- 	('5465dec6-d0a8-4b09-9a81-3d3ca3cd9905'::uuid, '6-192'),
-- 	('2a8958d3-b5d7-4909-9c9a-30c5f7661074'::uuid, '6-192'),
-- 	('dabfc4a5-3ce0-4bba-b21d-00e84f130062'::uuid, '6-191'),
-- 	('c1ff646a-30be-49f4-9165-ed48a36f3995'::uuid, '6-190'),
-- 	('521bb830-e068-4ec8-8116-54344551a8c5'::uuid, '6-190'),
-- 	('d1aac3e8-66aa-4f29-b366-15efebfd4688'::uuid, '6-191'),
-- 	('17eefe40-52ff-435d-8bae-c60cdf72d539'::uuid, '6-191'),
-- 	('0875dd5f-5b54-44ab-afc7-f29bfba7e6f0'::uuid, '6-193'),
-- 	('c4c39f2c-6d90-4764-bc72-cc5f5a5d730d'::uuid, '6-193')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('e39bbc4f-e688-4c8a-a9b8-611df16966cd'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('6755bb84-6e38-4532-b7cf-212ad2d546de'::uuid, 'Proportionnalité', 'Situations de proportionnalité', null::text),
-- 	('2a976308-5e11-4d85-9c27-93433fc64217'::uuid, 'Proportionnalité', 'Échelle d''une carte', null::text),
-- 	('7ca80535-4b54-42ca-a93a-303cbe8d9d72'::uuid, 'Proportionnalité', 'Échelle d''une carte', null::text),
-- 	('1843ccd9-0469-4e52-873a-da7cf5c0e52c'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('223de1d8-014a-468c-84e5-9f88c303f094'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('73f8782c-16ff-4252-9a31-fa1fe35a3f43'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('e289a547-cf8e-4c24-95d3-5fdef24c2dc2'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('fdbadfda-16d4-41e9-8605-8651752ef58f'::uuid, 'Nombres et calculs', 'Entiers : multiplication', 'triple et tiers'::text),
-- 	('5465dec6-d0a8-4b09-9a81-3d3ca3cd9905'::uuid, 'Proportionnalité', 'Situations de proportionnalité', null::text),
-- 	('2a8958d3-b5d7-4909-9c9a-30c5f7661074'::uuid, 'Proportionnalité', 'Situations de proportionnalité', null::text),
-- 	('dabfc4a5-3ce0-4bba-b21d-00e84f130062'::uuid, 'Proportionnalité', 'Situations de proportionnalité', null::text),
-- 	('c1ff646a-30be-49f4-9165-ed48a36f3995'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('521bb830-e068-4ec8-8116-54344551a8c5'::uuid, 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'::text),
-- 	('d1aac3e8-66aa-4f29-b366-15efebfd4688'::uuid, 'Proportionnalité', 'Situations de proportionnalité', null::text),
-- 	('17eefe40-52ff-435d-8bae-c60cdf72d539'::uuid, 'Proportionnalité', 'Situations de proportionnalité', null::text),
-- 	('0875dd5f-5b54-44ab-afc7-f29bfba7e6f0'::uuid, 'Proportionnalité', 'Échelle d''une carte', null::text),
-- 	('c4c39f2c-6d90-4764-bc72-cc5f5a5d730d'::uuid, 'Proportionnalité', 'Échelle d''une carte', null::text)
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
	('e39bbc4f-e688-4c8a-a9b8-611df16966cd', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('6755bb84-6e38-4532-b7cf-212ad2d546de', 'Proportionnalité', 'Situations de proportionnalité', null),
	('2a976308-5e11-4d85-9c27-93433fc64217', 'Proportionnalité', 'Échelle d''une carte', null),
	('7ca80535-4b54-42ca-a93a-303cbe8d9d72', 'Proportionnalité', 'Échelle d''une carte', null),
	('1843ccd9-0469-4e52-873a-da7cf5c0e52c', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('223de1d8-014a-468c-84e5-9f88c303f094', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('73f8782c-16ff-4252-9a31-fa1fe35a3f43', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('e289a547-cf8e-4c24-95d3-5fdef24c2dc2', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('fdbadfda-16d4-41e9-8605-8651752ef58f', 'Nombres et calculs', 'Entiers : multiplication', 'triple et tiers'),
	('5465dec6-d0a8-4b09-9a81-3d3ca3cd9905', 'Proportionnalité', 'Situations de proportionnalité', null),
	('2a8958d3-b5d7-4909-9c9a-30c5f7661074', 'Proportionnalité', 'Situations de proportionnalité', null),
	('dabfc4a5-3ce0-4bba-b21d-00e84f130062', 'Proportionnalité', 'Situations de proportionnalité', null),
	('c1ff646a-30be-49f4-9165-ed48a36f3995', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('521bb830-e068-4ec8-8116-54344551a8c5', 'Proportionnalité', 'Situations de proportionnalité', 'caractérisation'),
	('d1aac3e8-66aa-4f29-b366-15efebfd4688', 'Proportionnalité', 'Situations de proportionnalité', null),
	('17eefe40-52ff-435d-8bae-c60cdf72d539', 'Proportionnalité', 'Situations de proportionnalité', null),
	('0875dd5f-5b54-44ab-afc7-f29bfba7e6f0', 'Proportionnalité', 'Échelle d''une carte', null),
	('c4c39f2c-6d90-4764-bc72-cc5f5a5d730d', 'Proportionnalité', 'Échelle d''une carte', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('e39bbc4f-e688-4c8a-a9b8-611df16966cd', '6-189'),
	('6755bb84-6e38-4532-b7cf-212ad2d546de', '6-191'),
	('2a976308-5e11-4d85-9c27-93433fc64217', '6-193'),
	('7ca80535-4b54-42ca-a93a-303cbe8d9d72', '6-193'),
	('1843ccd9-0469-4e52-873a-da7cf5c0e52c', '6-189'),
	('223de1d8-014a-468c-84e5-9f88c303f094', '6-189'),
	('73f8782c-16ff-4252-9a31-fa1fe35a3f43', '6-190'),
	('e289a547-cf8e-4c24-95d3-5fdef24c2dc2', '6-190'),
	('fdbadfda-16d4-41e9-8605-8651752ef58f', '6-211'),
	('5465dec6-d0a8-4b09-9a81-3d3ca3cd9905', '6-192'),
	('2a8958d3-b5d7-4909-9c9a-30c5f7661074', '6-192'),
	('dabfc4a5-3ce0-4bba-b21d-00e84f130062', '6-191'),
	('c1ff646a-30be-49f4-9165-ed48a36f3995', '6-190'),
	('521bb830-e068-4ec8-8116-54344551a8c5', '6-190'),
	('d1aac3e8-66aa-4f29-b366-15efebfd4688', '6-191'),
	('17eefe40-52ff-435d-8bae-c60cdf72d539', '6-191'),
	('0875dd5f-5b54-44ab-afc7-f29bfba7e6f0', '6-193'),
	('c4c39f2c-6d90-4764-bc72-cc5f5a5d730d', '6-193');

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
	if v_presents not in (0, 18) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 18', v_presents;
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
