-- ============================================================================
-- Lot 5_series_fonctions : nœud et tag de 19 modèle(s)
-- ============================================================================
--   4a49b0ed « Cours : « en fonction de » (carte) » (01-C1-carte-en-fonction-de.json) → 5-092, sur « Fonctions > Généralités sur les fonctions »
--   52b96756 « Cours : vrai ou faux sur « en fonction de » » (02-C2-vrai-faux-en-fonction-de.json) → 5-092, sur « Fonctions > Généralités sur les fonctions »
--   9c2cff36 « Cours : lire un tableau de valeurs (carte) » (03-C3-carte-lire-un-tableau.json) → 5-094, sur « Fonctions > Généralités sur les fonctions »
--   0353be89 « Cours : vrai ou faux sur la lecture d'un tableau de valeurs » (04-C4-vrai-faux-lire-un-tableau.json) → 5-142, sur « Fonctions > Généralités sur les fonctions »
--   d23db0d3 « Méthode : où lire dans un tableau de valeurs ? » (05-M1-methode-ou-lire-un-tableau.json) → 5-094, sur « Fonctions > Généralités sur les fonctions »
--   ebc74060 « Cours : produire un tableau de valeurs (carte) » (06-C5-carte-produire-un-tableau.json) → 5-093, sur « Fonctions > Généralités sur les fonctions »
--   843e3f5f « Cours : vrai ou faux sur la production d'un tableau de valeurs » (07-C6-vrai-faux-produire-un-tableau.json) → 5-097, sur « Fonctions > Généralités sur les fonctions »
--   c107b79b « Méthode : compléter un tableau de valeurs à partir d'une formule » (08-M2-methode-completer-un-tableau.json) → 5-097, sur « Fonctions > Généralités sur les fonctions »
--   e842992f « Cours : vrai ou faux sur la formule d'une dépendance » (09-C7-vrai-faux-formule.json) → 5-098, sur « Fonctions > Généralités sur les fonctions »
--   2ebe8c07 « Méthode : quelle forme pour la formule d'une dépendance ? » (10-M3-methode-forme-formule.json) → 5-098, sur « Fonctions > Généralités sur les fonctions »
--   01910d3b « Problème : une formule pour comparer deux tarifs » (11-P1-comparer-deux-tarifs.json) → 5-098, sur « Fonctions > Généralités sur les fonctions »
--   f5d91090 « Programme : entrée, sortie et tableau de valeurs » (12-AL1-programme-tableau-de-valeurs.json) → 5-101, sur « Algorithmique > Variables et instructions »
--   776f25d6 « Cours : le graphique cartésien (carte) » (13-C8-carte-graphique-cartesien.json) → 5-096, sur « Fonctions > Généralités sur les fonctions »
--   904aef8d « Cours : vrai ou faux sur le graphique cartésien » (14-C9-vrai-faux-graphique-cartesien.json) → 5-095, sur « Fonctions > Généralités sur les fonctions »
--   b8ebd3d2 « Méthode : lire un graphique cartésien » (15-M4-methode-lire-un-graphique.json) → 5-096, sur « Fonctions > Généralités sur les fonctions »
--   b4618d43 « Cours : interpréter un graphique cartésien (carte) » (16-C10-carte-interpreter-un-graphique.json) → 5-143, sur « Fonctions > Généralités sur les fonctions »
--   e90ff077 « Cours : vrai ou faux sur l'interprétation d'un graphique » (17-C11-vrai-faux-interpreter-un-graphique.json) → 5-143, sur « Fonctions > Généralités sur les fonctions »
--   6376f89f « Méthode : répondre à une question sur un graphique » (18-M5-methode-question-sur-un-graphique.json) → 5-143, sur « Fonctions > Généralités sur les fonctions »
--   e7389720 « Problème : lire et interpréter une courbe en situation » (19-P2-lire-et-interpreter-une-courbe.json) → 5-143, sur « Fonctions > Généralités sur les fonctions »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-fonctions. État relevé en prod le 2026-12-22.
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
--   from (values ('01910d3b-3b7e-4d69-ab44-a6b72b1b1ebe'::uuid), ('0353be89-220e-4e84-b772-f57119a56b4c'::uuid), ('2ebe8c07-edc3-418e-abd2-0b68c7077387'::uuid), ('4a49b0ed-09ea-479e-a299-a68f41e05077'::uuid), ('52b96756-ebbd-459c-94e9-4c3c1cbe0591'::uuid), ('6376f89f-a839-43b2-824c-2d2f411c43fd'::uuid), ('776f25d6-42aa-477b-9bf2-6098fd2056ec'::uuid), ('843e3f5f-5ec9-4ab8-abea-c6f4ba556b27'::uuid), ('904aef8d-7031-47b3-9340-ba82f38f7282'::uuid), ('9c2cff36-aba3-478b-95a3-d2759e449612'::uuid), ('b4618d43-daa5-46f3-9d88-54bd932c1c9a'::uuid), ('b8ebd3d2-ed4b-4e63-906a-ffa1bb0cc9ec'::uuid), ('c107b79b-5a4f-47d3-8b0a-e1d9f18f1412'::uuid), ('d23db0d3-2515-40ee-879d-ac9d85f4e9b4'::uuid), ('e7389720-1c1e-40be-92d3-a31f4cf1d1a8'::uuid), ('e842992f-b98e-41d8-95eb-b170cdef3c43'::uuid), ('e90ff077-ce06-44a9-b835-d3793d9d8044'::uuid), ('ebc74060-1ef3-450f-84d9-ba88004ae254'::uuid), ('f5d91090-b5f5-4f10-8ed2-a77b2d467187'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('01910d3b-3b7e-4d69-ab44-a6b72b1b1ebe', '0353be89-220e-4e84-b772-f57119a56b4c', '2ebe8c07-edc3-418e-abd2-0b68c7077387', '4a49b0ed-09ea-479e-a299-a68f41e05077', '52b96756-ebbd-459c-94e9-4c3c1cbe0591', '6376f89f-a839-43b2-824c-2d2f411c43fd', '776f25d6-42aa-477b-9bf2-6098fd2056ec', '843e3f5f-5ec9-4ab8-abea-c6f4ba556b27', '904aef8d-7031-47b3-9340-ba82f38f7282', '9c2cff36-aba3-478b-95a3-d2759e449612', 'b4618d43-daa5-46f3-9d88-54bd932c1c9a', 'b8ebd3d2-ed4b-4e63-906a-ffa1bb0cc9ec', 'c107b79b-5a4f-47d3-8b0a-e1d9f18f1412', 'd23db0d3-2515-40ee-879d-ac9d85f4e9b4', 'e7389720-1c1e-40be-92d3-a31f4cf1d1a8', 'e842992f-b98e-41d8-95eb-b170cdef3c43', 'e90ff077-ce06-44a9-b835-d3793d9d8044', 'ebc74060-1ef3-450f-84d9-ba88004ae254', 'f5d91090-b5f5-4f10-8ed2-a77b2d467187') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('4a49b0ed-09ea-479e-a299-a68f41e05077'::uuid, '5-092', 'draft'),
-- 	('52b96756-ebbd-459c-94e9-4c3c1cbe0591'::uuid, '5-092', 'draft'),
-- 	('9c2cff36-aba3-478b-95a3-d2759e449612'::uuid, '5-094', 'draft'),
-- 	('0353be89-220e-4e84-b772-f57119a56b4c'::uuid, '5-142', 'draft'),
-- 	('d23db0d3-2515-40ee-879d-ac9d85f4e9b4'::uuid, '5-094', 'draft'),
-- 	('ebc74060-1ef3-450f-84d9-ba88004ae254'::uuid, '5-093', 'draft'),
-- 	('843e3f5f-5ec9-4ab8-abea-c6f4ba556b27'::uuid, '5-097', 'draft'),
-- 	('c107b79b-5a4f-47d3-8b0a-e1d9f18f1412'::uuid, '5-097', 'draft'),
-- 	('e842992f-b98e-41d8-95eb-b170cdef3c43'::uuid, '5-098', 'draft'),
-- 	('2ebe8c07-edc3-418e-abd2-0b68c7077387'::uuid, '5-098', 'draft'),
-- 	('01910d3b-3b7e-4d69-ab44-a6b72b1b1ebe'::uuid, '5-098', 'draft'),
-- 	('f5d91090-b5f5-4f10-8ed2-a77b2d467187'::uuid, '5-101', 'draft'),
-- 	('776f25d6-42aa-477b-9bf2-6098fd2056ec'::uuid, '5-096', 'draft'),
-- 	('904aef8d-7031-47b3-9340-ba82f38f7282'::uuid, '5-095', 'draft'),
-- 	('b8ebd3d2-ed4b-4e63-906a-ffa1bb0cc9ec'::uuid, '5-096', 'draft'),
-- 	('b4618d43-daa5-46f3-9d88-54bd932c1c9a'::uuid, '5-143', 'draft'),
-- 	('e90ff077-ce06-44a9-b835-d3793d9d8044'::uuid, '5-143', 'draft'),
-- 	('6376f89f-a839-43b2-824c-2d2f411c43fd'::uuid, '5-143', 'draft'),
-- 	('e7389720-1c1e-40be-92d3-a31f4cf1d1a8'::uuid, '5-143', 'draft')
--  ) as r(id, code, statut)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = r.statut;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('4a49b0ed-09ea-479e-a299-a68f41e05077'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('52b96756-ebbd-459c-94e9-4c3c1cbe0591'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('9c2cff36-aba3-478b-95a3-d2759e449612'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('0353be89-220e-4e84-b772-f57119a56b4c'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('d23db0d3-2515-40ee-879d-ac9d85f4e9b4'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('ebc74060-1ef3-450f-84d9-ba88004ae254'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('843e3f5f-5ec9-4ab8-abea-c6f4ba556b27'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('c107b79b-5a4f-47d3-8b0a-e1d9f18f1412'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('e842992f-b98e-41d8-95eb-b170cdef3c43'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('2ebe8c07-edc3-418e-abd2-0b68c7077387'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('01910d3b-3b7e-4d69-ab44-a6b72b1b1ebe'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('f5d91090-b5f5-4f10-8ed2-a77b2d467187'::uuid, 'Algorithmique', 'Variables et instructions', null::text),
-- 	('776f25d6-42aa-477b-9bf2-6098fd2056ec'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('904aef8d-7031-47b3-9340-ba82f38f7282'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('b8ebd3d2-ed4b-4e63-906a-ffa1bb0cc9ec'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('b4618d43-daa5-46f3-9d88-54bd932c1c9a'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('e90ff077-ce06-44a9-b835-d3793d9d8044'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('6376f89f-a839-43b2-824c-2d2f411c43fd'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text),
-- 	('e7389720-1c1e-40be-92d3-a31f4cf1d1a8'::uuid, 'Fonctions', 'Généralités sur les fonctions', null::text)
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
	('4a49b0ed-09ea-479e-a299-a68f41e05077', 'Fonctions', 'Généralités sur les fonctions', null),
	('52b96756-ebbd-459c-94e9-4c3c1cbe0591', 'Fonctions', 'Généralités sur les fonctions', null),
	('9c2cff36-aba3-478b-95a3-d2759e449612', 'Fonctions', 'Généralités sur les fonctions', null),
	('0353be89-220e-4e84-b772-f57119a56b4c', 'Fonctions', 'Généralités sur les fonctions', null),
	('d23db0d3-2515-40ee-879d-ac9d85f4e9b4', 'Fonctions', 'Généralités sur les fonctions', null),
	('ebc74060-1ef3-450f-84d9-ba88004ae254', 'Fonctions', 'Généralités sur les fonctions', null),
	('843e3f5f-5ec9-4ab8-abea-c6f4ba556b27', 'Fonctions', 'Généralités sur les fonctions', null),
	('c107b79b-5a4f-47d3-8b0a-e1d9f18f1412', 'Fonctions', 'Généralités sur les fonctions', null),
	('e842992f-b98e-41d8-95eb-b170cdef3c43', 'Fonctions', 'Généralités sur les fonctions', null),
	('2ebe8c07-edc3-418e-abd2-0b68c7077387', 'Fonctions', 'Généralités sur les fonctions', null),
	('01910d3b-3b7e-4d69-ab44-a6b72b1b1ebe', 'Fonctions', 'Généralités sur les fonctions', null),
	('f5d91090-b5f5-4f10-8ed2-a77b2d467187', 'Algorithmique', 'Variables et instructions', null),
	('776f25d6-42aa-477b-9bf2-6098fd2056ec', 'Fonctions', 'Généralités sur les fonctions', null),
	('904aef8d-7031-47b3-9340-ba82f38f7282', 'Fonctions', 'Généralités sur les fonctions', null),
	('b8ebd3d2-ed4b-4e63-906a-ffa1bb0cc9ec', 'Fonctions', 'Généralités sur les fonctions', null),
	('b4618d43-daa5-46f3-9d88-54bd932c1c9a', 'Fonctions', 'Généralités sur les fonctions', null),
	('e90ff077-ce06-44a9-b835-d3793d9d8044', 'Fonctions', 'Généralités sur les fonctions', null),
	('6376f89f-a839-43b2-824c-2d2f411c43fd', 'Fonctions', 'Généralités sur les fonctions', null),
	('e7389720-1c1e-40be-92d3-a31f4cf1d1a8', 'Fonctions', 'Généralités sur les fonctions', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('4a49b0ed-09ea-479e-a299-a68f41e05077', '5-092'),
	('52b96756-ebbd-459c-94e9-4c3c1cbe0591', '5-092'),
	('9c2cff36-aba3-478b-95a3-d2759e449612', '5-094'),
	('0353be89-220e-4e84-b772-f57119a56b4c', '5-142'),
	('d23db0d3-2515-40ee-879d-ac9d85f4e9b4', '5-094'),
	('ebc74060-1ef3-450f-84d9-ba88004ae254', '5-093'),
	('843e3f5f-5ec9-4ab8-abea-c6f4ba556b27', '5-097'),
	('c107b79b-5a4f-47d3-8b0a-e1d9f18f1412', '5-097'),
	('e842992f-b98e-41d8-95eb-b170cdef3c43', '5-098'),
	('2ebe8c07-edc3-418e-abd2-0b68c7077387', '5-098'),
	('01910d3b-3b7e-4d69-ab44-a6b72b1b1ebe', '5-098'),
	('f5d91090-b5f5-4f10-8ed2-a77b2d467187', '5-101'),
	('776f25d6-42aa-477b-9bf2-6098fd2056ec', '5-096'),
	('904aef8d-7031-47b3-9340-ba82f38f7282', '5-095'),
	('b8ebd3d2-ed4b-4e63-906a-ffa1bb0cc9ec', '5-096'),
	('b4618d43-daa5-46f3-9d88-54bd932c1c9a', '5-143'),
	('e90ff077-ce06-44a9-b835-d3793d9d8044', '5-143'),
	('6376f89f-a839-43b2-824c-2d2f411c43fd', '5-143'),
	('e7389720-1c1e-40be-92d3-a31f4cf1d1a8', '5-143');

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
	if v_presents not in (0, 19) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 19', v_presents;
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
