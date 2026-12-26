-- ============================================================================
-- Lot tspe_series_binomiale : nœud et tag de 9 modèle(s)
-- ============================================================================
--   ff607540 « Cours : succession d'épreuves indépendantes » (N1-cours-carte-succession-epreuves-independantes.json) → TSPE-501, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   d5491ef9 « Épreuves indépendantes : vrai ou faux ? » (N2-cours-vrai-faux-epreuves-independantes.json) → TSPE-612, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   3dd0575e « Méthode : quel calcul pour une succession d'épreuves ? » (N3-methode-quel-calcul-succession.json) → TSPE-507, sur « Probabilités > Probabilités conditionnelles »
--   553c3963 « Cours : succession de deux ou trois épreuves quelconques » (N4-cours-carte-epreuves-quelconques.json) → TSPE-615, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   7bba4905 « Cours : épreuve, loi et schéma de Bernoulli » (N5-cours-carte-schema-de-bernoulli.json) → TSPE-503, sur « Probabilités > Loi binomiale > schéma de Bernoulli »
--   8c477a50 « Cours : la loi binomiale B(n ; p) et ses probabilités » (N6-cours-carte-loi-binomiale.json) → TSPE-614, sur « Probabilités > Loi binomiale > expression de la loi »
--   796e5353 « Probabilités cumulées d'une loi binomiale : vrai ou faux ? » (N7-cours-vrai-faux-probabilites-cumulees.json) → TSPE-619, sur « Probabilités > Loi binomiale > expression de la loi »
--   72bd0a54 « Méthode : seuil ou intervalle, quelle démarche pour une loi binomiale ? » (N8-methode-quelle-demarche-seuil-intervalle.json) → TSPE-511, sur « Probabilités > Loi binomiale > intervalle de fluctuation »
--   6167c3f3 « Problème : comparer deux probabilités de nombres de succès » (N9-probleme-comparer-deux-probabilites-binomiales.json) → TSPE-509, sur « Probabilités > Loi binomiale > expression de la loi »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-binomiale. État relevé en prod le 2026-12-14.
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
--   from (values ('3dd0575e-60d7-4a87-8f55-f2854f7a7ec7'::uuid), ('553c3963-ebed-4de6-ba98-457147762509'::uuid), ('6167c3f3-08ec-43bf-89af-7f4e81267a77'::uuid), ('72bd0a54-aade-474b-bec1-1032f44e3b4e'::uuid), ('796e5353-a1d9-437f-a12a-86aead6be279'::uuid), ('7bba4905-26f5-47be-b7a7-f75266e75aaf'::uuid), ('8c477a50-3b69-4d18-807f-bcca2b473685'::uuid), ('d5491ef9-823b-4144-affa-6643356fe8be'::uuid), ('ff607540-e4f9-4dbd-9ccc-9322382a8530'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('ff607540-e4f9-4dbd-9ccc-9322382a8530'::uuid, 'TSPE-501'),
-- 	('d5491ef9-823b-4144-affa-6643356fe8be'::uuid, 'TSPE-612'),
-- 	('3dd0575e-60d7-4a87-8f55-f2854f7a7ec7'::uuid, 'TSPE-507'),
-- 	('553c3963-ebed-4de6-ba98-457147762509'::uuid, 'TSPE-615'),
-- 	('7bba4905-26f5-47be-b7a7-f75266e75aaf'::uuid, 'TSPE-503'),
-- 	('8c477a50-3b69-4d18-807f-bcca2b473685'::uuid, 'TSPE-614'),
-- 	('796e5353-a1d9-437f-a12a-86aead6be279'::uuid, 'TSPE-619'),
-- 	('72bd0a54-aade-474b-bec1-1032f44e3b4e'::uuid, 'TSPE-511'),
-- 	('6167c3f3-08ec-43bf-89af-7f4e81267a77'::uuid, 'TSPE-509')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('ff607540-e4f9-4dbd-9ccc-9322382a8530'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('d5491ef9-823b-4144-affa-6643356fe8be'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('3dd0575e-60d7-4a87-8f55-f2854f7a7ec7'::uuid, 'Probabilités', 'Probabilités conditionnelles', null::text),
-- 	('553c3963-ebed-4de6-ba98-457147762509'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('7bba4905-26f5-47be-b7a7-f75266e75aaf'::uuid, 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'::text),
-- 	('8c477a50-3b69-4d18-807f-bcca2b473685'::uuid, 'Probabilités', 'Loi binomiale', 'expression de la loi'::text),
-- 	('796e5353-a1d9-437f-a12a-86aead6be279'::uuid, 'Probabilités', 'Loi binomiale', 'expression de la loi'::text),
-- 	('72bd0a54-aade-474b-bec1-1032f44e3b4e'::uuid, 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'::text),
-- 	('6167c3f3-08ec-43bf-89af-7f4e81267a77'::uuid, 'Probabilités', 'Loi binomiale', 'expression de la loi'::text)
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
	('ff607540-e4f9-4dbd-9ccc-9322382a8530', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('d5491ef9-823b-4144-affa-6643356fe8be', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('3dd0575e-60d7-4a87-8f55-f2854f7a7ec7', 'Probabilités', 'Probabilités conditionnelles', null),
	('553c3963-ebed-4de6-ba98-457147762509', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('7bba4905-26f5-47be-b7a7-f75266e75aaf', 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'),
	('8c477a50-3b69-4d18-807f-bcca2b473685', 'Probabilités', 'Loi binomiale', 'expression de la loi'),
	('796e5353-a1d9-437f-a12a-86aead6be279', 'Probabilités', 'Loi binomiale', 'expression de la loi'),
	('72bd0a54-aade-474b-bec1-1032f44e3b4e', 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'),
	('6167c3f3-08ec-43bf-89af-7f4e81267a77', 'Probabilités', 'Loi binomiale', 'expression de la loi');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('ff607540-e4f9-4dbd-9ccc-9322382a8530', 'TSPE-501'),
	('d5491ef9-823b-4144-affa-6643356fe8be', 'TSPE-612'),
	('3dd0575e-60d7-4a87-8f55-f2854f7a7ec7', 'TSPE-507'),
	('553c3963-ebed-4de6-ba98-457147762509', 'TSPE-615'),
	('7bba4905-26f5-47be-b7a7-f75266e75aaf', 'TSPE-503'),
	('8c477a50-3b69-4d18-807f-bcca2b473685', 'TSPE-614'),
	('796e5353-a1d9-437f-a12a-86aead6be279', 'TSPE-619'),
	('72bd0a54-aade-474b-bec1-1032f44e3b4e', 'TSPE-511'),
	('6167c3f3-08ec-43bf-89af-7f4e81267a77', 'TSPE-509');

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
	if v_presents not in (0, 9) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 9', v_presents;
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
