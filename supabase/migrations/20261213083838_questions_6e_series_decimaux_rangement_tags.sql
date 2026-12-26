-- ============================================================================
-- Lot 6e_series_decimaux : nœud et tag de 20 modèle(s)
-- ============================================================================
--   a004259a « Cours : les rangs d'un nombre décimal, du millier au millième » (C1-cours-carte-les-rangs.json) → 6-102, sur « Nombres et calculs > Décimaux : numération > décomposition »
--   f7a47283 « Cours : vrai ou faux sur les arrondis et les encadrements » (C10-cours-vrai-faux-arrondir-encadrer.json) → 6-111, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   723b73bf « Cours : écriture fractionnaire et écriture à virgule d'un nombre décimal » (C2-cours-carte-nombre-decimal.json) → 6-104, sur « Nombres et calculs > Décimaux : numération »
--   a61a61cb « Cours : vrai ou faux sur les chiffres et les rangs d'un décimal » (C3-cours-vrai-faux-chiffres-et-rangs.json) → 6-101, sur « Nombres et calculs > Entiers : numération > décomposition »
--   85833dbe « Cours : origine, unité et abscisse sur une demi-droite graduée » (C5-cours-carte-demi-droite-graduee.json) → 6-108, sur « Nombres et calculs > Décimaux : numération > droite graduée »
--   bd247c70 « Cours : vrai ou faux sur la demi-droite graduée » (C6-cours-vrai-faux-demi-droite-graduee.json) → 6-108, sur « Nombres et calculs > Décimaux : numération > droite graduée »
--   492da5aa « Cours : comparer deux nombres décimaux rang par rang » (C7-cours-carte-comparer-deux-decimaux.json) → 6-109, sur « Nombres et calculs > Décimaux : numération > ordre »
--   85bd1a70 « Cours : vrai ou faux sur la comparaison des décimaux » (C8-cours-vrai-faux-comparer.json) → 6-109, sur « Nombres et calculs > Décimaux : numération > ordre »
--   37a02ba4 « Cours : encadrer, arrondir et intercaler un nombre décimal » (C9-cours-carte-arrondir-et-encadrer.json) → 6-111, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   ff506390 « Méthode : trouver le nombre de dizaines, de centaines ou de dixièmes » (M1-methode-nombre-de-ou-chiffre-des.json) → 6-101, sur « Nombres et calculs > Entiers : numération > décomposition »
--   2968507d « Méthode : quel chiffre regarder pour arrondir » (M10-methode-quel-chiffre-regarder.json) → 6-111, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   e7df72a6 « Méthode : intercaler un nombre entre deux décimaux » (M11-methode-intercaler.json) → 6-202, sur « Nombres et calculs > Décimaux : numération > encadrement »
--   036e0ae5 « Méthode : écrire en chiffres un nombre décimal donné en lettres » (M2-methode-ecrire-en-chiffres.json) → 6-101, sur « Nombres et calculs > Entiers : numération > décomposition »
--   e7bb7be4 « Méthode : reconnaître qu'une fraction est un nombre décimal » (M3-methode-fraction-decimale.json) → 6-104, sur « Nombres et calculs > Décimaux : numération »
--   df5b75e6 « Méthode : une classe vide dans l'écriture d'un grand nombre » (M5-methode-classe-vide.json) → 6-103, sur « Nombres et calculs > Entiers : numération > écritures »
--   b7c38273 « Méthode : trouver ce que vaut un petit intervalle d'une graduation » (M6-methode-valeur-d-un-petit-intervalle.json) → 6-108, sur « Nombres et calculs > Décimaux : numération > droite graduée »
--   030468ec « Méthode : placer un nombre au centième sur une droite graduée en dixièmes » (M7-methode-placer-au-centieme.json) → 6-107, sur « Nombres et calculs > Décimaux : numération > droite graduée »
--   6d2b7f6c « Méthode : comparer deux décimaux en étapes » (M8-methode-comparer-en-etapes.json) → 6-109, sur « Nombres et calculs > Décimaux : numération > ordre »
--   ef73bd99 « Méthode : choisir le bon raisonnement pour comparer deux décimaux » (M9-methode-quel-raisonnement-pour-comparer.json) → 6-109, sur « Nombres et calculs > Décimaux : numération > ordre »
--   141acd14 « Problème : classer des sauts, des temps et des prix » (P1-probleme-classer-en-contexte.json) → 6-110, sur « Nombres et calculs > Décimaux : numération > ordre »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-decimaux. État relevé en prod le 2026-12-13.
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
--   from (values ('030468ec-ce0f-44ff-82cc-91d24cb36fa8'::uuid), ('036e0ae5-0b82-4b21-a844-c7d1dacacdfd'::uuid), ('141acd14-7465-4171-9a84-4574685a6cea'::uuid), ('2968507d-d351-40e4-834b-de35ef08d5e4'::uuid), ('37a02ba4-f68b-4177-86aa-1c69d435a882'::uuid), ('492da5aa-74a8-4518-bf40-aedeaea54168'::uuid), ('6d2b7f6c-5a2e-47c6-8e58-27e5063df659'::uuid), ('723b73bf-a0ba-4c77-97c0-b891c743298b'::uuid), ('85833dbe-8090-4831-bdda-87cce084c5a7'::uuid), ('85bd1a70-98ea-49cc-991f-d17a3f5fb9a6'::uuid), ('a004259a-a643-4196-afbd-86b7869f3ec0'::uuid), ('a61a61cb-d2de-4c19-81f1-b60d068492e9'::uuid), ('b7c38273-c3bd-4c2d-9980-dacf4bd7a2ce'::uuid), ('bd247c70-0062-4b0a-b8aa-343343827f3a'::uuid), ('df5b75e6-c526-4ea4-b32b-cd1624d288ac'::uuid), ('e7bb7be4-727f-41bb-9f2d-071282a10c6b'::uuid), ('e7df72a6-2e4d-41e5-b96c-4b9b06ee9642'::uuid), ('ef73bd99-89f8-453d-bd5b-0dc51afff127'::uuid), ('f7a47283-3c56-4622-a602-50c5d610527d'::uuid), ('ff506390-b34e-4a8d-8acb-cd41cce976f3'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('a004259a-a643-4196-afbd-86b7869f3ec0'::uuid, '6-102'),
-- 	('f7a47283-3c56-4622-a602-50c5d610527d'::uuid, '6-111'),
-- 	('723b73bf-a0ba-4c77-97c0-b891c743298b'::uuid, '6-104'),
-- 	('a61a61cb-d2de-4c19-81f1-b60d068492e9'::uuid, '6-101'),
-- 	('85833dbe-8090-4831-bdda-87cce084c5a7'::uuid, '6-108'),
-- 	('bd247c70-0062-4b0a-b8aa-343343827f3a'::uuid, '6-108'),
-- 	('492da5aa-74a8-4518-bf40-aedeaea54168'::uuid, '6-109'),
-- 	('85bd1a70-98ea-49cc-991f-d17a3f5fb9a6'::uuid, '6-109'),
-- 	('37a02ba4-f68b-4177-86aa-1c69d435a882'::uuid, '6-111'),
-- 	('ff506390-b34e-4a8d-8acb-cd41cce976f3'::uuid, '6-101'),
-- 	('2968507d-d351-40e4-834b-de35ef08d5e4'::uuid, '6-111'),
-- 	('e7df72a6-2e4d-41e5-b96c-4b9b06ee9642'::uuid, '6-202'),
-- 	('036e0ae5-0b82-4b21-a844-c7d1dacacdfd'::uuid, '6-101'),
-- 	('e7bb7be4-727f-41bb-9f2d-071282a10c6b'::uuid, '6-104'),
-- 	('df5b75e6-c526-4ea4-b32b-cd1624d288ac'::uuid, '6-103'),
-- 	('b7c38273-c3bd-4c2d-9980-dacf4bd7a2ce'::uuid, '6-108'),
-- 	('030468ec-ce0f-44ff-82cc-91d24cb36fa8'::uuid, '6-107'),
-- 	('6d2b7f6c-5a2e-47c6-8e58-27e5063df659'::uuid, '6-109'),
-- 	('ef73bd99-89f8-453d-bd5b-0dc51afff127'::uuid, '6-109'),
-- 	('141acd14-7465-4171-9a84-4574685a6cea'::uuid, '6-110')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('a004259a-a643-4196-afbd-86b7869f3ec0'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'décomposition'::text),
-- 	('f7a47283-3c56-4622-a602-50c5d610527d'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('723b73bf-a0ba-4c77-97c0-b891c743298b'::uuid, 'Nombres et calculs', 'Décimaux : numération', null::text),
-- 	('a61a61cb-d2de-4c19-81f1-b60d068492e9'::uuid, 'Nombres et calculs', 'Entiers : numération', 'décomposition'::text),
-- 	('85833dbe-8090-4831-bdda-87cce084c5a7'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'::text),
-- 	('bd247c70-0062-4b0a-b8aa-343343827f3a'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'::text),
-- 	('492da5aa-74a8-4518-bf40-aedeaea54168'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'ordre'::text),
-- 	('85bd1a70-98ea-49cc-991f-d17a3f5fb9a6'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'ordre'::text),
-- 	('37a02ba4-f68b-4177-86aa-1c69d435a882'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('ff506390-b34e-4a8d-8acb-cd41cce976f3'::uuid, 'Nombres et calculs', 'Entiers : numération', 'décomposition'::text),
-- 	('2968507d-d351-40e4-834b-de35ef08d5e4'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('e7df72a6-2e4d-41e5-b96c-4b9b06ee9642'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'encadrement'::text),
-- 	('036e0ae5-0b82-4b21-a844-c7d1dacacdfd'::uuid, 'Nombres et calculs', 'Entiers : numération', 'décomposition'::text),
-- 	('e7bb7be4-727f-41bb-9f2d-071282a10c6b'::uuid, 'Nombres et calculs', 'Décimaux : numération', null::text),
-- 	('df5b75e6-c526-4ea4-b32b-cd1624d288ac'::uuid, 'Nombres et calculs', 'Entiers : numération', 'écritures'::text),
-- 	('b7c38273-c3bd-4c2d-9980-dacf4bd7a2ce'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'::text),
-- 	('030468ec-ce0f-44ff-82cc-91d24cb36fa8'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'::text),
-- 	('6d2b7f6c-5a2e-47c6-8e58-27e5063df659'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'ordre'::text),
-- 	('ef73bd99-89f8-453d-bd5b-0dc51afff127'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'ordre'::text),
-- 	('141acd14-7465-4171-9a84-4574685a6cea'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'ordre'::text)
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
	('a004259a-a643-4196-afbd-86b7869f3ec0', 'Nombres et calculs', 'Décimaux : numération', 'décomposition'),
	('f7a47283-3c56-4622-a602-50c5d610527d', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('723b73bf-a0ba-4c77-97c0-b891c743298b', 'Nombres et calculs', 'Décimaux : numération', null),
	('a61a61cb-d2de-4c19-81f1-b60d068492e9', 'Nombres et calculs', 'Entiers : numération', 'décomposition'),
	('85833dbe-8090-4831-bdda-87cce084c5a7', 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'),
	('bd247c70-0062-4b0a-b8aa-343343827f3a', 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'),
	('492da5aa-74a8-4518-bf40-aedeaea54168', 'Nombres et calculs', 'Décimaux : numération', 'ordre'),
	('85bd1a70-98ea-49cc-991f-d17a3f5fb9a6', 'Nombres et calculs', 'Décimaux : numération', 'ordre'),
	('37a02ba4-f68b-4177-86aa-1c69d435a882', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('ff506390-b34e-4a8d-8acb-cd41cce976f3', 'Nombres et calculs', 'Entiers : numération', 'décomposition'),
	('2968507d-d351-40e4-834b-de35ef08d5e4', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('e7df72a6-2e4d-41e5-b96c-4b9b06ee9642', 'Nombres et calculs', 'Décimaux : numération', 'encadrement'),
	('036e0ae5-0b82-4b21-a844-c7d1dacacdfd', 'Nombres et calculs', 'Entiers : numération', 'décomposition'),
	('e7bb7be4-727f-41bb-9f2d-071282a10c6b', 'Nombres et calculs', 'Décimaux : numération', null),
	('df5b75e6-c526-4ea4-b32b-cd1624d288ac', 'Nombres et calculs', 'Entiers : numération', 'écritures'),
	('b7c38273-c3bd-4c2d-9980-dacf4bd7a2ce', 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'),
	('030468ec-ce0f-44ff-82cc-91d24cb36fa8', 'Nombres et calculs', 'Décimaux : numération', 'droite graduée'),
	('6d2b7f6c-5a2e-47c6-8e58-27e5063df659', 'Nombres et calculs', 'Décimaux : numération', 'ordre'),
	('ef73bd99-89f8-453d-bd5b-0dc51afff127', 'Nombres et calculs', 'Décimaux : numération', 'ordre'),
	('141acd14-7465-4171-9a84-4574685a6cea', 'Nombres et calculs', 'Décimaux : numération', 'ordre');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('a004259a-a643-4196-afbd-86b7869f3ec0', '6-102'),
	('f7a47283-3c56-4622-a602-50c5d610527d', '6-111'),
	('723b73bf-a0ba-4c77-97c0-b891c743298b', '6-104'),
	('a61a61cb-d2de-4c19-81f1-b60d068492e9', '6-101'),
	('85833dbe-8090-4831-bdda-87cce084c5a7', '6-108'),
	('bd247c70-0062-4b0a-b8aa-343343827f3a', '6-108'),
	('492da5aa-74a8-4518-bf40-aedeaea54168', '6-109'),
	('85bd1a70-98ea-49cc-991f-d17a3f5fb9a6', '6-109'),
	('37a02ba4-f68b-4177-86aa-1c69d435a882', '6-111'),
	('ff506390-b34e-4a8d-8acb-cd41cce976f3', '6-101'),
	('2968507d-d351-40e4-834b-de35ef08d5e4', '6-111'),
	('e7df72a6-2e4d-41e5-b96c-4b9b06ee9642', '6-202'),
	('036e0ae5-0b82-4b21-a844-c7d1dacacdfd', '6-101'),
	('e7bb7be4-727f-41bb-9f2d-071282a10c6b', '6-104'),
	('df5b75e6-c526-4ea4-b32b-cd1624d288ac', '6-103'),
	('b7c38273-c3bd-4c2d-9980-dacf4bd7a2ce', '6-108'),
	('030468ec-ce0f-44ff-82cc-91d24cb36fa8', '6-107'),
	('6d2b7f6c-5a2e-47c6-8e58-27e5063df659', '6-109'),
	('ef73bd99-89f8-453d-bd5b-0dc51afff127', '6-109'),
	('141acd14-7465-4171-9a84-4574685a6cea', '6-110');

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
	if v_presents not in (0, 20) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 20', v_presents;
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
