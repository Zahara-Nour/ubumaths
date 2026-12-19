-- ============================================================================
-- Lot 4_series_translation : nœud et tag de 9 modèle(s)
-- ============================================================================
--   c3c1afa8 « Carte : la translation, faire glisser une figure » (01-C1-carte-translation.json) → 4-030, sur « Géométrie > Translations »
--   7fef154e « Cours : effet d'une translation, vrai ou faux » (02-C2-vrai-faux-effet.json) → 4-030, sur « Géométrie > Translations »
--   5cc5aa3b « Méthode : reconnaître une translation » (03-M1-methode-reconnaitre.json) → 4-030, sur « Géométrie > Translations »
--   3c8ac986 « Carte : ce que conserve une translation » (04-C3-carte-conservation.json) → 4-032, sur « Géométrie > Translations »
--   57aa8a27 « Cours : ce que conserve une translation, vrai ou faux » (05-C4-vrai-faux-conservation.json) → 4-032, sur « Géométrie > Translations »
--   115afed6 « Méthode : une longueur ou un angle par translation » (06-M2-methode-conservation.json) → 4-032, sur « Géométrie > Translations »
--   8b30506f « Angle image par une translation » (07-A1-angle-image.json) → 4-031, sur « Géométrie > Translations »
--   c06a09ce « Rayon, périmètre et aire de l'image par une translation » (08-A2-rayon-perimetre-aire.json) → 4-032, sur « Géométrie > Translations »
--   a32c8fee « Translater un tracé de la tortue » (09-T1-translater-un-trace.json) → 4-069, sur « Algorithmique > Variables et instructions »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-translation. État relevé en prod le 2026-12-19.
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
--   from (values ('115afed6-1e8d-4827-903e-a22e5f33bdfe'::uuid), ('3c8ac986-70f7-4c4b-b92c-1396a9ce8769'::uuid), ('57aa8a27-a355-46b6-9965-72a871d6e714'::uuid), ('5cc5aa3b-18a0-4ecb-8af1-31c0cd85b129'::uuid), ('7fef154e-7a78-491f-9114-02e28f203a0a'::uuid), ('8b30506f-59b5-4113-9863-879b8f18d678'::uuid), ('a32c8fee-ff8c-4f6d-a1bf-16d88067c283'::uuid), ('c06a09ce-30ed-489d-80ba-2ef973e6486f'::uuid), ('c3c1afa8-4b0d-494e-b6aa-d4f4946212cf'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('c3c1afa8-4b0d-494e-b6aa-d4f4946212cf'::uuid, '4-030'),
-- 	('7fef154e-7a78-491f-9114-02e28f203a0a'::uuid, '4-030'),
-- 	('5cc5aa3b-18a0-4ecb-8af1-31c0cd85b129'::uuid, '4-030'),
-- 	('3c8ac986-70f7-4c4b-b92c-1396a9ce8769'::uuid, '4-032'),
-- 	('57aa8a27-a355-46b6-9965-72a871d6e714'::uuid, '4-032'),
-- 	('115afed6-1e8d-4827-903e-a22e5f33bdfe'::uuid, '4-032'),
-- 	('8b30506f-59b5-4113-9863-879b8f18d678'::uuid, '4-031'),
-- 	('c06a09ce-30ed-489d-80ba-2ef973e6486f'::uuid, '4-032'),
-- 	('a32c8fee-ff8c-4f6d-a1bf-16d88067c283'::uuid, '4-069')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('c3c1afa8-4b0d-494e-b6aa-d4f4946212cf'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('7fef154e-7a78-491f-9114-02e28f203a0a'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('5cc5aa3b-18a0-4ecb-8af1-31c0cd85b129'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('3c8ac986-70f7-4c4b-b92c-1396a9ce8769'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('57aa8a27-a355-46b6-9965-72a871d6e714'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('115afed6-1e8d-4827-903e-a22e5f33bdfe'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('8b30506f-59b5-4113-9863-879b8f18d678'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('c06a09ce-30ed-489d-80ba-2ef973e6486f'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('a32c8fee-ff8c-4f6d-a1bf-16d88067c283'::uuid, 'Algorithmique', 'Variables et instructions', null::text)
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
	('c3c1afa8-4b0d-494e-b6aa-d4f4946212cf', 'Géométrie', 'Translations', null),
	('7fef154e-7a78-491f-9114-02e28f203a0a', 'Géométrie', 'Translations', null),
	('5cc5aa3b-18a0-4ecb-8af1-31c0cd85b129', 'Géométrie', 'Translations', null),
	('3c8ac986-70f7-4c4b-b92c-1396a9ce8769', 'Géométrie', 'Translations', null),
	('57aa8a27-a355-46b6-9965-72a871d6e714', 'Géométrie', 'Translations', null),
	('115afed6-1e8d-4827-903e-a22e5f33bdfe', 'Géométrie', 'Translations', null),
	('8b30506f-59b5-4113-9863-879b8f18d678', 'Géométrie', 'Translations', null),
	('c06a09ce-30ed-489d-80ba-2ef973e6486f', 'Géométrie', 'Translations', null),
	('a32c8fee-ff8c-4f6d-a1bf-16d88067c283', 'Algorithmique', 'Variables et instructions', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c3c1afa8-4b0d-494e-b6aa-d4f4946212cf', '4-030'),
	('7fef154e-7a78-491f-9114-02e28f203a0a', '4-030'),
	('5cc5aa3b-18a0-4ecb-8af1-31c0cd85b129', '4-030'),
	('3c8ac986-70f7-4c4b-b92c-1396a9ce8769', '4-032'),
	('57aa8a27-a355-46b6-9965-72a871d6e714', '4-032'),
	('115afed6-1e8d-4827-903e-a22e5f33bdfe', '4-032'),
	('8b30506f-59b5-4113-9863-879b8f18d678', '4-031'),
	('c06a09ce-30ed-489d-80ba-2ef973e6486f', '4-032'),
	('a32c8fee-ff8c-4f6d-a1bf-16d88067c283', '4-069');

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
