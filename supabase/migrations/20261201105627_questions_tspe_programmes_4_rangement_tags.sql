-- ============================================================================
-- Lot tspe-programmes-4 : nœud et tag de 7 modèle(s)
-- ============================================================================
--   36248788 « Programmer la planche de Galton en Python » (01-galton.json) → TSPE-513, sur « Probabilités > Loi binomiale > schéma de Bernoulli »
--   5035383b « Programmer le problème de la surréservation en Python » (02-surreservation.json) → TSPE-514, sur « Probabilités > Loi binomiale > intervalle de fluctuation »
--   c1e35c06 « Programmer la simulation d'un échantillon en Python » (03-echantillon.json) → TSPE-515, sur « Probabilités > Sommes et concentration > échantillons »
--   49c9884c « Programmer la probabilité d'un écart à np en Python » (04-ecart.json) → TSPE-534, sur « Probabilités > Sommes et concentration > Bienaymé-Tchebychev »
--   198aa4d1 « Programmer la comparaison avec Bienaymé-Tchebychev en Python » (05-bienayme.json) → TSPE-624, sur « Probabilités > Sommes et concentration > Bienaymé-Tchebychev »
--   8319bfce « Programmer une marche aléatoire en Python » (06-marche.json) → TSPE-535, sur « Probabilités > Probabilités conditionnelles > épreuves indépendantes successives »
--   2575597d « Programmer les moyennes d'échantillons et leur écart type en Python » (07-moyennes.json) → TSPE-536, sur « Probabilités > Sommes et concentration > loi des grands nombres »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-programmes-4. État relevé en prod le 2026-12-01.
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
--   from (values ('198aa4d1-51d6-4ffe-ba63-fd77ec1feb15'::uuid), ('2575597d-0a7b-4c3a-bd50-21f8b27aa66b'::uuid), ('36248788-9da3-4e7a-a769-5fd56dadeb7d'::uuid), ('49c9884c-45bc-436b-8573-4f2895079ff6'::uuid), ('5035383b-bd7c-4bea-9600-eda334444f18'::uuid), ('8319bfce-9e94-425e-8de4-781cc42c68f1'::uuid), ('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('36248788-9da3-4e7a-a769-5fd56dadeb7d'::uuid, 'TSPE-513'),
-- 	('5035383b-bd7c-4bea-9600-eda334444f18'::uuid, 'TSPE-514'),
-- 	('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7'::uuid, 'TSPE-515'),
-- 	('49c9884c-45bc-436b-8573-4f2895079ff6'::uuid, 'TSPE-534'),
-- 	('198aa4d1-51d6-4ffe-ba63-fd77ec1feb15'::uuid, 'TSPE-624'),
-- 	('8319bfce-9e94-425e-8de4-781cc42c68f1'::uuid, 'TSPE-535'),
-- 	('2575597d-0a7b-4c3a-bd50-21f8b27aa66b'::uuid, 'TSPE-536')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('36248788-9da3-4e7a-a769-5fd56dadeb7d'::uuid, 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'::text),
-- 	('5035383b-bd7c-4bea-9600-eda334444f18'::uuid, 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'::text),
-- 	('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7'::uuid, 'Probabilités', 'Sommes et concentration', 'échantillons'::text),
-- 	('49c9884c-45bc-436b-8573-4f2895079ff6'::uuid, 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'::text),
-- 	('198aa4d1-51d6-4ffe-ba63-fd77ec1feb15'::uuid, 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'::text),
-- 	('8319bfce-9e94-425e-8de4-781cc42c68f1'::uuid, 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'::text),
-- 	('2575597d-0a7b-4c3a-bd50-21f8b27aa66b'::uuid, 'Probabilités', 'Sommes et concentration', 'loi des grands nombres'::text)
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
	('36248788-9da3-4e7a-a769-5fd56dadeb7d', 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'),
	('5035383b-bd7c-4bea-9600-eda334444f18', 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'),
	('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7', 'Probabilités', 'Sommes et concentration', 'échantillons'),
	('49c9884c-45bc-436b-8573-4f2895079ff6', 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'),
	('198aa4d1-51d6-4ffe-ba63-fd77ec1feb15', 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'),
	('8319bfce-9e94-425e-8de4-781cc42c68f1', 'Probabilités', 'Probabilités conditionnelles', 'épreuves indépendantes successives'),
	('2575597d-0a7b-4c3a-bd50-21f8b27aa66b', 'Probabilités', 'Sommes et concentration', 'loi des grands nombres');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('36248788-9da3-4e7a-a769-5fd56dadeb7d', 'TSPE-513'),
	('5035383b-bd7c-4bea-9600-eda334444f18', 'TSPE-514'),
	('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7', 'TSPE-515'),
	('49c9884c-45bc-436b-8573-4f2895079ff6', 'TSPE-534'),
	('198aa4d1-51d6-4ffe-ba63-fd77ec1feb15', 'TSPE-624'),
	('8319bfce-9e94-425e-8de4-781cc42c68f1', 'TSPE-535'),
	('2575597d-0a7b-4c3a-bd50-21f8b27aa66b', 'TSPE-536');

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
