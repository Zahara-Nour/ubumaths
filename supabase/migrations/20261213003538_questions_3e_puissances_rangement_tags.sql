-- ============================================================================
-- Lot 3e_puissances : nœud et tag de 18 modèle(s)
-- ============================================================================
--   9fd3475d « Puissances de 10 d'exposant négatif et écriture décimale » (A1-puissance-de-10-d-exposant-negatif.json) → 3-004, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   a2aefb40 « Cours : puissance d'exposant négatif » (C1-cours-carte-exposant-negatif.json) → 3-004, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   97ca2ef8 « Cours : vrai ou faux sur les exposants négatifs » (C2-cours-vrai-faux-exposant-negatif.json) → 3-004, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   62ffdd2e « Cours : la valeur d'une puissance d'exposant négatif » (C3-cours-valeur-d-une-puissance-negative.json) → 3-004, sur « Nombres et calculs > Puissances : sens et écritures > définition »
--   3ec2075b « Cours : les règles de calcul sur les puissances » (C4-cours-carte-regles-de-calcul.json) → 3-005, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   50c3bc2f « Cours : le produit ou le quotient de deux puissances » (C5-cours-choisir-la-bonne-puissance.json) → 3-005, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   31f959ed « Cours : vrai ou faux sur les règles de calcul des puissances » (C6-cours-vrai-faux-regles-de-calcul.json) → 3-052, sur « Nombres et calculs > Puissances : calculs > quotient de puissances »
--   8a868817 « Cours : la notation scientifique » (C7-cours-carte-notation-scientifique.json) → 3-006, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   dfc9a8af « Cours : reconnaître une notation scientifique » (C8-cours-vrai-faux-notation-scientifique.json) → 3-006, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   cbae3564 « Cours : le signe de l'exposant en notation scientifique » (C9-cours-signe-de-l-exposant.json) → 3-006, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   78029184 « Méthode : quelle règle de calcul utiliser » (M1-methode-quelle-regle-utiliser.json) → 3-005, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   69b33e85 « Méthode : écrire un calcul de puissances sous une seule puissance, étape par étape » (M2-methode-ranger-une-seule-puissance.json) → 3-052, sur « Nombres et calculs > Puissances : calculs > quotient de puissances »
--   58e55361 « Méthode : calculer un produit de puissances de même exposant sans calculatrice » (M3-methode-regrouper-meme-exposant.json) → 3-005, sur « Nombres et calculs > Puissances : calculs > produit de puissances »
--   70a2f308 « Méthode : mettre en notation scientifique un nombre déjà écrit avec une puissance de 10 » (M4-methode-presque-notation-scientifique.json) → 3-006, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   75d8ec92 « Méthode : écrire 0,036 × 10⁵ en notation scientifique, étape par étape » (M5-methode-ranger-notation-scientifique.json) → 3-006, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   35e876ec « Méthode : comparer deux nombres en notation scientifique » (M6-methode-comparer-en-notation-scientifique.json) → 3-006, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   1d09df98 « Méthode : quelle opération pour un problème en notation scientifique » (M7-methode-quelle-operation-notation-scientifique.json) → 3-007, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   36de0e53 « Méthode : la même unité avant de calculer » (M8-methode-meme-unite-avant-de-calculer.json) → 3-007, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-puissances. État relevé en prod le 2026-12-13.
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
--   from (values ('1d09df98-cddd-4898-88a1-4b4dce626dcc'::uuid), ('31f959ed-0147-4aea-be5b-979e81d9214a'::uuid), ('35e876ec-95db-44a8-890e-28759bdfec1f'::uuid), ('36de0e53-df3d-4462-ac77-bddf11099af0'::uuid), ('3ec2075b-23e4-4120-a4dd-deaea83d90a2'::uuid), ('50c3bc2f-57c4-4f71-852b-128dada545a9'::uuid), ('58e55361-f06b-441f-9372-2a4b4ea03483'::uuid), ('62ffdd2e-dfa7-4f02-83bc-ce88ad743771'::uuid), ('69b33e85-7007-4b80-babd-2dd5178c73ca'::uuid), ('70a2f308-ed90-45eb-8179-e53fae6d3ca3'::uuid), ('75d8ec92-4f34-480b-85ce-163d5f7e6eae'::uuid), ('78029184-b834-443c-b7ad-21ea8f095816'::uuid), ('8a868817-e74b-41bb-b9a8-c581871ffc96'::uuid), ('97ca2ef8-f842-4077-bf86-ab5ba8a30924'::uuid), ('9fd3475d-e275-4a79-a497-3f663cd1591f'::uuid), ('a2aefb40-7f2b-4fbf-bb12-65a26aa2a264'::uuid), ('cbae3564-db07-4326-8585-ec575fd9fa82'::uuid), ('dfc9a8af-d398-49b2-83ad-603638b5ab6a'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9fd3475d-e275-4a79-a497-3f663cd1591f'::uuid, '3-004'),
-- 	('a2aefb40-7f2b-4fbf-bb12-65a26aa2a264'::uuid, '3-004'),
-- 	('97ca2ef8-f842-4077-bf86-ab5ba8a30924'::uuid, '3-004'),
-- 	('62ffdd2e-dfa7-4f02-83bc-ce88ad743771'::uuid, '3-004'),
-- 	('3ec2075b-23e4-4120-a4dd-deaea83d90a2'::uuid, '3-005'),
-- 	('50c3bc2f-57c4-4f71-852b-128dada545a9'::uuid, '3-005'),
-- 	('31f959ed-0147-4aea-be5b-979e81d9214a'::uuid, '3-052'),
-- 	('8a868817-e74b-41bb-b9a8-c581871ffc96'::uuid, '3-006'),
-- 	('dfc9a8af-d398-49b2-83ad-603638b5ab6a'::uuid, '3-006'),
-- 	('cbae3564-db07-4326-8585-ec575fd9fa82'::uuid, '3-006'),
-- 	('78029184-b834-443c-b7ad-21ea8f095816'::uuid, '3-005'),
-- 	('69b33e85-7007-4b80-babd-2dd5178c73ca'::uuid, '3-052'),
-- 	('58e55361-f06b-441f-9372-2a4b4ea03483'::uuid, '3-005'),
-- 	('70a2f308-ed90-45eb-8179-e53fae6d3ca3'::uuid, '3-006'),
-- 	('75d8ec92-4f34-480b-85ce-163d5f7e6eae'::uuid, '3-006'),
-- 	('35e876ec-95db-44a8-890e-28759bdfec1f'::uuid, '3-006'),
-- 	('1d09df98-cddd-4898-88a1-4b4dce626dcc'::uuid, '3-007'),
-- 	('36de0e53-df3d-4462-ac77-bddf11099af0'::uuid, '3-007')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9fd3475d-e275-4a79-a497-3f663cd1591f'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('a2aefb40-7f2b-4fbf-bb12-65a26aa2a264'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('97ca2ef8-f842-4077-bf86-ab5ba8a30924'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('62ffdd2e-dfa7-4f02-83bc-ce88ad743771'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'::text),
-- 	('3ec2075b-23e4-4120-a4dd-deaea83d90a2'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text),
-- 	('50c3bc2f-57c4-4f71-852b-128dada545a9'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text),
-- 	('31f959ed-0147-4aea-be5b-979e81d9214a'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'quotient de puissances'::text),
-- 	('8a868817-e74b-41bb-b9a8-c581871ffc96'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('dfc9a8af-d398-49b2-83ad-603638b5ab6a'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('cbae3564-db07-4326-8585-ec575fd9fa82'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('78029184-b834-443c-b7ad-21ea8f095816'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text),
-- 	('69b33e85-7007-4b80-babd-2dd5178c73ca'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'quotient de puissances'::text),
-- 	('58e55361-f06b-441f-9372-2a4b4ea03483'::uuid, 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'::text),
-- 	('70a2f308-ed90-45eb-8179-e53fae6d3ca3'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('75d8ec92-4f34-480b-85ce-163d5f7e6eae'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('35e876ec-95db-44a8-890e-28759bdfec1f'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('1d09df98-cddd-4898-88a1-4b4dce626dcc'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('36de0e53-df3d-4462-ac77-bddf11099af0'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text)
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
	('9fd3475d-e275-4a79-a497-3f663cd1591f', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('a2aefb40-7f2b-4fbf-bb12-65a26aa2a264', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('97ca2ef8-f842-4077-bf86-ab5ba8a30924', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('62ffdd2e-dfa7-4f02-83bc-ce88ad743771', 'Nombres et calculs', 'Puissances : sens et écritures', 'définition'),
	('3ec2075b-23e4-4120-a4dd-deaea83d90a2', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'),
	('50c3bc2f-57c4-4f71-852b-128dada545a9', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'),
	('31f959ed-0147-4aea-be5b-979e81d9214a', 'Nombres et calculs', 'Puissances : calculs', 'quotient de puissances'),
	('8a868817-e74b-41bb-b9a8-c581871ffc96', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('dfc9a8af-d398-49b2-83ad-603638b5ab6a', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('cbae3564-db07-4326-8585-ec575fd9fa82', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('78029184-b834-443c-b7ad-21ea8f095816', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'),
	('69b33e85-7007-4b80-babd-2dd5178c73ca', 'Nombres et calculs', 'Puissances : calculs', 'quotient de puissances'),
	('58e55361-f06b-441f-9372-2a4b4ea03483', 'Nombres et calculs', 'Puissances : calculs', 'produit de puissances'),
	('70a2f308-ed90-45eb-8179-e53fae6d3ca3', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('75d8ec92-4f34-480b-85ce-163d5f7e6eae', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('35e876ec-95db-44a8-890e-28759bdfec1f', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('1d09df98-cddd-4898-88a1-4b4dce626dcc', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('36de0e53-df3d-4462-ac77-bddf11099af0', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9fd3475d-e275-4a79-a497-3f663cd1591f', '3-004'),
	('a2aefb40-7f2b-4fbf-bb12-65a26aa2a264', '3-004'),
	('97ca2ef8-f842-4077-bf86-ab5ba8a30924', '3-004'),
	('62ffdd2e-dfa7-4f02-83bc-ce88ad743771', '3-004'),
	('3ec2075b-23e4-4120-a4dd-deaea83d90a2', '3-005'),
	('50c3bc2f-57c4-4f71-852b-128dada545a9', '3-005'),
	('31f959ed-0147-4aea-be5b-979e81d9214a', '3-052'),
	('8a868817-e74b-41bb-b9a8-c581871ffc96', '3-006'),
	('dfc9a8af-d398-49b2-83ad-603638b5ab6a', '3-006'),
	('cbae3564-db07-4326-8585-ec575fd9fa82', '3-006'),
	('78029184-b834-443c-b7ad-21ea8f095816', '3-005'),
	('69b33e85-7007-4b80-babd-2dd5178c73ca', '3-052'),
	('58e55361-f06b-441f-9372-2a4b4ea03483', '3-005'),
	('70a2f308-ed90-45eb-8179-e53fae6d3ca3', '3-006'),
	('75d8ec92-4f34-480b-85ce-163d5f7e6eae', '3-006'),
	('35e876ec-95db-44a8-890e-28759bdfec1f', '3-006'),
	('1d09df98-cddd-4898-88a1-4b4dce626dcc', '3-007'),
	('36de0e53-df3d-4462-ac77-bddf11099af0', '3-007');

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
