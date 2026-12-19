-- ============================================================================
-- Lot 2de_series_statistiques : nœud et tag de 17 modèle(s)
-- ============================================================================
--   d1053c70 « Série en classes lue sur un histogramme » (A1-serie-en-classes-lue-sur-un-histogramme.json) → 2-481, sur « Statistiques > Indicateurs > moyenne »
--   aa37aa1c « Cours : moyenne, linéarité et ajout d'une valeur » (C1-cours-carte-moyenne-linearite-et-ajout.json) → 2-369, sur « Statistiques > Indicateurs > moyenne »
--   6a892098 « Cours : série regroupée en classes, vrai ou faux » (C10-cours-vrai-faux-serie-en-classes.json) → 2-381, sur « Statistiques > Indicateurs > médiane »
--   d751d7b3 « Cours : moyenne, vrai ou faux » (C2-cours-vrai-faux-moyenne.json) → 2-371, sur « Statistiques > Indicateurs > moyenne »
--   1ddf555c « Cours : écart type d'une série » (C3-cours-carte-ecart-type.json) → 2-370, sur « Statistiques > Indicateurs > écart-type »
--   3c23ffa2 « Cours : écart type, vrai ou faux » (C4-cours-vrai-faux-ecart-type.json) → 2-370, sur « Statistiques > Indicateurs > écart-type »
--   2eaa5bf0 « Cours : comparer deux séries » (C5-cours-carte-comparer-deux-series.json) → 2-382, sur « Statistiques > Indicateurs »
--   03618573 « Cours : comparer deux séries, vrai ou faux » (C6-cours-vrai-faux-comparer-deux-series.json) → 2-483, sur « Statistiques > Indicateurs »
--   1b5f3049 « Cours : histogramme et polygone des fréquences cumulées » (C7-cours-carte-histogramme-et-polygone.json) → 2-372, sur « Statistiques > Représenter des données »
--   7b42334c « Cours : histogramme et polygone, vrai ou faux » (C8-cours-vrai-faux-histogramme-et-polygone.json) → 2-480, sur « Statistiques > Représenter des données »
--   59aeea3b « Cours : série regroupée en classes, moyenne et médiane » (C9-cours-carte-serie-en-classes-moyenne-et-mediane.json) → 2-481, sur « Statistiques > Indicateurs > moyenne »
--   8a679d73 « Méthode : moyenne, que faire ? » (M1-methode-moyenne-que-faire.json) → 2-371, sur « Statistiques > Indicateurs > moyenne »
--   0fee9472 « Méthode : comparer deux séries, quel couple d'indicateurs ? » (M2-methode-quel-couple-d-indicateurs.json) → 2-483, sur « Statistiques > Indicateurs »
--   87b78c87 « Méthode : série regroupée en classes, que faire ? » (M3-methode-serie-en-classes-que-faire.json) → 2-380, sur « Statistiques > Indicateurs > moyenne »
--   1e52357e « Méthode : estimer la médiane d'une série en classes, ranger les étapes » (M4-methode-estimer-la-mediane-ranger-les-etapes.json) → 2-482, sur « Statistiques > Indicateurs > médiane »
--   72351dea « Problème : choisir en comparant deux séries » (P1-probleme-choisir-en-comparant-deux-series.json) → 2-382, sur « Statistiques > Indicateurs »
--   983abcaf « Problème : comparer deux séries regroupées en classes » (P2-probleme-comparer-deux-series-en-classes.json) → 2-484, sur « Statistiques > Indicateurs »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-statistiques. État relevé en prod le 2026-12-15.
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
--   from (values ('03618573-7321-49cf-822d-0b9358720a87'::uuid), ('0fee9472-6b2c-41f4-a85e-c12c3c8dd28e'::uuid), ('1b5f3049-a29f-4378-88fa-2a1130c4035c'::uuid), ('1ddf555c-fd82-4ded-9db6-ee3fb4aedc94'::uuid), ('1e52357e-bb6c-42f3-a200-cbb7d9e8e9e8'::uuid), ('2eaa5bf0-5ee4-4345-82a5-9973327947b6'::uuid), ('3c23ffa2-fbf8-4df3-bd4d-9eb1df4a47aa'::uuid), ('59aeea3b-0fed-4089-9e48-75301e663ce3'::uuid), ('6a892098-2587-4a81-87a6-b9d11cf1d635'::uuid), ('72351dea-4c77-403a-999a-7646a45e66ab'::uuid), ('7b42334c-bf33-42e9-b8a2-81bafe43eb50'::uuid), ('87b78c87-c86d-4916-b910-ac24c6edd569'::uuid), ('8a679d73-d155-44cd-88b4-9ec9f45c3dff'::uuid), ('983abcaf-0337-4331-9dd9-191255914a32'::uuid), ('aa37aa1c-48ff-4092-85a0-ef4d2738a7da'::uuid), ('d1053c70-a028-4b56-880a-98ac47e03902'::uuid), ('d751d7b3-f0b5-443f-9446-d922cc616aae'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('d1053c70-a028-4b56-880a-98ac47e03902'::uuid, '2-481'),
-- 	('aa37aa1c-48ff-4092-85a0-ef4d2738a7da'::uuid, '2-369'),
-- 	('6a892098-2587-4a81-87a6-b9d11cf1d635'::uuid, '2-381'),
-- 	('d751d7b3-f0b5-443f-9446-d922cc616aae'::uuid, '2-371'),
-- 	('1ddf555c-fd82-4ded-9db6-ee3fb4aedc94'::uuid, '2-370'),
-- 	('3c23ffa2-fbf8-4df3-bd4d-9eb1df4a47aa'::uuid, '2-370'),
-- 	('2eaa5bf0-5ee4-4345-82a5-9973327947b6'::uuid, '2-382'),
-- 	('03618573-7321-49cf-822d-0b9358720a87'::uuid, '2-483'),
-- 	('1b5f3049-a29f-4378-88fa-2a1130c4035c'::uuid, '2-372'),
-- 	('7b42334c-bf33-42e9-b8a2-81bafe43eb50'::uuid, '2-480'),
-- 	('59aeea3b-0fed-4089-9e48-75301e663ce3'::uuid, '2-481'),
-- 	('8a679d73-d155-44cd-88b4-9ec9f45c3dff'::uuid, '2-371'),
-- 	('0fee9472-6b2c-41f4-a85e-c12c3c8dd28e'::uuid, '2-483'),
-- 	('87b78c87-c86d-4916-b910-ac24c6edd569'::uuid, '2-380'),
-- 	('1e52357e-bb6c-42f3-a200-cbb7d9e8e9e8'::uuid, '2-482'),
-- 	('72351dea-4c77-403a-999a-7646a45e66ab'::uuid, '2-382'),
-- 	('983abcaf-0337-4331-9dd9-191255914a32'::uuid, '2-484')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('d1053c70-a028-4b56-880a-98ac47e03902'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('aa37aa1c-48ff-4092-85a0-ef4d2738a7da'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('6a892098-2587-4a81-87a6-b9d11cf1d635'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('d751d7b3-f0b5-443f-9446-d922cc616aae'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('1ddf555c-fd82-4ded-9db6-ee3fb4aedc94'::uuid, 'Statistiques', 'Indicateurs', 'écart-type'::text),
-- 	('3c23ffa2-fbf8-4df3-bd4d-9eb1df4a47aa'::uuid, 'Statistiques', 'Indicateurs', 'écart-type'::text),
-- 	('2eaa5bf0-5ee4-4345-82a5-9973327947b6'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('03618573-7321-49cf-822d-0b9358720a87'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('1b5f3049-a29f-4378-88fa-2a1130c4035c'::uuid, 'Statistiques', 'Représenter des données', null::text),
-- 	('7b42334c-bf33-42e9-b8a2-81bafe43eb50'::uuid, 'Statistiques', 'Représenter des données', null::text),
-- 	('59aeea3b-0fed-4089-9e48-75301e663ce3'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('8a679d73-d155-44cd-88b4-9ec9f45c3dff'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('0fee9472-6b2c-41f4-a85e-c12c3c8dd28e'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('87b78c87-c86d-4916-b910-ac24c6edd569'::uuid, 'Statistiques', 'Indicateurs', 'moyenne'::text),
-- 	('1e52357e-bb6c-42f3-a200-cbb7d9e8e9e8'::uuid, 'Statistiques', 'Indicateurs', 'médiane'::text),
-- 	('72351dea-4c77-403a-999a-7646a45e66ab'::uuid, 'Statistiques', 'Indicateurs', null::text),
-- 	('983abcaf-0337-4331-9dd9-191255914a32'::uuid, 'Statistiques', 'Indicateurs', null::text)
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
	('d1053c70-a028-4b56-880a-98ac47e03902', 'Statistiques', 'Indicateurs', 'moyenne'),
	('aa37aa1c-48ff-4092-85a0-ef4d2738a7da', 'Statistiques', 'Indicateurs', 'moyenne'),
	('6a892098-2587-4a81-87a6-b9d11cf1d635', 'Statistiques', 'Indicateurs', 'médiane'),
	('d751d7b3-f0b5-443f-9446-d922cc616aae', 'Statistiques', 'Indicateurs', 'moyenne'),
	('1ddf555c-fd82-4ded-9db6-ee3fb4aedc94', 'Statistiques', 'Indicateurs', 'écart-type'),
	('3c23ffa2-fbf8-4df3-bd4d-9eb1df4a47aa', 'Statistiques', 'Indicateurs', 'écart-type'),
	('2eaa5bf0-5ee4-4345-82a5-9973327947b6', 'Statistiques', 'Indicateurs', null),
	('03618573-7321-49cf-822d-0b9358720a87', 'Statistiques', 'Indicateurs', null),
	('1b5f3049-a29f-4378-88fa-2a1130c4035c', 'Statistiques', 'Représenter des données', null),
	('7b42334c-bf33-42e9-b8a2-81bafe43eb50', 'Statistiques', 'Représenter des données', null),
	('59aeea3b-0fed-4089-9e48-75301e663ce3', 'Statistiques', 'Indicateurs', 'moyenne'),
	('8a679d73-d155-44cd-88b4-9ec9f45c3dff', 'Statistiques', 'Indicateurs', 'moyenne'),
	('0fee9472-6b2c-41f4-a85e-c12c3c8dd28e', 'Statistiques', 'Indicateurs', null),
	('87b78c87-c86d-4916-b910-ac24c6edd569', 'Statistiques', 'Indicateurs', 'moyenne'),
	('1e52357e-bb6c-42f3-a200-cbb7d9e8e9e8', 'Statistiques', 'Indicateurs', 'médiane'),
	('72351dea-4c77-403a-999a-7646a45e66ab', 'Statistiques', 'Indicateurs', null),
	('983abcaf-0337-4331-9dd9-191255914a32', 'Statistiques', 'Indicateurs', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('d1053c70-a028-4b56-880a-98ac47e03902', '2-481'),
	('aa37aa1c-48ff-4092-85a0-ef4d2738a7da', '2-369'),
	('6a892098-2587-4a81-87a6-b9d11cf1d635', '2-381'),
	('d751d7b3-f0b5-443f-9446-d922cc616aae', '2-371'),
	('1ddf555c-fd82-4ded-9db6-ee3fb4aedc94', '2-370'),
	('3c23ffa2-fbf8-4df3-bd4d-9eb1df4a47aa', '2-370'),
	('2eaa5bf0-5ee4-4345-82a5-9973327947b6', '2-382'),
	('03618573-7321-49cf-822d-0b9358720a87', '2-483'),
	('1b5f3049-a29f-4378-88fa-2a1130c4035c', '2-372'),
	('7b42334c-bf33-42e9-b8a2-81bafe43eb50', '2-480'),
	('59aeea3b-0fed-4089-9e48-75301e663ce3', '2-481'),
	('8a679d73-d155-44cd-88b4-9ec9f45c3dff', '2-371'),
	('0fee9472-6b2c-41f4-a85e-c12c3c8dd28e', '2-483'),
	('87b78c87-c86d-4916-b910-ac24c6edd569', '2-380'),
	('1e52357e-bb6c-42f3-a200-cbb7d9e8e9e8', '2-482'),
	('72351dea-4c77-403a-999a-7646a45e66ab', '2-382'),
	('983abcaf-0337-4331-9dd9-191255914a32', '2-484');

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
	if v_presents not in (0, 17) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 17', v_presents;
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
