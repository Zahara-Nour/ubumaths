-- ============================================================================
-- Lot 2de_series_arithmetique : nœud et tag de 11 modèle(s)
-- ============================================================================
--   5e7c28a2 « Cours : multiple et diviseur d'un entier, la définition » (C1-cours-carte-multiples-et-diviseurs.json) → 2-236, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   d3657544 « Cours : vrai ou faux sur les multiples et les diviseurs » (C2-cours-vrai-faux-multiples-et-diviseurs.json) → 2-418, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   723c0fbf « Cours : entier pair, entier impair, la définition » (C3-cours-carte-pair-impair.json) → 2-419, sur « Arithmétique > Divisibilité > pair ou impair »
--   ec63900d « Cours : vrai ou faux sur les entiers pairs et impairs » (C4-cours-vrai-faux-pair-impair.json) → 2-419, sur « Arithmétique > Divisibilité > pair ou impair »
--   49ce3a8e « Cours : ce qu'est une proposition mathématique » (C5-cours-carte-proposition-mathematique.json) → 2-208, sur « Logique > Proposition mathématique »
--   8f9aac05 « Cours : pour tout, il existe, et leur négation » (C6-cours-carte-pour-tout-il-existe-negation.json) → 2-215, sur « Logique > Quantificateurs et négation > pour tout, il existe »
--   1b4b4683 « Cours : vrai ou faux sur pour tout, il existe et la négation » (C7-cours-vrai-faux-pour-tout-il-existe.json) → 2-412, sur « Logique > Quantificateurs et négation > pour tout, il existe »
--   9aec6ec0 « Cours : réciproque et contraposée d'une implication » (C8-cours-carte-reciproque-et-contraposee.json) → 2-214, sur « Logique > Implication et équivalence »
--   83bf3884 « Cours : vrai ou faux sur la réciproque et la contraposée » (C9-cours-vrai-faux-reciproque-et-contraposee.json) → 2-411, sur « Logique > Implication et équivalence »
--   6ca8d5f8 « Méthode : choisir comment prouver qu'un entier est, ou n'est pas, un multiple » (M1-methode-prouver-multiple-ou-non.json) → 2-236, sur « Arithmétique > Divisibilité > multiples et diviseurs »
--   8f161127 « Méthode : contre-exemple, exemple, disjonction des cas ou démonstration générale » (M2-methode-choisir-un-raisonnement.json) → 2-212, sur « Logique > Raisonnements > contre-exemple »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-arithmetique. État relevé en prod le 2026-12-13.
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
--   from (values ('1b4b4683-adb3-4b02-ae05-e76e0b252fce'::uuid), ('49ce3a8e-fdcb-4c40-8fb9-b062b5fc851d'::uuid), ('5e7c28a2-246a-4194-98c6-0d903a154e0b'::uuid), ('6ca8d5f8-ad22-46be-ab07-b119153eebaa'::uuid), ('723c0fbf-b33d-4712-b61b-efe0ae881aaa'::uuid), ('83bf3884-1e2f-4722-a697-7290ea2f8021'::uuid), ('8f161127-8a8a-4cb9-b2ae-6b11f629b17e'::uuid), ('8f9aac05-9231-4cbc-8ad7-322de9ac47c9'::uuid), ('9aec6ec0-0044-4a5c-b722-a566c82d1bbf'::uuid), ('d3657544-1bf1-42ed-b056-adfaab45f599'::uuid), ('ec63900d-8522-4c72-8299-308c63e44616'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('5e7c28a2-246a-4194-98c6-0d903a154e0b'::uuid, '2-236'),
-- 	('d3657544-1bf1-42ed-b056-adfaab45f599'::uuid, '2-418'),
-- 	('723c0fbf-b33d-4712-b61b-efe0ae881aaa'::uuid, '2-419'),
-- 	('ec63900d-8522-4c72-8299-308c63e44616'::uuid, '2-419'),
-- 	('49ce3a8e-fdcb-4c40-8fb9-b062b5fc851d'::uuid, '2-208'),
-- 	('8f9aac05-9231-4cbc-8ad7-322de9ac47c9'::uuid, '2-215'),
-- 	('1b4b4683-adb3-4b02-ae05-e76e0b252fce'::uuid, '2-412'),
-- 	('9aec6ec0-0044-4a5c-b722-a566c82d1bbf'::uuid, '2-214'),
-- 	('83bf3884-1e2f-4722-a697-7290ea2f8021'::uuid, '2-411'),
-- 	('6ca8d5f8-ad22-46be-ab07-b119153eebaa'::uuid, '2-236'),
-- 	('8f161127-8a8a-4cb9-b2ae-6b11f629b17e'::uuid, '2-212')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('5e7c28a2-246a-4194-98c6-0d903a154e0b'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('d3657544-1bf1-42ed-b056-adfaab45f599'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('723c0fbf-b33d-4712-b61b-efe0ae881aaa'::uuid, 'Arithmétique', 'Divisibilité', 'pair ou impair'::text),
-- 	('ec63900d-8522-4c72-8299-308c63e44616'::uuid, 'Arithmétique', 'Divisibilité', 'pair ou impair'::text),
-- 	('49ce3a8e-fdcb-4c40-8fb9-b062b5fc851d'::uuid, 'Logique', 'Proposition mathématique', null::text),
-- 	('8f9aac05-9231-4cbc-8ad7-322de9ac47c9'::uuid, 'Logique', 'Quantificateurs et négation', 'pour tout, il existe'::text),
-- 	('1b4b4683-adb3-4b02-ae05-e76e0b252fce'::uuid, 'Logique', 'Quantificateurs et négation', 'pour tout, il existe'::text),
-- 	('9aec6ec0-0044-4a5c-b722-a566c82d1bbf'::uuid, 'Logique', 'Implication et équivalence', null::text),
-- 	('83bf3884-1e2f-4722-a697-7290ea2f8021'::uuid, 'Logique', 'Implication et équivalence', null::text),
-- 	('6ca8d5f8-ad22-46be-ab07-b119153eebaa'::uuid, 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'::text),
-- 	('8f161127-8a8a-4cb9-b2ae-6b11f629b17e'::uuid, 'Logique', 'Raisonnements', 'contre-exemple'::text)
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
	('5e7c28a2-246a-4194-98c6-0d903a154e0b', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('d3657544-1bf1-42ed-b056-adfaab45f599', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('723c0fbf-b33d-4712-b61b-efe0ae881aaa', 'Arithmétique', 'Divisibilité', 'pair ou impair'),
	('ec63900d-8522-4c72-8299-308c63e44616', 'Arithmétique', 'Divisibilité', 'pair ou impair'),
	('49ce3a8e-fdcb-4c40-8fb9-b062b5fc851d', 'Logique', 'Proposition mathématique', null),
	('8f9aac05-9231-4cbc-8ad7-322de9ac47c9', 'Logique', 'Quantificateurs et négation', 'pour tout, il existe'),
	('1b4b4683-adb3-4b02-ae05-e76e0b252fce', 'Logique', 'Quantificateurs et négation', 'pour tout, il existe'),
	('9aec6ec0-0044-4a5c-b722-a566c82d1bbf', 'Logique', 'Implication et équivalence', null),
	('83bf3884-1e2f-4722-a697-7290ea2f8021', 'Logique', 'Implication et équivalence', null),
	('6ca8d5f8-ad22-46be-ab07-b119153eebaa', 'Arithmétique', 'Divisibilité', 'multiples et diviseurs'),
	('8f161127-8a8a-4cb9-b2ae-6b11f629b17e', 'Logique', 'Raisonnements', 'contre-exemple');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('5e7c28a2-246a-4194-98c6-0d903a154e0b', '2-236'),
	('d3657544-1bf1-42ed-b056-adfaab45f599', '2-418'),
	('723c0fbf-b33d-4712-b61b-efe0ae881aaa', '2-419'),
	('ec63900d-8522-4c72-8299-308c63e44616', '2-419'),
	('49ce3a8e-fdcb-4c40-8fb9-b062b5fc851d', '2-208'),
	('8f9aac05-9231-4cbc-8ad7-322de9ac47c9', '2-215'),
	('1b4b4683-adb3-4b02-ae05-e76e0b252fce', '2-412'),
	('9aec6ec0-0044-4a5c-b722-a566c82d1bbf', '2-214'),
	('83bf3884-1e2f-4722-a697-7290ea2f8021', '2-411'),
	('6ca8d5f8-ad22-46be-ab07-b119153eebaa', '2-236'),
	('8f161127-8a8a-4cb9-b2ae-6b11f629b17e', '2-212');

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
	if v_presents not in (0, 11) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 11', v_presents;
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
