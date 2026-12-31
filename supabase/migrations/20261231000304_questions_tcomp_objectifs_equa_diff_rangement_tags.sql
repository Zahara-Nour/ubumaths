-- ============================================================================
-- Lot tcomp-objectifs-equa-diff : nœud et tag de 13 modèle(s)
-- ============================================================================
--   1d6485d0 « Vérifier si une fonction est une primitive d'une autre : cas 1 » (tcomp-objectifs-equa-diff-primitives/O1a-primitive-produit.json) → TCOMP-246, sur « Équations différentielles > y′ = f > primitives : notion »
--   883292a1 « Vérifier si une fonction est une primitive d'une autre : cas 2 » (tcomp-objectifs-equa-diff-primitives/O1b-primitive-composee.json) → TCOMP-246, sur « Équations différentielles > y′ = f > primitives : notion »
--   1738372e « Trouver une autre primitive d'une fonction » (tcomp-objectifs-equa-diff-primitives/O2a-d-une-primitive-a-une-autre.json) → TCOMP-247, sur « Équations différentielles > y′ = f > primitives : notion »
--   f0f9a8dc « Trouver la primitive qui vérifie une condition : cas 3 » (tcomp-objectifs-equa-diff-primitives/O7a-condition-avec-exponentielle.json) → TCOMP-251, sur « Équations différentielles > y′ = f > primitives des fonctions de référence »
--   ced82ce6 « Reconnaître u′eᵘ pour trouver une primitive : cas 2 » (tcomp-objectifs-equa-diff-composees/O11a-exponentielle-d-une-autre-fonction.json) → TCOMP-350, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   089a816b « Choisir entre les formes 2uu′, u′/u et u′eᵘ : cas 1 » (tcomp-objectifs-equa-diff-composees/O8a-quelle-forme-quotient.json) → TCOMP-351, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   66c1fe21 « Choisir entre les formes 2uu′, u′/u et u′eᵘ : cas 2 » (tcomp-objectifs-equa-diff-composees/O8b-quelle-forme-produit.json) → TCOMP-252, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   28c44cba « Trouver une primitive de la forme 2uu′ : cas 1 » (tcomp-objectifs-equa-diff-composees/O9a-u-polynome.json) → TCOMP-252, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   930876e1 « Trouver une primitive de la forme 2uu′ : cas 2 » (tcomp-objectifs-equa-diff-composees/O9b-u-avec-ln-ou-exponentielle.json) → TCOMP-252, sur « Équations différentielles > y′ = f > forme (v′∘u)×u′ »
--   d4eda373 « Trouver toutes les solutions de y′ = f : cas 1 » (tcomp-objectifs-equa-diff-resoudre/O13a-y-prime-egal-f.json) → TCOMP-246, sur « Équations différentielles > y′ = f > primitives : notion »
--   35036212 « Choisir la démarche pour y′ = f, y′ = ay ou y′ = ay + b : cas 1 » (tcomp-objectifs-equa-diff-resoudre/O18a-equation-y-prime-egal-f.json) → TCOMP-246, sur « Équations différentielles > y′ = f > primitives : notion »
--   d55a20b5 « Choisir la démarche pour y′ = f, y′ = ay ou y′ = ay + b : cas 2 » (tcomp-objectifs-equa-diff-resoudre/O18b-equation-y-prime-egal-ay.json) → TCOMP-253, sur « Équations différentielles > y′ = ay »
--   4e1630ac « Choisir la démarche pour y′ = f, y′ = ay ou y′ = ay + b : cas 3 » (tcomp-objectifs-equa-diff-resoudre/O18c-equation-y-prime-egal-ay-plus-b.json) → TCOMP-248, sur « Équations différentielles > y′ = ay + b »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-objectifs-equa-diff-primitives, scripts/questions/tcomp-objectifs-equa-diff-composees, scripts/questions/tcomp-objectifs-equa-diff-resoudre. État relevé en prod le 2026-12-31.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé (et, dans les deux cas, le statut du relevé), sinon une retouche
-- faite depuis à la main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent) et rend les modèles sans nœud (gardé :
-- un modèle rangé ici puis déplacé à la main, ou qui a reçu un autre tag à la main, garde son
-- nœud ET tous ses tags), rend les niveaux
-- d'avant (gardé : seulement si les niveaux sont encore ceux posés ici). Un modèle dont le statut
-- a changé depuis (publié : les élèves le voient) n'est PAS touché : le défaire à la main. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('089a816b-faf8-4b2d-b93c-4dc2578d2a87'::uuid), ('1738372e-11d0-468d-8214-0f7aee199e2b'::uuid), ('1d6485d0-f329-4983-a02d-7d4e0e9c3abe'::uuid), ('28c44cba-bd42-4c98-9d19-2124ed8ede4c'::uuid), ('35036212-b853-4b70-8174-c12c6962b848'::uuid), ('4e1630ac-5aab-49c4-a09e-3bf443da9fdc'::uuid), ('66c1fe21-7147-47ab-aeaf-24fd4d66a362'::uuid), ('883292a1-b0f1-475e-b26b-6309fcd59b23'::uuid), ('930876e1-303a-486b-aaa8-4cc469397951'::uuid), ('ced82ce6-b150-4661-a415-55d43228e2f6'::uuid), ('d4eda373-b259-4e29-b213-c3d84060d64c'::uuid), ('d55a20b5-c3ba-445d-8f21-17c0c9dec9c9'::uuid), ('f0f9a8dc-1e97-42f3-ba2b-d6a60aa8ef1f'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('089a816b-faf8-4b2d-b93c-4dc2578d2a87', '1738372e-11d0-468d-8214-0f7aee199e2b', '1d6485d0-f329-4983-a02d-7d4e0e9c3abe', '28c44cba-bd42-4c98-9d19-2124ed8ede4c', '35036212-b853-4b70-8174-c12c6962b848', '4e1630ac-5aab-49c4-a09e-3bf443da9fdc', '66c1fe21-7147-47ab-aeaf-24fd4d66a362', '883292a1-b0f1-475e-b26b-6309fcd59b23', '930876e1-303a-486b-aaa8-4cc469397951', 'ced82ce6-b150-4661-a415-55d43228e2f6', 'd4eda373-b259-4e29-b213-c3d84060d64c', 'd55a20b5-c3ba-445d-8f21-17c0c9dec9c9', 'f0f9a8dc-1e97-42f3-ba2b-d6a60aa8ef1f') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('1d6485d0-f329-4983-a02d-7d4e0e9c3abe'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text, 'TCOMP-246', array['TCOMP-246']::text[]),
-- 	('883292a1-b0f1-475e-b26b-6309fcd59b23'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text, 'TCOMP-246', array['TCOMP-246']::text[]),
-- 	('1738372e-11d0-468d-8214-0f7aee199e2b'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text, 'TCOMP-247', array['TCOMP-247']::text[]),
-- 	('f0f9a8dc-1e97-42f3-ba2b-d6a60aa8ef1f'::uuid, 'Équations différentielles', 'y′ = f', 'primitives des fonctions de référence'::text, 'TCOMP-251', array['TCOMP-251']::text[]),
-- 	('ced82ce6-b150-4661-a415-55d43228e2f6'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text, 'TCOMP-350', array['TCOMP-350']::text[]),
-- 	('089a816b-faf8-4b2d-b93c-4dc2578d2a87'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text, 'TCOMP-351', array['TCOMP-351']::text[]),
-- 	('66c1fe21-7147-47ab-aeaf-24fd4d66a362'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text, 'TCOMP-252', array['TCOMP-252']::text[]),
-- 	('28c44cba-bd42-4c98-9d19-2124ed8ede4c'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text, 'TCOMP-252', array['TCOMP-252']::text[]),
-- 	('930876e1-303a-486b-aaa8-4cc469397951'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text, 'TCOMP-252', array['TCOMP-252']::text[]),
-- 	('d4eda373-b259-4e29-b213-c3d84060d64c'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text, 'TCOMP-246', array['TCOMP-246']::text[]),
-- 	('35036212-b853-4b70-8174-c12c6962b848'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text, 'TCOMP-246', array['TCOMP-246']::text[]),
-- 	('d55a20b5-c3ba-445d-8f21-17c0c9dec9c9'::uuid, 'Équations différentielles', 'y′ = ay', null::text, 'TCOMP-253', array['TCOMP-253']::text[]),
-- 	('4e1630ac-5aab-49c4-a09e-3bf443da9fdc'::uuid, 'Équations différentielles', 'y′ = ay + b', null::text, 'TCOMP-248', array['TCOMP-248']::text[])
--  ) as r(id, branche, notion, sous_notion, code, poses)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = 'draft'
--    and not exists (select 1 from public.question_template_points a
--                      join public.curriculum_points c on c.id = a.point_id
--                     where a.template_id = r.id and (c.code = any (r.poses)) is not true)
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('1d6485d0-f329-4983-a02d-7d4e0e9c3abe'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('883292a1-b0f1-475e-b26b-6309fcd59b23'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('1738372e-11d0-468d-8214-0f7aee199e2b'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('f0f9a8dc-1e97-42f3-ba2b-d6a60aa8ef1f'::uuid, 'Équations différentielles', 'y′ = f', 'primitives des fonctions de référence'::text),
-- 	('ced82ce6-b150-4661-a415-55d43228e2f6'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('089a816b-faf8-4b2d-b93c-4dc2578d2a87'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('66c1fe21-7147-47ab-aeaf-24fd4d66a362'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('28c44cba-bd42-4c98-9d19-2124ed8ede4c'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('930876e1-303a-486b-aaa8-4cc469397951'::uuid, 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'::text),
-- 	('d4eda373-b259-4e29-b213-c3d84060d64c'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('35036212-b853-4b70-8174-c12c6962b848'::uuid, 'Équations différentielles', 'y′ = f', 'primitives : notion'::text),
-- 	('d55a20b5-c3ba-445d-8f21-17c0c9dec9c9'::uuid, 'Équations différentielles', 'y′ = ay', null::text),
-- 	('4e1630ac-5aab-49c4-a09e-3bf443da9fdc'::uuid, 'Équations différentielles', 'y′ = ay + b', null::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.status = 'draft'
--    and not exists (select 1 from public.question_template_points a where a.template_id = t.id)
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique (TOUT ou RIEN) et qui borne `set local` et les verrous. Les verrous sont pris ligne
-- par ligne.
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
	('1d6485d0-f329-4983-a02d-7d4e0e9c3abe', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('883292a1-b0f1-475e-b26b-6309fcd59b23', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('1738372e-11d0-468d-8214-0f7aee199e2b', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('f0f9a8dc-1e97-42f3-ba2b-d6a60aa8ef1f', 'Équations différentielles', 'y′ = f', 'primitives des fonctions de référence'),
	('ced82ce6-b150-4661-a415-55d43228e2f6', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('089a816b-faf8-4b2d-b93c-4dc2578d2a87', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('66c1fe21-7147-47ab-aeaf-24fd4d66a362', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('28c44cba-bd42-4c98-9d19-2124ed8ede4c', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('930876e1-303a-486b-aaa8-4cc469397951', 'Équations différentielles', 'y′ = f', 'forme (v′∘u)×u′'),
	('d4eda373-b259-4e29-b213-c3d84060d64c', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('35036212-b853-4b70-8174-c12c6962b848', 'Équations différentielles', 'y′ = f', 'primitives : notion'),
	('d55a20b5-c3ba-445d-8f21-17c0c9dec9c9', 'Équations différentielles', 'y′ = ay', null),
	('4e1630ac-5aab-49c4-a09e-3bf443da9fdc', 'Équations différentielles', 'y′ = ay + b', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('1d6485d0-f329-4983-a02d-7d4e0e9c3abe', 'TCOMP-246'),
	('883292a1-b0f1-475e-b26b-6309fcd59b23', 'TCOMP-246'),
	('1738372e-11d0-468d-8214-0f7aee199e2b', 'TCOMP-247'),
	('f0f9a8dc-1e97-42f3-ba2b-d6a60aa8ef1f', 'TCOMP-251'),
	('ced82ce6-b150-4661-a415-55d43228e2f6', 'TCOMP-350'),
	('089a816b-faf8-4b2d-b93c-4dc2578d2a87', 'TCOMP-351'),
	('66c1fe21-7147-47ab-aeaf-24fd4d66a362', 'TCOMP-252'),
	('28c44cba-bd42-4c98-9d19-2124ed8ede4c', 'TCOMP-252'),
	('930876e1-303a-486b-aaa8-4cc469397951', 'TCOMP-252'),
	('d4eda373-b259-4e29-b213-c3d84060d64c', 'TCOMP-246'),
	('35036212-b853-4b70-8174-c12c6962b848', 'TCOMP-246'),
	('d55a20b5-c3ba-445d-8f21-17c0c9dec9c9', 'TCOMP-253'),
	('4e1630ac-5aab-49c4-a09e-3bf443da9fdc', 'TCOMP-248');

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

-- ---- 3. Gardes : présence TOUT ou RIEN, brouillon, sans nœud, sans aucun tag --------------
do $garde$
declare v_presents integer; v_publies integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 13) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 13', v_presents;
	end if;
	-- Publié entre le relevé et db:migrate : les élèves le verraient déjà, le ranger change ce
	-- qu'ils voient. Il se range alors à la main.
	select count(*) into v_publies from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status <> 'draft';
	if v_publies <> 0 then
		raise exception 'modèles plus en brouillon depuis le relevé : %', v_publies;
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
