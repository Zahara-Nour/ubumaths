-- ============================================================================
-- Lot 5_series_symetrie : nœud et tag de 19 modèle(s)
-- ============================================================================
--   0cbc5ab7 « Cours : le symétrique d'un point par rapport à un point » (01-C1-cours-carte-symetrique-point.json) → 5-054, sur « Géométrie > Symétrie centrale »
--   6a9d5b04 « Cours : vrai ou faux sur la symétrie centrale » (02-C2-vrai-faux-symetrie-centrale.json) → 5-054, sur « Géométrie > Symétrie centrale »
--   ac42642f « Méthode : les étapes pour construire le symétrique d'un point par rapport à un point » (03-M1-methode-etapes-symetrique-point-compas.json) → 5-054, sur « Géométrie > Symétrie centrale »
--   78da5ace « Méthode : placer un symétrique par rapport à un point sur quadrillage » (04-M2-methode-symetrique-quadrillage.json) → 5-054, sur « Géométrie > Symétrie centrale »
--   e55c0aff « Longueurs et milieu dans une symétrie centrale » (05-A1-longueurs-milieu-symetrie-centrale.json) → 5-054, sur « Géométrie > Symétrie centrale »
--   999870f6 « Cours : ce que conserve la symétrie centrale » (06-C3-cours-carte-ce-que-conserve-symetrie-centrale.json) → 5-055, sur « Géométrie > Symétrie centrale »
--   ca92e52c « Cours : vrai ou faux sur ce que conserve la symétrie centrale » (07-C4-vrai-faux-ce-que-conserve-symetrie-centrale.json) → 5-055, sur « Géométrie > Symétrie centrale »
--   eb9517dd « Méthode : une longueur ou un angle par symétrie centrale » (08-M3-methode-longueur-angle-symetrie-centrale.json) → 5-055, sur « Géométrie > Symétrie centrale »
--   2f7804b1 « Méthode : construire le symétrique d'une figure par rapport à un point » (09-M4-methode-construire-symetrique-figure.json) → 5-055, sur « Géométrie > Symétrie centrale »
--   1d08a237 « Rayon, périmètre et aire de l'image par une symétrie centrale » (10-A2-rayon-perimetre-aire-image.json) → 5-055, sur « Géométrie > Symétrie centrale »
--   7c620842 « Problème : une figure qui a un centre de symétrie » (11-P1-probleme-centre-de-symetrie.json) → 5-054, sur « Géométrie > Symétrie centrale »
--   e341defc « Cours : les angles de l'équerre » (12-C5-cours-carte-angles-equerre.json) → 5-056, sur « Grandeurs et mesures > Angles »
--   5a75f9dd « Accoler deux angles d'équerre » (13-A3-accoler-angles-equerre.json) → 5-056, sur « Grandeurs et mesures > Angles »
--   56bd9e26 « Cours : angles alternes-internes et correspondants » (14-C6-cours-carte-alternes-internes-correspondants.json) → 5-057, sur « Géométrie > Figures planes > perpendiculaires et parallèles »
--   a2c43c3f « Cours : vrai ou faux sur les angles alternes-internes et correspondants » (15-C7-vrai-faux-alternes-internes-correspondants.json) → 5-057, sur « Géométrie > Figures planes > perpendiculaires et parallèles »
--   1fb48163 « Méthode : savoir si deux droites sont parallèles » (16-M5-methode-savoir-si-droites-paralleles.json) → 5-057, sur « Géométrie > Figures planes > perpendiculaires et parallèles »
--   5009dfc3 « Méthode : quelle propriété des angles et des parallèles utiliser » (17-M6-methode-quelle-propriete-paralleles.json) → 5-057, sur « Géométrie > Figures planes > perpendiculaires et parallèles »
--   d2c30278 « Un angle supplémentaire d'un angle alterne-interne ou correspondant » (18-A4-angle-supplementaire-alterne-correspondant.json) → 5-057, sur « Géométrie > Figures planes > perpendiculaires et parallèles »
--   503d17bb « Problème : des droites parallèles en situation » (19-P2-probleme-paralleles-en-situation.json) → 5-057, sur « Géométrie > Figures planes > perpendiculaires et parallèles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-symetrie. État relevé en prod le 2026-12-18.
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
--   from (values ('0cbc5ab7-140d-4270-a434-66bdfa7d3856'::uuid), ('1d08a237-b33a-498b-9dad-e27602c7b984'::uuid), ('1fb48163-7fce-449d-b84f-6041882bf4ee'::uuid), ('2f7804b1-8eec-4f28-ab82-8e5bd06ce670'::uuid), ('5009dfc3-4e82-4b4c-8bff-a94555243b56'::uuid), ('503d17bb-9d97-4f5f-a1a9-01a4317d7b43'::uuid), ('56bd9e26-0dac-4cf5-a38d-5445b534e237'::uuid), ('5a75f9dd-f6d5-4987-86ea-7717a339c660'::uuid), ('6a9d5b04-bb64-4f45-a916-e9ec916ae452'::uuid), ('78da5ace-9ca8-45d7-9be3-56f3a8f70014'::uuid), ('7c620842-9d4f-4dc9-afa4-3667d1a90bc5'::uuid), ('999870f6-58f3-4f88-8279-1106d7f95269'::uuid), ('a2c43c3f-a5d9-4be5-87d1-9278c263852c'::uuid), ('ac42642f-9fa1-4037-a06a-2c2cf8a7c0f4'::uuid), ('ca92e52c-90c1-489f-8661-97e1b48f3db0'::uuid), ('d2c30278-267d-42eb-84e1-cd5ea211eae0'::uuid), ('e341defc-2fbe-417c-90db-1f5b19394d24'::uuid), ('e55c0aff-3f4f-40de-85a3-0c054a77eb05'::uuid), ('eb9517dd-dd0d-4e74-a91e-917648df8459'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('0cbc5ab7-140d-4270-a434-66bdfa7d3856'::uuid, '5-054'),
-- 	('6a9d5b04-bb64-4f45-a916-e9ec916ae452'::uuid, '5-054'),
-- 	('ac42642f-9fa1-4037-a06a-2c2cf8a7c0f4'::uuid, '5-054'),
-- 	('78da5ace-9ca8-45d7-9be3-56f3a8f70014'::uuid, '5-054'),
-- 	('e55c0aff-3f4f-40de-85a3-0c054a77eb05'::uuid, '5-054'),
-- 	('999870f6-58f3-4f88-8279-1106d7f95269'::uuid, '5-055'),
-- 	('ca92e52c-90c1-489f-8661-97e1b48f3db0'::uuid, '5-055'),
-- 	('eb9517dd-dd0d-4e74-a91e-917648df8459'::uuid, '5-055'),
-- 	('2f7804b1-8eec-4f28-ab82-8e5bd06ce670'::uuid, '5-055'),
-- 	('1d08a237-b33a-498b-9dad-e27602c7b984'::uuid, '5-055'),
-- 	('7c620842-9d4f-4dc9-afa4-3667d1a90bc5'::uuid, '5-054'),
-- 	('e341defc-2fbe-417c-90db-1f5b19394d24'::uuid, '5-056'),
-- 	('5a75f9dd-f6d5-4987-86ea-7717a339c660'::uuid, '5-056'),
-- 	('56bd9e26-0dac-4cf5-a38d-5445b534e237'::uuid, '5-057'),
-- 	('a2c43c3f-a5d9-4be5-87d1-9278c263852c'::uuid, '5-057'),
-- 	('1fb48163-7fce-449d-b84f-6041882bf4ee'::uuid, '5-057'),
-- 	('5009dfc3-4e82-4b4c-8bff-a94555243b56'::uuid, '5-057'),
-- 	('d2c30278-267d-42eb-84e1-cd5ea211eae0'::uuid, '5-057'),
-- 	('503d17bb-9d97-4f5f-a1a9-01a4317d7b43'::uuid, '5-057')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('0cbc5ab7-140d-4270-a434-66bdfa7d3856'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('6a9d5b04-bb64-4f45-a916-e9ec916ae452'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('ac42642f-9fa1-4037-a06a-2c2cf8a7c0f4'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('78da5ace-9ca8-45d7-9be3-56f3a8f70014'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('e55c0aff-3f4f-40de-85a3-0c054a77eb05'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('999870f6-58f3-4f88-8279-1106d7f95269'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('ca92e52c-90c1-489f-8661-97e1b48f3db0'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('eb9517dd-dd0d-4e74-a91e-917648df8459'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('2f7804b1-8eec-4f28-ab82-8e5bd06ce670'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('1d08a237-b33a-498b-9dad-e27602c7b984'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('7c620842-9d4f-4dc9-afa4-3667d1a90bc5'::uuid, 'Géométrie', 'Symétrie centrale', null::text),
-- 	('e341defc-2fbe-417c-90db-1f5b19394d24'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('5a75f9dd-f6d5-4987-86ea-7717a339c660'::uuid, 'Grandeurs et mesures', 'Angles', null::text),
-- 	('56bd9e26-0dac-4cf5-a38d-5445b534e237'::uuid, 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'::text),
-- 	('a2c43c3f-a5d9-4be5-87d1-9278c263852c'::uuid, 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'::text),
-- 	('1fb48163-7fce-449d-b84f-6041882bf4ee'::uuid, 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'::text),
-- 	('5009dfc3-4e82-4b4c-8bff-a94555243b56'::uuid, 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'::text),
-- 	('d2c30278-267d-42eb-84e1-cd5ea211eae0'::uuid, 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'::text),
-- 	('503d17bb-9d97-4f5f-a1a9-01a4317d7b43'::uuid, 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'::text)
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
	('0cbc5ab7-140d-4270-a434-66bdfa7d3856', 'Géométrie', 'Symétrie centrale', null),
	('6a9d5b04-bb64-4f45-a916-e9ec916ae452', 'Géométrie', 'Symétrie centrale', null),
	('ac42642f-9fa1-4037-a06a-2c2cf8a7c0f4', 'Géométrie', 'Symétrie centrale', null),
	('78da5ace-9ca8-45d7-9be3-56f3a8f70014', 'Géométrie', 'Symétrie centrale', null),
	('e55c0aff-3f4f-40de-85a3-0c054a77eb05', 'Géométrie', 'Symétrie centrale', null),
	('999870f6-58f3-4f88-8279-1106d7f95269', 'Géométrie', 'Symétrie centrale', null),
	('ca92e52c-90c1-489f-8661-97e1b48f3db0', 'Géométrie', 'Symétrie centrale', null),
	('eb9517dd-dd0d-4e74-a91e-917648df8459', 'Géométrie', 'Symétrie centrale', null),
	('2f7804b1-8eec-4f28-ab82-8e5bd06ce670', 'Géométrie', 'Symétrie centrale', null),
	('1d08a237-b33a-498b-9dad-e27602c7b984', 'Géométrie', 'Symétrie centrale', null),
	('7c620842-9d4f-4dc9-afa4-3667d1a90bc5', 'Géométrie', 'Symétrie centrale', null),
	('e341defc-2fbe-417c-90db-1f5b19394d24', 'Grandeurs et mesures', 'Angles', null),
	('5a75f9dd-f6d5-4987-86ea-7717a339c660', 'Grandeurs et mesures', 'Angles', null),
	('56bd9e26-0dac-4cf5-a38d-5445b534e237', 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'),
	('a2c43c3f-a5d9-4be5-87d1-9278c263852c', 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'),
	('1fb48163-7fce-449d-b84f-6041882bf4ee', 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'),
	('5009dfc3-4e82-4b4c-8bff-a94555243b56', 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'),
	('d2c30278-267d-42eb-84e1-cd5ea211eae0', 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles'),
	('503d17bb-9d97-4f5f-a1a9-01a4317d7b43', 'Géométrie', 'Figures planes', 'perpendiculaires et parallèles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('0cbc5ab7-140d-4270-a434-66bdfa7d3856', '5-054'),
	('6a9d5b04-bb64-4f45-a916-e9ec916ae452', '5-054'),
	('ac42642f-9fa1-4037-a06a-2c2cf8a7c0f4', '5-054'),
	('78da5ace-9ca8-45d7-9be3-56f3a8f70014', '5-054'),
	('e55c0aff-3f4f-40de-85a3-0c054a77eb05', '5-054'),
	('999870f6-58f3-4f88-8279-1106d7f95269', '5-055'),
	('ca92e52c-90c1-489f-8661-97e1b48f3db0', '5-055'),
	('eb9517dd-dd0d-4e74-a91e-917648df8459', '5-055'),
	('2f7804b1-8eec-4f28-ab82-8e5bd06ce670', '5-055'),
	('1d08a237-b33a-498b-9dad-e27602c7b984', '5-055'),
	('7c620842-9d4f-4dc9-afa4-3667d1a90bc5', '5-054'),
	('e341defc-2fbe-417c-90db-1f5b19394d24', '5-056'),
	('5a75f9dd-f6d5-4987-86ea-7717a339c660', '5-056'),
	('56bd9e26-0dac-4cf5-a38d-5445b534e237', '5-057'),
	('a2c43c3f-a5d9-4be5-87d1-9278c263852c', '5-057'),
	('1fb48163-7fce-449d-b84f-6041882bf4ee', '5-057'),
	('5009dfc3-4e82-4b4c-8bff-a94555243b56', '5-057'),
	('d2c30278-267d-42eb-84e1-cd5ea211eae0', '5-057'),
	('503d17bb-9d97-4f5f-a1a9-01a4317d7b43', '5-057');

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
	if v_presents not in (0, 19) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 19', v_presents;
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
