-- ============================================================================
-- Lot tcomp-series-suites : nœud et tag de 18 modèle(s)
-- ============================================================================
--   0e4949de « Cours : énoncer le passage à la limite et les gendarmes (complémentaires) » (A1-cours-carte-inegalites-et-gendarmes.json) → TCOMP-205, sur « Suites > Limites de suites > comparaison et encadrement »
--   7adbb7ac « Cours : énoncer la limite de qⁿ et de 1 + q + … + qⁿ (q ⩾ 0) » (B1-cours-carte-limite-geometrique-raison-positive.json) → TCOMP-206, sur « Suites > Limites de suites > suites géométriques »
--   40b14b3f « Cours : vrai ou faux sur la limite de qⁿ (q ⩾ 0) » (B2-cours-vrai-faux-limite-de-q-puissance-n.json) → TCOMP-206, sur « Suites > Limites de suites > suites géométriques »
--   2841543f « Cours : vrai ou faux sur la limite de 1 + q + … + qⁿ » (B3-cours-vrai-faux-limite-de-la-somme-geometrique.json) → TCOMP-207, sur « Suites > Limites de suites > suites géométriques »
--   2895379c « Méthode : quelle démarche pour la limite d'une suite (complémentaires) ? » (C1-methode-quelle-demarche-pour-une-limite.json) → TCOMP-204, sur « Suites > Limites de suites > opérations »
--   ea4f32d0 « Méthode : limite d'une somme de termes géométriques (étapes) » (C2-methode-limite-d-une-somme-geometrique-etapes.json) → TCOMP-210, sur « Suites > Limites de suites > suites géométriques »
--   afb2b603 « Cours : énoncer la méthode des suites arithmético-géométriques » (D1-cours-carte-suite-arithmetico-geometrique.json) → TCOMP-208, sur « Suites > Suites arithmético-géométriques »
--   fdedc4a6 « Cours : vrai ou faux sur une suite arithmético-géométrique » (D2-cours-vrai-faux-suite-arithmetico-geometrique.json) → TCOMP-208, sur « Suites > Suites arithmético-géométriques »
--   b927fa43 « Méthode : exprimer uₙ quand uₙ₊₁ = a·uₙ + b (étapes) » (E1-methode-forme-explicite-arithmetico-geometrique-etapes.json) → TCOMP-214, sur « Suites > Suites arithmético-géométriques > suite auxiliaire »
--   f830c040 « Méthode : à quoi sert la solution constante ? » (E2-methode-solution-constante-et-suite-auxiliaire.json) → TCOMP-213, sur « Suites > Suites arithmético-géométriques > solution constante »
--   b221ea08 « Méthode : arithmétique, géométrique ou arithmético-géométrique ? » (E3-methode-arithmetique-geometrique-ou-arithmetico-geometrique.json) → TCOMP-208, sur « Suites > Suites arithmético-géométriques »
--   735fa166 « Refroidissement d'un café : loi de Newton, modèle discret » (F1-probleme-refroidissement-de-newton.json) → TCOMP-377, sur « Suites > Généralités sur les suites > explicite ou par récurrence »
--   23d42ba1 « Remboursement d'un emprunt : relation, solution constante, dette qui grandit » (F2-probleme-remboursement-d-un-emprunt.json) → TCOMP-377, sur « Suites > Généralités sur les suites > explicite ou par récurrence »
--   12a5da18 « Population de lapins : modèle de Verhulst discret » (F3-probleme-modele-de-verhulst-discret.json) → TCOMP-212, sur « Suites > Suites récurrentes »
--   82d2e2f2 « Cours : construire l'escalier et conjecturer la limite » (G1-cours-carte-construction-en-escalier.json) → TCOMP-211, sur « Suites > Suites récurrentes > escalier »
--   6087427d « Cours : lire la construction en escalier » (G2-cours-lire-la-construction-en-escalier.json) → TCOMP-211, sur « Suites > Suites récurrentes > escalier »
--   90af142b « Méthode : construire l'escalier d'une suite récurrente (étapes) » (H1-methode-construire-l-escalier-etapes.json) → TCOMP-211, sur « Suites > Suites récurrentes > escalier »
--   76e250ba « Méthode : conjecturer le comportement d'une suite uₙ₊₁ = f(uₙ) » (H2-methode-conjecturer-le-comportement-d-une-suite-recurrente.json) → TCOMP-212, sur « Suites > Suites récurrentes »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-suites. État relevé en prod le 2026-12-12.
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
--   from (values ('0e4949de-c280-4228-bda4-bd8e7b15539e'::uuid), ('12a5da18-eb29-4d41-b105-9c8ade5d23fc'::uuid), ('23d42ba1-7b39-490c-b846-f0d4a69b8209'::uuid), ('2841543f-1300-46c4-9ddb-8e5d48715551'::uuid), ('2895379c-49a5-4c8c-92d3-a24e2886aef8'::uuid), ('40b14b3f-d2d8-41ef-8cb8-bb8917e9cd13'::uuid), ('6087427d-28c4-4129-a8ed-76ed2a278060'::uuid), ('735fa166-e2b5-4ab3-b48b-7cf458aeabbb'::uuid), ('76e250ba-8020-4d79-b9c7-461ba08ddb81'::uuid), ('7adbb7ac-274b-4377-b2cf-10df89154a01'::uuid), ('82d2e2f2-43b5-4921-807b-3b77ead48442'::uuid), ('90af142b-3ecd-4bd3-8c51-4e9290bfd840'::uuid), ('afb2b603-bd64-469f-a49a-17b25039be74'::uuid), ('b221ea08-45e5-4f44-a8d1-5f2d9774e3cf'::uuid), ('b927fa43-90ac-47bf-b29e-0f5b39cedd76'::uuid), ('ea4f32d0-3e70-48db-8526-66c4d072379d'::uuid), ('f830c040-370d-45a5-b8bc-77b29b129994'::uuid), ('fdedc4a6-3ff5-4f3e-9243-819b618e0b89'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('0e4949de-c280-4228-bda4-bd8e7b15539e'::uuid, 'TCOMP-205'),
-- 	('7adbb7ac-274b-4377-b2cf-10df89154a01'::uuid, 'TCOMP-206'),
-- 	('40b14b3f-d2d8-41ef-8cb8-bb8917e9cd13'::uuid, 'TCOMP-206'),
-- 	('2841543f-1300-46c4-9ddb-8e5d48715551'::uuid, 'TCOMP-207'),
-- 	('2895379c-49a5-4c8c-92d3-a24e2886aef8'::uuid, 'TCOMP-204'),
-- 	('ea4f32d0-3e70-48db-8526-66c4d072379d'::uuid, 'TCOMP-210'),
-- 	('afb2b603-bd64-469f-a49a-17b25039be74'::uuid, 'TCOMP-208'),
-- 	('fdedc4a6-3ff5-4f3e-9243-819b618e0b89'::uuid, 'TCOMP-208'),
-- 	('b927fa43-90ac-47bf-b29e-0f5b39cedd76'::uuid, 'TCOMP-214'),
-- 	('f830c040-370d-45a5-b8bc-77b29b129994'::uuid, 'TCOMP-213'),
-- 	('b221ea08-45e5-4f44-a8d1-5f2d9774e3cf'::uuid, 'TCOMP-208'),
-- 	('735fa166-e2b5-4ab3-b48b-7cf458aeabbb'::uuid, 'TCOMP-377'),
-- 	('23d42ba1-7b39-490c-b846-f0d4a69b8209'::uuid, 'TCOMP-377'),
-- 	('12a5da18-eb29-4d41-b105-9c8ade5d23fc'::uuid, 'TCOMP-212'),
-- 	('82d2e2f2-43b5-4921-807b-3b77ead48442'::uuid, 'TCOMP-211'),
-- 	('6087427d-28c4-4129-a8ed-76ed2a278060'::uuid, 'TCOMP-211'),
-- 	('90af142b-3ecd-4bd3-8c51-4e9290bfd840'::uuid, 'TCOMP-211'),
-- 	('76e250ba-8020-4d79-b9c7-461ba08ddb81'::uuid, 'TCOMP-212')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('0e4949de-c280-4228-bda4-bd8e7b15539e'::uuid, 'Suites', 'Limites de suites', 'comparaison et encadrement'::text),
-- 	('7adbb7ac-274b-4377-b2cf-10df89154a01'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('40b14b3f-d2d8-41ef-8cb8-bb8917e9cd13'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('2841543f-1300-46c4-9ddb-8e5d48715551'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('2895379c-49a5-4c8c-92d3-a24e2886aef8'::uuid, 'Suites', 'Limites de suites', 'opérations'::text),
-- 	('ea4f32d0-3e70-48db-8526-66c4d072379d'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('afb2b603-bd64-469f-a49a-17b25039be74'::uuid, 'Suites', 'Suites arithmético-géométriques', null::text),
-- 	('fdedc4a6-3ff5-4f3e-9243-819b618e0b89'::uuid, 'Suites', 'Suites arithmético-géométriques', null::text),
-- 	('b927fa43-90ac-47bf-b29e-0f5b39cedd76'::uuid, 'Suites', 'Suites arithmético-géométriques', 'suite auxiliaire'::text),
-- 	('f830c040-370d-45a5-b8bc-77b29b129994'::uuid, 'Suites', 'Suites arithmético-géométriques', 'solution constante'::text),
-- 	('b221ea08-45e5-4f44-a8d1-5f2d9774e3cf'::uuid, 'Suites', 'Suites arithmético-géométriques', null::text),
-- 	('735fa166-e2b5-4ab3-b48b-7cf458aeabbb'::uuid, 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'::text),
-- 	('23d42ba1-7b39-490c-b846-f0d4a69b8209'::uuid, 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'::text),
-- 	('12a5da18-eb29-4d41-b105-9c8ade5d23fc'::uuid, 'Suites', 'Suites récurrentes', null::text),
-- 	('82d2e2f2-43b5-4921-807b-3b77ead48442'::uuid, 'Suites', 'Suites récurrentes', 'escalier'::text),
-- 	('6087427d-28c4-4129-a8ed-76ed2a278060'::uuid, 'Suites', 'Suites récurrentes', 'escalier'::text),
-- 	('90af142b-3ecd-4bd3-8c51-4e9290bfd840'::uuid, 'Suites', 'Suites récurrentes', 'escalier'::text),
-- 	('76e250ba-8020-4d79-b9c7-461ba08ddb81'::uuid, 'Suites', 'Suites récurrentes', null::text)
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
	('0e4949de-c280-4228-bda4-bd8e7b15539e', 'Suites', 'Limites de suites', 'comparaison et encadrement'),
	('7adbb7ac-274b-4377-b2cf-10df89154a01', 'Suites', 'Limites de suites', 'suites géométriques'),
	('40b14b3f-d2d8-41ef-8cb8-bb8917e9cd13', 'Suites', 'Limites de suites', 'suites géométriques'),
	('2841543f-1300-46c4-9ddb-8e5d48715551', 'Suites', 'Limites de suites', 'suites géométriques'),
	('2895379c-49a5-4c8c-92d3-a24e2886aef8', 'Suites', 'Limites de suites', 'opérations'),
	('ea4f32d0-3e70-48db-8526-66c4d072379d', 'Suites', 'Limites de suites', 'suites géométriques'),
	('afb2b603-bd64-469f-a49a-17b25039be74', 'Suites', 'Suites arithmético-géométriques', null),
	('fdedc4a6-3ff5-4f3e-9243-819b618e0b89', 'Suites', 'Suites arithmético-géométriques', null),
	('b927fa43-90ac-47bf-b29e-0f5b39cedd76', 'Suites', 'Suites arithmético-géométriques', 'suite auxiliaire'),
	('f830c040-370d-45a5-b8bc-77b29b129994', 'Suites', 'Suites arithmético-géométriques', 'solution constante'),
	('b221ea08-45e5-4f44-a8d1-5f2d9774e3cf', 'Suites', 'Suites arithmético-géométriques', null),
	('735fa166-e2b5-4ab3-b48b-7cf458aeabbb', 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'),
	('23d42ba1-7b39-490c-b846-f0d4a69b8209', 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'),
	('12a5da18-eb29-4d41-b105-9c8ade5d23fc', 'Suites', 'Suites récurrentes', null),
	('82d2e2f2-43b5-4921-807b-3b77ead48442', 'Suites', 'Suites récurrentes', 'escalier'),
	('6087427d-28c4-4129-a8ed-76ed2a278060', 'Suites', 'Suites récurrentes', 'escalier'),
	('90af142b-3ecd-4bd3-8c51-4e9290bfd840', 'Suites', 'Suites récurrentes', 'escalier'),
	('76e250ba-8020-4d79-b9c7-461ba08ddb81', 'Suites', 'Suites récurrentes', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('0e4949de-c280-4228-bda4-bd8e7b15539e', 'TCOMP-205'),
	('7adbb7ac-274b-4377-b2cf-10df89154a01', 'TCOMP-206'),
	('40b14b3f-d2d8-41ef-8cb8-bb8917e9cd13', 'TCOMP-206'),
	('2841543f-1300-46c4-9ddb-8e5d48715551', 'TCOMP-207'),
	('2895379c-49a5-4c8c-92d3-a24e2886aef8', 'TCOMP-204'),
	('ea4f32d0-3e70-48db-8526-66c4d072379d', 'TCOMP-210'),
	('afb2b603-bd64-469f-a49a-17b25039be74', 'TCOMP-208'),
	('fdedc4a6-3ff5-4f3e-9243-819b618e0b89', 'TCOMP-208'),
	('b927fa43-90ac-47bf-b29e-0f5b39cedd76', 'TCOMP-214'),
	('f830c040-370d-45a5-b8bc-77b29b129994', 'TCOMP-213'),
	('b221ea08-45e5-4f44-a8d1-5f2d9774e3cf', 'TCOMP-208'),
	('735fa166-e2b5-4ab3-b48b-7cf458aeabbb', 'TCOMP-377'),
	('23d42ba1-7b39-490c-b846-f0d4a69b8209', 'TCOMP-377'),
	('12a5da18-eb29-4d41-b105-9c8ade5d23fc', 'TCOMP-212'),
	('82d2e2f2-43b5-4921-807b-3b77ead48442', 'TCOMP-211'),
	('6087427d-28c4-4129-a8ed-76ed2a278060', 'TCOMP-211'),
	('90af142b-3ecd-4bd3-8c51-4e9290bfd840', 'TCOMP-211'),
	('76e250ba-8020-4d79-b9c7-461ba08ddb81', 'TCOMP-212');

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
