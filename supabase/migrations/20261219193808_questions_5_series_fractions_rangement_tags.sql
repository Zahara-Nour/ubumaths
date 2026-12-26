-- ============================================================================
-- Lot 5_series_fractions : nœud et tag de 21 modèle(s)
-- ============================================================================
--   629a0a85 « Cours : le dénominateur commun de deux fractions » (01-C1-cours-carte-denominateur-commun.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   89970810 « Cours : vrai ou faux sur le dénominateur commun » (02-C2-vrai-faux-denominateur-commun.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   d9ce2f29 « Méthode : choisir un dénominateur commun » (03-M1-methode-choisir-denominateur-commun.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   7d31c5f5 « Méthode : les étapes pour mettre deux fractions au même dénominateur » (04-M2-methode-etapes-meme-denominateur.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   58af1504 « Le plus petit dénominateur commun de deux fractions » (05-A1-plus-petit-denominateur-commun.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   65512a4b « Écrire deux fractions avec un dénominateur commun donné » (06-A2-ecrire-avec-denominateur-commun.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   77a921eb « Cours : comparer deux fractions de dénominateurs quelconques » (07-C3-cours-carte-comparer-des-fractions.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   dbf9c104 « Cours : vrai ou faux pour comparer des fractions » (08-C4-vrai-faux-comparer-des-fractions.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   bc4a0af5 « Méthode : les étapes pour comparer deux fractions » (09-M3-methode-etapes-comparer.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   80751843 « Comparer deux fractions de dénominateurs quelconques » (10-A3-comparer-denominateurs-quelconques.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   46131d82 « Ranger des fractions de dénominateurs différents » (11-A4-ranger-denominateurs-differents.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   3f0915da « Problème : qui en a le plus ? » (12-P1-probleme-qui-en-a-le-plus.json) → 5-025, sur « Nombres et calculs > Fractions : sens et écritures > ordre »
--   e338aa35 « Cours : additionner et soustraire des fractions de dénominateurs quelconques » (13-C5-cours-carte-additionner-soustraire.json) → 5-026, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   a7f9d165 « Cours : vrai ou faux sur les sommes de fractions de dénominateurs quelconques » (14-C6-vrai-faux-sommes-quelconques.json) → 5-026, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   9db94233 « Méthode : la première étape d'une somme de fractions » (15-M4-methode-premiere-etape-somme.json) → 5-026, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   faca2580 « Méthode : les étapes pour soustraire deux fractions » (16-M5-methode-etapes-soustraire.json) → 5-123, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   5156d89b « Additionner deux fractions de dénominateurs quelconques » (17-A5-additionner-denominateurs-quelconques.json) → 5-026, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   bd7c6362 « Soustraire deux fractions de dénominateurs quelconques » (18-A6-soustraire-denominateurs-quelconques.json) → 5-123, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   74a3e618 « Méthode : quel calcul pour un problème de parts » (19-M6-methode-quel-calcul-probleme-parts.json) → 5-027, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   bcd5a5cf « Problème : de combien de plus ? » (20-P2-probleme-de-combien-de-plus.json) → 5-027, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   5e29a5ed « Problème : ce qui reste après trois parts » (21-P3-probleme-ce-qui-reste-trois-parts.json) → 5-027, sur « Nombres et calculs > Fractions : calculs > addition et soustraction »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/5e-series-fractions. État relevé en prod le 2026-12-19.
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
--   from (values ('3f0915da-ac2f-4c62-bf64-ac1e07e8fd9c'::uuid), ('46131d82-cf84-4eaa-aff0-17d9cee45f8d'::uuid), ('5156d89b-ce07-40ba-9e85-ddd6cbabc6fb'::uuid), ('58af1504-5724-4853-bc10-ea419eccc608'::uuid), ('5e29a5ed-3d0e-4cf2-8750-e73f781e9b8f'::uuid), ('629a0a85-1ca3-4e52-8b35-a4a7da7cf272'::uuid), ('65512a4b-adc1-437c-a759-985c33b4426b'::uuid), ('74a3e618-7b97-4336-8eeb-7c8dd2ff5d85'::uuid), ('77a921eb-6127-4743-96af-ed4f49a3f9e5'::uuid), ('7d31c5f5-27da-46f3-bb0a-12b1b954c4dc'::uuid), ('80751843-19aa-4f52-b261-d51a053a32c4'::uuid), ('89970810-fb56-4d40-af78-ff4080beeb6d'::uuid), ('9db94233-fd37-4b04-b4f6-c6c55e68027d'::uuid), ('a7f9d165-9033-409b-b000-6b95a47123d9'::uuid), ('bc4a0af5-ea7b-4966-93fb-5d4d1c5fb41c'::uuid), ('bcd5a5cf-4a12-4924-a657-7f90c1435788'::uuid), ('bd7c6362-b20a-403a-974b-fbd602720fbd'::uuid), ('d9ce2f29-4528-4c92-b0ee-c8d4e85b2f72'::uuid), ('dbf9c104-e9b4-4673-bc12-87e354985150'::uuid), ('e338aa35-407d-4d14-b7a7-ddf030f1d83d'::uuid), ('faca2580-dbd2-48bd-9b56-7e1211d31aaa'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('629a0a85-1ca3-4e52-8b35-a4a7da7cf272'::uuid, '5-025'),
-- 	('89970810-fb56-4d40-af78-ff4080beeb6d'::uuid, '5-025'),
-- 	('d9ce2f29-4528-4c92-b0ee-c8d4e85b2f72'::uuid, '5-025'),
-- 	('7d31c5f5-27da-46f3-bb0a-12b1b954c4dc'::uuid, '5-025'),
-- 	('58af1504-5724-4853-bc10-ea419eccc608'::uuid, '5-025'),
-- 	('65512a4b-adc1-437c-a759-985c33b4426b'::uuid, '5-025'),
-- 	('77a921eb-6127-4743-96af-ed4f49a3f9e5'::uuid, '5-025'),
-- 	('dbf9c104-e9b4-4673-bc12-87e354985150'::uuid, '5-025'),
-- 	('bc4a0af5-ea7b-4966-93fb-5d4d1c5fb41c'::uuid, '5-025'),
-- 	('80751843-19aa-4f52-b261-d51a053a32c4'::uuid, '5-025'),
-- 	('46131d82-cf84-4eaa-aff0-17d9cee45f8d'::uuid, '5-025'),
-- 	('3f0915da-ac2f-4c62-bf64-ac1e07e8fd9c'::uuid, '5-025'),
-- 	('e338aa35-407d-4d14-b7a7-ddf030f1d83d'::uuid, '5-026'),
-- 	('a7f9d165-9033-409b-b000-6b95a47123d9'::uuid, '5-026'),
-- 	('9db94233-fd37-4b04-b4f6-c6c55e68027d'::uuid, '5-026'),
-- 	('faca2580-dbd2-48bd-9b56-7e1211d31aaa'::uuid, '5-123'),
-- 	('5156d89b-ce07-40ba-9e85-ddd6cbabc6fb'::uuid, '5-026'),
-- 	('bd7c6362-b20a-403a-974b-fbd602720fbd'::uuid, '5-123'),
-- 	('74a3e618-7b97-4336-8eeb-7c8dd2ff5d85'::uuid, '5-027'),
-- 	('bcd5a5cf-4a12-4924-a657-7f90c1435788'::uuid, '5-027'),
-- 	('5e29a5ed-3d0e-4cf2-8750-e73f781e9b8f'::uuid, '5-027')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('629a0a85-1ca3-4e52-8b35-a4a7da7cf272'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('89970810-fb56-4d40-af78-ff4080beeb6d'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('d9ce2f29-4528-4c92-b0ee-c8d4e85b2f72'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('7d31c5f5-27da-46f3-bb0a-12b1b954c4dc'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('58af1504-5724-4853-bc10-ea419eccc608'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('65512a4b-adc1-437c-a759-985c33b4426b'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('77a921eb-6127-4743-96af-ed4f49a3f9e5'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('dbf9c104-e9b4-4673-bc12-87e354985150'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('bc4a0af5-ea7b-4966-93fb-5d4d1c5fb41c'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('80751843-19aa-4f52-b261-d51a053a32c4'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('46131d82-cf84-4eaa-aff0-17d9cee45f8d'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('3f0915da-ac2f-4c62-bf64-ac1e07e8fd9c'::uuid, 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'::text),
-- 	('e338aa35-407d-4d14-b7a7-ddf030f1d83d'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('a7f9d165-9033-409b-b000-6b95a47123d9'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('9db94233-fd37-4b04-b4f6-c6c55e68027d'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('faca2580-dbd2-48bd-9b56-7e1211d31aaa'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('5156d89b-ce07-40ba-9e85-ddd6cbabc6fb'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('bd7c6362-b20a-403a-974b-fbd602720fbd'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('74a3e618-7b97-4336-8eeb-7c8dd2ff5d85'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('bcd5a5cf-4a12-4924-a657-7f90c1435788'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text),
-- 	('5e29a5ed-3d0e-4cf2-8750-e73f781e9b8f'::uuid, 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'::text)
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
	('629a0a85-1ca3-4e52-8b35-a4a7da7cf272', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('89970810-fb56-4d40-af78-ff4080beeb6d', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('d9ce2f29-4528-4c92-b0ee-c8d4e85b2f72', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('7d31c5f5-27da-46f3-bb0a-12b1b954c4dc', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('58af1504-5724-4853-bc10-ea419eccc608', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('65512a4b-adc1-437c-a759-985c33b4426b', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('77a921eb-6127-4743-96af-ed4f49a3f9e5', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('dbf9c104-e9b4-4673-bc12-87e354985150', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('bc4a0af5-ea7b-4966-93fb-5d4d1c5fb41c', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('80751843-19aa-4f52-b261-d51a053a32c4', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('46131d82-cf84-4eaa-aff0-17d9cee45f8d', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('3f0915da-ac2f-4c62-bf64-ac1e07e8fd9c', 'Nombres et calculs', 'Fractions : sens et écritures', 'ordre'),
	('e338aa35-407d-4d14-b7a7-ddf030f1d83d', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('a7f9d165-9033-409b-b000-6b95a47123d9', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('9db94233-fd37-4b04-b4f6-c6c55e68027d', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('faca2580-dbd2-48bd-9b56-7e1211d31aaa', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('5156d89b-ce07-40ba-9e85-ddd6cbabc6fb', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('bd7c6362-b20a-403a-974b-fbd602720fbd', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('74a3e618-7b97-4336-8eeb-7c8dd2ff5d85', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('bcd5a5cf-4a12-4924-a657-7f90c1435788', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction'),
	('5e29a5ed-3d0e-4cf2-8750-e73f781e9b8f', 'Nombres et calculs', 'Fractions : calculs', 'addition et soustraction');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('629a0a85-1ca3-4e52-8b35-a4a7da7cf272', '5-025'),
	('89970810-fb56-4d40-af78-ff4080beeb6d', '5-025'),
	('d9ce2f29-4528-4c92-b0ee-c8d4e85b2f72', '5-025'),
	('7d31c5f5-27da-46f3-bb0a-12b1b954c4dc', '5-025'),
	('58af1504-5724-4853-bc10-ea419eccc608', '5-025'),
	('65512a4b-adc1-437c-a759-985c33b4426b', '5-025'),
	('77a921eb-6127-4743-96af-ed4f49a3f9e5', '5-025'),
	('dbf9c104-e9b4-4673-bc12-87e354985150', '5-025'),
	('bc4a0af5-ea7b-4966-93fb-5d4d1c5fb41c', '5-025'),
	('80751843-19aa-4f52-b261-d51a053a32c4', '5-025'),
	('46131d82-cf84-4eaa-aff0-17d9cee45f8d', '5-025'),
	('3f0915da-ac2f-4c62-bf64-ac1e07e8fd9c', '5-025'),
	('e338aa35-407d-4d14-b7a7-ddf030f1d83d', '5-026'),
	('a7f9d165-9033-409b-b000-6b95a47123d9', '5-026'),
	('9db94233-fd37-4b04-b4f6-c6c55e68027d', '5-026'),
	('faca2580-dbd2-48bd-9b56-7e1211d31aaa', '5-123'),
	('5156d89b-ce07-40ba-9e85-ddd6cbabc6fb', '5-026'),
	('bd7c6362-b20a-403a-974b-fbd602720fbd', '5-123'),
	('74a3e618-7b97-4336-8eeb-7c8dd2ff5d85', '5-027'),
	('bcd5a5cf-4a12-4924-a657-7f90c1435788', '5-027'),
	('5e29a5ed-3d0e-4cf2-8750-e73f781e9b8f', '5-027');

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
	if v_presents not in (0, 21) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 21', v_presents;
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
