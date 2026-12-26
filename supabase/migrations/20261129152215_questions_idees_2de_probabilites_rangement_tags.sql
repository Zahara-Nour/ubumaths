-- ============================================================================
-- Lot idees-2de-probabilites : nœud et tag de 3 modèle(s), niveau(x) ajouté(s) à 1 modèle(s), tag(s) ajouté(s) à 1 modèle(s)
-- ============================================================================
--   1b8ae7a8 « Loi d'un dé truqué » (idees-2de-probabilites-neufs/n1-loi-d-un-de-truque.json) → 2-499, sur « Probabilités > Expériences aléatoires > événements »
--   6ddd7dfc « Deux tirages sans remise » (idees-2de-probabilites-neufs/n2-deux-tirages-sans-remise.json) → 2-390, sur « Probabilités > Probabilités conditionnelles »
--   52796a6c « Urne numérotée : dénombrer, retrouver un effectif » (idees-2de-probabilites-neufs/n3-urne-numerotee-et-effectifs.json) → 2-500, sur « Probabilités > Expériences aléatoires > équiprobabilité »
--   247fddd1 « Évènement contraire » (idees-2de-probabilites-publies/247fddd1.json) : niveaux {4} → {4, 2}
--   247fddd1 « Évènement contraire » (idees-2de-probabilites-publies/247fddd1.json) : tags {4-079} + 2-498
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/idees-2de-probabilites-neufs, scripts/questions/idees-2de-probabilites-publies. État relevé en prod le 2026-11-29.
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
--   from (values ('1b8ae7a8-c66c-4856-b099-f945290b520c'::uuid), ('247fddd1-1467-46db-888a-0871b02617c5'::uuid), ('52796a6c-7be5-49f7-a01b-489c646db95e'::uuid), ('6ddd7dfc-891d-4173-b33e-b52049325622'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('1b8ae7a8-c66c-4856-b099-f945290b520c'::uuid, '2-499'),
-- 	('6ddd7dfc-891d-4173-b33e-b52049325622'::uuid, '2-390'),
-- 	('52796a6c-7be5-49f7-a01b-489c646db95e'::uuid, '2-500'),
-- 	('247fddd1-1467-46db-888a-0871b02617c5'::uuid, '2-498')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('1b8ae7a8-c66c-4856-b099-f945290b520c'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('6ddd7dfc-891d-4173-b33e-b52049325622'::uuid, 'Probabilités', 'Probabilités conditionnelles', null::text),
-- 	('52796a6c-7be5-49f7-a01b-489c646db95e'::uuid, 'Probabilités', 'Expériences aléatoires', 'équiprobabilité'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- update public.question_templates set grades = array['4']::text[]
--  where id = '247fddd1-1467-46db-888a-0871b02617c5' and grades = array['4', '2']::text[];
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
	('1b8ae7a8-c66c-4856-b099-f945290b520c', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('6ddd7dfc-891d-4173-b33e-b52049325622', 'Probabilités', 'Probabilités conditionnelles', null),
	('52796a6c-7be5-49f7-a01b-489c646db95e', 'Probabilités', 'Expériences aléatoires', 'équiprobabilité');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('1b8ae7a8-c66c-4856-b099-f945290b520c', '2-499'),
	('6ddd7dfc-891d-4173-b33e-b52049325622', '2-390'),
	('52796a6c-7be5-49f7-a01b-489c646db95e', '2-500');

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
	if v_presents not in (0, 3) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 3', v_presents;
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

-- ---- Niveaux ajoutés à des modèles déjà rangés ---------------------------------------
-- Garde : niveaux EXACTEMENT ceux du relevé, sinon une retouche faite depuis serait écrasée.
-- Modèle absent (base locale) : rien. Le modèle garde son nœud, son point et son statut.
select 1 from public.question_templates where id in ('247fddd1-1467-46db-888a-0871b02617c5') order by id for update;
do $niveaux$
declare v_grades text[];
begin
	select grades into v_grades from public.question_templates where id = '247fddd1-1467-46db-888a-0871b02617c5';
	if found and v_grades is distinct from array['4']::text[] then
		raise exception 'niveaux de 247fddd1 changés depuis le relevé : %', v_grades;
	end if;
end $niveaux$;
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates set grades = array['4', '2']::text[]
 where id = '247fddd1-1467-46db-888a-0871b02617c5' and grades = array['4']::text[];
alter table public.question_templates enable trigger update_question_templates_updated_at;

-- ---- Points ajoutés à des modèles déjà rangés ---------------------------------------
-- Garde : tags EXACTEMENT ceux du relevé. Modèle absent (base locale) : rien. Le trigger
-- question_template_points_rules vérifie encore, tag par tag, le nœud et « un point par programme ».
drop table if exists pg_temp._qt_ajouts;
create temporary table _qt_ajouts (
	id uuid not null,
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qt_ajouts (id, code) values
	('247fddd1-1467-46db-888a-0871b02617c5', '2-498');
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || a.id::text, 0))
  from (select distinct id from _qt_ajouts) a order by a.id;
select 1 from public.question_templates where id in (select id from _qt_ajouts) order by id for update;
update _qt_ajouts a set point_id = p.id
  from public.curriculum_points p
 where p.code = a.code and p.archived_at is null;
do $tags$
declare v_codes text[]; v_presents integer;
begin
	select count(distinct a.id) into v_presents
	  from _qt_ajouts a join public.question_templates q on q.id = a.id;
	if v_presents not in (0, 1) then
		raise exception 'modèles à taguer partiellement présents : % sur 1', v_presents;
	end if;
	if exists (select 1 from public.question_templates where id = '247fddd1-1467-46db-888a-0871b02617c5') then
		select coalesce(array_agg(p.code), '{}') into v_codes
		  from public.question_template_points q
		  join public.curriculum_points p on p.id = q.point_id
		 where q.template_id = '247fddd1-1467-46db-888a-0871b02617c5';
		if not (v_codes @> array['4-079']::text[] and v_codes <@ array['4-079']::text[]) then
			raise exception 'tags de 247fddd1 changés depuis le relevé : %', v_codes;
		end if;
	end if;
	if exists (select 1 from _qt_ajouts a join public.question_templates q on q.id = a.id
	            where a.point_id is null) then
		raise exception 'points ajoutés introuvables : %',
			(select count(*) from _qt_ajouts a join public.question_templates q on q.id = a.id
			  where a.point_id is null);
	end if;
	-- Un point d'un niveau que le modèle n'a pas (niveaux retirés depuis le relevé) : refus. Le
	-- trigger des tags ne regarde pas les niveaux. Les niveaux ajoutés plus haut comptent.
	if exists (select 1 from _qt_ajouts a
	             join public.question_templates q on q.id = a.id
	             join public.curriculum_points p on p.id = a.point_id
	            where p.grade is not null and not (p.grade = any (q.grades))) then
		raise exception 'point ajouté d''un niveau absent du modèle';
	end if;
end $tags$;
insert into public.question_template_points (template_id, point_id)
select a.id, a.point_id
  from _qt_ajouts a
  join public.question_templates q on q.id = a.id;
do $tags_check$
declare v_attendus integer; v_poses integer;
begin
	select count(*) into v_attendus from _qt_ajouts a join public.question_templates q on q.id = a.id;
	select count(*) into v_poses from _qt_ajouts a
	  join public.question_template_points q on q.template_id = a.id and q.point_id = a.point_id;
	if v_poses <> v_attendus then
		raise exception 'tags ajoutés incohérents : %/%', v_poses, v_attendus;
	end if;
end $tags_check$;
drop table _qt_ajouts;
