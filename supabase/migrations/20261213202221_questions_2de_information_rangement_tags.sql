-- ============================================================================
-- Lot 2de_information : nœud et tag de 14 modèle(s)
-- ============================================================================
--   45a3c8bd « Cours : proportion d'une partie dans un tout » (C1-cours-carte-proportion.json) → 2-375, sur « Statistiques > Représenter des données > effectifs et fréquences »
--   8f3f3640 « Cours : évolutions successives, vrai ou faux » (C10-cours-vrai-faux-evolutions-successives.json) → 2-378, sur « Proportionnalité > Évolutions > évolutions successives et réciproque »
--   5e708250 « Cours : proportions, vrai ou faux » (C2-cours-vrai-faux-proportions.json) → 2-375, sur « Statistiques > Représenter des données > effectifs et fréquences »
--   f64fb7e8 « Cours : pourcentage de pourcentage, vrai ou faux » (C3-cours-vrai-faux-pourcentage-de-pourcentage.json) → 2-364, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   1c2ae50a « Cours : comparer deux nombres par une différence ou un rapport » (C4-cours-carte-comparer-deux-nombres.json) → 2-425, sur « Algèbre > Inégalités > comparaison et encadrement »
--   0e065a78 « Cours : comparer par une différence ou un rapport, vrai ou faux » (C5-cours-vrai-faux-comparer.json) → 2-428, sur « Algèbre > Inégalités > comparaison et encadrement »
--   c42c5055 « Cours : évolution d'une grandeur, variation absolue, coefficient, taux » (C6-cours-carte-evolution-d-une-grandeur.json) → 2-366, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   ab45b11e « Cours : coefficient multiplicateur et taux, vrai ou faux » (C7-cours-vrai-faux-coefficient-et-taux.json) → 2-366, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   698b2684 « Cours : un pourcentage, proportion ou évolution » (C8-cours-proportion-ou-evolution.json) → 2-367, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   f0255de7 « Cours : évolutions successives et évolution réciproque » (C9-cours-carte-evolutions-successives.json) → 2-368, sur « Proportionnalité > Évolutions > évolutions successives et réciproque »
--   526af634 « Méthode : proportion, partie ou tout, quel calcul » (M1-methode-proportion-que-calcule-t-on.json) → 2-490, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   b752e9ac « Méthode : comparer par une différence ou par un rapport » (M2-methode-difference-ou-rapport.json) → 2-427, sur « Algèbre > Inégalités > comparaison et encadrement »
--   2132870c « Méthode : évolution en pourcentage, quel calcul » (M3-methode-evolution-quel-calcul.json) → 2-377, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   1e239899 « Méthode : évolutions successives et réciproque, quelle démarche » (M4-methode-evolutions-successives.json) → 2-379, sur « Proportionnalité > Évolutions > évolutions successives et réciproque »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-information. État relevé en prod le 2026-12-13.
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
--   from (values ('0e065a78-f5ef-4672-b081-268d88478274'::uuid), ('1c2ae50a-1e10-4003-a355-7c37a8d2e801'::uuid), ('1e239899-0188-41f4-8957-4252f452b2d3'::uuid), ('2132870c-a228-455f-9eb3-931d84a05865'::uuid), ('45a3c8bd-f01b-407b-974f-b9fd1cd89313'::uuid), ('526af634-88af-4625-a915-2756dbf8e1d4'::uuid), ('5e708250-2148-4649-9368-5197deaffd7b'::uuid), ('698b2684-e67d-46f7-8b26-b54ed260e13b'::uuid), ('8f3f3640-e068-4737-9b7a-395b9c8f05c4'::uuid), ('ab45b11e-3deb-4369-b0d8-4041887a9602'::uuid), ('b752e9ac-634a-45f8-84b5-e8a51f4edd24'::uuid), ('c42c5055-0ad4-476a-96e2-ed284f15bbf4'::uuid), ('f0255de7-080f-42d8-9eea-d75cdc61f991'::uuid), ('f64fb7e8-7f2c-4a7c-818c-682828b50d50'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('45a3c8bd-f01b-407b-974f-b9fd1cd89313'::uuid, '2-375'),
-- 	('8f3f3640-e068-4737-9b7a-395b9c8f05c4'::uuid, '2-378'),
-- 	('5e708250-2148-4649-9368-5197deaffd7b'::uuid, '2-375'),
-- 	('f64fb7e8-7f2c-4a7c-818c-682828b50d50'::uuid, '2-364'),
-- 	('1c2ae50a-1e10-4003-a355-7c37a8d2e801'::uuid, '2-425'),
-- 	('0e065a78-f5ef-4672-b081-268d88478274'::uuid, '2-428'),
-- 	('c42c5055-0ad4-476a-96e2-ed284f15bbf4'::uuid, '2-366'),
-- 	('ab45b11e-3deb-4369-b0d8-4041887a9602'::uuid, '2-366'),
-- 	('698b2684-e67d-46f7-8b26-b54ed260e13b'::uuid, '2-367'),
-- 	('f0255de7-080f-42d8-9eea-d75cdc61f991'::uuid, '2-368'),
-- 	('526af634-88af-4625-a915-2756dbf8e1d4'::uuid, '2-490'),
-- 	('b752e9ac-634a-45f8-84b5-e8a51f4edd24'::uuid, '2-427'),
-- 	('2132870c-a228-455f-9eb3-931d84a05865'::uuid, '2-377'),
-- 	('1e239899-0188-41f4-8957-4252f452b2d3'::uuid, '2-379')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('45a3c8bd-f01b-407b-974f-b9fd1cd89313'::uuid, 'Statistiques', 'Représenter des données', 'effectifs et fréquences'::text),
-- 	('8f3f3640-e068-4737-9b7a-395b9c8f05c4'::uuid, 'Proportionnalité', 'Évolutions', 'évolutions successives et réciproque'::text),
-- 	('5e708250-2148-4649-9368-5197deaffd7b'::uuid, 'Statistiques', 'Représenter des données', 'effectifs et fréquences'::text),
-- 	('f64fb7e8-7f2c-4a7c-818c-682828b50d50'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('1c2ae50a-1e10-4003-a355-7c37a8d2e801'::uuid, 'Algèbre', 'Inégalités', 'comparaison et encadrement'::text),
-- 	('0e065a78-f5ef-4672-b081-268d88478274'::uuid, 'Algèbre', 'Inégalités', 'comparaison et encadrement'::text),
-- 	('c42c5055-0ad4-476a-96e2-ed284f15bbf4'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('ab45b11e-3deb-4369-b0d8-4041887a9602'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('698b2684-e67d-46f7-8b26-b54ed260e13b'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('f0255de7-080f-42d8-9eea-d75cdc61f991'::uuid, 'Proportionnalité', 'Évolutions', 'évolutions successives et réciproque'::text),
-- 	('526af634-88af-4625-a915-2756dbf8e1d4'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('b752e9ac-634a-45f8-84b5-e8a51f4edd24'::uuid, 'Algèbre', 'Inégalités', 'comparaison et encadrement'::text),
-- 	('2132870c-a228-455f-9eb3-931d84a05865'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('1e239899-0188-41f4-8957-4252f452b2d3'::uuid, 'Proportionnalité', 'Évolutions', 'évolutions successives et réciproque'::text)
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
	('45a3c8bd-f01b-407b-974f-b9fd1cd89313', 'Statistiques', 'Représenter des données', 'effectifs et fréquences'),
	('8f3f3640-e068-4737-9b7a-395b9c8f05c4', 'Proportionnalité', 'Évolutions', 'évolutions successives et réciproque'),
	('5e708250-2148-4649-9368-5197deaffd7b', 'Statistiques', 'Représenter des données', 'effectifs et fréquences'),
	('f64fb7e8-7f2c-4a7c-818c-682828b50d50', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('1c2ae50a-1e10-4003-a355-7c37a8d2e801', 'Algèbre', 'Inégalités', 'comparaison et encadrement'),
	('0e065a78-f5ef-4672-b081-268d88478274', 'Algèbre', 'Inégalités', 'comparaison et encadrement'),
	('c42c5055-0ad4-476a-96e2-ed284f15bbf4', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('ab45b11e-3deb-4369-b0d8-4041887a9602', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('698b2684-e67d-46f7-8b26-b54ed260e13b', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('f0255de7-080f-42d8-9eea-d75cdc61f991', 'Proportionnalité', 'Évolutions', 'évolutions successives et réciproque'),
	('526af634-88af-4625-a915-2756dbf8e1d4', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('b752e9ac-634a-45f8-84b5-e8a51f4edd24', 'Algèbre', 'Inégalités', 'comparaison et encadrement'),
	('2132870c-a228-455f-9eb3-931d84a05865', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('1e239899-0188-41f4-8957-4252f452b2d3', 'Proportionnalité', 'Évolutions', 'évolutions successives et réciproque');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('45a3c8bd-f01b-407b-974f-b9fd1cd89313', '2-375'),
	('8f3f3640-e068-4737-9b7a-395b9c8f05c4', '2-378'),
	('5e708250-2148-4649-9368-5197deaffd7b', '2-375'),
	('f64fb7e8-7f2c-4a7c-818c-682828b50d50', '2-364'),
	('1c2ae50a-1e10-4003-a355-7c37a8d2e801', '2-425'),
	('0e065a78-f5ef-4672-b081-268d88478274', '2-428'),
	('c42c5055-0ad4-476a-96e2-ed284f15bbf4', '2-366'),
	('ab45b11e-3deb-4369-b0d8-4041887a9602', '2-366'),
	('698b2684-e67d-46f7-8b26-b54ed260e13b', '2-367'),
	('f0255de7-080f-42d8-9eea-d75cdc61f991', '2-368'),
	('526af634-88af-4625-a915-2756dbf8e1d4', '2-490'),
	('b752e9ac-634a-45f8-84b5-e8a51f4edd24', '2-427'),
	('2132870c-a228-455f-9eb3-931d84a05865', '2-377'),
	('1e239899-0188-41f4-8957-4252f452b2d3', '2-379');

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
