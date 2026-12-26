-- ============================================================================
-- Lot 2de_series_signe : nœud et tag de 13 modèle(s)
-- ============================================================================
--   cbee0276 « Cours : tableau de signes d'un produit » (C1-cours-carte-tableau-de-signes-d-un-produit.json) → 2-330, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   5c0ae49c « Cours : signe d'un produit, vrai ou faux » (C2-cours-vrai-faux-signe-d-un-produit.json) → 2-268, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   f47fcdbc « Cours : tableau de signes d'un quotient » (C3-cours-carte-tableau-de-signes-d-un-quotient.json) → 2-446, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   617a7e50 « Cours : signe d'un quotient, vrai ou faux » (C4-cours-vrai-faux-signe-d-un-quotient.json) → 2-426, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   e4aeded2 « Cours : équation quotient, vrai ou faux » (C5-cours-vrai-faux-equation-quotient.json) → 2-269, sur « Algèbre > Équations : produit et quotient > équation quotient »
--   549b656e « Méthode : étudier le signe d'une expression, par quoi commencer ? » (M1-methode-etudier-le-signe-par-quoi-commencer.json) → 2-268, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   922db2c5 « Méthode : tableau de signes d'un produit, les étapes » (M2-methode-tableau-de-signes-d-un-produit-les-etapes.json) → 2-330, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   81f94f54 « Méthode : tableau de signes d'un quotient, 0 ou double barre ? » (M3-methode-tableau-de-signes-d-un-quotient-0-ou-double-barre.json) → 2-446, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   2a7201af « Méthode : lire les solutions dans un tableau de signes » (M4-methode-lire-les-solutions-dans-un-tableau-de-signes.json) → 2-450, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   3e94dee8 « Méthode : inéquation quotient, les étapes » (M5-methode-inequation-quotient-les-etapes.json) → 2-451, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   717ad142 « Méthode : équation quotient, quelle démarche ? » (M6-methode-equation-quotient-quelle-demarche.json) → 2-269, sur « Algèbre > Équations : produit et quotient > équation quotient »
--   cc5b27a9 « Problème : quand un produit est-il positif ? » (P1-probleme-quand-un-produit-est-il-positif.json) → 2-450, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   d982e7d4 « Problème : un quotient en situation » (P2-probleme-un-quotient-en-situation.json) → 2-451, sur « Algèbre > Inéquations : produit et quotient > tableau de signes »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-signe. État relevé en prod le 2026-12-16.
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
--   from (values ('2a7201af-2af9-4672-bc9e-aefbc2aeece1'::uuid), ('3e94dee8-bf84-4645-8b9a-83b7ac50190e'::uuid), ('549b656e-fcfd-4343-9315-84b4b10751e6'::uuid), ('5c0ae49c-b5d5-48c2-811e-335785dafdc0'::uuid), ('617a7e50-f245-497c-afd3-0e26d9c6c0ab'::uuid), ('717ad142-d36a-4ad8-afeb-1f89e34b770c'::uuid), ('81f94f54-a80c-4aec-b8ec-c4875726cac7'::uuid), ('922db2c5-be69-46d8-83b3-0bba1bc09271'::uuid), ('cbee0276-193c-456b-8876-a9a7d5931dec'::uuid), ('cc5b27a9-53f2-4856-86c3-4f90f1e57b8d'::uuid), ('d982e7d4-5c5b-4711-ac61-56ad0dec7e58'::uuid), ('e4aeded2-6502-4a6d-a5e7-085f55d7b152'::uuid), ('f47fcdbc-39bb-49ac-8058-b35164f3c121'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('cbee0276-193c-456b-8876-a9a7d5931dec'::uuid, '2-330'),
-- 	('5c0ae49c-b5d5-48c2-811e-335785dafdc0'::uuid, '2-268'),
-- 	('f47fcdbc-39bb-49ac-8058-b35164f3c121'::uuid, '2-446'),
-- 	('617a7e50-f245-497c-afd3-0e26d9c6c0ab'::uuid, '2-426'),
-- 	('e4aeded2-6502-4a6d-a5e7-085f55d7b152'::uuid, '2-269'),
-- 	('549b656e-fcfd-4343-9315-84b4b10751e6'::uuid, '2-268'),
-- 	('922db2c5-be69-46d8-83b3-0bba1bc09271'::uuid, '2-330'),
-- 	('81f94f54-a80c-4aec-b8ec-c4875726cac7'::uuid, '2-446'),
-- 	('2a7201af-2af9-4672-bc9e-aefbc2aeece1'::uuid, '2-450'),
-- 	('3e94dee8-bf84-4645-8b9a-83b7ac50190e'::uuid, '2-451'),
-- 	('717ad142-d36a-4ad8-afeb-1f89e34b770c'::uuid, '2-269'),
-- 	('cc5b27a9-53f2-4856-86c3-4f90f1e57b8d'::uuid, '2-450'),
-- 	('d982e7d4-5c5b-4711-ac61-56ad0dec7e58'::uuid, '2-451')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('cbee0276-193c-456b-8876-a9a7d5931dec'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('5c0ae49c-b5d5-48c2-811e-335785dafdc0'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('f47fcdbc-39bb-49ac-8058-b35164f3c121'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('617a7e50-f245-497c-afd3-0e26d9c6c0ab'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('e4aeded2-6502-4a6d-a5e7-085f55d7b152'::uuid, 'Algèbre', 'Équations : produit et quotient', 'équation quotient'::text),
-- 	('549b656e-fcfd-4343-9315-84b4b10751e6'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('922db2c5-be69-46d8-83b3-0bba1bc09271'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('81f94f54-a80c-4aec-b8ec-c4875726cac7'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('2a7201af-2af9-4672-bc9e-aefbc2aeece1'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('3e94dee8-bf84-4645-8b9a-83b7ac50190e'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('717ad142-d36a-4ad8-afeb-1f89e34b770c'::uuid, 'Algèbre', 'Équations : produit et quotient', 'équation quotient'::text),
-- 	('cc5b27a9-53f2-4856-86c3-4f90f1e57b8d'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text),
-- 	('d982e7d4-5c5b-4711-ac61-56ad0dec7e58'::uuid, 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'::text)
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
	('cbee0276-193c-456b-8876-a9a7d5931dec', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('5c0ae49c-b5d5-48c2-811e-335785dafdc0', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('f47fcdbc-39bb-49ac-8058-b35164f3c121', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('617a7e50-f245-497c-afd3-0e26d9c6c0ab', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('e4aeded2-6502-4a6d-a5e7-085f55d7b152', 'Algèbre', 'Équations : produit et quotient', 'équation quotient'),
	('549b656e-fcfd-4343-9315-84b4b10751e6', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('922db2c5-be69-46d8-83b3-0bba1bc09271', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('81f94f54-a80c-4aec-b8ec-c4875726cac7', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('2a7201af-2af9-4672-bc9e-aefbc2aeece1', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('3e94dee8-bf84-4645-8b9a-83b7ac50190e', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('717ad142-d36a-4ad8-afeb-1f89e34b770c', 'Algèbre', 'Équations : produit et quotient', 'équation quotient'),
	('cc5b27a9-53f2-4856-86c3-4f90f1e57b8d', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes'),
	('d982e7d4-5c5b-4711-ac61-56ad0dec7e58', 'Algèbre', 'Inéquations : produit et quotient', 'tableau de signes');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('cbee0276-193c-456b-8876-a9a7d5931dec', '2-330'),
	('5c0ae49c-b5d5-48c2-811e-335785dafdc0', '2-268'),
	('f47fcdbc-39bb-49ac-8058-b35164f3c121', '2-446'),
	('617a7e50-f245-497c-afd3-0e26d9c6c0ab', '2-426'),
	('e4aeded2-6502-4a6d-a5e7-085f55d7b152', '2-269'),
	('549b656e-fcfd-4343-9315-84b4b10751e6', '2-268'),
	('922db2c5-be69-46d8-83b3-0bba1bc09271', '2-330'),
	('81f94f54-a80c-4aec-b8ec-c4875726cac7', '2-446'),
	('2a7201af-2af9-4672-bc9e-aefbc2aeece1', '2-450'),
	('3e94dee8-bf84-4645-8b9a-83b7ac50190e', '2-451'),
	('717ad142-d36a-4ad8-afeb-1f89e34b770c', '2-269'),
	('cc5b27a9-53f2-4856-86c3-4f90f1e57b8d', '2-450'),
	('d982e7d4-5c5b-4711-ac61-56ad0dec7e58', '2-451');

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
