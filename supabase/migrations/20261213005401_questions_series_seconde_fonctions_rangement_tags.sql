-- ============================================================================
-- Lot series_seconde_fonctions : nœud et tag de 16 modèle(s)
-- ============================================================================
--   e0462bd8 « Cours : fonction, image et antécédent » (A1-cours-carte-fonction-image-antecedent.json) → 2-325, sur « Fonctions > Généralités sur les fonctions »
--   b56022e4 « Cours : vrai ou faux sur les images et les antécédents » (A2-cours-vrai-faux-image-antecedent.json) → 2-325, sur « Fonctions > Généralités sur les fonctions »
--   47574c36 « Méthode : lire une image ou des antécédents sur une courbe » (B3-methode-image-ou-antecedent-graphique.json) → 2-492, sur « Fonctions > Généralités sur les fonctions > images et antécédents »
--   a5148699 « Méthode : image ou antécédents d'un nombre par une formule » (B4-methode-image-ou-antecedent-formule.json) → 2-325, sur « Fonctions > Généralités sur les fonctions »
--   2a8eed8a « Cours : l'ensemble de définition d'une fonction » (C5-cours-carte-ensemble-de-definition.json) → 2-326, sur « Fonctions > Généralités sur les fonctions > ensemble de définition »
--   475bef5e « Cours : vrai ou faux sur l'ensemble de définition » (C6-cours-vrai-faux-ensemble-de-definition.json) → 2-326, sur « Fonctions > Généralités sur les fonctions > ensemble de définition »
--   2862184a « Cours : la courbe représentative d'une fonction » (D7-cours-carte-courbe-representative.json) → 2-327, sur « Fonctions > Généralités sur les fonctions > appartenance à une courbe »
--   effef972 « Méthode : quel calcul pour un point de la courbe ? » (E8-methode-point-de-la-courbe.json) → 2-331, sur « Fonctions > Généralités sur les fonctions > appartenance à une courbe »
--   5c9da6af « Cours : vrai ou faux sur la résolution graphique » (F10-cours-vrai-faux-lecture-graphique.json) → 2-453, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   1aebfe04 « Cours : résoudre graphiquement une équation ou une inéquation » (F9-cours-carte-resoudre-graphiquement.json) → 2-336, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   02977291 « Méthode : résoudre graphiquement, par le calcul ou avec un outil numérique ? » (G11-methode-graphique-algebrique-numerique.json) → 2-336, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   2e6abac2 « Méthode : quelle partie du graphique lire pour une inéquation ? » (G12-methode-lire-une-inequation.json) → 2-453, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   9f46a440 « Encadrer la solution de f(x) = g(x) avec un tableau de valeurs » (H13-encadrer-une-solution-avec-un-tableur.json) → 2-452, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   6f84bbd9 « Résoudre f(x) < g(x) avec un tableau de valeurs » (H14-inequation-avec-un-tableur.json) → 2-454, sur « Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k »
--   1101af87 « Problème : une grandeur qui dépend du temps, lue sur sa courbe » (I15-probleme-grandeur-en-fonction-du-temps.json) → 2-495, sur « Fonctions > Généralités sur les fonctions »
--   2067e731 « Problème : une aire en fonction d'une longueur » (I16-probleme-aire-en-fonction-d-une-longueur.json) → 2-495, sur « Fonctions > Généralités sur les fonctions »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-fonctions. État relevé en prod le 2026-12-13.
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
--   from (values ('02977291-4677-4664-9483-13bf2d4e502a'::uuid), ('1101af87-7b97-4ff3-b35f-cd3ea360dedd'::uuid), ('1aebfe04-a783-4e88-b73e-9d17dcc07115'::uuid), ('2067e731-3173-4950-ab5b-e5791c65e8b3'::uuid), ('2862184a-5ef5-4cc6-9697-9d6278faeb94'::uuid), ('2a8eed8a-123a-4253-b504-cda9d2cca6bc'::uuid), ('2e6abac2-7d0e-451a-9cab-ddf943238433'::uuid), ('47574c36-2fe9-4239-b356-e694330be133'::uuid), ('475bef5e-3cc6-483f-8d19-58c02ee236d1'::uuid), ('5c9da6af-135a-4945-b59e-597bc23810b0'::uuid), ('6f84bbd9-24dc-43c4-8a69-cd6bf8c6f563'::uuid), ('9f46a440-a75d-42b0-9efb-da2114bd64a5'::uuid), ('a5148699-26e3-4a21-b7b0-49839195ebf1'::uuid), ('b56022e4-1ff2-4665-88ee-7351d95dbf64'::uuid), ('e0462bd8-882b-490b-92d3-7b9941c22987'::uuid), ('effef972-112a-4250-bf51-9ec75f761aa1'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('e0462bd8-882b-490b-92d3-7b9941c22987'::uuid, '2-325'),
-- 	('b56022e4-1ff2-4665-88ee-7351d95dbf64'::uuid, '2-325'),
-- 	('47574c36-2fe9-4239-b356-e694330be133'::uuid, '2-492'),
-- 	('a5148699-26e3-4a21-b7b0-49839195ebf1'::uuid, '2-325'),
-- 	('2a8eed8a-123a-4253-b504-cda9d2cca6bc'::uuid, '2-326'),
-- 	('475bef5e-3cc6-483f-8d19-58c02ee236d1'::uuid, '2-326'),
-- 	('2862184a-5ef5-4cc6-9697-9d6278faeb94'::uuid, '2-327'),
-- 	('effef972-112a-4250-bf51-9ec75f761aa1'::uuid, '2-331'),
-- 	('5c9da6af-135a-4945-b59e-597bc23810b0'::uuid, '2-453'),
-- 	('1aebfe04-a783-4e88-b73e-9d17dcc07115'::uuid, '2-336'),
-- 	('02977291-4677-4664-9483-13bf2d4e502a'::uuid, '2-336'),
-- 	('2e6abac2-7d0e-451a-9cab-ddf943238433'::uuid, '2-453'),
-- 	('9f46a440-a75d-42b0-9efb-da2114bd64a5'::uuid, '2-452'),
-- 	('6f84bbd9-24dc-43c4-8a69-cd6bf8c6f563'::uuid, '2-454'),
-- 	('1101af87-7b97-4ff3-b35f-cd3ea360dedd'::uuid, '2-495'),
-- 	('2067e731-3173-4950-ab5b-e5791c65e8b3'::uuid, '2-495')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('e0462bd8-882b-490b-92d3-7b9941c22987'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('b56022e4-1ff2-4665-88ee-7351d95dbf64'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('47574c36-2fe9-4239-b356-e694330be133'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'::text),
-- 	('a5148699-26e3-4a21-b7b0-49839195ebf1'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('2a8eed8a-123a-4253-b504-cda9d2cca6bc'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'ensemble de définition'::text),
-- 	('475bef5e-3cc6-483f-8d19-58c02ee236d1'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'ensemble de définition'::text),
-- 	('2862184a-5ef5-4cc6-9697-9d6278faeb94'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'::text),
-- 	('effef972-112a-4250-bf51-9ec75f761aa1'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'::text),
-- 	('5c9da6af-135a-4945-b59e-597bc23810b0'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text),
-- 	('1aebfe04-a783-4e88-b73e-9d17dcc07115'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text),
-- 	('02977291-4677-4664-9483-13bf2d4e502a'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text),
-- 	('2e6abac2-7d0e-451a-9cab-ddf943238433'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text),
-- 	('9f46a440-a75d-42b0-9efb-da2114bd64a5'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text),
-- 	('6f84bbd9-24dc-43c4-8a69-cd6bf8c6f563'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'::text),
-- 	('1101af87-7b97-4ff3-b35f-cd3ea360dedd'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('2067e731-3173-4950-ab5b-e5791c65e8b3'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text)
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
	('e0462bd8-882b-490b-92d3-7b9941c22987', 'Fonctions', 'Généralités sur les fonctions', null),
	('b56022e4-1ff2-4665-88ee-7351d95dbf64', 'Fonctions', 'Généralités sur les fonctions', null),
	('47574c36-2fe9-4239-b356-e694330be133', 'Fonctions', 'Généralités sur les fonctions', 'images et antécédents'),
	('a5148699-26e3-4a21-b7b0-49839195ebf1', 'Fonctions', 'Généralités sur les fonctions', null),
	('2a8eed8a-123a-4253-b504-cda9d2cca6bc', 'Fonctions', 'Généralités sur les fonctions', 'ensemble de définition'),
	('475bef5e-3cc6-483f-8d19-58c02ee236d1', 'Fonctions', 'Généralités sur les fonctions', 'ensemble de définition'),
	('2862184a-5ef5-4cc6-9697-9d6278faeb94', 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'),
	('effef972-112a-4250-bf51-9ec75f761aa1', 'Fonctions', 'Généralités sur les fonctions', 'appartenance à une courbe'),
	('5c9da6af-135a-4945-b59e-597bc23810b0', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'),
	('1aebfe04-a783-4e88-b73e-9d17dcc07115', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'),
	('02977291-4677-4664-9483-13bf2d4e502a', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'),
	('2e6abac2-7d0e-451a-9cab-ddf943238433', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'),
	('9f46a440-a75d-42b0-9efb-da2114bd64a5', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'),
	('6f84bbd9-24dc-43c4-8a69-cd6bf8c6f563', 'Fonctions', 'Généralités sur les fonctions', 'équations et inéquations f(x) = k'),
	('1101af87-7b97-4ff3-b35f-cd3ea360dedd', 'Fonctions', 'Généralités sur les fonctions', null),
	('2067e731-3173-4950-ab5b-e5791c65e8b3', 'Fonctions', 'Généralités sur les fonctions', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('e0462bd8-882b-490b-92d3-7b9941c22987', '2-325'),
	('b56022e4-1ff2-4665-88ee-7351d95dbf64', '2-325'),
	('47574c36-2fe9-4239-b356-e694330be133', '2-492'),
	('a5148699-26e3-4a21-b7b0-49839195ebf1', '2-325'),
	('2a8eed8a-123a-4253-b504-cda9d2cca6bc', '2-326'),
	('475bef5e-3cc6-483f-8d19-58c02ee236d1', '2-326'),
	('2862184a-5ef5-4cc6-9697-9d6278faeb94', '2-327'),
	('effef972-112a-4250-bf51-9ec75f761aa1', '2-331'),
	('5c9da6af-135a-4945-b59e-597bc23810b0', '2-453'),
	('1aebfe04-a783-4e88-b73e-9d17dcc07115', '2-336'),
	('02977291-4677-4664-9483-13bf2d4e502a', '2-336'),
	('2e6abac2-7d0e-451a-9cab-ddf943238433', '2-453'),
	('9f46a440-a75d-42b0-9efb-da2114bd64a5', '2-452'),
	('6f84bbd9-24dc-43c4-8a69-cd6bf8c6f563', '2-454'),
	('1101af87-7b97-4ff3-b35f-cd3ea360dedd', '2-495'),
	('2067e731-3173-4950-ab5b-e5791c65e8b3', '2-495');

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
	if v_presents not in (0, 16) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 16', v_presents;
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
