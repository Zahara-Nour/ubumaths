-- ============================================================================
-- Lot 4e-series-pourcentages : nœud et tag de 16 modèle(s)
-- ============================================================================
--   ae09649f « Cours : un pourcentage en écriture décimale » (01-C1-carte-ecriture-decimale.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   f06e81fc « Cours : vrai ou faux sur l'écriture décimale d'un pourcentage » (02-C2-vrai-faux-ecriture-decimale.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   2c3fb909 « Méthode : le raccourci ou le décimal pour t % » (03-M1-methode-raccourci-ou-decimal.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   7eed695f « Pourcentages à virgule, au-delà de 100 % et de tête » (04-A1-pourcentages-virgule-au-dela-de-100.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   6ab980ec « Problème : des pourcentages de la vie courante » (05-P1-probleme-pourcentages-vie-courante.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   2f3fb55e « Cours : retrouver un taux ou une quantité de départ » (06-C3-carte-retrouver-taux-quantite.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   b1f7c958 « Cours : vrai ou faux sur le taux et la quantité de départ » (07-C4-vrai-faux-taux-quantite.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   b06aa4e5 « Méthode : quel calcul pour le taux ou la quantité de départ ? » (08-M2-methode-taux-ou-quantite.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   c8d4c7e8 « Quel pourcentage d'une quantité ? » (09-A2-quel-pourcentage.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   b193d6e2 « Retrouver une quantité dont on connaît un pourcentage » (10-A3-retrouver-une-quantite.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   1d61e49e « Problème : retrouver un prix, un taux ou une capacité » (11-P2-probleme-prix-taux-capacite.json) → 4-056, sur « Proportionnalité > Pourcentages > calculs de pourcentages »
--   dbfa7d50 « Cours : le coefficient multiplicateur » (12-C5-carte-coefficient-multiplicateur.json) → 4-058, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   0fbe4fd3 « Cours : vrai ou faux sur le coefficient multiplicateur » (13-C6-vrai-faux-coefficient-multiplicateur.json) → 4-058, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   08eb0cb4 « Méthode : du taux au coefficient et du coefficient au taux » (14-M3-methode-taux-et-coefficient.json) → 4-057, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   348422f6 « Méthode : calculer une évolution avec le coefficient » (15-M4-methode-evolution-coefficient.json) → 4-080, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   1cc70556 « Problème : TVA, population, soldes et salaire » (16-P3-probleme-tva-population-soldes-salaire.json) → 4-057, sur « Proportionnalité > Évolutions > variations en pourcentage »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-pourcentages. État relevé en prod le 2026-12-22.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé (et, dans les deux cas, le statut du relevé), sinon une retouche
-- faite depuis à la main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent), rend les modèles sans nœud (gardé : seulement s'ils sont
-- encore sur le nœud posé ici), rend les niveaux d'avant (gardé : seulement si les niveaux sont
-- encore ceux posés ici). Un modèle dont le statut a changé depuis (publié : les élèves le voient)
-- n'est PAS touché : le défaire à la main. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('08eb0cb4-96d4-46b9-85fc-5f47e9e7139a'::uuid), ('0fbe4fd3-889f-4c58-a819-6a51cfbd4962'::uuid), ('1cc70556-3453-4b27-a010-e3db1c5fbbe8'::uuid), ('1d61e49e-8c2f-4a49-b1d9-17088a231c54'::uuid), ('2c3fb909-09b2-4c5e-ac48-18527a7068d7'::uuid), ('2f3fb55e-e207-4364-b1d6-3b97642dab2b'::uuid), ('348422f6-3aa2-4192-bed6-2d6b59f64e90'::uuid), ('6ab980ec-12e1-4604-8164-ca5f3ff3ea8c'::uuid), ('7eed695f-40d2-49c7-8faa-0f1863817be0'::uuid), ('ae09649f-ffb9-4c82-af3f-1b3edd02c5b4'::uuid), ('b06aa4e5-a564-4cd1-bea2-ea6833625d04'::uuid), ('b193d6e2-30f7-47bc-9fc3-05363b9d8997'::uuid), ('b1f7c958-2892-4d11-b34d-fdd58e9bfeff'::uuid), ('c8d4c7e8-0e5b-4e63-8b34-cd1b63c5167c'::uuid), ('dbfa7d50-c81c-489a-8803-95b4e4ef9432'::uuid), ('f06e81fc-1fcd-41ba-ad7b-cd2b2098f194'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('08eb0cb4-96d4-46b9-85fc-5f47e9e7139a', '0fbe4fd3-889f-4c58-a819-6a51cfbd4962', '1cc70556-3453-4b27-a010-e3db1c5fbbe8', '1d61e49e-8c2f-4a49-b1d9-17088a231c54', '2c3fb909-09b2-4c5e-ac48-18527a7068d7', '2f3fb55e-e207-4364-b1d6-3b97642dab2b', '348422f6-3aa2-4192-bed6-2d6b59f64e90', '6ab980ec-12e1-4604-8164-ca5f3ff3ea8c', '7eed695f-40d2-49c7-8faa-0f1863817be0', 'ae09649f-ffb9-4c82-af3f-1b3edd02c5b4', 'b06aa4e5-a564-4cd1-bea2-ea6833625d04', 'b193d6e2-30f7-47bc-9fc3-05363b9d8997', 'b1f7c958-2892-4d11-b34d-fdd58e9bfeff', 'c8d4c7e8-0e5b-4e63-8b34-cd1b63c5167c', 'dbfa7d50-c81c-489a-8803-95b4e4ef9432', 'f06e81fc-1fcd-41ba-ad7b-cd2b2098f194') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('ae09649f-ffb9-4c82-af3f-1b3edd02c5b4'::uuid, '4-056', 'draft'),
-- 	('f06e81fc-1fcd-41ba-ad7b-cd2b2098f194'::uuid, '4-056', 'draft'),
-- 	('2c3fb909-09b2-4c5e-ac48-18527a7068d7'::uuid, '4-056', 'draft'),
-- 	('7eed695f-40d2-49c7-8faa-0f1863817be0'::uuid, '4-056', 'draft'),
-- 	('6ab980ec-12e1-4604-8164-ca5f3ff3ea8c'::uuid, '4-056', 'draft'),
-- 	('2f3fb55e-e207-4364-b1d6-3b97642dab2b'::uuid, '4-056', 'draft'),
-- 	('b1f7c958-2892-4d11-b34d-fdd58e9bfeff'::uuid, '4-056', 'draft'),
-- 	('b06aa4e5-a564-4cd1-bea2-ea6833625d04'::uuid, '4-056', 'draft'),
-- 	('c8d4c7e8-0e5b-4e63-8b34-cd1b63c5167c'::uuid, '4-056', 'draft'),
-- 	('b193d6e2-30f7-47bc-9fc3-05363b9d8997'::uuid, '4-056', 'draft'),
-- 	('1d61e49e-8c2f-4a49-b1d9-17088a231c54'::uuid, '4-056', 'draft'),
-- 	('dbfa7d50-c81c-489a-8803-95b4e4ef9432'::uuid, '4-058', 'draft'),
-- 	('0fbe4fd3-889f-4c58-a819-6a51cfbd4962'::uuid, '4-058', 'draft'),
-- 	('08eb0cb4-96d4-46b9-85fc-5f47e9e7139a'::uuid, '4-057', 'draft'),
-- 	('348422f6-3aa2-4192-bed6-2d6b59f64e90'::uuid, '4-080', 'draft'),
-- 	('1cc70556-3453-4b27-a010-e3db1c5fbbe8'::uuid, '4-057', 'draft')
--  ) as r(id, code, statut)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = r.statut;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('ae09649f-ffb9-4c82-af3f-1b3edd02c5b4'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('f06e81fc-1fcd-41ba-ad7b-cd2b2098f194'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('2c3fb909-09b2-4c5e-ac48-18527a7068d7'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('7eed695f-40d2-49c7-8faa-0f1863817be0'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('6ab980ec-12e1-4604-8164-ca5f3ff3ea8c'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('2f3fb55e-e207-4364-b1d6-3b97642dab2b'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('b1f7c958-2892-4d11-b34d-fdd58e9bfeff'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('b06aa4e5-a564-4cd1-bea2-ea6833625d04'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('c8d4c7e8-0e5b-4e63-8b34-cd1b63c5167c'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('b193d6e2-30f7-47bc-9fc3-05363b9d8997'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('1d61e49e-8c2f-4a49-b1d9-17088a231c54'::uuid, 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'::text),
-- 	('dbfa7d50-c81c-489a-8803-95b4e4ef9432'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('0fbe4fd3-889f-4c58-a819-6a51cfbd4962'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('08eb0cb4-96d4-46b9-85fc-5f47e9e7139a'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('348422f6-3aa2-4192-bed6-2d6b59f64e90'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text),
-- 	('1cc70556-3453-4b27-a010-e3db1c5fbbe8'::uuid, 'Proportionnalité', 'Évolutions', 'variations en pourcentage'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.status = 'draft'
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique (TOUT ou RIEN) et qui borne `set local` et les verrous. Les verrous sont pris ligne
-- par ligne.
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
	('ae09649f-ffb9-4c82-af3f-1b3edd02c5b4', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('f06e81fc-1fcd-41ba-ad7b-cd2b2098f194', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('2c3fb909-09b2-4c5e-ac48-18527a7068d7', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('7eed695f-40d2-49c7-8faa-0f1863817be0', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('6ab980ec-12e1-4604-8164-ca5f3ff3ea8c', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('2f3fb55e-e207-4364-b1d6-3b97642dab2b', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('b1f7c958-2892-4d11-b34d-fdd58e9bfeff', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('b06aa4e5-a564-4cd1-bea2-ea6833625d04', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('c8d4c7e8-0e5b-4e63-8b34-cd1b63c5167c', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('b193d6e2-30f7-47bc-9fc3-05363b9d8997', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('1d61e49e-8c2f-4a49-b1d9-17088a231c54', 'Proportionnalité', 'Pourcentages', 'calculs de pourcentages'),
	('dbfa7d50-c81c-489a-8803-95b4e4ef9432', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('0fbe4fd3-889f-4c58-a819-6a51cfbd4962', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('08eb0cb4-96d4-46b9-85fc-5f47e9e7139a', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('348422f6-3aa2-4192-bed6-2d6b59f64e90', 'Proportionnalité', 'Évolutions', 'variations en pourcentage'),
	('1cc70556-3453-4b27-a010-e3db1c5fbbe8', 'Proportionnalité', 'Évolutions', 'variations en pourcentage');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('ae09649f-ffb9-4c82-af3f-1b3edd02c5b4', '4-056'),
	('f06e81fc-1fcd-41ba-ad7b-cd2b2098f194', '4-056'),
	('2c3fb909-09b2-4c5e-ac48-18527a7068d7', '4-056'),
	('7eed695f-40d2-49c7-8faa-0f1863817be0', '4-056'),
	('6ab980ec-12e1-4604-8164-ca5f3ff3ea8c', '4-056'),
	('2f3fb55e-e207-4364-b1d6-3b97642dab2b', '4-056'),
	('b1f7c958-2892-4d11-b34d-fdd58e9bfeff', '4-056'),
	('b06aa4e5-a564-4cd1-bea2-ea6833625d04', '4-056'),
	('c8d4c7e8-0e5b-4e63-8b34-cd1b63c5167c', '4-056'),
	('b193d6e2-30f7-47bc-9fc3-05363b9d8997', '4-056'),
	('1d61e49e-8c2f-4a49-b1d9-17088a231c54', '4-056'),
	('dbfa7d50-c81c-489a-8803-95b4e4ef9432', '4-058'),
	('0fbe4fd3-889f-4c58-a819-6a51cfbd4962', '4-058'),
	('08eb0cb4-96d4-46b9-85fc-5f47e9e7139a', '4-057'),
	('348422f6-3aa2-4192-bed6-2d6b59f64e90', '4-080'),
	('1cc70556-3453-4b27-a010-e3db1c5fbbe8', '4-057');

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

-- ---- 3. Gardes : présence TOUT ou RIEN, brouillon, sans nœud, sans aucun tag --------------
do $garde$
declare v_presents integer; v_publies integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 16) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 16', v_presents;
	end if;
	-- Publié entre le relevé et db:migrate : les élèves le verraient déjà, le ranger change ce
	-- qu'ils voient. Il se range alors à la main.
	select count(*) into v_publies from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status <> 'draft';
	if v_publies <> 0 then
		raise exception 'modèles plus en brouillon depuis le relevé : %', v_publies;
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
