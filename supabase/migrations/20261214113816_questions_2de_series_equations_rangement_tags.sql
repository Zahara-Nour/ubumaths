-- ============================================================================
-- Lot 2de_series_equations : nœud et tag de 14 modèle(s), tag(s) ajouté(s) à 1 modèle(s)
-- ============================================================================
--   1474f433 « Cours : équations du premier degré » (2-series-equations/C1-cours-carte-equations-premier-degre.json) → 2-265, sur « Algèbre > Équations : premier degré > ax + b = c »
--   e7cb67d5 « Cours : inéquations du premier degré, vrai ou faux » (2-series-equations/C10-cours-vrai-faux-inequations-premier-degre.json) → 2-266, sur « Algèbre > Inéquations : premier degré > ax + b < c »
--   bb72d7d0 « Cours : équations du premier degré, vrai ou faux » (2-series-equations/C2-cours-vrai-faux-equations-premier-degre.json) → 2-265, sur « Algèbre > Équations : premier degré > ax + b = c »
--   4e9660ad « Cours : implication et équivalence » (2-series-equations/C3-cours-carte-implication-et-equivalence.json) → 2-409, sur « Logique > Implication et équivalence »
--   1a96717f « Cours : implication et équivalence, vrai ou faux » (2-series-equations/C4-cours-vrai-faux-implication-et-equivalence.json) → 2-410, sur « Logique > Implication et équivalence »
--   0d18da49 « Cours : équation produit nul et équation x² = a » (2-series-equations/C5-cours-carte-produit-nul-et-x2-egal-a.json) → 2-281, sur « Algèbre > Équations : produit et quotient > x² = a »
--   3cf9da89 « Cours : équation produit nul et équation x² = a, vrai ou faux » (2-series-equations/C6-cours-vrai-faux-produit-nul-et-x2-egal-a.json) → 2-267, sur « Algèbre > Équations : produit et quotient > produit nul »
--   d0510908 « Cours : règles de calcul sur les inégalités » (2-series-equations/C7-cours-carte-regles-inegalites.json) → 2-263, sur « Algèbre > Inégalités > règles de calcul »
--   97d09fda « Cours : règles de calcul sur les inégalités, vrai ou faux » (2-series-equations/C8-cours-vrai-faux-regles-inegalites.json) → 2-424, sur « Algèbre > Inégalités > règles de calcul »
--   1ddb8d9c « Cours : inéquations du premier degré » (2-series-equations/C9-cours-carte-inequations-premier-degre.json) → 2-280, sur « Algèbre > Inéquations : premier degré »
--   70e48e00 « Méthode : équation du premier degré, quelle première étape ? » (2-series-equations/M1-methode-equation-premiere-etape.json) → 2-279, sur « Algèbre > Équations : premier degré > ax + b = cx + d »
--   13bd1001 « Méthode : quelle équation, quelle démarche ? » (2-series-equations/M2-methode-quelle-equation-quelle-demarche.json) → 2-267, sur « Algèbre > Équations : produit et quotient > produit nul »
--   57ed76c5 « Méthode : comment encadrer une expression ? » (2-series-equations/M3-methode-comment-encadrer.json) → 2-424, sur « Algèbre > Inégalités > règles de calcul »
--   2f757541 « Méthode : inéquation du premier degré, quelle étape et quel sens ? » (2-series-equations/M4-methode-inequation-etape-et-sens.json) → 2-280, sur « Algèbre > Inéquations : premier degré »
--   911fab6d « Raisonner sans tout résoudre » (2-series-equations-ajouts/911fab6d.json) : tags {} + 2-265
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-equations, scripts/questions/2-series-equations-ajouts. État relevé en prod le 2026-12-14.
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
--   from (values ('0d18da49-17d3-4e30-8dbf-c5506bd82f2e'::uuid), ('13bd1001-788c-4244-9a94-9bde9d72c173'::uuid), ('1474f433-2eb1-447d-acd9-6f6362bcc369'::uuid), ('1a96717f-8473-4eac-8859-75d9db3289e8'::uuid), ('1ddb8d9c-6596-4c27-91b2-e69b1aab25a4'::uuid), ('2f757541-8874-473c-84ec-92abc974e92d'::uuid), ('3cf9da89-4b41-4d82-8f7c-e3f94ea7c249'::uuid), ('4e9660ad-1647-4a30-9685-c984fc8d6720'::uuid), ('57ed76c5-f865-408f-86db-6645c0637a0f'::uuid), ('70e48e00-fefa-4bfb-a9f6-dc8a0902044e'::uuid), ('911fab6d-e392-4789-a819-29666ed9c082'::uuid), ('97d09fda-64a6-4f9d-9077-784eec9ce10f'::uuid), ('bb72d7d0-302b-45ed-8cc8-4721f4abeab5'::uuid), ('d0510908-6863-436b-8007-7bd79116a66d'::uuid), ('e7cb67d5-c4a7-4337-9859-47a4b740bccf'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('1474f433-2eb1-447d-acd9-6f6362bcc369'::uuid, '2-265'),
-- 	('e7cb67d5-c4a7-4337-9859-47a4b740bccf'::uuid, '2-266'),
-- 	('bb72d7d0-302b-45ed-8cc8-4721f4abeab5'::uuid, '2-265'),
-- 	('4e9660ad-1647-4a30-9685-c984fc8d6720'::uuid, '2-409'),
-- 	('1a96717f-8473-4eac-8859-75d9db3289e8'::uuid, '2-410'),
-- 	('0d18da49-17d3-4e30-8dbf-c5506bd82f2e'::uuid, '2-281'),
-- 	('3cf9da89-4b41-4d82-8f7c-e3f94ea7c249'::uuid, '2-267'),
-- 	('d0510908-6863-436b-8007-7bd79116a66d'::uuid, '2-263'),
-- 	('97d09fda-64a6-4f9d-9077-784eec9ce10f'::uuid, '2-424'),
-- 	('1ddb8d9c-6596-4c27-91b2-e69b1aab25a4'::uuid, '2-280'),
-- 	('70e48e00-fefa-4bfb-a9f6-dc8a0902044e'::uuid, '2-279'),
-- 	('13bd1001-788c-4244-9a94-9bde9d72c173'::uuid, '2-267'),
-- 	('57ed76c5-f865-408f-86db-6645c0637a0f'::uuid, '2-424'),
-- 	('2f757541-8874-473c-84ec-92abc974e92d'::uuid, '2-280'),
-- 	('911fab6d-e392-4789-a819-29666ed9c082'::uuid, '2-265')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('1474f433-2eb1-447d-acd9-6f6362bcc369'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = c'::text),
-- 	('e7cb67d5-c4a7-4337-9859-47a4b740bccf'::uuid, 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'::text),
-- 	('bb72d7d0-302b-45ed-8cc8-4721f4abeab5'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = c'::text),
-- 	('4e9660ad-1647-4a30-9685-c984fc8d6720'::uuid, 'Logique', 'Implication et équivalence', null::text),
-- 	('1a96717f-8473-4eac-8859-75d9db3289e8'::uuid, 'Logique', 'Implication et équivalence', null::text),
-- 	('0d18da49-17d3-4e30-8dbf-c5506bd82f2e'::uuid, 'Algèbre', 'Équations : produit et quotient', 'x² = a'::text),
-- 	('3cf9da89-4b41-4d82-8f7c-e3f94ea7c249'::uuid, 'Algèbre', 'Équations : produit et quotient', 'produit nul'::text),
-- 	('d0510908-6863-436b-8007-7bd79116a66d'::uuid, 'Algèbre', 'Inégalités', 'règles de calcul'::text),
-- 	('97d09fda-64a6-4f9d-9077-784eec9ce10f'::uuid, 'Algèbre', 'Inégalités', 'règles de calcul'::text),
-- 	('1ddb8d9c-6596-4c27-91b2-e69b1aab25a4'::uuid, 'Algèbre', 'Inéquations : premier degré', null::text),
-- 	('70e48e00-fefa-4bfb-a9f6-dc8a0902044e'::uuid, 'Algèbre', 'Équations : premier degré', 'ax + b = cx + d'::text),
-- 	('13bd1001-788c-4244-9a94-9bde9d72c173'::uuid, 'Algèbre', 'Équations : produit et quotient', 'produit nul'::text),
-- 	('57ed76c5-f865-408f-86db-6645c0637a0f'::uuid, 'Algèbre', 'Inégalités', 'règles de calcul'::text),
-- 	('2f757541-8874-473c-84ec-92abc974e92d'::uuid, 'Algèbre', 'Inéquations : premier degré', null::text)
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
	('1474f433-2eb1-447d-acd9-6f6362bcc369', 'Algèbre', 'Équations : premier degré', 'ax + b = c'),
	('e7cb67d5-c4a7-4337-9859-47a4b740bccf', 'Algèbre', 'Inéquations : premier degré', 'ax + b < c'),
	('bb72d7d0-302b-45ed-8cc8-4721f4abeab5', 'Algèbre', 'Équations : premier degré', 'ax + b = c'),
	('4e9660ad-1647-4a30-9685-c984fc8d6720', 'Logique', 'Implication et équivalence', null),
	('1a96717f-8473-4eac-8859-75d9db3289e8', 'Logique', 'Implication et équivalence', null),
	('0d18da49-17d3-4e30-8dbf-c5506bd82f2e', 'Algèbre', 'Équations : produit et quotient', 'x² = a'),
	('3cf9da89-4b41-4d82-8f7c-e3f94ea7c249', 'Algèbre', 'Équations : produit et quotient', 'produit nul'),
	('d0510908-6863-436b-8007-7bd79116a66d', 'Algèbre', 'Inégalités', 'règles de calcul'),
	('97d09fda-64a6-4f9d-9077-784eec9ce10f', 'Algèbre', 'Inégalités', 'règles de calcul'),
	('1ddb8d9c-6596-4c27-91b2-e69b1aab25a4', 'Algèbre', 'Inéquations : premier degré', null),
	('70e48e00-fefa-4bfb-a9f6-dc8a0902044e', 'Algèbre', 'Équations : premier degré', 'ax + b = cx + d'),
	('13bd1001-788c-4244-9a94-9bde9d72c173', 'Algèbre', 'Équations : produit et quotient', 'produit nul'),
	('57ed76c5-f865-408f-86db-6645c0637a0f', 'Algèbre', 'Inégalités', 'règles de calcul'),
	('2f757541-8874-473c-84ec-92abc974e92d', 'Algèbre', 'Inéquations : premier degré', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('1474f433-2eb1-447d-acd9-6f6362bcc369', '2-265'),
	('e7cb67d5-c4a7-4337-9859-47a4b740bccf', '2-266'),
	('bb72d7d0-302b-45ed-8cc8-4721f4abeab5', '2-265'),
	('4e9660ad-1647-4a30-9685-c984fc8d6720', '2-409'),
	('1a96717f-8473-4eac-8859-75d9db3289e8', '2-410'),
	('0d18da49-17d3-4e30-8dbf-c5506bd82f2e', '2-281'),
	('3cf9da89-4b41-4d82-8f7c-e3f94ea7c249', '2-267'),
	('d0510908-6863-436b-8007-7bd79116a66d', '2-263'),
	('97d09fda-64a6-4f9d-9077-784eec9ce10f', '2-424'),
	('1ddb8d9c-6596-4c27-91b2-e69b1aab25a4', '2-280'),
	('70e48e00-fefa-4bfb-a9f6-dc8a0902044e', '2-279'),
	('13bd1001-788c-4244-9a94-9bde9d72c173', '2-267'),
	('57ed76c5-f865-408f-86db-6645c0637a0f', '2-424'),
	('2f757541-8874-473c-84ec-92abc974e92d', '2-280');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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
	('911fab6d-e392-4789-a819-29666ed9c082', '2-265');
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
	if exists (select 1 from public.question_templates where id = '911fab6d-e392-4789-a819-29666ed9c082') then
		select coalesce(array_agg(p.code), '{}') into v_codes
		  from public.question_template_points q
		  join public.curriculum_points p on p.id = q.point_id
		 where q.template_id = '911fab6d-e392-4789-a819-29666ed9c082';
		if not (v_codes @> array[]::text[] and v_codes <@ array[]::text[]) then
			raise exception 'tags de 911fab6d changés depuis le relevé : %', v_codes;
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
