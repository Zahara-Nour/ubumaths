-- ============================================================================
-- Lot 2de_objectifs_tableaux_croises : nœud et tag de 10 modèle(s)
-- ============================================================================
--   1fd969a7 « Compter avec « et », « ou », « non » : cas 1 » (2de-objectifs-tableaux-croises-effectifs/O2a-ou.json) → 2-383, sur « Statistiques > Tableaux croisés > tableau croisé d'effectifs »
--   8d3261b7 « Compter avec « et », « ou », « non » : cas 2 » (2de-objectifs-tableaux-croises-effectifs/O2b-et-ne-pas.json) → 2-383, sur « Statistiques > Tableaux croisés > tableau croisé d'effectifs »
--   4605031e « Compter avec « et », « ou », « non » : cas 3 » (2de-objectifs-tableaux-croises-effectifs/O2c-ni-ni.json) → 2-383, sur « Statistiques > Tableaux croisés > tableau croisé d'effectifs »
--   679c7df6 « Compléter un tableau croisé à l'aide d'un pourcentage : cas 3 » (2de-objectifs-tableaux-croises-effectifs/O5c-effectif-du-groupe.json) → 2-487, sur « Statistiques > Tableaux croisés > tableau croisé d'effectifs »
--   4860e103 « Construire un tableau croisé à partir d'un texte : cas 1 » (2de-objectifs-tableaux-croises-effectifs/O6a-effectifs.json) → 2-386, sur « Statistiques > Tableaux croisés > tableau croisé d'effectifs »
--   bc6ef2e6 « Construire un tableau croisé à partir d'un texte : cas 2 » (2de-objectifs-tableaux-croises-effectifs/O6b-pourcentages.json) → 2-487, sur « Statistiques > Tableaux croisés > tableau croisé d'effectifs »
--   adea0f2c « Choisir la phrase qui décrit une fréquence : cas 1 » (2de-objectifs-tableaux-croises-frequences/O10a-divise-par-un-groupe.json) → 2-384, sur « Statistiques > Tableaux croisés > fréquences marginales et conditionnelles »
--   c0c6f3f0 « Choisir la phrase qui décrit une fréquence : cas 2 » (2de-objectifs-tableaux-croises-frequences/O10b-divise-par-le-total.json) → 2-485, sur « Statistiques > Tableaux croisés > fréquences marginales et conditionnelles »
--   76c85e01 « Dire par quel effectif on divise : cas 1 » (2de-objectifs-tableaux-croises-frequences/O7a-un-groupe.json) → 2-384, sur « Statistiques > Tableaux croisés > fréquences marginales et conditionnelles »
--   22dd753a « Dire par quel effectif on divise : cas 2 » (2de-objectifs-tableaux-croises-frequences/O7b-toute-la-population.json) → 2-485, sur « Statistiques > Tableaux croisés > fréquences marginales et conditionnelles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2de-objectifs-tableaux-croises-effectifs, scripts/questions/2de-objectifs-tableaux-croises-frequences. État relevé en prod le 2026-12-30.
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
--   from (values ('1fd969a7-fdb0-413e-9d7c-85e905fd3c43'::uuid), ('22dd753a-68d5-45fa-b334-02eeed064340'::uuid), ('4605031e-8120-4720-a81a-4ff296e6c79a'::uuid), ('4860e103-b2a9-4a50-ab1b-71fa356ab8b4'::uuid), ('679c7df6-21cd-4b3b-8a13-357fda37d27f'::uuid), ('76c85e01-da91-47a3-80f6-68b67e2702cc'::uuid), ('8d3261b7-1137-426b-b0e6-83e61c63f4c5'::uuid), ('adea0f2c-559f-4512-aca3-99926bc4ec75'::uuid), ('bc6ef2e6-6a40-4f65-94e4-3b325d0d2bc1'::uuid), ('c0c6f3f0-83be-428e-ae70-f1208fec90bf'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('1fd969a7-fdb0-413e-9d7c-85e905fd3c43', '22dd753a-68d5-45fa-b334-02eeed064340', '4605031e-8120-4720-a81a-4ff296e6c79a', '4860e103-b2a9-4a50-ab1b-71fa356ab8b4', '679c7df6-21cd-4b3b-8a13-357fda37d27f', '76c85e01-da91-47a3-80f6-68b67e2702cc', '8d3261b7-1137-426b-b0e6-83e61c63f4c5', 'adea0f2c-559f-4512-aca3-99926bc4ec75', 'bc6ef2e6-6a40-4f65-94e4-3b325d0d2bc1', 'c0c6f3f0-83be-428e-ae70-f1208fec90bf') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('1fd969a7-fdb0-413e-9d7c-85e905fd3c43'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text, '2-383', array['2-383']::text[]),
-- 	('8d3261b7-1137-426b-b0e6-83e61c63f4c5'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text, '2-383', array['2-383']::text[]),
-- 	('4605031e-8120-4720-a81a-4ff296e6c79a'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text, '2-383', array['2-383']::text[]),
-- 	('679c7df6-21cd-4b3b-8a13-357fda37d27f'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text, '2-487', array['2-487']::text[]),
-- 	('4860e103-b2a9-4a50-ab1b-71fa356ab8b4'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text, '2-386', array['2-386']::text[]),
-- 	('bc6ef2e6-6a40-4f65-94e4-3b325d0d2bc1'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text, '2-487', array['2-487']::text[]),
-- 	('adea0f2c-559f-4512-aca3-99926bc4ec75'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text, '2-384', array['2-384']::text[]),
-- 	('c0c6f3f0-83be-428e-ae70-f1208fec90bf'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text, '2-485', array['2-485']::text[]),
-- 	('76c85e01-da91-47a3-80f6-68b67e2702cc'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text, '2-384', array['2-384']::text[]),
-- 	('22dd753a-68d5-45fa-b334-02eeed064340'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text, '2-485', array['2-485']::text[])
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
-- 	('1fd969a7-fdb0-413e-9d7c-85e905fd3c43'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text),
-- 	('8d3261b7-1137-426b-b0e6-83e61c63f4c5'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text),
-- 	('4605031e-8120-4720-a81a-4ff296e6c79a'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text),
-- 	('679c7df6-21cd-4b3b-8a13-357fda37d27f'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text),
-- 	('4860e103-b2a9-4a50-ab1b-71fa356ab8b4'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text),
-- 	('bc6ef2e6-6a40-4f65-94e4-3b325d0d2bc1'::uuid, 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'::text),
-- 	('adea0f2c-559f-4512-aca3-99926bc4ec75'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text),
-- 	('c0c6f3f0-83be-428e-ae70-f1208fec90bf'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text),
-- 	('76c85e01-da91-47a3-80f6-68b67e2702cc'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text),
-- 	('22dd753a-68d5-45fa-b334-02eeed064340'::uuid, 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'::text)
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
	('1fd969a7-fdb0-413e-9d7c-85e905fd3c43', 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'),
	('8d3261b7-1137-426b-b0e6-83e61c63f4c5', 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'),
	('4605031e-8120-4720-a81a-4ff296e6c79a', 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'),
	('679c7df6-21cd-4b3b-8a13-357fda37d27f', 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'),
	('4860e103-b2a9-4a50-ab1b-71fa356ab8b4', 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'),
	('bc6ef2e6-6a40-4f65-94e4-3b325d0d2bc1', 'Statistiques', 'Tableaux croisés', 'tableau croisé d''effectifs'),
	('adea0f2c-559f-4512-aca3-99926bc4ec75', 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'),
	('c0c6f3f0-83be-428e-ae70-f1208fec90bf', 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'),
	('76c85e01-da91-47a3-80f6-68b67e2702cc', 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles'),
	('22dd753a-68d5-45fa-b334-02eeed064340', 'Statistiques', 'Tableaux croisés', 'fréquences marginales et conditionnelles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('1fd969a7-fdb0-413e-9d7c-85e905fd3c43', '2-383'),
	('8d3261b7-1137-426b-b0e6-83e61c63f4c5', '2-383'),
	('4605031e-8120-4720-a81a-4ff296e6c79a', '2-383'),
	('679c7df6-21cd-4b3b-8a13-357fda37d27f', '2-487'),
	('4860e103-b2a9-4a50-ab1b-71fa356ab8b4', '2-386'),
	('bc6ef2e6-6a40-4f65-94e4-3b325d0d2bc1', '2-487'),
	('adea0f2c-559f-4512-aca3-99926bc4ec75', '2-384'),
	('c0c6f3f0-83be-428e-ae70-f1208fec90bf', '2-485'),
	('76c85e01-da91-47a3-80f6-68b67e2702cc', '2-384'),
	('22dd753a-68d5-45fa-b334-02eeed064340', '2-485');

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
	if v_presents not in (0, 10) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 10', v_presents;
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
