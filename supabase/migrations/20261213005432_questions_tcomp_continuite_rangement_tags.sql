-- ============================================================================
-- Lot tcomp_continuite : nœud et tag de 13 modèle(s)
-- ============================================================================
--   fc7e86be « Cours : asymptote horizontale, asymptote verticale (complémentaires) » (A1-cours-carte-limites-et-asymptotes.json) → TCOMP-219, sur « Fonctions > Limites de fonctions > asymptotes »
--   8abfd66e « Vrai ou faux : limites et asymptotes » (A2-cours-vrai-faux-asymptotes.json) → TCOMP-219, sur « Fonctions > Limites de fonctions > asymptotes »
--   1b56ba63 « Méthode : quelle démarche pour calculer cette limite ? » (B1-methode-calculer-une-limite.json) → TCOMP-230, sur « Fonctions > Limites de fonctions »
--   ca26b9b6 « Méthode : résoudre f(x) ⩽ k avec le tableau de variation (étapes) » (C1-methode-resoudre-f-inferieur-a-k.json) → TCOMP-234, sur « Fonctions > Généralités sur les fonctions > variations »
--   0e73624f « Méthode : balayage, dichotomie ou Newton ? » (D1-methode-balayage-dichotomie-newton.json) → TCOMP-235, sur « Fonctions > Continuité > encadrement d'une solution »
--   a5446ab7 « Cours : la fonction réciproque et sa courbe » (E1-cours-carte-fonction-reciproque.json) → TCOMP-223, sur « Fonctions > Continuité > fonction réciproque »
--   76439243 « Cours : dériver f(ax + b), eᵘ et u² » (F1-cours-carte-derivees-composees.json) → TCOMP-228, sur « Fonctions > Dérivation > fonctions composées »
--   48a87e2f « Vrai ou faux : dériver une composée » (F2-cours-vrai-faux-derivees-composees.json) → TCOMP-228, sur « Fonctions > Dérivation > fonctions composées »
--   1da5e8f9 « Méthode : quelle formule pour dériver cette fonction (composées) ? » (F3-methode-quelle-formule-de-derivation.json) → TCOMP-229, sur « Fonctions > Dérivation > opérations sur les dérivées »
--   ba9f0b21 « Dresser le tableau de variation complet, limites comprises (sans ln) » (G1-application-tableau-de-variation-complet.json) → TCOMP-231, sur « Fonctions > Dérivation > variations et extremums »
--   02a19b5b « Méthode : résoudre avec l'équation fonctionnelle de l'exponentielle (étapes) » (H1-methode-resoudre-avec-l-equation-fonctionnelle.json) → TCOMP-237, sur « Fonctions > Fonction exponentielle > équations et inéquations »
--   37d08368 « Résoudre une équation exponentielle après transformation » (H2-application-equation-apres-transformation.json) → TCOMP-237, sur « Fonctions > Fonction exponentielle > équations et inéquations »
--   038b23bb « Résoudre une inéquation exponentielle après transformation » (H3-application-inequation-apres-transformation.json) → TCOMP-344, sur « Fonctions > Fonction exponentielle > équations et inéquations »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-continuite. État relevé en prod le 2026-12-13.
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
--   from (values ('02a19b5b-7708-4d74-ae3c-04508567077a'::uuid), ('038b23bb-8213-461f-bab4-92dce61bed35'::uuid), ('0e73624f-0fd5-4e0f-9c1f-1e5c03c95db1'::uuid), ('1b56ba63-c89e-4ae3-81ed-61f406c670c2'::uuid), ('1da5e8f9-16b9-4b88-9c93-b9d8767b0e68'::uuid), ('37d08368-655d-4c8f-bdc6-bfef82f86737'::uuid), ('48a87e2f-b91d-4504-a3b9-e3a8ef89611b'::uuid), ('76439243-1c70-4c46-a59a-837dcfff1649'::uuid), ('8abfd66e-d175-4d9f-be82-cbe538e527e5'::uuid), ('a5446ab7-20ba-4181-82e0-326f30011bdf'::uuid), ('ba9f0b21-e31a-4530-b9fd-ffc3777c5348'::uuid), ('ca26b9b6-ecea-44ef-b859-095015f86b13'::uuid), ('fc7e86be-0bdf-4833-a30c-32dc5ef1163f'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('fc7e86be-0bdf-4833-a30c-32dc5ef1163f'::uuid, 'TCOMP-219'),
-- 	('8abfd66e-d175-4d9f-be82-cbe538e527e5'::uuid, 'TCOMP-219'),
-- 	('1b56ba63-c89e-4ae3-81ed-61f406c670c2'::uuid, 'TCOMP-230'),
-- 	('ca26b9b6-ecea-44ef-b859-095015f86b13'::uuid, 'TCOMP-234'),
-- 	('0e73624f-0fd5-4e0f-9c1f-1e5c03c95db1'::uuid, 'TCOMP-235'),
-- 	('a5446ab7-20ba-4181-82e0-326f30011bdf'::uuid, 'TCOMP-223'),
-- 	('76439243-1c70-4c46-a59a-837dcfff1649'::uuid, 'TCOMP-228'),
-- 	('48a87e2f-b91d-4504-a3b9-e3a8ef89611b'::uuid, 'TCOMP-228'),
-- 	('1da5e8f9-16b9-4b88-9c93-b9d8767b0e68'::uuid, 'TCOMP-229'),
-- 	('ba9f0b21-e31a-4530-b9fd-ffc3777c5348'::uuid, 'TCOMP-231'),
-- 	('02a19b5b-7708-4d74-ae3c-04508567077a'::uuid, 'TCOMP-237'),
-- 	('37d08368-655d-4c8f-bdc6-bfef82f86737'::uuid, 'TCOMP-237'),
-- 	('038b23bb-8213-461f-bab4-92dce61bed35'::uuid, 'TCOMP-344')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('fc7e86be-0bdf-4833-a30c-32dc5ef1163f'::uuid, 'Fonctions', 'Limites de fonctions', 'asymptotes'::text),
-- 	('8abfd66e-d175-4d9f-be82-cbe538e527e5'::uuid, 'Fonctions', 'Limites de fonctions', 'asymptotes'::text),
-- 	('1b56ba63-c89e-4ae3-81ed-61f406c670c2'::uuid, 'Fonctions', 'Limites de fonctions', null::text),
-- 	('ca26b9b6-ecea-44ef-b859-095015f86b13'::uuid, 'Fonctions', 'Généralités sur les fonctions', 'variations'::text),
-- 	('0e73624f-0fd5-4e0f-9c1f-1e5c03c95db1'::uuid, 'Fonctions', 'Continuité', 'encadrement d''une solution'::text),
-- 	('a5446ab7-20ba-4181-82e0-326f30011bdf'::uuid, 'Fonctions', 'Continuité', 'fonction réciproque'::text),
-- 	('76439243-1c70-4c46-a59a-837dcfff1649'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('48a87e2f-b91d-4504-a3b9-e3a8ef89611b'::uuid, 'Fonctions', 'Dérivation', 'fonctions composées'::text),
-- 	('1da5e8f9-16b9-4b88-9c93-b9d8767b0e68'::uuid, 'Fonctions', 'Dérivation', 'opérations sur les dérivées'::text),
-- 	('ba9f0b21-e31a-4530-b9fd-ffc3777c5348'::uuid, 'Fonctions', 'Dérivation', 'variations et extremums'::text),
-- 	('02a19b5b-7708-4d74-ae3c-04508567077a'::uuid, 'Fonctions', 'Fonction exponentielle', 'équations et inéquations'::text),
-- 	('37d08368-655d-4c8f-bdc6-bfef82f86737'::uuid, 'Fonctions', 'Fonction exponentielle', 'équations et inéquations'::text),
-- 	('038b23bb-8213-461f-bab4-92dce61bed35'::uuid, 'Fonctions', 'Fonction exponentielle', 'équations et inéquations'::text)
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
	('fc7e86be-0bdf-4833-a30c-32dc5ef1163f', 'Fonctions', 'Limites de fonctions', 'asymptotes'),
	('8abfd66e-d175-4d9f-be82-cbe538e527e5', 'Fonctions', 'Limites de fonctions', 'asymptotes'),
	('1b56ba63-c89e-4ae3-81ed-61f406c670c2', 'Fonctions', 'Limites de fonctions', null),
	('ca26b9b6-ecea-44ef-b859-095015f86b13', 'Fonctions', 'Généralités sur les fonctions', 'variations'),
	('0e73624f-0fd5-4e0f-9c1f-1e5c03c95db1', 'Fonctions', 'Continuité', 'encadrement d''une solution'),
	('a5446ab7-20ba-4181-82e0-326f30011bdf', 'Fonctions', 'Continuité', 'fonction réciproque'),
	('76439243-1c70-4c46-a59a-837dcfff1649', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('48a87e2f-b91d-4504-a3b9-e3a8ef89611b', 'Fonctions', 'Dérivation', 'fonctions composées'),
	('1da5e8f9-16b9-4b88-9c93-b9d8767b0e68', 'Fonctions', 'Dérivation', 'opérations sur les dérivées'),
	('ba9f0b21-e31a-4530-b9fd-ffc3777c5348', 'Fonctions', 'Dérivation', 'variations et extremums'),
	('02a19b5b-7708-4d74-ae3c-04508567077a', 'Fonctions', 'Fonction exponentielle', 'équations et inéquations'),
	('37d08368-655d-4c8f-bdc6-bfef82f86737', 'Fonctions', 'Fonction exponentielle', 'équations et inéquations'),
	('038b23bb-8213-461f-bab4-92dce61bed35', 'Fonctions', 'Fonction exponentielle', 'équations et inéquations');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('fc7e86be-0bdf-4833-a30c-32dc5ef1163f', 'TCOMP-219'),
	('8abfd66e-d175-4d9f-be82-cbe538e527e5', 'TCOMP-219'),
	('1b56ba63-c89e-4ae3-81ed-61f406c670c2', 'TCOMP-230'),
	('ca26b9b6-ecea-44ef-b859-095015f86b13', 'TCOMP-234'),
	('0e73624f-0fd5-4e0f-9c1f-1e5c03c95db1', 'TCOMP-235'),
	('a5446ab7-20ba-4181-82e0-326f30011bdf', 'TCOMP-223'),
	('76439243-1c70-4c46-a59a-837dcfff1649', 'TCOMP-228'),
	('48a87e2f-b91d-4504-a3b9-e3a8ef89611b', 'TCOMP-228'),
	('1da5e8f9-16b9-4b88-9c93-b9d8767b0e68', 'TCOMP-229'),
	('ba9f0b21-e31a-4530-b9fd-ffc3777c5348', 'TCOMP-231'),
	('02a19b5b-7708-4d74-ae3c-04508567077a', 'TCOMP-237'),
	('37d08368-655d-4c8f-bdc6-bfef82f86737', 'TCOMP-237'),
	('038b23bb-8213-461f-bab4-92dce61bed35', 'TCOMP-344');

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
