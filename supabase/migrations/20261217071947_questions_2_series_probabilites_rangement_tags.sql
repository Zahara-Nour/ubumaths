-- ============================================================================
-- Lot 2_series_probabilites : nœud et tag de 7 modèle(s)
-- ============================================================================
--   f30fa7bf « Cours : le modèle probabiliste, vrai ou faux » (C1-cours-le-modele-probabiliste-vrai-ou-faux.json) → 2-497, sur « Probabilités > Expériences aléatoires > probabilité simple »
--   478b0a73 « Cours : la loi des grands nombres, vrai ou faux » (C2-cours-la-loi-des-grands-nombres-vrai-ou-faux.json) → 2-389, sur « Statistiques > Échantillonnage > fluctuation »
--   ab4176f4 « Cours : l'arbre pondéré » (C3-cours-carte-l-arbre-pondere.json) → 2-398, sur « Probabilités > Probabilités conditionnelles > arbres pondérés »
--   da536dc1 « Cours : le vocabulaire d'un test de dépistage » (C4-cours-carte-le-vocabulaire-d-un-test-de-depistage.json) → 2-400, sur « Probabilités > Probabilités conditionnelles > inversion du conditionnement »
--   f571d3a5 « Cours : sensibilité, spécificité, faux positifs » (C5-cours-sensibilite-specificite-faux-positifs.json) → 2-400, sur « Probabilités > Probabilités conditionnelles > inversion du conditionnement »
--   9e85acd7 « Méthode : d'un test de dépistage à P_T(M), par 10 000 personnes » (M1-methode-d-un-test-de-depistage-a-pt-m-par-10-000-personnes.json) → 2-400, sur « Probabilités > Probabilités conditionnelles > inversion du conditionnement »
--   6e1f606a « Problème : un test de dépistage sur 10 000 personnes » (P1-probleme-un-test-de-depistage-sur-10-000-personnes.json) → 2-400, sur « Probabilités > Probabilités conditionnelles > inversion du conditionnement »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-probabilites. État relevé en prod le 2026-12-17.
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
--   from (values ('478b0a73-a902-448f-b976-35054adcd6d8'::uuid), ('6e1f606a-7f79-4200-86d5-caa895d95589'::uuid), ('9e85acd7-52e3-4074-936e-11d0a7b8bc81'::uuid), ('ab4176f4-7728-42e9-aef3-0e201b65f7e1'::uuid), ('da536dc1-7358-4964-aea5-b85597894a8f'::uuid), ('f30fa7bf-5554-4945-92b5-894506aae50e'::uuid), ('f571d3a5-7b32-45fc-b08b-d8c4a40f3267'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('f30fa7bf-5554-4945-92b5-894506aae50e'::uuid, '2-497'),
-- 	('478b0a73-a902-448f-b976-35054adcd6d8'::uuid, '2-389'),
-- 	('ab4176f4-7728-42e9-aef3-0e201b65f7e1'::uuid, '2-398'),
-- 	('da536dc1-7358-4964-aea5-b85597894a8f'::uuid, '2-400'),
-- 	('f571d3a5-7b32-45fc-b08b-d8c4a40f3267'::uuid, '2-400'),
-- 	('9e85acd7-52e3-4074-936e-11d0a7b8bc81'::uuid, '2-400'),
-- 	('6e1f606a-7f79-4200-86d5-caa895d95589'::uuid, '2-400')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('f30fa7bf-5554-4945-92b5-894506aae50e'::uuid, 'Probabilités', 'Expériences aléatoires', 'probabilité simple'::text),
-- 	('478b0a73-a902-448f-b976-35054adcd6d8'::uuid, 'Statistiques', 'Échantillonnage', 'fluctuation'::text),
-- 	('ab4176f4-7728-42e9-aef3-0e201b65f7e1'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'arbres pondérés'::text),
-- 	('da536dc1-7358-4964-aea5-b85597894a8f'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'::text),
-- 	('f571d3a5-7b32-45fc-b08b-d8c4a40f3267'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'::text),
-- 	('9e85acd7-52e3-4074-936e-11d0a7b8bc81'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'::text),
-- 	('6e1f606a-7f79-4200-86d5-caa895d95589'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'::text)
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
	('f30fa7bf-5554-4945-92b5-894506aae50e', 'Probabilités', 'Expériences aléatoires', 'probabilité simple'),
	('478b0a73-a902-448f-b976-35054adcd6d8', 'Statistiques', 'Échantillonnage', 'fluctuation'),
	('ab4176f4-7728-42e9-aef3-0e201b65f7e1', 'Probabilités', 'Probabilités conditionnelles', 'arbres pondérés'),
	('da536dc1-7358-4964-aea5-b85597894a8f', 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'),
	('f571d3a5-7b32-45fc-b08b-d8c4a40f3267', 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'),
	('9e85acd7-52e3-4074-936e-11d0a7b8bc81', 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement'),
	('6e1f606a-7f79-4200-86d5-caa895d95589', 'Probabilités', 'Probabilités conditionnelles', 'inversion du conditionnement');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('f30fa7bf-5554-4945-92b5-894506aae50e', '2-497'),
	('478b0a73-a902-448f-b976-35054adcd6d8', '2-389'),
	('ab4176f4-7728-42e9-aef3-0e201b65f7e1', '2-398'),
	('da536dc1-7358-4964-aea5-b85597894a8f', '2-400'),
	('f571d3a5-7b32-45fc-b08b-d8c4a40f3267', '2-400'),
	('9e85acd7-52e3-4074-936e-11d0a7b8bc81', '2-400'),
	('6e1f606a-7f79-4200-86d5-caa895d95589', '2-400');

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
	if v_presents not in (0, 7) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 7', v_presents;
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
