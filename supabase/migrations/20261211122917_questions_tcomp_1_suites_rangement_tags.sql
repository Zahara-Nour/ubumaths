-- ============================================================================
-- Lot tcomp-1-suites : nœud et tag de 9 modèle(s)
-- ============================================================================
--   22d00398 « Cours : limite de qⁿ, raison positive » (01-limite-de-q-puissance-n.json) → TCOMP-206, sur « Suites > Limites de suites > suites géométriques »
--   9105f61f « Cours : limite de 1 + q + … + qⁿ, raison entre 0 et 1 » (02-limite-somme-geometrique.json) → TCOMP-207, sur « Suites > Limites de suites > suites géométriques »
--   ba3ddc52 « Suite arithmético-géométrique : la reconnaître, sa limite » (03-suite-arithmetico-geometrique-limite.json) → TCOMP-208, sur « Suites > Suites arithmético-géométriques > limite »
--   37192c60 « uₙ₊₁ = f(uₙ) : construire l'escalier » (04-construire-escalier.json) → TCOMP-211, sur « Suites > Suites récurrentes > escalier »
--   bb6dedba « Démontrer la limite de 1 + q + … + qⁿ quand 0 ⩽ q < 1 » (05-demontrer-limite-somme-geometrique.json) → TCOMP-215, sur « Suites > Limites de suites > suites géométriques »
--   bd1cb5fb « Termes successifs d'une suite récurrente : lire un programme Python » (06-lire-termes-successifs-python.json) → TCOMP-217, sur « Suites > Suites récurrentes »
--   3fc4d098 « Programmer le calcul des termes d'une suite récurrente en Python » (07-programmer-termes-successifs-python.json) → TCOMP-217, sur « Suites > Suites récurrentes »
--   4c1a5c19 « Valeurs approchées de √2, ln 2 et π en Python » (08-valeurs-approchees-racine2-ln2-pi.json) → TCOMP-218, sur « Suites > Limites de suites »
--   f8b8ca36 « Passage à la limite dans une inégalité » (09-passage-a-la-limite-inegalites.json) → TCOMP-332, sur « Suites > Limites de suites > comparaison et encadrement »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-1-suites. État relevé en prod le 2026-12-11.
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
--   from (values ('22d00398-796e-4cf7-9a84-065eb509c72d'::uuid), ('37192c60-bcfc-4177-945f-a47c958ed4e7'::uuid), ('3fc4d098-ee40-47b7-84c6-55c19934952c'::uuid), ('4c1a5c19-cc93-4935-96c4-76d06092a01c'::uuid), ('9105f61f-6c17-4131-b75e-3f77a2e4e8e2'::uuid), ('ba3ddc52-0738-40c6-8a8d-11857fd157c1'::uuid), ('bb6dedba-e565-489b-8e19-d1aad5cd504a'::uuid), ('bd1cb5fb-6761-43f8-8e3b-13032160075e'::uuid), ('f8b8ca36-6b92-44f9-b988-dee01ff5f225'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('22d00398-796e-4cf7-9a84-065eb509c72d'::uuid, 'TCOMP-206'),
-- 	('9105f61f-6c17-4131-b75e-3f77a2e4e8e2'::uuid, 'TCOMP-207'),
-- 	('ba3ddc52-0738-40c6-8a8d-11857fd157c1'::uuid, 'TCOMP-208'),
-- 	('37192c60-bcfc-4177-945f-a47c958ed4e7'::uuid, 'TCOMP-211'),
-- 	('bb6dedba-e565-489b-8e19-d1aad5cd504a'::uuid, 'TCOMP-215'),
-- 	('bd1cb5fb-6761-43f8-8e3b-13032160075e'::uuid, 'TCOMP-217'),
-- 	('3fc4d098-ee40-47b7-84c6-55c19934952c'::uuid, 'TCOMP-217'),
-- 	('4c1a5c19-cc93-4935-96c4-76d06092a01c'::uuid, 'TCOMP-218'),
-- 	('f8b8ca36-6b92-44f9-b988-dee01ff5f225'::uuid, 'TCOMP-332')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('22d00398-796e-4cf7-9a84-065eb509c72d'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('9105f61f-6c17-4131-b75e-3f77a2e4e8e2'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('ba3ddc52-0738-40c6-8a8d-11857fd157c1'::uuid, 'Suites', 'Suites arithmético-géométriques', 'limite'::text),
-- 	('37192c60-bcfc-4177-945f-a47c958ed4e7'::uuid, 'Suites', 'Suites récurrentes', 'escalier'::text),
-- 	('bb6dedba-e565-489b-8e19-d1aad5cd504a'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('bd1cb5fb-6761-43f8-8e3b-13032160075e'::uuid, 'Suites', 'Suites récurrentes', null::text),
-- 	('3fc4d098-ee40-47b7-84c6-55c19934952c'::uuid, 'Suites', 'Suites récurrentes', null::text),
-- 	('4c1a5c19-cc93-4935-96c4-76d06092a01c'::uuid, 'Suites', 'Limites de suites', null::text),
-- 	('f8b8ca36-6b92-44f9-b988-dee01ff5f225'::uuid, 'Suites', 'Limites de suites', 'comparaison et encadrement'::text)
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
	('22d00398-796e-4cf7-9a84-065eb509c72d', 'Suites', 'Limites de suites', 'suites géométriques'),
	('9105f61f-6c17-4131-b75e-3f77a2e4e8e2', 'Suites', 'Limites de suites', 'suites géométriques'),
	('ba3ddc52-0738-40c6-8a8d-11857fd157c1', 'Suites', 'Suites arithmético-géométriques', 'limite'),
	('37192c60-bcfc-4177-945f-a47c958ed4e7', 'Suites', 'Suites récurrentes', 'escalier'),
	('bb6dedba-e565-489b-8e19-d1aad5cd504a', 'Suites', 'Limites de suites', 'suites géométriques'),
	('bd1cb5fb-6761-43f8-8e3b-13032160075e', 'Suites', 'Suites récurrentes', null),
	('3fc4d098-ee40-47b7-84c6-55c19934952c', 'Suites', 'Suites récurrentes', null),
	('4c1a5c19-cc93-4935-96c4-76d06092a01c', 'Suites', 'Limites de suites', null),
	('f8b8ca36-6b92-44f9-b988-dee01ff5f225', 'Suites', 'Limites de suites', 'comparaison et encadrement');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('22d00398-796e-4cf7-9a84-065eb509c72d', 'TCOMP-206'),
	('9105f61f-6c17-4131-b75e-3f77a2e4e8e2', 'TCOMP-207'),
	('ba3ddc52-0738-40c6-8a8d-11857fd157c1', 'TCOMP-208'),
	('37192c60-bcfc-4177-945f-a47c958ed4e7', 'TCOMP-211'),
	('bb6dedba-e565-489b-8e19-d1aad5cd504a', 'TCOMP-215'),
	('bd1cb5fb-6761-43f8-8e3b-13032160075e', 'TCOMP-217'),
	('3fc4d098-ee40-47b7-84c6-55c19934952c', 'TCOMP-217'),
	('4c1a5c19-cc93-4935-96c4-76d06092a01c', 'TCOMP-218'),
	('f8b8ca36-6b92-44f9-b988-dee01ff5f225', 'TCOMP-332');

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
