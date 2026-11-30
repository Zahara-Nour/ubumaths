-- ============================================================================
-- Lot automatismes_lycee_calcul : nœud et tag de 8 modèle(s)
-- ============================================================================
--   62694d9b « Énigmes de puissances » (h1-enigmes-puissances.json) → sans tag, sur « Nombres et calculs > Puissances : calculs »
--   911fab6d « Raisonner sans tout résoudre » (h2-raisonner-sans-resoudre.json) → sans tag, sur « Algèbre > Équations : premier degré > ax + b = c »
--   304f7238 « Isoler une lettre dans une somme d'inverses » (h3-somme-inverses.json) → sans tag, sur « Algèbre > Calcul littéral > isoler une variable »
--   76fad8ba « Estimer un ordre de grandeur » (n2-ordre-de-grandeur.json) → 2-502, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   c1efaedb « S'assurer de la vraisemblance d'un résultat » (n3-vraisemblance.json) → 2-503, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   5d8d9436 « Développer, factoriser, réduire (1re) » (n4-developper-factoriser-1re.json) → 1SPE-438, sur « Algèbre > Calcul littéral > factorisation »
--   b3f6aaf8 « Calculer mentalement avec une identité remarquable » (n5-identites-calcul-mental.json) → 3-058, sur « Algèbre > Calcul littéral > identités remarquables »
--   1f44f932 « Convertir dans une grandeur quotient » (n6-grandeur-quotient.json) → 4-052, sur « Proportionnalité > Vitesse »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/automatismes-lycee-calcul-neufs. État relevé en prod le 2026-11-30.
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
--   from (values ('1f44f932-d96c-41d9-aba8-079f41cd7040'::uuid), ('304f7238-a67b-43ba-b615-c8982f92a8f3'::uuid), ('5d8d9436-ea94-4e63-9470-21015b6e385e'::uuid), ('62694d9b-38a2-459c-95df-a13027e241ad'::uuid), ('76fad8ba-c075-4dac-8c8c-4185a61af099'::uuid), ('911fab6d-e392-4789-a819-29666ed9c082'::uuid), ('b3f6aaf8-12f5-4c10-a5ac-7d546963a073'::uuid), ('c1efaedb-a44e-48b7-b9a4-0705fa76adce'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('76fad8ba-c075-4dac-8c8c-4185a61af099'::uuid, '2-502'),
-- 	('c1efaedb-a44e-48b7-b9a4-0705fa76adce'::uuid, '2-503'),
-- 	('5d8d9436-ea94-4e63-9470-21015b6e385e'::uuid, '1SPE-438'),
-- 	('b3f6aaf8-12f5-4c10-a5ac-7d546963a073'::uuid, '3-058'),
-- 	('1f44f932-d96c-41d9-aba8-079f41cd7040'::uuid, '4-052')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('62694d9b-38a2-459c-95df-a13027e241ad'::uuid, 'Nombres et calculs', 'Puissances : calculs', null::text),
-- 	('911fab6d-e392-4789-a819-29666ed9c082'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = c'::text),
-- 	('304f7238-a67b-43ba-b615-c8982f92a8f3'::uuid, 'Algèbre', 'Calcul littéral', 'isoler une variable'::text),
-- 	('76fad8ba-c075-4dac-8c8c-4185a61af099'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('c1efaedb-a44e-48b7-b9a4-0705fa76adce'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('5d8d9436-ea94-4e63-9470-21015b6e385e'::uuid, 'Algèbre', 'Calcul littéral', 'factorisation'::text),
-- 	('b3f6aaf8-12f5-4c10-a5ac-7d546963a073'::uuid, 'Algèbre', 'Calcul littéral', 'identités remarquables'::text),
-- 	('1f44f932-d96c-41d9-aba8-079f41cd7040'::uuid, 'Proportionnalité', 'Vitesse', null::text)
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
	('62694d9b-38a2-459c-95df-a13027e241ad', 'Nombres et calculs', 'Puissances : calculs', null),
	('911fab6d-e392-4789-a819-29666ed9c082', 'Algèbre', 'Équations : premier degré', 'ax + b = c'),
	('304f7238-a67b-43ba-b615-c8982f92a8f3', 'Algèbre', 'Calcul littéral', 'isoler une variable'),
	('76fad8ba-c075-4dac-8c8c-4185a61af099', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('c1efaedb-a44e-48b7-b9a4-0705fa76adce', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('5d8d9436-ea94-4e63-9470-21015b6e385e', 'Algèbre', 'Calcul littéral', 'factorisation'),
	('b3f6aaf8-12f5-4c10-a5ac-7d546963a073', 'Algèbre', 'Calcul littéral', 'identités remarquables'),
	('1f44f932-d96c-41d9-aba8-079f41cd7040', 'Proportionnalité', 'Vitesse', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('76fad8ba-c075-4dac-8c8c-4185a61af099', '2-502'),
	('c1efaedb-a44e-48b7-b9a4-0705fa76adce', '2-503'),
	('5d8d9436-ea94-4e63-9470-21015b6e385e', '1SPE-438'),
	('b3f6aaf8-12f5-4c10-a5ac-7d546963a073', '3-058'),
	('1f44f932-d96c-41d9-aba8-079f41cd7040', '4-052');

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
	if v_presents not in (0, 8) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 8', v_presents;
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
