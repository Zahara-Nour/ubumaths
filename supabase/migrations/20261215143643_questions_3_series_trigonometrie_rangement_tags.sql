-- ============================================================================
-- Lot 3_series_trigonometrie : nœud et tag de 13 modèle(s)
-- ============================================================================
--   1044ba78 « Carte : cosinus, sinus et tangente dans le triangle rectangle » (C1-cours-carte-cosinus-sinus-tangente.json) → 3-023, sur « Géométrie > Trigonométrie du triangle rectangle »
--   a8802c98 « Cours : hypoténuse, côté adjacent, côté opposé » (C2-cours-hypotenuse-adjacent-oppose.json) → 3-023, sur « Géométrie > Trigonométrie du triangle rectangle »
--   9a57f548 « Cours : vrai ou faux sur cosinus, sinus et tangente » (C3-cours-vrai-faux-cosinus-sinus-tangente.json) → 3-023, sur « Géométrie > Trigonométrie du triangle rectangle »
--   9e4abbae « Carte : calculer un angle avec la calculatrice » (C4-cours-carte-angle-a-la-calculatrice.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul d'angles »
--   2e48a11b « Cours : vrai ou faux sur le calcul d'un angle » (C5-cours-vrai-faux-calcul-d-un-angle.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul d'angles »
--   3cbce98e « Méthode : les étapes pour écrire le cosinus d'un angle » (M1-methode-ranger-ecrire-un-cosinus.json) → 3-023, sur « Géométrie > Trigonométrie du triangle rectangle »
--   999d2751 « Méthode : quel rapport relie ces deux côtés ? » (M2-methode-quel-rapport-relie-deux-cotes.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle »
--   a81d1cdc « Méthode : Pythagore ou trigonométrie ? » (M3-methode-pythagore-ou-trigonometrie.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul de longueurs »
--   7b3c989e « Méthode : les étapes pour calculer une longueur par la trigonométrie » (M4-methode-ranger-calculer-une-longueur.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul de longueurs »
--   158b4daf « Méthode : de la valeur du cosinus à l'angle » (M5-methode-de-la-valeur-du-rapport-a-l-angle.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul d'angles »
--   a79ffbc3 « Méthode : les étapes pour calculer un angle par la trigonométrie » (M6-methode-ranger-calculer-un-angle.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul d'angles »
--   1338d0cc « Problème : l'échelle et le toboggan » (P1-probleme-echelle-et-toboggan.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul de longueurs »
--   4e11c2b2 « Problème : pente d'une route et rampe d'accès » (P2-probleme-pente-et-rampe-d-acces.json) → 3-061, sur « Géométrie > Trigonométrie du triangle rectangle > calcul d'angles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-trigonometrie. État relevé en prod le 2026-12-15.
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
--   from (values ('1044ba78-db92-45f5-9af9-6bcb36f8708d'::uuid), ('1338d0cc-c70f-4543-9879-d6a86c1612a5'::uuid), ('158b4daf-fc13-4687-9c16-18f201c68b55'::uuid), ('2e48a11b-3c35-4206-95ad-8453ed0272d3'::uuid), ('3cbce98e-705d-4087-a5fd-109d383a48a4'::uuid), ('4e11c2b2-944c-48f6-b4f8-0686bfba5db8'::uuid), ('7b3c989e-2d96-4008-9335-3c111db1b44e'::uuid), ('999d2751-d7be-42c0-bd1c-b727b942bf6d'::uuid), ('9a57f548-69b9-44f8-b3bd-73f5a083b461'::uuid), ('9e4abbae-0083-420f-9ff9-e8b63882d8e6'::uuid), ('a79ffbc3-60d7-49eb-a17c-c6924d13bc0a'::uuid), ('a81d1cdc-866c-446a-8f49-9ea6a1b0ff29'::uuid), ('a8802c98-df94-4df1-8b36-f87e607c7ad1'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('1044ba78-db92-45f5-9af9-6bcb36f8708d'::uuid, '3-023'),
-- 	('a8802c98-df94-4df1-8b36-f87e607c7ad1'::uuid, '3-023'),
-- 	('9a57f548-69b9-44f8-b3bd-73f5a083b461'::uuid, '3-023'),
-- 	('9e4abbae-0083-420f-9ff9-e8b63882d8e6'::uuid, '3-061'),
-- 	('2e48a11b-3c35-4206-95ad-8453ed0272d3'::uuid, '3-061'),
-- 	('3cbce98e-705d-4087-a5fd-109d383a48a4'::uuid, '3-023'),
-- 	('999d2751-d7be-42c0-bd1c-b727b942bf6d'::uuid, '3-061'),
-- 	('a81d1cdc-866c-446a-8f49-9ea6a1b0ff29'::uuid, '3-061'),
-- 	('7b3c989e-2d96-4008-9335-3c111db1b44e'::uuid, '3-061'),
-- 	('158b4daf-fc13-4687-9c16-18f201c68b55'::uuid, '3-061'),
-- 	('a79ffbc3-60d7-49eb-a17c-c6924d13bc0a'::uuid, '3-061'),
-- 	('1338d0cc-c70f-4543-9879-d6a86c1612a5'::uuid, '3-061'),
-- 	('4e11c2b2-944c-48f6-b4f8-0686bfba5db8'::uuid, '3-061')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('1044ba78-db92-45f5-9af9-6bcb36f8708d'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', null::text),
-- 	('a8802c98-df94-4df1-8b36-f87e607c7ad1'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', null::text),
-- 	('9a57f548-69b9-44f8-b3bd-73f5a083b461'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', null::text),
-- 	('9e4abbae-0083-420f-9ff9-e8b63882d8e6'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'::text),
-- 	('2e48a11b-3c35-4206-95ad-8453ed0272d3'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'::text),
-- 	('3cbce98e-705d-4087-a5fd-109d383a48a4'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', null::text),
-- 	('999d2751-d7be-42c0-bd1c-b727b942bf6d'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', null::text),
-- 	('a81d1cdc-866c-446a-8f49-9ea6a1b0ff29'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul de longueurs'::text),
-- 	('7b3c989e-2d96-4008-9335-3c111db1b44e'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul de longueurs'::text),
-- 	('158b4daf-fc13-4687-9c16-18f201c68b55'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'::text),
-- 	('a79ffbc3-60d7-49eb-a17c-c6924d13bc0a'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'::text),
-- 	('1338d0cc-c70f-4543-9879-d6a86c1612a5'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul de longueurs'::text),
-- 	('4e11c2b2-944c-48f6-b4f8-0686bfba5db8'::uuid, 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'::text)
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
	('1044ba78-db92-45f5-9af9-6bcb36f8708d', 'Géométrie', 'Trigonométrie du triangle rectangle', null),
	('a8802c98-df94-4df1-8b36-f87e607c7ad1', 'Géométrie', 'Trigonométrie du triangle rectangle', null),
	('9a57f548-69b9-44f8-b3bd-73f5a083b461', 'Géométrie', 'Trigonométrie du triangle rectangle', null),
	('9e4abbae-0083-420f-9ff9-e8b63882d8e6', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'),
	('2e48a11b-3c35-4206-95ad-8453ed0272d3', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'),
	('3cbce98e-705d-4087-a5fd-109d383a48a4', 'Géométrie', 'Trigonométrie du triangle rectangle', null),
	('999d2751-d7be-42c0-bd1c-b727b942bf6d', 'Géométrie', 'Trigonométrie du triangle rectangle', null),
	('a81d1cdc-866c-446a-8f49-9ea6a1b0ff29', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul de longueurs'),
	('7b3c989e-2d96-4008-9335-3c111db1b44e', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul de longueurs'),
	('158b4daf-fc13-4687-9c16-18f201c68b55', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'),
	('a79ffbc3-60d7-49eb-a17c-c6924d13bc0a', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles'),
	('1338d0cc-c70f-4543-9879-d6a86c1612a5', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul de longueurs'),
	('4e11c2b2-944c-48f6-b4f8-0686bfba5db8', 'Géométrie', 'Trigonométrie du triangle rectangle', 'calcul d''angles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('1044ba78-db92-45f5-9af9-6bcb36f8708d', '3-023'),
	('a8802c98-df94-4df1-8b36-f87e607c7ad1', '3-023'),
	('9a57f548-69b9-44f8-b3bd-73f5a083b461', '3-023'),
	('9e4abbae-0083-420f-9ff9-e8b63882d8e6', '3-061'),
	('2e48a11b-3c35-4206-95ad-8453ed0272d3', '3-061'),
	('3cbce98e-705d-4087-a5fd-109d383a48a4', '3-023'),
	('999d2751-d7be-42c0-bd1c-b727b942bf6d', '3-061'),
	('a81d1cdc-866c-446a-8f49-9ea6a1b0ff29', '3-061'),
	('7b3c989e-2d96-4008-9335-3c111db1b44e', '3-061'),
	('158b4daf-fc13-4687-9c16-18f201c68b55', '3-061'),
	('a79ffbc3-60d7-49eb-a17c-c6924d13bc0a', '3-061'),
	('1338d0cc-c70f-4543-9879-d6a86c1612a5', '3-061'),
	('4e11c2b2-944c-48f6-b4f8-0686bfba5db8', '3-061');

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
	if v_presents not in (0, 13) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 13', v_presents;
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
