-- ============================================================================
-- Lot 3e-objectifs-fractions : nœud et tag de 16 modèle(s)
-- ============================================================================
--   f5a8efa6 « Critères de divisibilité par 2, 3, 5 et 9 » (3e-objectifs-fractions-premiers/O1a-cocher-criteres.json) → sans tag, sur « Arithmétique > Divisibilité > critères de divisibilité »
--   b9411e13 « Ranger des fractions positives et négatives » (3e-objectifs-fractions-simplifier/O10a-ranger-avec-negatifs.json) → sans tag, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   37b14dc2 « Écrire une fraction irréductible : cas 1 » (3e-objectifs-fractions-simplifier/O7a-petits-nombres.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   88290914 « Écrire une fraction irréductible : cas 2 » (3e-objectifs-fractions-simplifier/O7b-signes-moins.json) → 3-001, sur « Nombres et calculs > Fractions : sens et écritures > simplification »
--   d3f38a1c « Écrire deux fractions avec le plus petit dénominateur commun » (3e-objectifs-fractions-simplifier/O9a-plus-petit-denominateur-commun.json) → sans tag, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   7ecd6ebe « Multiplier des fractions : cas 1 » (3e-objectifs-fractions-calculer/O12a-signes-moins.json) → sans tag, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   5235bf8a « Multiplier des fractions : cas 2 » (3e-objectifs-fractions-calculer/O12b-entier-par-fraction.json) → sans tag, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   079a0162 « Choisir le calcul d'un problème de fractions : cas 1 » (3e-objectifs-fractions-problemes/O16a-multiplier-ou-diviser.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   dbbd2a43 « Choisir le calcul d'un problème de fractions : cas 2 » (3e-objectifs-fractions-problemes/O16b-reste-ou-part-du-reste.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   996c8feb « Calculer une fraction d'une quantité ou d'une fraction : cas 1 » (3e-objectifs-fractions-problemes/O17a-d-une-quantite.json) → 3-003, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   c542e485 « Calculer une fraction d'une quantité ou d'une fraction : cas 2 » (3e-objectifs-fractions-problemes/O17b-d-une-fraction.json) → 3-003, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   0ba0fb3e « Retrouver une quantité quand on en connaît une fraction : cas 1 » (3e-objectifs-fractions-problemes/O20a-partie-connue.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   19f6f84c « Retrouver une quantité quand on en connaît une fraction : cas 2 » (3e-objectifs-fractions-problemes/O20b-reste-connu.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   74478dca « Méthode : les étapes pour retrouver une quantité » (3e-objectifs-fractions-problemes/O20c-etapes.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   01f5f300 « Trouver combien de parts on peut faire » (3e-objectifs-fractions-problemes/O21a-nombre-de-parts.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   91523a16 « Écrire la division qui donne le nombre de parts » (3e-objectifs-fractions-problemes/O21b-ecrire-la-division.json) → 3-003, sur « Nombres et calculs > Fractions : calculs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3e-objectifs-fractions-premiers, scripts/questions/3e-objectifs-fractions-simplifier, scripts/questions/3e-objectifs-fractions-calculer, scripts/questions/3e-objectifs-fractions-problemes. État relevé en prod le 2026-12-31.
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
--   from (values ('01f5f300-149a-465e-bb0b-671d00b69125'::uuid), ('079a0162-421f-470a-be62-882a161df6b5'::uuid), ('0ba0fb3e-bfac-48ab-8663-52c25c4f0a91'::uuid), ('19f6f84c-acae-450d-8394-e96a04b565d6'::uuid), ('37b14dc2-d110-430b-96e0-c1e7f8e637df'::uuid), ('5235bf8a-8914-4916-8477-681dce3926d6'::uuid), ('74478dca-391f-4283-bb96-87ad30a3fd12'::uuid), ('7ecd6ebe-6638-4847-a270-6c6928b9ee0b'::uuid), ('88290914-f587-402a-a9a8-37d229422fb1'::uuid), ('91523a16-becf-429e-a638-792b350aa25a'::uuid), ('996c8feb-4679-4097-abbb-a171aff23013'::uuid), ('b9411e13-7805-43ef-bba0-869a90daabb2'::uuid), ('c542e485-6068-4e89-abe5-17128b0a3df7'::uuid), ('d3f38a1c-5253-4c67-9276-e3d9e2bed87d'::uuid), ('dbbd2a43-7409-4f97-bbc6-b3e1ef9309d9'::uuid), ('f5a8efa6-7531-4786-b4e8-9854d176e364'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('01f5f300-149a-465e-bb0b-671d00b69125', '079a0162-421f-470a-be62-882a161df6b5', '0ba0fb3e-bfac-48ab-8663-52c25c4f0a91', '19f6f84c-acae-450d-8394-e96a04b565d6', '37b14dc2-d110-430b-96e0-c1e7f8e637df', '5235bf8a-8914-4916-8477-681dce3926d6', '74478dca-391f-4283-bb96-87ad30a3fd12', '7ecd6ebe-6638-4847-a270-6c6928b9ee0b', '88290914-f587-402a-a9a8-37d229422fb1', '91523a16-becf-429e-a638-792b350aa25a', '996c8feb-4679-4097-abbb-a171aff23013', 'b9411e13-7805-43ef-bba0-869a90daabb2', 'c542e485-6068-4e89-abe5-17128b0a3df7', 'd3f38a1c-5253-4c67-9276-e3d9e2bed87d', 'dbbd2a43-7409-4f97-bbc6-b3e1ef9309d9', 'f5a8efa6-7531-4786-b4e8-9854d176e364') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('37b14dc2-d110-430b-96e0-c1e7f8e637df'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text, '3-001', array['3-001']::text[]),
-- 	('88290914-f587-402a-a9a8-37d229422fb1'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text, '3-001', array['3-001']::text[]),
-- 	('079a0162-421f-470a-be62-882a161df6b5'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[]),
-- 	('dbbd2a43-7409-4f97-bbc6-b3e1ef9309d9'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[]),
-- 	('996c8feb-4679-4097-abbb-a171aff23013'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text, '3-003', array['3-003']::text[]),
-- 	('c542e485-6068-4e89-abe5-17128b0a3df7'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text, '3-003', array['3-003']::text[]),
-- 	('0ba0fb3e-bfac-48ab-8663-52c25c4f0a91'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[]),
-- 	('19f6f84c-acae-450d-8394-e96a04b565d6'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[]),
-- 	('74478dca-391f-4283-bb96-87ad30a3fd12'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[]),
-- 	('01f5f300-149a-465e-bb0b-671d00b69125'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[]),
-- 	('91523a16-becf-429e-a638-792b350aa25a'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text, '3-003', array['3-003']::text[])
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
-- 	('f5a8efa6-7531-4786-b4e8-9854d176e364'::uuid, 'Arithmétique', 'Divisibilité', 'critères de divisibilité'::text),
-- 	('b9411e13-7805-43ef-bba0-869a90daabb2'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('37b14dc2-d110-430b-96e0-c1e7f8e637df'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('88290914-f587-402a-a9a8-37d229422fb1'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'::text),
-- 	('d3f38a1c-5253-4c67-9276-e3d9e2bed87d'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('7ecd6ebe-6638-4847-a270-6c6928b9ee0b'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('5235bf8a-8914-4916-8477-681dce3926d6'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('079a0162-421f-470a-be62-882a161df6b5'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('dbbd2a43-7409-4f97-bbc6-b3e1ef9309d9'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('996c8feb-4679-4097-abbb-a171aff23013'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('c542e485-6068-4e89-abe5-17128b0a3df7'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('0ba0fb3e-bfac-48ab-8663-52c25c4f0a91'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('19f6f84c-acae-450d-8394-e96a04b565d6'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('74478dca-391f-4283-bb96-87ad30a3fd12'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('01f5f300-149a-465e-bb0b-671d00b69125'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text),
-- 	('91523a16-becf-429e-a638-792b350aa25a'::uuid, 'Nombres et calculs', 'Fractions : calculs', null::text)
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
	('f5a8efa6-7531-4786-b4e8-9854d176e364', 'Arithmétique', 'Divisibilité', 'critères de divisibilité'),
	('b9411e13-7805-43ef-bba0-869a90daabb2', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('37b14dc2-d110-430b-96e0-c1e7f8e637df', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('88290914-f587-402a-a9a8-37d229422fb1', 'Nombres et calculs', 'Fractions : sens et écritures', 'simplification'),
	('d3f38a1c-5253-4c67-9276-e3d9e2bed87d', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('7ecd6ebe-6638-4847-a270-6c6928b9ee0b', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('5235bf8a-8914-4916-8477-681dce3926d6', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('079a0162-421f-470a-be62-882a161df6b5', 'Nombres et calculs', 'Fractions : calculs', null),
	('dbbd2a43-7409-4f97-bbc6-b3e1ef9309d9', 'Nombres et calculs', 'Fractions : calculs', null),
	('996c8feb-4679-4097-abbb-a171aff23013', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('c542e485-6068-4e89-abe5-17128b0a3df7', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('0ba0fb3e-bfac-48ab-8663-52c25c4f0a91', 'Nombres et calculs', 'Fractions : calculs', null),
	('19f6f84c-acae-450d-8394-e96a04b565d6', 'Nombres et calculs', 'Fractions : calculs', null),
	('74478dca-391f-4283-bb96-87ad30a3fd12', 'Nombres et calculs', 'Fractions : calculs', null),
	('01f5f300-149a-465e-bb0b-671d00b69125', 'Nombres et calculs', 'Fractions : calculs', null),
	('91523a16-becf-429e-a638-792b350aa25a', 'Nombres et calculs', 'Fractions : calculs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('37b14dc2-d110-430b-96e0-c1e7f8e637df', '3-001'),
	('88290914-f587-402a-a9a8-37d229422fb1', '3-001'),
	('079a0162-421f-470a-be62-882a161df6b5', '3-003'),
	('dbbd2a43-7409-4f97-bbc6-b3e1ef9309d9', '3-003'),
	('996c8feb-4679-4097-abbb-a171aff23013', '3-003'),
	('c542e485-6068-4e89-abe5-17128b0a3df7', '3-003'),
	('0ba0fb3e-bfac-48ab-8663-52c25c4f0a91', '3-003'),
	('19f6f84c-acae-450d-8394-e96a04b565d6', '3-003'),
	('74478dca-391f-4283-bb96-87ad30a3fd12', '3-003'),
	('01f5f300-149a-465e-bb0b-671d00b69125', '3-003'),
	('91523a16-becf-429e-a638-792b350aa25a', '3-003');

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
	if v_presents not in (0, 16) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 16', v_presents;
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
