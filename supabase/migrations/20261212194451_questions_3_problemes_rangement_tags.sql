-- ============================================================================
-- Lot 3-problemes : nœud et tag de 10 modèle(s)
-- ============================================================================
--   1764d709 « Une partie, puis une partie du reste » (01-une-partie-puis-une-partie-du-reste.json) → 3-003, sur « Nombres et calculs > Fractions : calculs > fraction d'une quantité »
--   ac63bdae « Ce qui reste de la tarte » (02-ce-qui-reste-de-la-tarte.json) → 3-003, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   eede19fb « Une partie d'une partie » (03-une-partie-d-une-partie.json) → 3-003, sur « Nombres et calculs > Fractions : calculs > multiplication »
--   d95b5eff « Le trajet de la lumière » (04-le-trajet-de-la-lumiere.json) → 3-007, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   f0ad3ff0 « Comparer de très petites masses » (05-comparer-de-tres-petites-masses.json) → 3-007, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   3a27da01 « Beaucoup de très petits » (06-beaucoup-de-tres-petits.json) → 3-007, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   65d05984 « Méga, giga : clés USB et téléchargements » (07-mega-giga.json) → 3-007, sur « Nombres et calculs > Puissances : sens et écritures > notation scientifique »
--   9fa43ab4 « Une droite et un cercle » (08-une-droite-et-un-cercle.json) → 3-009, sur « Nombres et calculs > Racines carrées : calculs > techniques de calcul »
--   b14419e7 « Échelle contre un mur » (09-echelle-contre-un-mur.json) → 3-009, sur « Nombres et calculs > Racines carrées : calculs > techniques de calcul »
--   d9eb247d « Agrandir une aire » (10-agrandir-une-aire.json) → 3-009, sur « Nombres et calculs > Racines carrées : calculs > techniques de calcul »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-problemes. État relevé en prod le 2026-12-12.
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
--   from (values ('1764d709-57a0-45aa-bd29-c430454e95a5'::uuid), ('3a27da01-651a-41ff-b45a-4ba51963ec2a'::uuid), ('65d05984-666d-4749-9851-d4f60f83512f'::uuid), ('9fa43ab4-12a1-49f4-8ecc-f44383c073c4'::uuid), ('ac63bdae-faee-48e1-9d89-e496d42b4844'::uuid), ('b14419e7-d24f-4e82-a564-a48723b2dd24'::uuid), ('d95b5eff-201d-40e6-bb0a-570710330c57'::uuid), ('d9eb247d-70e3-49f2-b96a-1f5686cb7e66'::uuid), ('eede19fb-a23a-4a94-af93-3f3163370155'::uuid), ('f0ad3ff0-3785-4521-921d-ab43a71ca407'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('1764d709-57a0-45aa-bd29-c430454e95a5'::uuid, '3-003'),
-- 	('ac63bdae-faee-48e1-9d89-e496d42b4844'::uuid, '3-003'),
-- 	('eede19fb-a23a-4a94-af93-3f3163370155'::uuid, '3-003'),
-- 	('d95b5eff-201d-40e6-bb0a-570710330c57'::uuid, '3-007'),
-- 	('f0ad3ff0-3785-4521-921d-ab43a71ca407'::uuid, '3-007'),
-- 	('3a27da01-651a-41ff-b45a-4ba51963ec2a'::uuid, '3-007'),
-- 	('65d05984-666d-4749-9851-d4f60f83512f'::uuid, '3-007'),
-- 	('9fa43ab4-12a1-49f4-8ecc-f44383c073c4'::uuid, '3-009'),
-- 	('b14419e7-d24f-4e82-a564-a48723b2dd24'::uuid, '3-009'),
-- 	('d9eb247d-70e3-49f2-b96a-1f5686cb7e66'::uuid, '3-009')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('1764d709-57a0-45aa-bd29-c430454e95a5'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'::text),
-- 	('ac63bdae-faee-48e1-9d89-e496d42b4844'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('eede19fb-a23a-4a94-af93-3f3163370155'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'multiplication'::text),
-- 	('d95b5eff-201d-40e6-bb0a-570710330c57'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('f0ad3ff0-3785-4521-921d-ab43a71ca407'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('3a27da01-651a-41ff-b45a-4ba51963ec2a'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('65d05984-666d-4749-9851-d4f60f83512f'::uuid, 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'::text),
-- 	('9fa43ab4-12a1-49f4-8ecc-f44383c073c4'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'::text),
-- 	('b14419e7-d24f-4e82-a564-a48723b2dd24'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'::text),
-- 	('d9eb247d-70e3-49f2-b96a-1f5686cb7e66'::uuid, 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'::text)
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
	('1764d709-57a0-45aa-bd29-c430454e95a5', 'Nombres et calculs', 'Fractions : calculs', 'fraction d''une quantité'),
	('ac63bdae-faee-48e1-9d89-e496d42b4844', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('eede19fb-a23a-4a94-af93-3f3163370155', 'Nombres et calculs', 'Fractions : calculs', 'multiplication'),
	('d95b5eff-201d-40e6-bb0a-570710330c57', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('f0ad3ff0-3785-4521-921d-ab43a71ca407', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('3a27da01-651a-41ff-b45a-4ba51963ec2a', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('65d05984-666d-4749-9851-d4f60f83512f', 'Nombres et calculs', 'Puissances : sens et écritures', 'notation scientifique'),
	('9fa43ab4-12a1-49f4-8ecc-f44383c073c4', 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'),
	('b14419e7-d24f-4e82-a564-a48723b2dd24', 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul'),
	('d9eb247d-70e3-49f2-b96a-1f5686cb7e66', 'Nombres et calculs', 'Racines carrées : calculs', 'techniques de calcul');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('1764d709-57a0-45aa-bd29-c430454e95a5', '3-003'),
	('ac63bdae-faee-48e1-9d89-e496d42b4844', '3-003'),
	('eede19fb-a23a-4a94-af93-3f3163370155', '3-003'),
	('d95b5eff-201d-40e6-bb0a-570710330c57', '3-007'),
	('f0ad3ff0-3785-4521-921d-ab43a71ca407', '3-007'),
	('3a27da01-651a-41ff-b45a-4ba51963ec2a', '3-007'),
	('65d05984-666d-4749-9851-d4f60f83512f', '3-007'),
	('9fa43ab4-12a1-49f4-8ecc-f44383c073c4', '3-009'),
	('b14419e7-d24f-4e82-a564-a48723b2dd24', '3-009'),
	('d9eb247d-70e3-49f2-b96a-1f5686cb7e66', '3-009');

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
	if v_presents not in (0, 10) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 10', v_presents;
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
