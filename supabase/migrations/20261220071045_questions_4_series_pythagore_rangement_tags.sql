-- ============================================================================
-- Lot 4_series_pythagore : nœud et tag de 13 modèle(s)
-- ============================================================================
--   62812376 « Cours : la racine carrée d'un nombre (carte) » (01-C1-carte-racine-carree.json) → 4-019, sur « Nombres et calculs > Racines carrées : sens et écritures > définition »
--   13d1aa29 « Cours : vrai ou faux sur la racine carrée » (02-C2-vrai-faux-racine-carree.json) → 4-019, sur « Nombres et calculs > Racines carrées : sens et écritures > définition »
--   83d9b7fb « Méthode : calculer avec une racine carrée » (03-M1-methode-racine-carree.json) → 4-019, sur « Nombres et calculs > Racines carrées : sens et écritures > définition »
--   e080b0b9 « Méthode : encadrer une racine carrée » (04-M2-methode-encadrer.json) → 4-020, sur « Nombres et calculs > Racines carrées : sens et écritures > définition »
--   df0ecc71 « Cours : le théorème de Pythagore (carte) » (05-C3-carte-pythagore.json) → 4-034, sur « Géométrie > Théorème de Pythagore > calcul de longueurs »
--   9f8e13ed « Cours : vrai ou faux sur le théorème de Pythagore » (06-C4-vrai-faux-pythagore.json) → 4-034, sur « Géométrie > Théorème de Pythagore > calcul de longueurs »
--   3c0bed71 « Méthode : quel calcul pour une longueur avec Pythagore ? » (07-M3-methode-pythagore.json) → 4-034, sur « Géométrie > Théorème de Pythagore > calcul de longueurs »
--   ca10d441 « Problème : Pythagore en situation » (08-P1-probleme-pythagore.json) → 4-034, sur « Géométrie > Théorème de Pythagore > calcul de longueurs »
--   ae75f61e « Cours : réciproque et contraposée de Pythagore (carte) » (09-C5-carte-reciproque.json) → 4-072, sur « Géométrie > Théorème de Pythagore > réciproque »
--   69b2a747 « Cours : vrai ou faux sur la réciproque de Pythagore » (10-C6-vrai-faux-reciproque.json) → 4-072, sur « Géométrie > Théorème de Pythagore > réciproque »
--   fd1146c7 « Méthode : prouver qu'un triangle est rectangle ou non » (11-M4-methode-reciproque.json) → 4-072, sur « Géométrie > Théorème de Pythagore > réciproque »
--   326ded4e « Tester si un triangle est rectangle » (12-R1-tester-un-triangle.json) → 4-072, sur « Géométrie > Théorème de Pythagore > réciproque »
--   a589c237 « Programme qui teste un triangle rectangle » (13-A1-programme-triangle.json) → 4-066, sur « Algorithmique > Variables et instructions > instructions conditionnelles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-pythagore. État relevé en prod le 2026-12-20.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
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
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('13d1aa29-20ba-4966-aa17-12b0f24828b7'::uuid), ('326ded4e-1a94-4f82-82bc-8d73b9c2f862'::uuid), ('3c0bed71-8ee1-4e33-974b-80295b49c6df'::uuid), ('62812376-ae70-4fb9-9234-9f528c8ba21b'::uuid), ('69b2a747-d251-48c9-88cc-0f2e4e10210d'::uuid), ('83d9b7fb-6515-43ce-8168-b3fca24caa29'::uuid), ('9f8e13ed-d35d-4802-a841-7bf96584fb6c'::uuid), ('a589c237-1d06-42f5-b16d-9cd7ae011922'::uuid), ('ae75f61e-1a34-4525-8133-ff383b01b9e5'::uuid), ('ca10d441-b0c6-49eb-a79f-f76f4e71c80a'::uuid), ('df0ecc71-9391-473e-be9c-bc54b9c185cb'::uuid), ('e080b0b9-485b-4749-ac21-d1aa5f7fc7be'::uuid), ('fd1146c7-9d3a-4006-8d41-48c3e418f73c'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('62812376-ae70-4fb9-9234-9f528c8ba21b'::uuid, '4-019'),
-- 	('13d1aa29-20ba-4966-aa17-12b0f24828b7'::uuid, '4-019'),
-- 	('83d9b7fb-6515-43ce-8168-b3fca24caa29'::uuid, '4-019'),
-- 	('e080b0b9-485b-4749-ac21-d1aa5f7fc7be'::uuid, '4-020'),
-- 	('df0ecc71-9391-473e-be9c-bc54b9c185cb'::uuid, '4-034'),
-- 	('9f8e13ed-d35d-4802-a841-7bf96584fb6c'::uuid, '4-034'),
-- 	('3c0bed71-8ee1-4e33-974b-80295b49c6df'::uuid, '4-034'),
-- 	('ca10d441-b0c6-49eb-a79f-f76f4e71c80a'::uuid, '4-034'),
-- 	('ae75f61e-1a34-4525-8133-ff383b01b9e5'::uuid, '4-072'),
-- 	('69b2a747-d251-48c9-88cc-0f2e4e10210d'::uuid, '4-072'),
-- 	('fd1146c7-9d3a-4006-8d41-48c3e418f73c'::uuid, '4-072'),
-- 	('326ded4e-1a94-4f82-82bc-8d73b9c2f862'::uuid, '4-072'),
-- 	('a589c237-1d06-42f5-b16d-9cd7ae011922'::uuid, '4-066')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('62812376-ae70-4fb9-9234-9f528c8ba21b'::uuid, 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'::text),
-- 	('13d1aa29-20ba-4966-aa17-12b0f24828b7'::uuid, 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'::text),
-- 	('83d9b7fb-6515-43ce-8168-b3fca24caa29'::uuid, 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'::text),
-- 	('e080b0b9-485b-4749-ac21-d1aa5f7fc7be'::uuid, 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'::text),
-- 	('df0ecc71-9391-473e-be9c-bc54b9c185cb'::uuid, 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'::text),
-- 	('9f8e13ed-d35d-4802-a841-7bf96584fb6c'::uuid, 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'::text),
-- 	('3c0bed71-8ee1-4e33-974b-80295b49c6df'::uuid, 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'::text),
-- 	('ca10d441-b0c6-49eb-a79f-f76f4e71c80a'::uuid, 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'::text),
-- 	('ae75f61e-1a34-4525-8133-ff383b01b9e5'::uuid, 'Géométrie', 'Théorème de Pythagore', 'réciproque'::text),
-- 	('69b2a747-d251-48c9-88cc-0f2e4e10210d'::uuid, 'Géométrie', 'Théorème de Pythagore', 'réciproque'::text),
-- 	('fd1146c7-9d3a-4006-8d41-48c3e418f73c'::uuid, 'Géométrie', 'Théorème de Pythagore', 'réciproque'::text),
-- 	('326ded4e-1a94-4f82-82bc-8d73b9c2f862'::uuid, 'Géométrie', 'Théorème de Pythagore', 'réciproque'::text),
-- 	('a589c237-1d06-42f5-b16d-9cd7ae011922'::uuid, 'Algorithmique', 'Variables et instructions', 'instructions conditionnelles'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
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
	('62812376-ae70-4fb9-9234-9f528c8ba21b', 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'),
	('13d1aa29-20ba-4966-aa17-12b0f24828b7', 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'),
	('83d9b7fb-6515-43ce-8168-b3fca24caa29', 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'),
	('e080b0b9-485b-4749-ac21-d1aa5f7fc7be', 'Nombres et calculs', 'Racines carrées : sens et écritures', 'définition'),
	('df0ecc71-9391-473e-be9c-bc54b9c185cb', 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'),
	('9f8e13ed-d35d-4802-a841-7bf96584fb6c', 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'),
	('3c0bed71-8ee1-4e33-974b-80295b49c6df', 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'),
	('ca10d441-b0c6-49eb-a79f-f76f4e71c80a', 'Géométrie', 'Théorème de Pythagore', 'calcul de longueurs'),
	('ae75f61e-1a34-4525-8133-ff383b01b9e5', 'Géométrie', 'Théorème de Pythagore', 'réciproque'),
	('69b2a747-d251-48c9-88cc-0f2e4e10210d', 'Géométrie', 'Théorème de Pythagore', 'réciproque'),
	('fd1146c7-9d3a-4006-8d41-48c3e418f73c', 'Géométrie', 'Théorème de Pythagore', 'réciproque'),
	('326ded4e-1a94-4f82-82bc-8d73b9c2f862', 'Géométrie', 'Théorème de Pythagore', 'réciproque'),
	('a589c237-1d06-42f5-b16d-9cd7ae011922', 'Algorithmique', 'Variables et instructions', 'instructions conditionnelles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('62812376-ae70-4fb9-9234-9f528c8ba21b', '4-019'),
	('13d1aa29-20ba-4966-aa17-12b0f24828b7', '4-019'),
	('83d9b7fb-6515-43ce-8168-b3fca24caa29', '4-019'),
	('e080b0b9-485b-4749-ac21-d1aa5f7fc7be', '4-020'),
	('df0ecc71-9391-473e-be9c-bc54b9c185cb', '4-034'),
	('9f8e13ed-d35d-4802-a841-7bf96584fb6c', '4-034'),
	('3c0bed71-8ee1-4e33-974b-80295b49c6df', '4-034'),
	('ca10d441-b0c6-49eb-a79f-f76f4e71c80a', '4-034'),
	('ae75f61e-1a34-4525-8133-ff383b01b9e5', '4-072'),
	('69b2a747-d251-48c9-88cc-0f2e4e10210d', '4-072'),
	('fd1146c7-9d3a-4006-8d41-48c3e418f73c', '4-072'),
	('326ded4e-1a94-4f82-82bc-8d73b9c2f862', '4-072'),
	('a589c237-1d06-42f5-b16d-9cd7ae011922', '4-066');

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
