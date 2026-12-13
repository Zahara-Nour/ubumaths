-- ============================================================================
-- Lot tcomp_binomiale : nœud et tag de 12 modèle(s)
-- ============================================================================
--   530a04b2 « Cours : la loi de Bernoulli (complémentaires) » (A1-cours-carte-loi-de-bernoulli.json) → TCOMP-286, sur « Probabilités > Loi binomiale > schéma de Bernoulli »
--   a5fd6528 « Écart type d'une loi de Bernoulli » (A2-application-ecart-type-bernoulli.json) → TCOMP-359, sur « Probabilités > Loi binomiale > schéma de Bernoulli »
--   e52215b0 « Cours : la loi uniforme sur {1, …, n} » (B1-cours-carte-loi-uniforme.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   37ae6b00 « Loi uniforme ou non ? » (B2-cours-loi-uniforme-ou-non.json) → TCOMP-285, sur « Probabilités > Autres lois > loi uniforme discrète »
--   3ec6b828 « Cours : les coefficients binomiaux et le triangle de Pascal (complémentaires) » (C1-cours-carte-coefficients-binomiaux.json) → TCOMP-288, sur « Dénombrement > Combinaisons > coefficients binomiaux »
--   2985426d « Cours : la loi binomiale B(n ; p) (complémentaires) » (D1-cours-carte-loi-binomiale.json) → TCOMP-289, sur « Probabilités > Loi binomiale »
--   50fec39e « Méthode : justifier qu'une variable suit une loi binomiale (étapes) » (D2-methode-justifier-loi-binomiale.json) → TCOMP-367, sur « Probabilités > Loi binomiale »
--   f7aa89d4 « Méthode : quel calcul pour cette probabilité binomiale ? » (D3-methode-quel-calcul-loi-binomiale.json) → TCOMP-297, sur « Probabilités > Loi binomiale > expression de la loi »
--   480b58aa « Problème : décider avec l'espérance d'une loi binomiale » (E1-probleme-decider-avec-esperance.json) → TCOMP-300, sur « Probabilités > Variables aléatoires > espérance »
--   9c6e9e04 « Méthode : un intervalle pour X avec la table des probabilités cumulées (étapes) » (F1-methode-intervalle-binomiale.json) → TCOMP-299, sur « Probabilités > Loi binomiale > intervalle de fluctuation »
--   ac0b2c8f « Problème : surréservation, stock, test d'une pièce avec une table » (F2-probleme-surreservation-test-piece.json) → TCOMP-299, sur « Probabilités > Loi binomiale > intervalle de fluctuation »
--   37737e58 « Cours : la formule de Bayes, inverser le conditionnement » (G1-cours-carte-formule-de-bayes.json) → TCOMP-302, sur « Probabilités > Probabilités conditionnelles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-series-binomiale. État relevé en prod le 2026-12-13.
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
--   from (values ('2985426d-9ee3-426d-a79e-a3f7c8889bb7'::uuid), ('37737e58-8804-42e8-af6d-9c232af33696'::uuid), ('37ae6b00-5853-4b69-8f23-7dad6f03a924'::uuid), ('3ec6b828-53b3-4b8c-a25c-fcb06ce284a5'::uuid), ('480b58aa-ac4c-4bdb-896c-bd053f0c6337'::uuid), ('50fec39e-6250-4f7c-a9a6-e5fc691bd687'::uuid), ('530a04b2-45f2-4f4b-8448-e333340e006b'::uuid), ('9c6e9e04-dcf7-45d8-bd8b-c592917b76aa'::uuid), ('a5fd6528-d325-4d65-8416-44861d3b6142'::uuid), ('ac0b2c8f-79a1-48a3-9915-997edbdfdc5f'::uuid), ('e52215b0-7d0c-4576-99b1-052669373672'::uuid), ('f7aa89d4-5796-4782-a1df-853104293678'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('530a04b2-45f2-4f4b-8448-e333340e006b'::uuid, 'TCOMP-286'),
-- 	('a5fd6528-d325-4d65-8416-44861d3b6142'::uuid, 'TCOMP-359'),
-- 	('e52215b0-7d0c-4576-99b1-052669373672'::uuid, 'TCOMP-285'),
-- 	('37ae6b00-5853-4b69-8f23-7dad6f03a924'::uuid, 'TCOMP-285'),
-- 	('3ec6b828-53b3-4b8c-a25c-fcb06ce284a5'::uuid, 'TCOMP-288'),
-- 	('2985426d-9ee3-426d-a79e-a3f7c8889bb7'::uuid, 'TCOMP-289'),
-- 	('50fec39e-6250-4f7c-a9a6-e5fc691bd687'::uuid, 'TCOMP-367'),
-- 	('f7aa89d4-5796-4782-a1df-853104293678'::uuid, 'TCOMP-297'),
-- 	('480b58aa-ac4c-4bdb-896c-bd053f0c6337'::uuid, 'TCOMP-300'),
-- 	('9c6e9e04-dcf7-45d8-bd8b-c592917b76aa'::uuid, 'TCOMP-299'),
-- 	('ac0b2c8f-79a1-48a3-9915-997edbdfdc5f'::uuid, 'TCOMP-299'),
-- 	('37737e58-8804-42e8-af6d-9c232af33696'::uuid, 'TCOMP-302')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('530a04b2-45f2-4f4b-8448-e333340e006b'::uuid, 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'::text),
-- 	('a5fd6528-d325-4d65-8416-44861d3b6142'::uuid, 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'::text),
-- 	('e52215b0-7d0c-4576-99b1-052669373672'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('37ae6b00-5853-4b69-8f23-7dad6f03a924'::uuid, 'Probabilités', 'Autres lois', 'loi uniforme discrète'::text),
-- 	('3ec6b828-53b3-4b8c-a25c-fcb06ce284a5'::uuid, 'Dénombrement', 'Combinaisons', 'coefficients binomiaux'::text),
-- 	('2985426d-9ee3-426d-a79e-a3f7c8889bb7'::uuid, 'Probabilités', 'Loi binomiale', null::text),
-- 	('50fec39e-6250-4f7c-a9a6-e5fc691bd687'::uuid, 'Probabilités', 'Loi binomiale', null::text),
-- 	('f7aa89d4-5796-4782-a1df-853104293678'::uuid, 'Probabilités', 'Loi binomiale', 'expression de la loi'::text),
-- 	('480b58aa-ac4c-4bdb-896c-bd053f0c6337'::uuid, 'Probabilités', 'Variables aléatoires', 'espérance'::text),
-- 	('9c6e9e04-dcf7-45d8-bd8b-c592917b76aa'::uuid, 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'::text),
-- 	('ac0b2c8f-79a1-48a3-9915-997edbdfdc5f'::uuid, 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'::text),
-- 	('37737e58-8804-42e8-af6d-9c232af33696'::uuid, 'Probabilités', 'Probabilités conditionnelles', null::text)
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
	('530a04b2-45f2-4f4b-8448-e333340e006b', 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'),
	('a5fd6528-d325-4d65-8416-44861d3b6142', 'Probabilités', 'Loi binomiale', 'schéma de Bernoulli'),
	('e52215b0-7d0c-4576-99b1-052669373672', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('37ae6b00-5853-4b69-8f23-7dad6f03a924', 'Probabilités', 'Autres lois', 'loi uniforme discrète'),
	('3ec6b828-53b3-4b8c-a25c-fcb06ce284a5', 'Dénombrement', 'Combinaisons', 'coefficients binomiaux'),
	('2985426d-9ee3-426d-a79e-a3f7c8889bb7', 'Probabilités', 'Loi binomiale', null),
	('50fec39e-6250-4f7c-a9a6-e5fc691bd687', 'Probabilités', 'Loi binomiale', null),
	('f7aa89d4-5796-4782-a1df-853104293678', 'Probabilités', 'Loi binomiale', 'expression de la loi'),
	('480b58aa-ac4c-4bdb-896c-bd053f0c6337', 'Probabilités', 'Variables aléatoires', 'espérance'),
	('9c6e9e04-dcf7-45d8-bd8b-c592917b76aa', 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'),
	('ac0b2c8f-79a1-48a3-9915-997edbdfdc5f', 'Probabilités', 'Loi binomiale', 'intervalle de fluctuation'),
	('37737e58-8804-42e8-af6d-9c232af33696', 'Probabilités', 'Probabilités conditionnelles', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('530a04b2-45f2-4f4b-8448-e333340e006b', 'TCOMP-286'),
	('a5fd6528-d325-4d65-8416-44861d3b6142', 'TCOMP-359'),
	('e52215b0-7d0c-4576-99b1-052669373672', 'TCOMP-285'),
	('37ae6b00-5853-4b69-8f23-7dad6f03a924', 'TCOMP-285'),
	('3ec6b828-53b3-4b8c-a25c-fcb06ce284a5', 'TCOMP-288'),
	('2985426d-9ee3-426d-a79e-a3f7c8889bb7', 'TCOMP-289'),
	('50fec39e-6250-4f7c-a9a6-e5fc691bd687', 'TCOMP-367'),
	('f7aa89d4-5796-4782-a1df-853104293678', 'TCOMP-297'),
	('480b58aa-ac4c-4bdb-896c-bd053f0c6337', 'TCOMP-300'),
	('9c6e9e04-dcf7-45d8-bd8b-c592917b76aa', 'TCOMP-299'),
	('ac0b2c8f-79a1-48a3-9915-997edbdfdc5f', 'TCOMP-299'),
	('37737e58-8804-42e8-af6d-9c232af33696', 'TCOMP-302');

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
