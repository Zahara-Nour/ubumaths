-- ============================================================================
-- Lot 3_series_racine_carree : nœud et tag de 13 modèle(s)
-- ============================================================================
--   c86cc8ab « Valeurs approchées des solutions de x² = a sur la courbe » (A1-valeurs-approchees-solutions-x2-sur-la-courbe.json) → 3-053, sur « Fonctions > Fonction carré > x² = k, x² < k »
--   0e696da4 « Approcher une racine carrée par balayage » (ALG1-approcher-racine-carree-par-balayage.json) → 3-049, sur « Algorithmique > Boucles > boucle non bornée »
--   ee0bb30c « Balayage : la condition d'arrêt de la boucle » (ALG2-balayage-condition-d-arret.json) → 3-049, sur « Algorithmique > Boucles > boucle non bornée »
--   1e08c2d2 « Carte : l'équation x² = a » (C1-cours-carte-equation-x2-egal-a.json) → 3-008, sur « Algèbre > Équations : produit et quotient > x² = a »
--   88362fd6 « Cours : vrai ou faux sur l'équation x² = a » (C2-cours-vrai-faux-equation-x2-egal-a.json) → 3-008, sur « Algèbre > Équations : produit et quotient > x² = a »
--   f60a19d4 « Cours : combien de solutions pour x² = a ? » (C3-cours-combien-de-solutions-x2-egal-a.json) → 3-008, sur « Algèbre > Équations : produit et quotient > x² = a »
--   53a974d3 « Carte : la fonction carré » (C4-cours-carte-fonction-carre.json) → 3-046, sur « Fonctions > Fonction carré > définition et courbe »
--   30483b6a « Cours : la fonction carré en 3e, vrai ou faux » (C5-cours-vrai-faux-fonction-carre.json) → 3-046, sur « Fonctions > Fonction carré > définition et courbe »
--   f398f591 « Méthode : par quoi commencer pour résoudre une équation avec x² ? » (M1-methode-par-quoi-commencer-x2.json) → 3-008, sur « Algèbre > Équations : produit et quotient > x² = a »
--   3ba04fe9 « Méthode : les étapes pour résoudre une équation avec x² » (M2-methode-ranger-resoudre-equation-x2.json) → 3-008, sur « Algèbre > Équations : produit et quotient > x² = a »
--   ec7a6b9d « Méthode : quel calcul donne la longueur ? » (M3-methode-quel-calcul-donne-la-longueur.json) → 3-009, sur « Nombres et calculs > Racines carrées : calculs > techniques de calcul »
--   ed48ea34 « Méthode : résoudre x² = a avec la courbe » (M4-methode-resoudre-x2-avec-la-courbe.json) → 3-053, sur « Fonctions > Fonction carré > x² = k, x² < k »
--   88052bb9 « Problème : la chute d'un objet et le périmètre d'un carré » (P1-probleme-chute-et-perimetre-carre.json) → 3-009, sur « Nombres et calculs > Racines carrées : calculs > techniques de calcul »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-racine-carree. État relevé en prod le 2026-12-15.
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
--   from (values ('0e696da4-eb55-4a3a-9df2-84a853c59525'::uuid), ('1e08c2d2-5402-460d-b8ed-b94f54c9ec6d'::uuid), ('30483b6a-6df4-4c0f-a676-78ff02e71490'::uuid), ('3ba04fe9-6ebc-46fa-ba20-96254d15d742'::uuid), ('53a974d3-4072-4625-866b-c70e5d2a47cb'::uuid), ('88052bb9-4f38-475a-9bb6-9096a025d05c'::uuid), ('88362fd6-d88c-4632-8c2a-d92a26fde302'::uuid), ('c86cc8ab-5598-4623-88c2-7b29bb7afc58'::uuid), ('ec7a6b9d-7d6b-4b98-9e44-e1fb02f82e7e'::uuid), ('ed48ea34-ea47-4292-a4d8-6ab31dd70676'::uuid), ('ee0bb30c-5d44-4edb-9c64-6244751b0976'::uuid), ('f398f591-9919-473e-bf25-01055a6b6138'::uuid), ('f60a19d4-298c-4a78-847d-8506c4d9612e'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('c86cc8ab-5598-4623-88c2-7b29bb7afc58'::uuid, '3-053'),
-- 	('0e696da4-eb55-4a3a-9df2-84a853c59525'::uuid, '3-049'),
-- 	('ee0bb30c-5d44-4edb-9c64-6244751b0976'::uuid, '3-049'),
-- 	('1e08c2d2-5402-460d-b8ed-b94f54c9ec6d'::uuid, '3-008'),
-- 	('88362fd6-d88c-4632-8c2a-d92a26fde302'::uuid, '3-008'),
-- 	('f60a19d4-298c-4a78-847d-8506c4d9612e'::uuid, '3-008'),
-- 	('53a974d3-4072-4625-866b-c70e5d2a47cb'::uuid, '3-046'),
-- 	('30483b6a-6df4-4c0f-a676-78ff02e71490'::uuid, '3-046'),
-- 	('f398f591-9919-473e-bf25-01055a6b6138'::uuid, '3-008'),
-- 	('3ba04fe9-6ebc-46fa-ba20-96254d15d742'::uuid, '3-008'),
-- 	('ec7a6b9d-7d6b-4b98-9e44-e1fb02f82e7e'::uuid, '3-009'),
-- 	('ed48ea34-ea47-4292-a4d8-6ab31dd70676'::uuid, '3-053'),
-- 	('88052bb9-4f38-475a-9bb6-9096a025d05c'::uuid, '3-009')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('c86cc8ab-5598-4623-88c2-7b29bb7afc58'::uuid, 'Fonctions', 'Fonction carré', 'x² = k, x² < k'::text),
-- 	('0e696da4-eb55-4a3a-9df2-84a853c59525'::uuid, 'Algorithmique', 'Boucles', 'boucle non bornée'::text),
-- 	('ee0bb30c-5d44-4edb-9c64-6244751b0976'::uuid, 'Algorithmique', 'Boucles', 'boucle non bornée'::text),
-- 	('1e08c2d2-5402-460d-b8ed-b94f54c9ec6d'::uuid, 'Algèbre', 'Équations : produit et quotient', 'x² = a'::text),
-- 	('88362fd6-d88c-4632-8c2a-d92a26fde302'::uuid, 'Algèbre', 'Équations : produit et quotient', 'x² = a'::text),
-- 	('f60a19d4-298c-4a78-847d-8506c4d9612e'::uuid, 'Algèbre', 'Équations : produit et quotient', 'x² = a'::text),
-- 	('53a974d3-4072-4625-866b-c70e5d2a47cb'::uuid, 'Fonctions', 'Fonction carré', 'définition et courbe'::text),
-- 	('30483b6a-6df4-4c0f-a676-78ff02e71490'::uuid, 'Fonctions', 'Fonction carré', 'définition et courbe'::text),
-- 	('f398f591-9919-473e-bf25-01055a6b6138'::uuid, 'Algèbre', 'Équations : produit et quotient', 'x² = a'::text),
-- 	('3ba04fe9-6ebc-46fa-ba20-96254d15d742'::uuid, 'Algèbre', 'Équations : produit et quotient', 'x² = a'::text),
-- 	('ec7a6b9d-7d6b-4b98-9e44-e1fb02f82e7e'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'::text),
-- 	('ed48ea34-ea47-4292-a4d8-6ab31dd70676'::uuid, 'Fonctions', 'Fonction carré', 'x² = k, x² < k'::text),
-- 	('88052bb9-4f38-475a-9bb6-9096a025d05c'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'::text)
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
	('c86cc8ab-5598-4623-88c2-7b29bb7afc58', 'Fonctions', 'Fonction carré', 'x² = k, x² < k'),
	('0e696da4-eb55-4a3a-9df2-84a853c59525', 'Algorithmique', 'Boucles', 'boucle non bornée'),
	('ee0bb30c-5d44-4edb-9c64-6244751b0976', 'Algorithmique', 'Boucles', 'boucle non bornée'),
	('1e08c2d2-5402-460d-b8ed-b94f54c9ec6d', 'Algèbre', 'Équations : produit et quotient', 'x² = a'),
	('88362fd6-d88c-4632-8c2a-d92a26fde302', 'Algèbre', 'Équations : produit et quotient', 'x² = a'),
	('f60a19d4-298c-4a78-847d-8506c4d9612e', 'Algèbre', 'Équations : produit et quotient', 'x² = a'),
	('53a974d3-4072-4625-866b-c70e5d2a47cb', 'Fonctions', 'Fonction carré', 'définition et courbe'),
	('30483b6a-6df4-4c0f-a676-78ff02e71490', 'Fonctions', 'Fonction carré', 'définition et courbe'),
	('f398f591-9919-473e-bf25-01055a6b6138', 'Algèbre', 'Équations : produit et quotient', 'x² = a'),
	('3ba04fe9-6ebc-46fa-ba20-96254d15d742', 'Algèbre', 'Équations : produit et quotient', 'x² = a'),
	('ec7a6b9d-7d6b-4b98-9e44-e1fb02f82e7e', 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'),
	('ed48ea34-ea47-4292-a4d8-6ab31dd70676', 'Fonctions', 'Fonction carré', 'x² = k, x² < k'),
	('88052bb9-4f38-475a-9bb6-9096a025d05c', 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c86cc8ab-5598-4623-88c2-7b29bb7afc58', '3-053'),
	('0e696da4-eb55-4a3a-9df2-84a853c59525', '3-049'),
	('ee0bb30c-5d44-4edb-9c64-6244751b0976', '3-049'),
	('1e08c2d2-5402-460d-b8ed-b94f54c9ec6d', '3-008'),
	('88362fd6-d88c-4632-8c2a-d92a26fde302', '3-008'),
	('f60a19d4-298c-4a78-847d-8506c4d9612e', '3-008'),
	('53a974d3-4072-4625-866b-c70e5d2a47cb', '3-046'),
	('30483b6a-6df4-4c0f-a676-78ff02e71490', '3-046'),
	('f398f591-9919-473e-bf25-01055a6b6138', '3-008'),
	('3ba04fe9-6ebc-46fa-ba20-96254d15d742', '3-008'),
	('ec7a6b9d-7d6b-4b98-9e44-e1fb02f82e7e', '3-009'),
	('ed48ea34-ea47-4292-a4d8-6ab31dd70676', '3-053'),
	('88052bb9-4f38-475a-9bb6-9096a025d05c', '3-009');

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
	if v_presents not in (0, 13) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 13', v_presents;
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
