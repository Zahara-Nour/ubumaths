-- ============================================================================
-- Lot 3_series_probabilites : nœud et tag de 15 modèle(s)
-- ============================================================================
--   6f76aeac « Se servir d'une probabilité estimée par une fréquence » (A1-se-servir-d-une-probabilite-estimee.json) → 3-035, sur « Probabilités > Expériences aléatoires > fréquences »
--   9f4ddef8 « Scratch : que simule ce programme ? » (ALG1-scratch-que-simule-ce-programme.json) → 3-051, sur « Algorithmique > Variables et instructions »
--   10e7dfde « Scratch : la fréquence affichée par une simulation » (ALG2-scratch-la-frequence-affichee.json) → 3-051, sur « Algorithmique > Variables et instructions »
--   2e131398 « Scratch : compléter une simulation de deux dés » (ALG3-scratch-completer-une-simulation-de-deux-des.json) → 3-051, sur « Algorithmique > Variables et instructions »
--   72267870 « Carte : réunion et intersection d'évènements » (C1-cours-carte-reunion-intersection.json) → 3-033, sur « Probabilités > Expériences aléatoires > événements »
--   964ccd10 « Cours : vrai ou faux sur la réunion et l'intersection » (C2-cours-vrai-faux-reunion-intersection.json) → 3-033, sur « Probabilités > Expériences aléatoires > événements »
--   67cefcc5 « Cours : compléter la relation entre P(A ∪ B) et P(A ∩ B) » (C3-cours-completer-la-relation.json) → 3-033, sur « Probabilités > Expériences aléatoires > événements »
--   6df4332a « Carte : la stabilisation des fréquences » (C4-cours-carte-stabilisation-des-frequences.json) → 3-035, sur « Probabilités > Expériences aléatoires > fréquences »
--   b13443bb « Cours : vrai ou faux sur la stabilisation des fréquences » (C5-cours-vrai-faux-stabilisation-des-frequences.json) → 3-035, sur « Probabilités > Expériences aléatoires > fréquences »
--   56a8a031 « Cours : vrai ou faux sur les épreuves indépendantes (3e) » (C6-cours-vrai-faux-epreuves-independantes.json) → 3-034, sur « Probabilités > Expériences aléatoires > fréquences »
--   ff9aafea « Méthode : que calculer avec P(A ∪ B) + P(A ∩ B) = P(A) + P(B) ? » (M1-methode-que-calculer-avec-la-relation.json) → 3-033, sur « Probabilités > Expériences aléatoires > événements »
--   d6143143 « Méthode : compter les issues de « A ou B » dans un tableau » (M2-methode-compter-a-ou-b-dans-un-tableau.json) → 3-033, sur « Probabilités > Expériences aléatoires > événements »
--   bbbb824e « Méthode : les étapes pour calculer P(A ∪ B) » (M3-methode-ranger-calculer-p-a-ou-b.json) → 3-033, sur « Probabilités > Expériences aléatoires > événements »
--   84f79eda « Méthode : estimer une probabilité par une fréquence » (M4-methode-estimer-une-probabilite.json) → 3-035, sur « Probabilités > Expériences aléatoires > fréquences »
--   57d6c759 « Méthode : quel tirage au hasard pour simuler l'expérience ? » (M5-methode-quel-tirage-pour-simuler.json) → 3-034, sur « Probabilités > Expériences aléatoires > fréquences »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-probabilites. État relevé en prod le 2026-12-15.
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
--   from (values ('10e7dfde-ad18-4a69-8d1c-c1a7e01573df'::uuid), ('2e131398-4d34-41a0-862c-b189b94c6e1d'::uuid), ('56a8a031-4d22-41fa-a156-1962f2c7e903'::uuid), ('57d6c759-5886-4ff9-845b-718967a5b3f2'::uuid), ('67cefcc5-74aa-4521-bfe0-1b6444b1d00b'::uuid), ('6df4332a-e12f-4b17-a619-d67517f8504e'::uuid), ('6f76aeac-4b39-484b-9d2d-56512002dab8'::uuid), ('72267870-9303-4a64-8368-f9f1582ad63d'::uuid), ('84f79eda-d97f-4b24-975e-c4dd25f62dbc'::uuid), ('964ccd10-626b-4460-94e8-a83402b4888a'::uuid), ('9f4ddef8-eac7-4aba-8789-0365acb0c435'::uuid), ('b13443bb-49d2-48c9-8ea5-00501dfa06f4'::uuid), ('bbbb824e-4827-402f-b142-69705dc934ea'::uuid), ('d6143143-a7c9-444e-85c0-4c5aaf6ab839'::uuid), ('ff9aafea-cb21-4ada-9048-05c0506cf7ee'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('6f76aeac-4b39-484b-9d2d-56512002dab8'::uuid, '3-035'),
-- 	('9f4ddef8-eac7-4aba-8789-0365acb0c435'::uuid, '3-051'),
-- 	('10e7dfde-ad18-4a69-8d1c-c1a7e01573df'::uuid, '3-051'),
-- 	('2e131398-4d34-41a0-862c-b189b94c6e1d'::uuid, '3-051'),
-- 	('72267870-9303-4a64-8368-f9f1582ad63d'::uuid, '3-033'),
-- 	('964ccd10-626b-4460-94e8-a83402b4888a'::uuid, '3-033'),
-- 	('67cefcc5-74aa-4521-bfe0-1b6444b1d00b'::uuid, '3-033'),
-- 	('6df4332a-e12f-4b17-a619-d67517f8504e'::uuid, '3-035'),
-- 	('b13443bb-49d2-48c9-8ea5-00501dfa06f4'::uuid, '3-035'),
-- 	('56a8a031-4d22-41fa-a156-1962f2c7e903'::uuid, '3-034'),
-- 	('ff9aafea-cb21-4ada-9048-05c0506cf7ee'::uuid, '3-033'),
-- 	('d6143143-a7c9-444e-85c0-4c5aaf6ab839'::uuid, '3-033'),
-- 	('bbbb824e-4827-402f-b142-69705dc934ea'::uuid, '3-033'),
-- 	('84f79eda-d97f-4b24-975e-c4dd25f62dbc'::uuid, '3-035'),
-- 	('57d6c759-5886-4ff9-845b-718967a5b3f2'::uuid, '3-034')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('6f76aeac-4b39-484b-9d2d-56512002dab8'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text),
-- 	('9f4ddef8-eac7-4aba-8789-0365acb0c435'::uuid, 'Algorithmique', 'Variables et instructions', null::text),
-- 	('10e7dfde-ad18-4a69-8d1c-c1a7e01573df'::uuid, 'Algorithmique', 'Variables et instructions', null::text),
-- 	('2e131398-4d34-41a0-862c-b189b94c6e1d'::uuid, 'Algorithmique', 'Variables et instructions', null::text),
-- 	('72267870-9303-4a64-8368-f9f1582ad63d'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('964ccd10-626b-4460-94e8-a83402b4888a'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('67cefcc5-74aa-4521-bfe0-1b6444b1d00b'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('6df4332a-e12f-4b17-a619-d67517f8504e'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text),
-- 	('b13443bb-49d2-48c9-8ea5-00501dfa06f4'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text),
-- 	('56a8a031-4d22-41fa-a156-1962f2c7e903'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text),
-- 	('ff9aafea-cb21-4ada-9048-05c0506cf7ee'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('d6143143-a7c9-444e-85c0-4c5aaf6ab839'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('bbbb824e-4827-402f-b142-69705dc934ea'::uuid, 'Probabilités', 'Expériences aléatoires', 'événements'::text),
-- 	('84f79eda-d97f-4b24-975e-c4dd25f62dbc'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text),
-- 	('57d6c759-5886-4ff9-845b-718967a5b3f2'::uuid, 'Probabilités', 'Expériences aléatoires', 'fréquences'::text)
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
	('6f76aeac-4b39-484b-9d2d-56512002dab8', 'Probabilités', 'Expériences aléatoires', 'fréquences'),
	('9f4ddef8-eac7-4aba-8789-0365acb0c435', 'Algorithmique', 'Variables et instructions', null),
	('10e7dfde-ad18-4a69-8d1c-c1a7e01573df', 'Algorithmique', 'Variables et instructions', null),
	('2e131398-4d34-41a0-862c-b189b94c6e1d', 'Algorithmique', 'Variables et instructions', null),
	('72267870-9303-4a64-8368-f9f1582ad63d', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('964ccd10-626b-4460-94e8-a83402b4888a', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('67cefcc5-74aa-4521-bfe0-1b6444b1d00b', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('6df4332a-e12f-4b17-a619-d67517f8504e', 'Probabilités', 'Expériences aléatoires', 'fréquences'),
	('b13443bb-49d2-48c9-8ea5-00501dfa06f4', 'Probabilités', 'Expériences aléatoires', 'fréquences'),
	('56a8a031-4d22-41fa-a156-1962f2c7e903', 'Probabilités', 'Expériences aléatoires', 'fréquences'),
	('ff9aafea-cb21-4ada-9048-05c0506cf7ee', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('d6143143-a7c9-444e-85c0-4c5aaf6ab839', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('bbbb824e-4827-402f-b142-69705dc934ea', 'Probabilités', 'Expériences aléatoires', 'événements'),
	('84f79eda-d97f-4b24-975e-c4dd25f62dbc', 'Probabilités', 'Expériences aléatoires', 'fréquences'),
	('57d6c759-5886-4ff9-845b-718967a5b3f2', 'Probabilités', 'Expériences aléatoires', 'fréquences');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('6f76aeac-4b39-484b-9d2d-56512002dab8', '3-035'),
	('9f4ddef8-eac7-4aba-8789-0365acb0c435', '3-051'),
	('10e7dfde-ad18-4a69-8d1c-c1a7e01573df', '3-051'),
	('2e131398-4d34-41a0-862c-b189b94c6e1d', '3-051'),
	('72267870-9303-4a64-8368-f9f1582ad63d', '3-033'),
	('964ccd10-626b-4460-94e8-a83402b4888a', '3-033'),
	('67cefcc5-74aa-4521-bfe0-1b6444b1d00b', '3-033'),
	('6df4332a-e12f-4b17-a619-d67517f8504e', '3-035'),
	('b13443bb-49d2-48c9-8ea5-00501dfa06f4', '3-035'),
	('56a8a031-4d22-41fa-a156-1962f2c7e903', '3-034'),
	('ff9aafea-cb21-4ada-9048-05c0506cf7ee', '3-033'),
	('d6143143-a7c9-444e-85c0-4c5aaf6ab839', '3-033'),
	('bbbb824e-4827-402f-b142-69705dc934ea', '3-033'),
	('84f79eda-d97f-4b24-975e-c4dd25f62dbc', '3-035'),
	('57d6c759-5886-4ff9-845b-718967a5b3f2', '3-034');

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
