-- ============================================================================
-- Lot questions_1spe_series_geometrie_reperee : nœud et tag de 15 modèle(s)
-- ============================================================================
--   53fbdece « Carte : vecteur normal à une droite » (A1-carte-vecteur-normal.json) → 1SPE-327, sur « Géométrie > Géométrie repérée > vecteur normal et équation de droite »
--   ecb6c280 « Cours : vecteur normal ou vecteur directeur ? » (A2-cours-vecteur-normal-ou-directeur.json) → 1SPE-417, sur « Géométrie > Géométrie repérée > vecteur normal et équation de droite »
--   9901905a « Méthode : quel vecteur normal prendre ? » (A3-methode-quel-vecteur-normal.json) → 1SPE-330, sur « Géométrie > Géométrie repérée > vecteur normal et équation de droite »
--   03e2dd42 « Méthode : équation par un point et un vecteur normal » (A4-methode-equation-point-et-vecteur-normal.json) → 1SPE-330, sur « Géométrie > Géométrie repérée > vecteur normal et équation de droite »
--   ccdf8afe « Carte : projeté orthogonal d'un point sur une droite » (B1-carte-projete-orthogonal.json) → 1SPE-328, sur « Géométrie > Géométrie repérée > projeté orthogonal »
--   e0f35980 « Cours : caractériser le projeté orthogonal » (B2-cours-caracteriser-le-projete.json) → 1SPE-328, sur « Géométrie > Géométrie repérée > projeté orthogonal »
--   bd4bf029 « Méthode : coordonnées du projeté orthogonal » (B3-methode-coordonnees-du-projete.json) → 1SPE-331, sur « Géométrie > Géométrie repérée > projeté orthogonal »
--   4cb98be9 « Méthode : distance d'un point à une droite » (B4-methode-distance-point-droite.json) → 1SPE-331, sur « Géométrie > Géométrie repérée > projeté orthogonal »
--   8162b904 « Carte : équation d'un cercle » (C1-carte-equation-de-cercle.json) → 1SPE-329, sur « Géométrie > Géométrie repérée > équation de cercle »
--   72ae4d67 « Cours : lire le centre et le rayon d'un cercle » (C2-cours-lire-centre-et-rayon.json) → 1SPE-329, sur « Géométrie > Géométrie repérée > équation de cercle »
--   fbdb68f9 « Méthode : centre et rayon d'une équation développée » (C3-methode-centre-et-rayon.json) → 1SPE-419, sur « Géométrie > Géométrie repérée > équation de cercle »
--   9982b4f8 « Méthode : équation d'un cercle, que calculer ? » (C4-methode-equation-du-cercle-que-calculer.json) → 1SPE-332, sur « Géométrie > Géométrie repérée > équation de cercle »
--   75d7d754 « Méthode : choisir un repère pour étudier une figure » (D1-methode-choisir-un-repere.json) → 1SPE-437, sur « Géométrie > Géométrie repérée »
--   376b97ef « Problème : le phare et le bateau » (D2-probleme-phare-et-bateau.json) → 1SPE-437, sur « Géométrie > Géométrie repérée »
--   c244ebc1 « Problème : la route tangente au rond-point » (D3-probleme-route-tangente-au-rond-point.json) → 1SPE-437, sur « Géométrie > Géométrie repérée »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1spe-series-geometrie-reperee. État relevé en prod le 2026-12-13.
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
--   from (values ('03e2dd42-2f30-4a4e-aab3-5b643b19c42e'::uuid), ('376b97ef-3d6e-4c57-824c-c8357f7a6b2f'::uuid), ('4cb98be9-77b1-46fd-aae5-946c9eb1cd71'::uuid), ('53fbdece-5b28-419f-99d8-40d2765b42e0'::uuid), ('72ae4d67-16b7-4e43-8555-55f299307ac8'::uuid), ('75d7d754-e136-47d8-b547-3cd8f13ea2e4'::uuid), ('8162b904-7118-40e9-b540-4bbc00a21349'::uuid), ('9901905a-a479-4dfd-bc15-6ed869ec7f2c'::uuid), ('9982b4f8-bfac-44a1-b770-c1f8204594d5'::uuid), ('bd4bf029-d6c6-4652-853c-f299a9b3a9cd'::uuid), ('c244ebc1-9f8a-41f6-b25c-7b8dc1d99996'::uuid), ('ccdf8afe-9c78-4fb0-a2c4-03d63488093f'::uuid), ('e0f35980-6694-43c3-94d5-b467ab3975d8'::uuid), ('ecb6c280-00f6-4425-a154-f43552a22a36'::uuid), ('fbdb68f9-49a2-44e3-9f34-bde029f16ec8'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('53fbdece-5b28-419f-99d8-40d2765b42e0'::uuid, '1SPE-327'),
-- 	('ecb6c280-00f6-4425-a154-f43552a22a36'::uuid, '1SPE-417'),
-- 	('9901905a-a479-4dfd-bc15-6ed869ec7f2c'::uuid, '1SPE-330'),
-- 	('03e2dd42-2f30-4a4e-aab3-5b643b19c42e'::uuid, '1SPE-330'),
-- 	('ccdf8afe-9c78-4fb0-a2c4-03d63488093f'::uuid, '1SPE-328'),
-- 	('e0f35980-6694-43c3-94d5-b467ab3975d8'::uuid, '1SPE-328'),
-- 	('bd4bf029-d6c6-4652-853c-f299a9b3a9cd'::uuid, '1SPE-331'),
-- 	('4cb98be9-77b1-46fd-aae5-946c9eb1cd71'::uuid, '1SPE-331'),
-- 	('8162b904-7118-40e9-b540-4bbc00a21349'::uuid, '1SPE-329'),
-- 	('72ae4d67-16b7-4e43-8555-55f299307ac8'::uuid, '1SPE-329'),
-- 	('fbdb68f9-49a2-44e3-9f34-bde029f16ec8'::uuid, '1SPE-419'),
-- 	('9982b4f8-bfac-44a1-b770-c1f8204594d5'::uuid, '1SPE-332'),
-- 	('75d7d754-e136-47d8-b547-3cd8f13ea2e4'::uuid, '1SPE-437'),
-- 	('376b97ef-3d6e-4c57-824c-c8357f7a6b2f'::uuid, '1SPE-437'),
-- 	('c244ebc1-9f8a-41f6-b25c-7b8dc1d99996'::uuid, '1SPE-437')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('53fbdece-5b28-419f-99d8-40d2765b42e0'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'::text),
-- 	('ecb6c280-00f6-4425-a154-f43552a22a36'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'::text),
-- 	('9901905a-a479-4dfd-bc15-6ed869ec7f2c'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'::text),
-- 	('03e2dd42-2f30-4a4e-aab3-5b643b19c42e'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'::text),
-- 	('ccdf8afe-9c78-4fb0-a2c4-03d63488093f'::uuid, 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'::text),
-- 	('e0f35980-6694-43c3-94d5-b467ab3975d8'::uuid, 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'::text),
-- 	('bd4bf029-d6c6-4652-853c-f299a9b3a9cd'::uuid, 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'::text),
-- 	('4cb98be9-77b1-46fd-aae5-946c9eb1cd71'::uuid, 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'::text),
-- 	('8162b904-7118-40e9-b540-4bbc00a21349'::uuid, 'Géométrie', 'Géométrie repérée', 'équation de cercle'::text),
-- 	('72ae4d67-16b7-4e43-8555-55f299307ac8'::uuid, 'Géométrie', 'Géométrie repérée', 'équation de cercle'::text),
-- 	('fbdb68f9-49a2-44e3-9f34-bde029f16ec8'::uuid, 'Géométrie', 'Géométrie repérée', 'équation de cercle'::text),
-- 	('9982b4f8-bfac-44a1-b770-c1f8204594d5'::uuid, 'Géométrie', 'Géométrie repérée', 'équation de cercle'::text),
-- 	('75d7d754-e136-47d8-b547-3cd8f13ea2e4'::uuid, 'Géométrie', 'Géométrie repérée', null::text),
-- 	('376b97ef-3d6e-4c57-824c-c8357f7a6b2f'::uuid, 'Géométrie', 'Géométrie repérée', null::text),
-- 	('c244ebc1-9f8a-41f6-b25c-7b8dc1d99996'::uuid, 'Géométrie', 'Géométrie repérée', null::text)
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
	('53fbdece-5b28-419f-99d8-40d2765b42e0', 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'),
	('ecb6c280-00f6-4425-a154-f43552a22a36', 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'),
	('9901905a-a479-4dfd-bc15-6ed869ec7f2c', 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'),
	('03e2dd42-2f30-4a4e-aab3-5b643b19c42e', 'Géométrie', 'Géométrie repérée', 'vecteur normal et équation de droite'),
	('ccdf8afe-9c78-4fb0-a2c4-03d63488093f', 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'),
	('e0f35980-6694-43c3-94d5-b467ab3975d8', 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'),
	('bd4bf029-d6c6-4652-853c-f299a9b3a9cd', 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'),
	('4cb98be9-77b1-46fd-aae5-946c9eb1cd71', 'Géométrie', 'Géométrie repérée', 'projeté orthogonal'),
	('8162b904-7118-40e9-b540-4bbc00a21349', 'Géométrie', 'Géométrie repérée', 'équation de cercle'),
	('72ae4d67-16b7-4e43-8555-55f299307ac8', 'Géométrie', 'Géométrie repérée', 'équation de cercle'),
	('fbdb68f9-49a2-44e3-9f34-bde029f16ec8', 'Géométrie', 'Géométrie repérée', 'équation de cercle'),
	('9982b4f8-bfac-44a1-b770-c1f8204594d5', 'Géométrie', 'Géométrie repérée', 'équation de cercle'),
	('75d7d754-e136-47d8-b547-3cd8f13ea2e4', 'Géométrie', 'Géométrie repérée', null),
	('376b97ef-3d6e-4c57-824c-c8357f7a6b2f', 'Géométrie', 'Géométrie repérée', null),
	('c244ebc1-9f8a-41f6-b25c-7b8dc1d99996', 'Géométrie', 'Géométrie repérée', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('53fbdece-5b28-419f-99d8-40d2765b42e0', '1SPE-327'),
	('ecb6c280-00f6-4425-a154-f43552a22a36', '1SPE-417'),
	('9901905a-a479-4dfd-bc15-6ed869ec7f2c', '1SPE-330'),
	('03e2dd42-2f30-4a4e-aab3-5b643b19c42e', '1SPE-330'),
	('ccdf8afe-9c78-4fb0-a2c4-03d63488093f', '1SPE-328'),
	('e0f35980-6694-43c3-94d5-b467ab3975d8', '1SPE-328'),
	('bd4bf029-d6c6-4652-853c-f299a9b3a9cd', '1SPE-331'),
	('4cb98be9-77b1-46fd-aae5-946c9eb1cd71', '1SPE-331'),
	('8162b904-7118-40e9-b540-4bbc00a21349', '1SPE-329'),
	('72ae4d67-16b7-4e43-8555-55f299307ac8', '1SPE-329'),
	('fbdb68f9-49a2-44e3-9f34-bde029f16ec8', '1SPE-419'),
	('9982b4f8-bfac-44a1-b770-c1f8204594d5', '1SPE-332'),
	('75d7d754-e136-47d8-b547-3cd8f13ea2e4', '1SPE-437'),
	('376b97ef-3d6e-4c57-824c-c8357f7a6b2f', '1SPE-437'),
	('c244ebc1-9f8a-41f6-b25c-7b8dc1d99996', '1SPE-437');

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
	if v_presents not in (0, 15) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 15', v_presents;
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
