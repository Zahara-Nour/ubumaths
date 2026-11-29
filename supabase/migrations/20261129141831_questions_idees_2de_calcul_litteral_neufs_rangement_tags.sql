-- ============================================================================
-- Lot idees-2de-calcul-litteral-neufs : nœud et tag de 8 modèle(s)
-- ============================================================================
--   a1f649aa « Développer avec une identité remarquable : coefficients négatifs ou fractions » (n1-developper-identites-coefficients-negatifs-fractions.json) → 2-262, sur « Algèbre > Calcul littéral »
--   9c51a729 « Développer et réduire une somme de produits et de carrés » (n2-developper-reduire-somme-carres-produits.json) → 2-262, sur « Algèbre > Calcul littéral »
--   f3665dda « Écrire une expression en un seul quotient » (n3-ecrire-en-un-seul-quotient.json) → 2-262, sur « Algèbre > Calcul littéral »
--   3c235b93 « Calculer une expression pour une valeur donnée » (n4-calculer-expression-valeur-donnee.json) → 2-262, sur « Algèbre > Calcul littéral »
--   7560468d « Ces nombres sont-ils solutions ? » (n5-ces-nombres-sont-ils-solutions.json) → sans tag, sur « Algèbre > Équations : premier degré »
--   206a24c4 « Trouver l'erreur dans une résolution » (n6-trouver-l-erreur-dans-une-resolution.json) → 2-279, sur « Algèbre > Équations : premier degré > ax + b = cx + d »
--   2a98fb0b « Position relative de deux droites » (n7-position-relative-de-deux-droites.json) → 2-280, sur « Algèbre > Inéquations : premier degré »
--   c178b28c « Résoudre un problème par une équation » (n8-resoudre-un-probleme-par-une-equation.json) → 2-279, sur « Algèbre > Équations : premier degré > ax + b = cx + d »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/idees-2de-calcul-litteral-neufs. État relevé en prod le 2026-11-29.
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
--   from (values ('206a24c4-d39e-4257-9569-b3423527178b'::uuid), ('2a98fb0b-f1c1-4d5f-923d-90a59e953924'::uuid), ('3c235b93-5ef5-43fd-aedb-01dd6445bc6d'::uuid), ('7560468d-36cf-44bc-83b0-925ef8153a26'::uuid), ('9c51a729-917d-41e7-b410-9e5a7fae160d'::uuid), ('a1f649aa-265e-4dfa-8cc4-f88b978c4140'::uuid), ('c178b28c-7de4-436e-a3b3-0b8021cf19d9'::uuid), ('f3665dda-3b8e-498f-a46d-2c2e60b97450'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('a1f649aa-265e-4dfa-8cc4-f88b978c4140'::uuid, '2-262'),
-- 	('9c51a729-917d-41e7-b410-9e5a7fae160d'::uuid, '2-262'),
-- 	('f3665dda-3b8e-498f-a46d-2c2e60b97450'::uuid, '2-262'),
-- 	('3c235b93-5ef5-43fd-aedb-01dd6445bc6d'::uuid, '2-262'),
-- 	('206a24c4-d39e-4257-9569-b3423527178b'::uuid, '2-279'),
-- 	('2a98fb0b-f1c1-4d5f-923d-90a59e953924'::uuid, '2-280'),
-- 	('c178b28c-7de4-436e-a3b3-0b8021cf19d9'::uuid, '2-279')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('a1f649aa-265e-4dfa-8cc4-f88b978c4140'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('9c51a729-917d-41e7-b410-9e5a7fae160d'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('f3665dda-3b8e-498f-a46d-2c2e60b97450'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('3c235b93-5ef5-43fd-aedb-01dd6445bc6d'::uuid, 'Algèbre', 'Calcul littéral', null::text),
-- 	('7560468d-36cf-44bc-83b0-925ef8153a26'::uuid, 'Algèbre', 'Équations : premier degré', null::text),
-- 	('206a24c4-d39e-4257-9569-b3423527178b'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = cx + d'::text),
-- 	('2a98fb0b-f1c1-4d5f-923d-90a59e953924'::uuid, 'Algèbre', 'Inéquations : premier degré', null::text),
-- 	('c178b28c-7de4-436e-a3b3-0b8021cf19d9'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = cx + d'::text)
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
	('a1f649aa-265e-4dfa-8cc4-f88b978c4140', 'Algèbre', 'Calcul littéral', null),
	('9c51a729-917d-41e7-b410-9e5a7fae160d', 'Algèbre', 'Calcul littéral', null),
	('f3665dda-3b8e-498f-a46d-2c2e60b97450', 'Algèbre', 'Calcul littéral', null),
	('3c235b93-5ef5-43fd-aedb-01dd6445bc6d', 'Algèbre', 'Calcul littéral', null),
	('7560468d-36cf-44bc-83b0-925ef8153a26', 'Algèbre', 'Équations : premier degré', null),
	('206a24c4-d39e-4257-9569-b3423527178b', 'Algèbre', 'Équations : premier degré', 'ax + b = cx + d'),
	('2a98fb0b-f1c1-4d5f-923d-90a59e953924', 'Algèbre', 'Inéquations : premier degré', null),
	('c178b28c-7de4-436e-a3b3-0b8021cf19d9', 'Algèbre', 'Équations : premier degré', 'ax + b = cx + d');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('a1f649aa-265e-4dfa-8cc4-f88b978c4140', '2-262'),
	('9c51a729-917d-41e7-b410-9e5a7fae160d', '2-262'),
	('f3665dda-3b8e-498f-a46d-2c2e60b97450', '2-262'),
	('3c235b93-5ef5-43fd-aedb-01dd6445bc6d', '2-262'),
	('206a24c4-d39e-4257-9569-b3423527178b', '2-279'),
	('2a98fb0b-f1c1-4d5f-923d-90a59e953924', '2-280'),
	('c178b28c-7de4-436e-a3b3-0b8021cf19d9', '2-279');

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
