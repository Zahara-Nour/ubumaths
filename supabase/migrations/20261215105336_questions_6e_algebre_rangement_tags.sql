-- ============================================================================
-- Lot 6e_algebre : nœud et tag de 17 modèle(s)
-- ============================================================================
--   6b7b6ba8 « Cours : le schéma en barres » (a-C1-cours-carte-schema-en-barres.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   c676a306 « Cours : vrai ou faux sur le schéma en barres » (a-C2-cours-vrai-faux-schema-en-barres.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   c77e086b « Méthode : combien de parts égales dans un schéma en barres ? » (a-M1-methode-combien-de-parts-egales.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   1dc99013 « Méthode : des objets identiques et un objet en plus, par quoi commencer ? » (a-M2-methode-objets-identiques-et-un-en-plus.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   a3cb675d « Méthode : une somme et un écart, par quoi commencer ? » (a-M3-methode-somme-et-ecart.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   52af750c « Méthode : trois primes et leurs écarts, par quoi commencer ? » (a-M4-methode-trois-primes.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   c69c5a4b « Méthode : deux nombres inconnus, par quoi commencer ? » (a-M5-methode-deux-nombres-inconnus.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   fd24a1ef « Problème : la veste et le pantalon » (a-P1-probleme-veste-et-pantalon.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   412ba446 « Problème : l'album et le livre » (a-P2-probleme-album-et-livre.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   fa26eddb « Problème : un partage de billes en trois » (a-P3-probleme-partage-de-billes-en-trois.json) → 6-142, sur « Algèbre > Premiers pas algébriques > nombre inconnu »
--   5a9211c9 « Cours : le motif évolutif » (b-C3-cours-carte-motif-evolutif.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   75da45f3 « Cours : vrai ou faux sur le motif évolutif » (b-C4-cours-vrai-faux-motif-evolutif.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   a2997652 « Méthode : combien d'ajouts jusqu'à l'étape n ? » (b-M6-methode-combien-d-ajouts.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   11df6ca6 « Méthode : à quelle étape le motif compte-t-il N éléments ? » (b-M7-methode-quelle-etape.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   c48a6695 « Méthode : la forme n° R d'un motif répétitif » (b-M8-methode-forme-motif-repetitif.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   06627065 « Problème : les maisons d'allumettes » (b-P4-probleme-maisons-d-allumettes.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   a746c8b7 « Problème : les tables accolées » (b-P5-probleme-tables-accolees.json) → 6-143, sur « Algèbre > Premiers pas algébriques > suites de motifs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-algebre. État relevé en prod le 2026-12-15.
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
--   from (values ('06627065-5d8c-412e-8322-7712defa6001'::uuid), ('11df6ca6-30c3-4d62-98a2-1b6f0bf015ed'::uuid), ('1dc99013-2289-4a0c-85d2-0eff08943254'::uuid), ('412ba446-b774-47c1-a2b2-95b33d082d01'::uuid), ('52af750c-76bd-48b8-a53f-456686ba12e7'::uuid), ('5a9211c9-520a-45e6-8723-b5becbf090ee'::uuid), ('6b7b6ba8-0ce0-45ab-a3b3-f58d1cfece7f'::uuid), ('75da45f3-99b2-4432-94cf-d97180eb3087'::uuid), ('a2997652-6f0e-40c6-893f-640194659856'::uuid), ('a3cb675d-edda-42e0-92a9-27699bc300ec'::uuid), ('a746c8b7-9af8-4974-8bea-a81ad57df415'::uuid), ('c48a6695-461a-4da1-bd3f-b27fd8e3bc7d'::uuid), ('c676a306-88e9-4393-a951-30b66d370fab'::uuid), ('c69c5a4b-b504-45ce-8170-546f55d27caf'::uuid), ('c77e086b-76d4-435d-8992-07d8d4003a30'::uuid), ('fa26eddb-fb38-4350-8105-3e7af2894087'::uuid), ('fd24a1ef-5173-4c14-a24b-b00a26b2f4c8'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('6b7b6ba8-0ce0-45ab-a3b3-f58d1cfece7f'::uuid, '6-142'),
-- 	('c676a306-88e9-4393-a951-30b66d370fab'::uuid, '6-142'),
-- 	('c77e086b-76d4-435d-8992-07d8d4003a30'::uuid, '6-142'),
-- 	('1dc99013-2289-4a0c-85d2-0eff08943254'::uuid, '6-142'),
-- 	('a3cb675d-edda-42e0-92a9-27699bc300ec'::uuid, '6-142'),
-- 	('52af750c-76bd-48b8-a53f-456686ba12e7'::uuid, '6-142'),
-- 	('c69c5a4b-b504-45ce-8170-546f55d27caf'::uuid, '6-142'),
-- 	('fd24a1ef-5173-4c14-a24b-b00a26b2f4c8'::uuid, '6-142'),
-- 	('412ba446-b774-47c1-a2b2-95b33d082d01'::uuid, '6-142'),
-- 	('fa26eddb-fb38-4350-8105-3e7af2894087'::uuid, '6-142'),
-- 	('5a9211c9-520a-45e6-8723-b5becbf090ee'::uuid, '6-143'),
-- 	('75da45f3-99b2-4432-94cf-d97180eb3087'::uuid, '6-143'),
-- 	('a2997652-6f0e-40c6-893f-640194659856'::uuid, '6-143'),
-- 	('11df6ca6-30c3-4d62-98a2-1b6f0bf015ed'::uuid, '6-143'),
-- 	('c48a6695-461a-4da1-bd3f-b27fd8e3bc7d'::uuid, '6-143'),
-- 	('06627065-5d8c-412e-8322-7712defa6001'::uuid, '6-143'),
-- 	('a746c8b7-9af8-4974-8bea-a81ad57df415'::uuid, '6-143')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('6b7b6ba8-0ce0-45ab-a3b3-f58d1cfece7f'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('c676a306-88e9-4393-a951-30b66d370fab'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('c77e086b-76d4-435d-8992-07d8d4003a30'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('1dc99013-2289-4a0c-85d2-0eff08943254'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('a3cb675d-edda-42e0-92a9-27699bc300ec'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('52af750c-76bd-48b8-a53f-456686ba12e7'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('c69c5a4b-b504-45ce-8170-546f55d27caf'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('fd24a1ef-5173-4c14-a24b-b00a26b2f4c8'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('412ba446-b774-47c1-a2b2-95b33d082d01'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('fa26eddb-fb38-4350-8105-3e7af2894087'::uuid, 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'::text),
-- 	('5a9211c9-520a-45e6-8723-b5becbf090ee'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text),
-- 	('75da45f3-99b2-4432-94cf-d97180eb3087'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text),
-- 	('a2997652-6f0e-40c6-893f-640194659856'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text),
-- 	('11df6ca6-30c3-4d62-98a2-1b6f0bf015ed'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text),
-- 	('c48a6695-461a-4da1-bd3f-b27fd8e3bc7d'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text),
-- 	('06627065-5d8c-412e-8322-7712defa6001'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text),
-- 	('a746c8b7-9af8-4974-8bea-a81ad57df415'::uuid, 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'::text)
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
	('6b7b6ba8-0ce0-45ab-a3b3-f58d1cfece7f', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('c676a306-88e9-4393-a951-30b66d370fab', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('c77e086b-76d4-435d-8992-07d8d4003a30', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('1dc99013-2289-4a0c-85d2-0eff08943254', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('a3cb675d-edda-42e0-92a9-27699bc300ec', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('52af750c-76bd-48b8-a53f-456686ba12e7', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('c69c5a4b-b504-45ce-8170-546f55d27caf', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('fd24a1ef-5173-4c14-a24b-b00a26b2f4c8', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('412ba446-b774-47c1-a2b2-95b33d082d01', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('fa26eddb-fb38-4350-8105-3e7af2894087', 'Algèbre', 'Premiers pas algébriques', 'nombre inconnu'),
	('5a9211c9-520a-45e6-8723-b5becbf090ee', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'),
	('75da45f3-99b2-4432-94cf-d97180eb3087', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'),
	('a2997652-6f0e-40c6-893f-640194659856', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'),
	('11df6ca6-30c3-4d62-98a2-1b6f0bf015ed', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'),
	('c48a6695-461a-4da1-bd3f-b27fd8e3bc7d', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'),
	('06627065-5d8c-412e-8322-7712defa6001', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs'),
	('a746c8b7-9af8-4974-8bea-a81ad57df415', 'Algèbre', 'Premiers pas algébriques', 'suites de motifs');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('6b7b6ba8-0ce0-45ab-a3b3-f58d1cfece7f', '6-142'),
	('c676a306-88e9-4393-a951-30b66d370fab', '6-142'),
	('c77e086b-76d4-435d-8992-07d8d4003a30', '6-142'),
	('1dc99013-2289-4a0c-85d2-0eff08943254', '6-142'),
	('a3cb675d-edda-42e0-92a9-27699bc300ec', '6-142'),
	('52af750c-76bd-48b8-a53f-456686ba12e7', '6-142'),
	('c69c5a4b-b504-45ce-8170-546f55d27caf', '6-142'),
	('fd24a1ef-5173-4c14-a24b-b00a26b2f4c8', '6-142'),
	('412ba446-b774-47c1-a2b2-95b33d082d01', '6-142'),
	('fa26eddb-fb38-4350-8105-3e7af2894087', '6-142'),
	('5a9211c9-520a-45e6-8723-b5becbf090ee', '6-143'),
	('75da45f3-99b2-4432-94cf-d97180eb3087', '6-143'),
	('a2997652-6f0e-40c6-893f-640194659856', '6-143'),
	('11df6ca6-30c3-4d62-98a2-1b6f0bf015ed', '6-143'),
	('c48a6695-461a-4da1-bd3f-b27fd8e3bc7d', '6-143'),
	('06627065-5d8c-412e-8322-7712defa6001', '6-143'),
	('a746c8b7-9af8-4974-8bea-a81ad57df415', '6-143');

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
	if v_presents not in (0, 17) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 17', v_presents;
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
