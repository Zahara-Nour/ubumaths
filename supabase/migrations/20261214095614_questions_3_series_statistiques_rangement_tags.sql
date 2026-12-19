-- ============================================================================
-- Lot 3-series-statistiques : nœud et tag de 12 modèle(s)
-- ============================================================================
--   2eef19dd « Cours : la médiane d'une série (carte) » (C1-cours-carte-la-mediane.json) → 3-056, sur « Statistiques > Indicateurs > médiane »
--   f9145921 « Cours : vrai ou faux sur la médiane » (C2-cours-vrai-faux-la-mediane.json) → 3-056, sur « Statistiques > Indicateurs > médiane »
--   afacba84 « Cours : les quartiles d'une série (carte) » (C3-cours-carte-les-quartiles.json) → 3-029, sur « Statistiques > Indicateurs > quartiles »
--   476e70f2 « Cours : vrai ou faux sur les quartiles » (C4-cours-vrai-faux-les-quartiles.json) → 3-029, sur « Statistiques > Indicateurs > quartiles »
--   db441365 « Cours : la boîte à moustaches (carte) » (C5-cours-carte-la-boite-a-moustaches.json) → 3-030, sur « Statistiques > Indicateurs > boîte à moustaches »
--   ed230d35 « Cours : vrai ou faux sur une boîte à moustaches » (C6-cours-vrai-faux-lire-une-boite.json) → 3-062, sur « Statistiques > Indicateurs > boîte à moustaches »
--   e647533a « Méthode : trouver la médiane d'un tableau d'effectifs, les étapes » (M1-methode-trouver-la-mediane-etapes.json) → 3-056, sur « Statistiques > Indicateurs > médiane »
--   f51430d2 « Méthode : le rang de la médiane » (M2-methode-rang-de-la-mediane.json) → 3-056, sur « Statistiques > Indicateurs > médiane »
--   fd34227a « Méthode : le rang d'un quartile » (M3-methode-rang-d-un-quartile.json) → 3-029, sur « Statistiques > Indicateurs > quartiles »
--   c2dec3b3 « Méthode : construire une boîte à moustaches, les étapes » (M4-methode-construire-une-boite-etapes.json) → 3-030, sur « Statistiques > Indicateurs > boîte à moustaches »
--   2461c13c « Problème : la note médiane de deux classes » (P1-probleme-mediane-de-deux-classes.json) → 3-056, sur « Statistiques > Indicateurs > médiane »
--   8d89ae4e « Problème : une sélection par le premier quartile » (P2-probleme-selection-par-le-premier-quartile.json) → 3-062, sur « Statistiques > Indicateurs > boîte à moustaches »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-statistiques. État relevé en prod le 2026-12-14.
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
--   from (values ('2461c13c-bf06-4cbe-9b3c-ab5b49b3033b'::uuid), ('2eef19dd-4d22-4153-840e-eb4e9949cf59'::uuid), ('476e70f2-c358-428e-9fcb-6a123588cb91'::uuid), ('8d89ae4e-f411-4e72-8b1c-7f2bb7eb95b7'::uuid), ('afacba84-9203-4a6c-99a2-aae77914dd8e'::uuid), ('c2dec3b3-1150-40fe-8b78-f598a8c1f77f'::uuid), ('db441365-b5e1-462a-b351-08688b7f34bd'::uuid), ('e647533a-93c7-4bc8-94e4-b6278dd3cd7a'::uuid), ('ed230d35-5b45-42cf-a713-d72fe6c6a23a'::uuid), ('f51430d2-e6b6-4d38-9d8f-af8638c86243'::uuid), ('f9145921-605d-4da9-af55-b2e22e753a90'::uuid), ('fd34227a-d4af-4dcb-8c35-a76efff3b3a9'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('2eef19dd-4d22-4153-840e-eb4e9949cf59'::uuid, '3-056'),
-- 	('f9145921-605d-4da9-af55-b2e22e753a90'::uuid, '3-056'),
-- 	('afacba84-9203-4a6c-99a2-aae77914dd8e'::uuid, '3-029'),
-- 	('476e70f2-c358-428e-9fcb-6a123588cb91'::uuid, '3-029'),
-- 	('db441365-b5e1-462a-b351-08688b7f34bd'::uuid, '3-030'),
-- 	('ed230d35-5b45-42cf-a713-d72fe6c6a23a'::uuid, '3-062'),
-- 	('e647533a-93c7-4bc8-94e4-b6278dd3cd7a'::uuid, '3-056'),
-- 	('f51430d2-e6b6-4d38-9d8f-af8638c86243'::uuid, '3-056'),
-- 	('fd34227a-d4af-4dcb-8c35-a76efff3b3a9'::uuid, '3-029'),
-- 	('c2dec3b3-1150-40fe-8b78-f598a8c1f77f'::uuid, '3-030'),
-- 	('2461c13c-bf06-4cbe-9b3c-ab5b49b3033b'::uuid, '3-056'),
-- 	('8d89ae4e-f411-4e72-8b1c-7f2bb7eb95b7'::uuid, '3-062')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('2eef19dd-4d22-4153-840e-eb4e9949cf59'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('f9145921-605d-4da9-af55-b2e22e753a90'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('afacba84-9203-4a6c-99a2-aae77914dd8e'::uuid, 'Statistiques', 'Indicateurs', 'quartiles'::text),
-- 	('476e70f2-c358-428e-9fcb-6a123588cb91'::uuid, 'Statistiques', 'Indicateurs', 'quartiles'::text),
-- 	('db441365-b5e1-462a-b351-08688b7f34bd'::uuid, 'Statistiques', 'Indicateurs', 'boîte à moustaches'::text),
-- 	('ed230d35-5b45-42cf-a713-d72fe6c6a23a'::uuid, 'Statistiques', 'Indicateurs', 'boîte à moustaches'::text),
-- 	('e647533a-93c7-4bc8-94e4-b6278dd3cd7a'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('f51430d2-e6b6-4d38-9d8f-af8638c86243'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('fd34227a-d4af-4dcb-8c35-a76efff3b3a9'::uuid, 'Statistiques', 'Indicateurs', 'quartiles'::text),
-- 	('c2dec3b3-1150-40fe-8b78-f598a8c1f77f'::uuid, 'Statistiques', 'Indicateurs', 'boîte à moustaches'::text),
-- 	('2461c13c-bf06-4cbe-9b3c-ab5b49b3033b'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('8d89ae4e-f411-4e72-8b1c-7f2bb7eb95b7'::uuid, 'Statistiques', 'Indicateurs', 'boîte à moustaches'::text)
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
	('2eef19dd-4d22-4153-840e-eb4e9949cf59', 'Statistiques', 'Indicateurs', 'médiane'),
	('f9145921-605d-4da9-af55-b2e22e753a90', 'Statistiques', 'Indicateurs', 'médiane'),
	('afacba84-9203-4a6c-99a2-aae77914dd8e', 'Statistiques', 'Indicateurs', 'quartiles'),
	('476e70f2-c358-428e-9fcb-6a123588cb91', 'Statistiques', 'Indicateurs', 'quartiles'),
	('db441365-b5e1-462a-b351-08688b7f34bd', 'Statistiques', 'Indicateurs', 'boîte à moustaches'),
	('ed230d35-5b45-42cf-a713-d72fe6c6a23a', 'Statistiques', 'Indicateurs', 'boîte à moustaches'),
	('e647533a-93c7-4bc8-94e4-b6278dd3cd7a', 'Statistiques', 'Indicateurs', 'médiane'),
	('f51430d2-e6b6-4d38-9d8f-af8638c86243', 'Statistiques', 'Indicateurs', 'médiane'),
	('fd34227a-d4af-4dcb-8c35-a76efff3b3a9', 'Statistiques', 'Indicateurs', 'quartiles'),
	('c2dec3b3-1150-40fe-8b78-f598a8c1f77f', 'Statistiques', 'Indicateurs', 'boîte à moustaches'),
	('2461c13c-bf06-4cbe-9b3c-ab5b49b3033b', 'Statistiques', 'Indicateurs', 'médiane'),
	('8d89ae4e-f411-4e72-8b1c-7f2bb7eb95b7', 'Statistiques', 'Indicateurs', 'boîte à moustaches');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('2eef19dd-4d22-4153-840e-eb4e9949cf59', '3-056'),
	('f9145921-605d-4da9-af55-b2e22e753a90', '3-056'),
	('afacba84-9203-4a6c-99a2-aae77914dd8e', '3-029'),
	('476e70f2-c358-428e-9fcb-6a123588cb91', '3-029'),
	('db441365-b5e1-462a-b351-08688b7f34bd', '3-030'),
	('ed230d35-5b45-42cf-a713-d72fe6c6a23a', '3-062'),
	('e647533a-93c7-4bc8-94e4-b6278dd3cd7a', '3-056'),
	('f51430d2-e6b6-4d38-9d8f-af8638c86243', '3-056'),
	('fd34227a-d4af-4dcb-8c35-a76efff3b3a9', '3-029'),
	('c2dec3b3-1150-40fe-8b78-f598a8c1f77f', '3-030'),
	('2461c13c-bf06-4cbe-9b3c-ab5b49b3033b', '3-056'),
	('8d89ae4e-f411-4e72-8b1c-7f2bb7eb95b7', '3-062');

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
	if v_presents not in (0, 12) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 12', v_presents;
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
