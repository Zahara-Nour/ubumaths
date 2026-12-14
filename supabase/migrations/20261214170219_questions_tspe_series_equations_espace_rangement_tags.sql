-- ============================================================================
-- Lot tspe-series-equations-espace : nœud et tag de 13 modèle(s)
-- ============================================================================
--   e292a28a « Cours : représentation paramétrique d'une droite de l'espace » (N01-cours-carte-representation-parametrique.json) → TSPE-363, sur « Géométrie > Espace > représentation paramétrique »
--   67b7e99a « Cours : vrai ou faux sur les représentations paramétriques de droites » (N02-cours-vrai-faux-representation-parametrique.json) → TSPE-366, sur « Géométrie > Espace > représentation paramétrique »
--   bc200726 « Méthode : quelle démarche avec une représentation paramétrique ? » (N03-methode-representations-parametriques.json) → TSPE-365, sur « Géométrie > Espace > représentation paramétrique »
--   b20b85a4 « Cours : vecteur normal et équation cartésienne d'un plan » (N04-cours-carte-equation-cartesienne-d-un-plan.json) → TSPE-364, sur « Géométrie > Orthogonalité et distances dans l'espace > vecteur normal et équation cartésienne »
--   5cb16425 « Cours : vrai ou faux sur les équations cartésiennes de plans » (N05-cours-vrai-faux-equation-cartesienne.json) → TSPE-565, sur « Géométrie > Orthogonalité et distances dans l'espace > vecteur normal et équation cartésienne »
--   424177e5 « Méthode : quelle démarche pour une équation cartésienne de plan ? » (N06-methode-equation-cartesienne-d-un-plan.json) → TSPE-367, sur « Géométrie > Orthogonalité et distances dans l'espace > vecteur normal et équation cartésienne »
--   12effd34 « Méthode : quel système écrire pour une base ou des points coplanaires ? » (N07-methode-quel-systeme-ecrire.json) → TSPE-371, sur « Géométrie > Espace »
--   210dc698 « Cours : intersections dans l'espace et solutions d'un système » (N08-cours-carte-intersections-et-systemes.json) → TSPE-568, sur « Géométrie > Espace > positions relatives et intersections »
--   8b827e25 « Cours : vrai ou faux sur les intersections de droites et de plans » (N09-cours-vrai-faux-positions-relatives.json) → TSPE-568, sur « Géométrie > Espace > positions relatives et intersections »
--   7744065b « Méthode : quelle démarche pour une position relative ou une intersection ? » (N10-methode-positions-relatives.json) → TSPE-567, sur « Géométrie > Espace > positions relatives et intersections »
--   2171a1cb « Méthode : les étapes du calcul des coordonnées d'un projeté orthogonal » (N11-methode-etapes-projete-en-coordonnees.json) → TSPE-369, sur « Géométrie > Orthogonalité et distances dans l'espace > projeté orthogonal »
--   6af86b6c « Problème : intersection de la diagonale (EC) du cube et du plan (BDG) » (N12-probleme-cube-droite-ec-et-plan-bdg.json) → TSPE-567, sur « Géométrie > Espace > positions relatives et intersections »
--   5ceca55d « Problème : distance du sommet O au plan (ABC) d'un tétraèdre trirectangle » (N13-probleme-tetraedre-distance-de-o-au-plan-abc.json) → TSPE-369, sur « Géométrie > Orthogonalité et distances dans l'espace > projeté orthogonal »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-equations-espace. État relevé en prod le 2026-12-14.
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
--   from (values ('12effd34-f5f0-4a08-a022-decf8f2f1f9b'::uuid), ('210dc698-e31c-402c-9429-bd6fd130ea79'::uuid), ('2171a1cb-7783-49fe-956f-67611c95582f'::uuid), ('424177e5-fc72-45ef-a1a7-f33aba1c2f0e'::uuid), ('5cb16425-30cd-48de-8546-49ea9ec1faa5'::uuid), ('5ceca55d-611a-49a3-a4e8-b59d8e1dfcf1'::uuid), ('67b7e99a-1ab8-4271-a7d8-a966f3c71210'::uuid), ('6af86b6c-da0c-4f5c-978f-c90a2becf5b8'::uuid), ('7744065b-8bd7-483e-b03c-c7beabd9697c'::uuid), ('8b827e25-9b4e-4ffa-9291-d46bd2c6f5bb'::uuid), ('b20b85a4-aa36-4133-b11b-8c7c7847267b'::uuid), ('bc200726-cd79-49c8-9f65-bca1973898d8'::uuid), ('e292a28a-1271-4a4e-a5c4-be34c4bb4672'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('e292a28a-1271-4a4e-a5c4-be34c4bb4672'::uuid, 'TSPE-363'),
-- 	('67b7e99a-1ab8-4271-a7d8-a966f3c71210'::uuid, 'TSPE-366'),
-- 	('bc200726-cd79-49c8-9f65-bca1973898d8'::uuid, 'TSPE-365'),
-- 	('b20b85a4-aa36-4133-b11b-8c7c7847267b'::uuid, 'TSPE-364'),
-- 	('5cb16425-30cd-48de-8546-49ea9ec1faa5'::uuid, 'TSPE-565'),
-- 	('424177e5-fc72-45ef-a1a7-f33aba1c2f0e'::uuid, 'TSPE-367'),
-- 	('12effd34-f5f0-4a08-a022-decf8f2f1f9b'::uuid, 'TSPE-371'),
-- 	('210dc698-e31c-402c-9429-bd6fd130ea79'::uuid, 'TSPE-568'),
-- 	('8b827e25-9b4e-4ffa-9291-d46bd2c6f5bb'::uuid, 'TSPE-568'),
-- 	('7744065b-8bd7-483e-b03c-c7beabd9697c'::uuid, 'TSPE-567'),
-- 	('2171a1cb-7783-49fe-956f-67611c95582f'::uuid, 'TSPE-369'),
-- 	('6af86b6c-da0c-4f5c-978f-c90a2becf5b8'::uuid, 'TSPE-567'),
-- 	('5ceca55d-611a-49a3-a4e8-b59d8e1dfcf1'::uuid, 'TSPE-369')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('e292a28a-1271-4a4e-a5c4-be34c4bb4672'::uuid, 'Géométrie', 'Espace', 'représentation paramétrique'::text),
-- 	('67b7e99a-1ab8-4271-a7d8-a966f3c71210'::uuid, 'Géométrie', 'Espace', 'représentation paramétrique'::text),
-- 	('bc200726-cd79-49c8-9f65-bca1973898d8'::uuid, 'Géométrie', 'Espace', 'représentation paramétrique'::text),
-- 	('b20b85a4-aa36-4133-b11b-8c7c7847267b'::uuid, 'Géométrie', 'Orthogonalité et distances dans l''espace', 'vecteur normal et équation cartésienne'::text),
-- 	('5cb16425-30cd-48de-8546-49ea9ec1faa5'::uuid, 'Géométrie', 'Orthogonalité et distances dans l''espace', 'vecteur normal et équation cartésienne'::text),
-- 	('424177e5-fc72-45ef-a1a7-f33aba1c2f0e'::uuid, 'Géométrie', 'Orthogonalité et distances dans l''espace', 'vecteur normal et équation cartésienne'::text),
-- 	('12effd34-f5f0-4a08-a022-decf8f2f1f9b'::uuid, 'Géométrie', 'Espace', null::text),
-- 	('210dc698-e31c-402c-9429-bd6fd130ea79'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('8b827e25-9b4e-4ffa-9291-d46bd2c6f5bb'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('7744065b-8bd7-483e-b03c-c7beabd9697c'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('2171a1cb-7783-49fe-956f-67611c95582f'::uuid, 'Géométrie', 'Orthogonalité et distances dans l''espace', 'projeté orthogonal'::text),
-- 	('6af86b6c-da0c-4f5c-978f-c90a2becf5b8'::uuid, 'Géométrie', 'Espace', 'positions relatives et intersections'::text),
-- 	('5ceca55d-611a-49a3-a4e8-b59d8e1dfcf1'::uuid, 'Géométrie', 'Orthogonalité et distances dans l''espace', 'projeté orthogonal'::text)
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
	('e292a28a-1271-4a4e-a5c4-be34c4bb4672', 'Géométrie', 'Espace', 'représentation paramétrique'),
	('67b7e99a-1ab8-4271-a7d8-a966f3c71210', 'Géométrie', 'Espace', 'représentation paramétrique'),
	('bc200726-cd79-49c8-9f65-bca1973898d8', 'Géométrie', 'Espace', 'représentation paramétrique'),
	('b20b85a4-aa36-4133-b11b-8c7c7847267b', 'Géométrie', 'Orthogonalité et distances dans l''espace', 'vecteur normal et équation cartésienne'),
	('5cb16425-30cd-48de-8546-49ea9ec1faa5', 'Géométrie', 'Orthogonalité et distances dans l''espace', 'vecteur normal et équation cartésienne'),
	('424177e5-fc72-45ef-a1a7-f33aba1c2f0e', 'Géométrie', 'Orthogonalité et distances dans l''espace', 'vecteur normal et équation cartésienne'),
	('12effd34-f5f0-4a08-a022-decf8f2f1f9b', 'Géométrie', 'Espace', null),
	('210dc698-e31c-402c-9429-bd6fd130ea79', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('8b827e25-9b4e-4ffa-9291-d46bd2c6f5bb', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('7744065b-8bd7-483e-b03c-c7beabd9697c', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('2171a1cb-7783-49fe-956f-67611c95582f', 'Géométrie', 'Orthogonalité et distances dans l''espace', 'projeté orthogonal'),
	('6af86b6c-da0c-4f5c-978f-c90a2becf5b8', 'Géométrie', 'Espace', 'positions relatives et intersections'),
	('5ceca55d-611a-49a3-a4e8-b59d8e1dfcf1', 'Géométrie', 'Orthogonalité et distances dans l''espace', 'projeté orthogonal');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('e292a28a-1271-4a4e-a5c4-be34c4bb4672', 'TSPE-363'),
	('67b7e99a-1ab8-4271-a7d8-a966f3c71210', 'TSPE-366'),
	('bc200726-cd79-49c8-9f65-bca1973898d8', 'TSPE-365'),
	('b20b85a4-aa36-4133-b11b-8c7c7847267b', 'TSPE-364'),
	('5cb16425-30cd-48de-8546-49ea9ec1faa5', 'TSPE-565'),
	('424177e5-fc72-45ef-a1a7-f33aba1c2f0e', 'TSPE-367'),
	('12effd34-f5f0-4a08-a022-decf8f2f1f9b', 'TSPE-371'),
	('210dc698-e31c-402c-9429-bd6fd130ea79', 'TSPE-568'),
	('8b827e25-9b4e-4ffa-9291-d46bd2c6f5bb', 'TSPE-568'),
	('7744065b-8bd7-483e-b03c-c7beabd9697c', 'TSPE-567'),
	('2171a1cb-7783-49fe-956f-67611c95582f', 'TSPE-369'),
	('6af86b6c-da0c-4f5c-978f-c90a2becf5b8', 'TSPE-567'),
	('5ceca55d-611a-49a3-a4e8-b59d8e1dfcf1', 'TSPE-369');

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
