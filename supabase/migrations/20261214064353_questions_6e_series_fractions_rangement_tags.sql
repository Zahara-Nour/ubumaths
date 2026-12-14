-- ============================================================================
-- Lot 6e_series_fractions : nœud et tag de 20 modèle(s)
-- ============================================================================
--   9df36637 « Graduer un segment de longueur donnée » (A1-application-graduer-un-segment.json) → 6-129, sur « Nombres et calculs > Fractions : sens et écritures > droite graduée »
--   87122074 « Cours : la fraction, un quotient » (C1-cours-carte-fraction-quotient.json) → 6-126, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   6ee07e5a « Cours : vrai ou faux sur la fraction quotient » (C2-cours-vrai-faux-fraction-quotient.json) → 6-126, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   d3df5612 « Cours : une fraction peut être entière, décimale ou non décimale » (C3-cours-carte-entier-decimal-non-decimal.json) → 6-130, sur « Nombres et calculs > Fractions : sens et écritures > forme décimale »
--   965119df « Cours : vrai ou faux sur les fractions décimales et non décimales » (C4-cours-vrai-faux-entier-decimal.json) → 6-130, sur « Nombres et calculs > Fractions : sens et écritures > forme décimale »
--   44c2dfb2 « Cours : vrai ou faux sur les fractions et la demi-droite graduée » (C5-cours-vrai-faux-placer-une-fraction.json) → 6-128, sur « Nombres et calculs > Fractions : sens et écritures > droite graduée »
--   e4a21734 « Cours : écrire des fractions égales » (C6-cours-carte-fractions-egales.json) → 6-132, sur « Nombres et calculs > Fractions : sens et écritures > égalité de fractions »
--   7e9646e1 « Cours : vrai ou faux sur les fractions égales » (C7-cours-vrai-faux-fractions-egales.json) → 6-132, sur « Nombres et calculs > Fractions : sens et écritures > égalité de fractions »
--   a913a8ff « Cours : comparer des fractions » (C8-cours-carte-comparer-fractions.json) → 6-133, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   ded942cf « Cours : vrai ou faux sur la comparaison de fractions » (C9-cours-vrai-faux-comparer-fractions.json) → 6-133, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   d24b7118 « Méthode : trouver la forme décimale d'une fraction » (M1-methode-forme-decimale-par-division.json) → 6-125, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   1863c349 « Méthode : trouver le facteur manquant d'un produit » (M2-methode-egalite-a-trou-quotient.json) → 6-127, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   48a4d101 « Méthode : savoir si une fraction est un nombre décimal » (M3-methode-savoir-si-decimal.json) → 6-130, sur « Nombres et calculs > Fractions : sens et écritures > forme décimale »
--   e5617537 « Méthode : les étapes pour arrondir une fraction au centième » (M4-methode-arrondir-une-fraction.json) → 6-112, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   3eaa1c4e « Méthode : placer une fraction sur une demi-droite graduée » (M5-methode-placer-une-fraction.json) → 6-128, sur « Nombres et calculs > Fractions : sens et écritures > droite graduée »
--   7760e9be « Méthode : compléter une égalité de fractions » (M6-methode-completer-egalite-fractions.json) → 6-132, sur « Nombres et calculs > Fractions : sens et écritures > égalité de fractions »
--   afcce2a3 « Méthode : choisir comment comparer deux fractions » (M7-methode-comment-comparer.json) → 6-133, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   09af7f7b « Méthode : encadrer une fraction par deux entiers consécutifs » (M8-methode-encadrer-une-fraction.json) → 6-203, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   e4978a40 « Méthode : ranger des fractions et des nombres mixtes » (M9-methode-ranger-nombres-mixtes.json) → 6-204, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   f9c15fcc « Problème : la part de chacun, sous forme d'une fraction » (P1-probleme-partage-fraction.json) → 6-125, sur « Nombres et calculs > Fractions : sens et écritures > définition »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/6e-series-fractions. État relevé en prod le 2026-12-14.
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
--   from (values ('09af7f7b-be3a-4af8-b0ff-f3b08828cbf4'::uuid), ('1863c349-7db0-4a59-8f9f-45503eab3f8c'::uuid), ('3eaa1c4e-fa3f-4334-8c2f-722e4631b403'::uuid), ('44c2dfb2-c2e5-4abd-9231-b75edca32b42'::uuid), ('48a4d101-a4ff-4e49-ab3d-bb1fd6b3c3e8'::uuid), ('6ee07e5a-3297-4d2f-9c85-90cfc252a666'::uuid), ('7760e9be-299b-41e8-9563-95862b0a5aa5'::uuid), ('7e9646e1-c86e-4d30-b63d-2e29f8ecc298'::uuid), ('87122074-bc9c-409b-9b91-427f51398f25'::uuid), ('965119df-2e7e-4ce2-9b3b-7a839f079990'::uuid), ('9df36637-66b9-4f63-a78e-eec652c95fa7'::uuid), ('a913a8ff-1262-4206-957c-7c371451f86a'::uuid), ('afcce2a3-b376-412a-b0e4-d2cb52d7896e'::uuid), ('d24b7118-024b-4c5b-a67f-86d08db3d97e'::uuid), ('d3df5612-ab64-4eb4-a375-a094b1a8a38f'::uuid), ('ded942cf-b921-4418-88c5-7b1de2f4b570'::uuid), ('e4978a40-0616-4397-9da4-f9984eef23c4'::uuid), ('e4a21734-dca1-463a-a68e-cb78358c5abb'::uuid), ('e5617537-c546-4554-aa43-e77197c4599c'::uuid), ('f9c15fcc-43be-4cf9-ac2e-478e0e24911c'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9df36637-66b9-4f63-a78e-eec652c95fa7'::uuid, '6-129'),
-- 	('87122074-bc9c-409b-9b91-427f51398f25'::uuid, '6-126'),
-- 	('6ee07e5a-3297-4d2f-9c85-90cfc252a666'::uuid, '6-126'),
-- 	('d3df5612-ab64-4eb4-a375-a094b1a8a38f'::uuid, '6-130'),
-- 	('965119df-2e7e-4ce2-9b3b-7a839f079990'::uuid, '6-130'),
-- 	('44c2dfb2-c2e5-4abd-9231-b75edca32b42'::uuid, '6-128'),
-- 	('e4a21734-dca1-463a-a68e-cb78358c5abb'::uuid, '6-132'),
-- 	('7e9646e1-c86e-4d30-b63d-2e29f8ecc298'::uuid, '6-132'),
-- 	('a913a8ff-1262-4206-957c-7c371451f86a'::uuid, '6-133'),
-- 	('ded942cf-b921-4418-88c5-7b1de2f4b570'::uuid, '6-133'),
-- 	('d24b7118-024b-4c5b-a67f-86d08db3d97e'::uuid, '6-125'),
-- 	('1863c349-7db0-4a59-8f9f-45503eab3f8c'::uuid, '6-127'),
-- 	('48a4d101-a4ff-4e49-ab3d-bb1fd6b3c3e8'::uuid, '6-130'),
-- 	('e5617537-c546-4554-aa43-e77197c4599c'::uuid, '6-112'),
-- 	('3eaa1c4e-fa3f-4334-8c2f-722e4631b403'::uuid, '6-128'),
-- 	('7760e9be-299b-41e8-9563-95862b0a5aa5'::uuid, '6-132'),
-- 	('afcce2a3-b376-412a-b0e4-d2cb52d7896e'::uuid, '6-133'),
-- 	('09af7f7b-be3a-4af8-b0ff-f3b08828cbf4'::uuid, '6-203'),
-- 	('e4978a40-0616-4397-9da4-f9984eef23c4'::uuid, '6-204'),
-- 	('f9c15fcc-43be-4cf9-ac2e-478e0e24911c'::uuid, '6-125')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9df36637-66b9-4f63-a78e-eec652c95fa7'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'droite graduée'::text),
-- 	('87122074-bc9c-409b-9b91-427f51398f25'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('6ee07e5a-3297-4d2f-9c85-90cfc252a666'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('d3df5612-ab64-4eb4-a375-a094b1a8a38f'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'forme décimale'::text),
-- 	('965119df-2e7e-4ce2-9b3b-7a839f079990'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'forme décimale'::text),
-- 	('44c2dfb2-c2e5-4abd-9231-b75edca32b42'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'droite graduée'::text),
-- 	('e4a21734-dca1-463a-a68e-cb78358c5abb'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'égalité de fractions'::text),
-- 	('7e9646e1-c86e-4d30-b63d-2e29f8ecc298'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'égalité de fractions'::text),
-- 	('a913a8ff-1262-4206-957c-7c371451f86a'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('ded942cf-b921-4418-88c5-7b1de2f4b570'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('d24b7118-024b-4c5b-a67f-86d08db3d97e'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('1863c349-7db0-4a59-8f9f-45503eab3f8c'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text),
-- 	('48a4d101-a4ff-4e49-ab3d-bb1fd6b3c3e8'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'forme décimale'::text),
-- 	('e5617537-c546-4554-aa43-e77197c4599c'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('3eaa1c4e-fa3f-4334-8c2f-722e4631b403'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'droite graduée'::text),
-- 	('7760e9be-299b-41e8-9563-95862b0a5aa5'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'égalité de fractions'::text),
-- 	('afcce2a3-b376-412a-b0e4-d2cb52d7896e'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('09af7f7b-be3a-4af8-b0ff-f3b08828cbf4'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('e4978a40-0616-4397-9da4-f9984eef23c4'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('f9c15fcc-43be-4cf9-ac2e-478e0e24911c'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'::text)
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
	('9df36637-66b9-4f63-a78e-eec652c95fa7', 'Nombres et calculs', 'Fractions : sens et écritures', 'droite graduée'),
	('87122074-bc9c-409b-9b91-427f51398f25', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('6ee07e5a-3297-4d2f-9c85-90cfc252a666', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('d3df5612-ab64-4eb4-a375-a094b1a8a38f', 'Nombres et calculs', 'Fractions : sens et écritures', 'forme décimale'),
	('965119df-2e7e-4ce2-9b3b-7a839f079990', 'Nombres et calculs', 'Fractions : sens et écritures', 'forme décimale'),
	('44c2dfb2-c2e5-4abd-9231-b75edca32b42', 'Nombres et calculs', 'Fractions : sens et écritures', 'droite graduée'),
	('e4a21734-dca1-463a-a68e-cb78358c5abb', 'Nombres et calculs', 'Fractions : sens et écritures', 'égalité de fractions'),
	('7e9646e1-c86e-4d30-b63d-2e29f8ecc298', 'Nombres et calculs', 'Fractions : sens et écritures', 'égalité de fractions'),
	('a913a8ff-1262-4206-957c-7c371451f86a', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('ded942cf-b921-4418-88c5-7b1de2f4b570', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('d24b7118-024b-4c5b-a67f-86d08db3d97e', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('1863c349-7db0-4a59-8f9f-45503eab3f8c', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition'),
	('48a4d101-a4ff-4e49-ab3d-bb1fd6b3c3e8', 'Nombres et calculs', 'Fractions : sens et écritures', 'forme décimale'),
	('e5617537-c546-4554-aa43-e77197c4599c', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('3eaa1c4e-fa3f-4334-8c2f-722e4631b403', 'Nombres et calculs', 'Fractions : sens et écritures', 'droite graduée'),
	('7760e9be-299b-41e8-9563-95862b0a5aa5', 'Nombres et calculs', 'Fractions : sens et écritures', 'égalité de fractions'),
	('afcce2a3-b376-412a-b0e4-d2cb52d7896e', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('09af7f7b-be3a-4af8-b0ff-f3b08828cbf4', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('e4978a40-0616-4397-9da4-f9984eef23c4', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('f9c15fcc-43be-4cf9-ac2e-478e0e24911c', 'Nombres et calculs', 'Fractions : sens et écritures', 'définition');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9df36637-66b9-4f63-a78e-eec652c95fa7', '6-129'),
	('87122074-bc9c-409b-9b91-427f51398f25', '6-126'),
	('6ee07e5a-3297-4d2f-9c85-90cfc252a666', '6-126'),
	('d3df5612-ab64-4eb4-a375-a094b1a8a38f', '6-130'),
	('965119df-2e7e-4ce2-9b3b-7a839f079990', '6-130'),
	('44c2dfb2-c2e5-4abd-9231-b75edca32b42', '6-128'),
	('e4a21734-dca1-463a-a68e-cb78358c5abb', '6-132'),
	('7e9646e1-c86e-4d30-b63d-2e29f8ecc298', '6-132'),
	('a913a8ff-1262-4206-957c-7c371451f86a', '6-133'),
	('ded942cf-b921-4418-88c5-7b1de2f4b570', '6-133'),
	('d24b7118-024b-4c5b-a67f-86d08db3d97e', '6-125'),
	('1863c349-7db0-4a59-8f9f-45503eab3f8c', '6-127'),
	('48a4d101-a4ff-4e49-ab3d-bb1fd6b3c3e8', '6-130'),
	('e5617537-c546-4554-aa43-e77197c4599c', '6-112'),
	('3eaa1c4e-fa3f-4334-8c2f-722e4631b403', '6-128'),
	('7760e9be-299b-41e8-9563-95862b0a5aa5', '6-132'),
	('afcce2a3-b376-412a-b0e4-d2cb52d7896e', '6-133'),
	('09af7f7b-be3a-4af8-b0ff-f3b08828cbf4', '6-203'),
	('e4978a40-0616-4397-9da4-f9984eef23c4', '6-204'),
	('f9c15fcc-43be-4cf9-ac2e-478e0e24911c', '6-125');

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
