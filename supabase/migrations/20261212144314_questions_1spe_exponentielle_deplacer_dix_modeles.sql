-- ============================================================================
-- series-1spe-exponentielle : dix modèles publiés passent de la Dérivation à la Fonction exponentielle
-- ============================================================================
-- Décision de David (2026-12-12) : l'exponentielle est vue après la dérivation ; ces modèles, qui
-- demandent de connaître l'exponentielle, appartiennent au chapitre de l'exponentielle. Aucun n'est
-- utilisé par les séries du chapitre Dérivation. Chacun change de nœud et de point (un seul tag,
-- 1re spé, avant comme après) ; l'ancien point de la Dérivation est retiré (recommandation suivie
-- par David) — chaque point retiré garde au moins deux autres modèles.
--
--   8 modèles → Fonctions > Fonction exponentielle > dérivée, point 1SPE-295 (dérivée de t ↦ e^(at))
--     2f0add65 Dériver un produit avec une exponentielle .......... opérations sur les dérivées, 1SPE-394
--     496f958d Dériver un produit de fonction affine et d'exp. .... opérations sur les dérivées, 1SPE-274
--     4c5c5839 Dériver un quotient avec une exponentielle ......... opérations sur les dérivées, 1SPE-396
--     cffdd283 Dériver une somme d'exponentielle et de polynôme ... opérations sur les dérivées, 1SPE-274
--     9a04eb9f Intervalle où f est croissante, f′ = (ax + b)eˣ .... variations et extremums,     1SPE-281
--     a86fc757 Extremum de x ↦ (x + a)eˣ .......................... variations et extremums,     1SPE-401
--     c7b5130d Sens de variation d'une exp. de paramètre k ........ variations et extremums,     1SPE-283
--     f61ddbbb Tableau de variations d'une fonction avec exp. ..... variations et extremums,     1SPE-283
--   2 modèles → Fonctions > Fonction exponentielle > courbe, point 1SPE-406 (courbe de exp)
--     15d3aaa0 Tangente à la courbe de exp en un point ............ tangente,                    1SPE-272
--     9765d776 Tangente à la courbe de exp en 0 ................... tangente,                    1SPE-272
--
-- Ni le contenu, ni le statut, ni les niveaux des modèles ne changent ; `updated_at` est PRÉSERVÉ.
-- Relevé de la prod du 2026-12-12 (MCP, lecture seule) : les dix publiés, niveaux {1_SPE}, un tag
-- chacun (celui listé ci-dessus), nœuds ci-dessus ; 1SPE-295 sur « Fonction exponentielle > dérivée »,
-- 1SPE-406 sur « Fonction exponentielle > courbe ».
--
-- Ordre imposé par les triggers des tags : l'ancien tag est retiré AVANT le déplacement
-- (question_templates_guard_point_tags refuserait un nœud incompatible avec un tag restant), le
-- nouveau posé APRÈS (question_template_points_check_rules exige un point du nœud ou de sa notion).
--
-- Présence : pas de « tout ou rien ». La base locale porte 7 des 10 modèles (copies anciennes,
-- dans l'état relevé), la pile de la CI aucun ; la prod les 10. Chaque modèle PRÉSENT doit être
-- exactement dans l'état relevé, un modèle absent est ignoré. Prouvée par
-- tests/integration/questions-1spe-exponentielle-deplacer-dix-modeles.test.ts, qui fabrique des
-- copies portant les vrais identifiants, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes (avant toute écriture) : chaque modèle présent encore publié, aux niveaux, au nœud et aux
-- tags exactement relevés. Nœuds désignés par leur chemin, points par leur code, résolus
-- STRICTEMENT. Sinon : exception, rien n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change. Question d'accès posée à David AVANT le SQL, tranchée
-- par lui le 2026-12-12 : personne ne gagne d'accès (les dix modèles sont déjà publiés, donc
-- lisibles) ; en miroir, personne ne perd de lecture : ils changent seulement de rangement.
--
-- Rollback (aucune donnée d'élève). Il remet chaque modèle sur son nœud et son point d'origine.
-- Garde : il refuse si un modèle présent n'est plus exactement sur le nœud et les tags laissés par
-- la migration. Bloc éprouvé par le test d'intégration, à jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._expo10_retour;
-- create temporary table _expo10_retour (
-- 	id uuid primary key, notion_source text not null, sous_notion_source text not null,
-- 	sous_notion_cible text not null, ancien text not null, nouveau text not null,
-- 	source uuid, cible uuid
-- );
-- insert into _expo10_retour values
-- 	('2f0add65-4ac6-4f63-87a6-fc8ba0e6bce6', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-394', '1SPE-295', null, null),
-- 	('496f958d-4733-45a2-be3c-243dc9f7dd66', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-274', '1SPE-295', null, null),
-- 	('4c5c5839-73e4-4966-b40d-9ff2f77be5ce', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-396', '1SPE-295', null, null),
-- 	('cffdd283-49ee-4292-b8ca-b6096b8b1ae2', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-274', '1SPE-295', null, null),
-- 	('9a04eb9f-18f7-413e-97b7-7ce41a899747', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-281', '1SPE-295', null, null),
-- 	('a86fc757-1639-4b22-84bd-af5abcf2b9e0', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-401', '1SPE-295', null, null),
-- 	('c7b5130d-15f7-4b80-b678-34c3c13dff40', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-283', '1SPE-295', null, null),
-- 	('f61ddbbb-d952-4b9b-9f1e-28335a508b32', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-283', '1SPE-295', null, null),
-- 	('15d3aaa0-5eef-4c08-a38c-5b5c8d5ed6e1', 'Dérivation', 'tangente', 'courbe', '1SPE-272', '1SPE-406', null, null),
-- 	('9765d776-cc70-4472-95e9-1c0d05396584', 'Dérivation', 'tangente', 'courbe', '1SPE-272', '1SPE-406', null, null);
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
--   from _expo10_retour order by id;
-- select 1 from public.question_templates where id in (select id from _expo10_retour) order by id for update;
-- update _expo10_retour x set source = ss.id, cible = sc.id
--   from public.classification_nodes b
--   join public.classification_nodes ns on ns.parent_id = b.id and ns.kind = 'notion' and ns.archived_at is null
--   join public.classification_nodes ss on ss.parent_id = ns.id and ss.kind = 'subnotion' and ss.archived_at is null
--   join public.classification_nodes nc on nc.parent_id = b.id and nc.kind = 'notion' and nc.archived_at is null
--   join public.classification_nodes sc on sc.parent_id = nc.id and sc.kind = 'subnotion' and sc.archived_at is null
--  where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
--    and ns.name = x.notion_source and ss.name = x.sous_notion_source
--    and nc.name = 'Fonction exponentielle' and sc.name = x.sous_notion_cible;
-- do $garde_retour$
-- declare v_presents integer; v_conformes integer;
-- begin
-- 	if exists (select 1 from _expo10_retour where source is null or cible is null) then
-- 		raise exception 'rollback : nœud introuvable';
-- 	end if;
-- 	select count(*) into v_presents from _expo10_retour r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _expo10_retour r
-- 	  join public.question_templates q on q.id = r.id
-- 	 where q.classification_node_id = r.cible
-- 	   and (select array_agg(p.code order by p.code)
-- 	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
-- 	         where t.template_id = r.id) = array[r.nouveau];
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback : nœud ou tags changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_retour$;
-- delete from public.question_template_points t
--  using _expo10_retour r, public.curriculum_points p
--  where t.template_id = r.id and p.id = t.point_id and p.code = r.nouveau;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set classification_node_id = r.source
--   from _expo10_retour r where q.id = r.id;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- insert into public.question_template_points (template_id, point_id)
-- select r.id, p.id
--   from _expo10_retour r
--   join public.question_templates q on q.id = r.id
--   join public.curriculum_points p on p.code = r.ancien and p.grade = '1_SPE' and p.archived_at is null;
-- drop table _expo10_retour;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris après l'étape 1, ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Les modèles, en table temporaire -------------------------------------------------------
drop table if exists pg_temp._expo10;
create temporary table _expo10 (
	id uuid primary key,
	notion_source text not null,
	sous_notion_source text not null,
	sous_notion_cible text not null,
	ancien text not null,
	nouveau text not null,
	source uuid,
	cible uuid
);
insert into _expo10 values
	('2f0add65-4ac6-4f63-87a6-fc8ba0e6bce6', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-394', '1SPE-295', null, null),
	('496f958d-4733-45a2-be3c-243dc9f7dd66', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-274', '1SPE-295', null, null),
	('4c5c5839-73e4-4966-b40d-9ff2f77be5ce', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-396', '1SPE-295', null, null),
	('cffdd283-49ee-4292-b8ca-b6096b8b1ae2', 'Dérivation', 'opérations sur les dérivées', 'dérivée', '1SPE-274', '1SPE-295', null, null),
	('9a04eb9f-18f7-413e-97b7-7ce41a899747', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-281', '1SPE-295', null, null),
	('a86fc757-1639-4b22-84bd-af5abcf2b9e0', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-401', '1SPE-295', null, null),
	('c7b5130d-15f7-4b80-b678-34c3c13dff40', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-283', '1SPE-295', null, null),
	('f61ddbbb-d952-4b9b-9f1e-28335a508b32', 'Dérivation', 'variations et extremums', 'dérivée', '1SPE-283', '1SPE-295', null, null),
	('15d3aaa0-5eef-4c08-a38c-5b5c8d5ed6e1', 'Dérivation', 'tangente', 'courbe', '1SPE-272', '1SPE-406', null, null),
	('9765d776-cc70-4472-95e9-1c0d05396584', 'Dérivation', 'tangente', 'courbe', '1SPE-272', '1SPE-406', null, null);

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), puis les lignes des modèles.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _expo10 order by id;
select 1 from public.question_templates where id in (select id from _expo10) order by id for update;

-- ---- 2. Résolution STRICTE des nœuds -----------------------------------------------------------
update _expo10 x set source = ss.id, cible = sc.id
  from public.classification_nodes b
  join public.classification_nodes ns on ns.parent_id = b.id and ns.kind = 'notion' and ns.archived_at is null
  join public.classification_nodes ss on ss.parent_id = ns.id and ss.kind = 'subnotion' and ss.archived_at is null
  join public.classification_nodes nc on nc.parent_id = b.id and nc.kind = 'notion' and nc.archived_at is null
  join public.classification_nodes sc on sc.parent_id = nc.id and sc.kind = 'subnotion' and sc.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = 'Fonctions'
   and ns.name = x.notion_source and ss.name = x.sous_notion_source
   and nc.name = 'Fonction exponentielle' and sc.name = x.sous_notion_cible;

-- ---- 3. Gardes (avant toute écriture) ----------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer; v_points integer;
begin
	if exists (select 1 from _expo10 where source is null or cible is null) then
		raise exception 'nœuds introuvables : % modèle(s)',
			(select count(*) from _expo10 where source is null or cible is null);
	end if;
	-- les deux points d'arrivée, actifs et sur leur nœud cible
	select count(distinct p.code) into v_points from public.curriculum_points p
	  join _expo10 x on x.nouveau = p.code
	 where p.grade = '1_SPE' and p.archived_at is null and p.node_id = x.cible;
	if v_points <> 2 then
		raise exception 'points d''arrivée introuvables ou déplacés : % sur 2', v_points;
	end if;

	select count(*) into v_presents from _expo10 r join public.question_templates q on q.id = r.id;
	-- publiés, {1_SPE}, sur leur nœud d'origine, avec exactement leur ancien tag
	select count(*) into v_conformes from _expo10 r
	  join public.question_templates q on q.id = r.id
	 where q.status = 'published'
	   and q.grades::text[] = array['1_SPE']
	   and q.classification_node_id = r.source
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.ancien];
	if v_conformes <> v_presents then
		raise exception 'modèle(s) changé(s) depuis le relevé (statut, niveaux, nœud ou tags) : % sur % conformes', v_conformes, v_presents;
	end if;
end $garde$;

-- ---- 4. Ancien tag retiré, nœud changé, nouveau tag posé ---------------------------------------
-- (un modèle absent n'est pas touché)
delete from public.question_template_points t
 using _expo10 r, public.curriculum_points p
 where t.template_id = r.id and p.id = t.point_id and p.code = r.ancien;

alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = r.cible
  from _expo10 r
 where q.id = r.id and q.classification_node_id = r.source;
alter table public.question_templates enable trigger update_question_templates_updated_at;

insert into public.question_template_points (template_id, point_id)
select r.id, p.id
  from _expo10 r
  join public.question_templates q on q.id = r.id
  join public.curriculum_points p on p.code = r.nouveau and p.grade = '1_SPE' and p.archived_at is null;

-- ---- 5. Vérifications ------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer;
begin
	select count(*) into v_presents from _expo10 r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _expo10 r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id = r.cible
	   and (select array_agg(p.code order by p.code)
	          from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
	         where t.template_id = r.id) = array[r.nouveau];
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : nœud ou tags % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _expo10;
