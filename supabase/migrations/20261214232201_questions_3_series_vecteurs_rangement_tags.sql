-- ============================================================================
-- Lot 3-series-vecteurs : nœud et tag de 19 modèle(s)
-- ============================================================================
--   c30aba98 « Image d'un point par une translation dans un repère » (A1-image-point-translation-repere.json) → 3-024, sur « Géométrie > Translations »
--   fd7b5085 « Placer un point défini par une égalité de vecteurs » (A2-placer-point-egalite-vecteurs.json) → 3-025, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   9373d0ae « Image d'un point par deux translations à la suite » (A3-image-point-deux-translations.json) → 3-026, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   1191f8d2 « Compléter une relation de Chasles » (A4-completer-relation-chasles.json) → 3-027, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   6dd778e0 « Cours : la translation et le parallélogramme » (C1-cours-carte-translation.json) → 3-024, sur « Géométrie > Translations »
--   11b25659 « Cours : translation, vrai ou faux » (C2-cours-vrai-faux-translation.json) → 3-024, sur « Géométrie > Translations »
--   435230fc « Cours : vecteur, vecteurs égaux et opposés » (C3-cours-carte-vecteur.json) → 3-025, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   5abb25f6 « Cours : vecteurs égaux et opposés, vrai ou faux » (C4-cours-vrai-faux-vecteurs-egaux.json) → 3-025, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   5acd7521 « Cours : somme de deux vecteurs et translations » (C5-cours-carte-somme-vecteurs.json) → 3-026, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   5f575123 « Cours : somme de deux vecteurs et translations, vrai ou faux » (C6-cours-vrai-faux-somme-vecteurs.json) → 3-026, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   95ff24a5 « Cours : la relation de Chasles » (C7-cours-carte-chasles.json) → 3-027, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   e6efd998 « Cours : relation de Chasles, vrai ou faux » (C8-cours-vrai-faux-chasles.json) → 3-027, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   a24bb462 « Méthode : translation, quelle démarche ? » (M1-methode-translation-quelle-demarche.json) → 3-024, sur « Géométrie > Translations »
--   35f4b5cb « Méthode : démontrer avec des vecteurs égaux » (M2-methode-demontrer-vecteurs-egaux.json) → 3-025, sur « Géométrie > Vecteurs > égalité de vecteurs »
--   b6f715bb « Méthode : construire la somme de deux vecteurs » (M3-methode-construire-somme-vecteurs.json) → 3-026, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   89f3b8dd « Méthode : relation de Chasles, quelle écriture ? » (M4-methode-chasles-quelle-ecriture.json) → 3-027, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   0b5e8250 « Problème : translations dans un pavage » (P1-probleme-translations-pavage.json) → 3-024, sur « Géométrie > Translations > frises et pavages »
--   ac665f1e « Problème : un courant qui déplace les bateaux » (P2-probleme-courant-bateaux.json) → 3-024, sur « Géométrie > Translations »
--   cfa9e691 « Problème : deux déplacements à la suite » (P3-probleme-deux-deplacements.json) → 3-026, sur « Géométrie > Vecteurs > somme et relation de Chasles »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/3-series-vecteurs. État relevé en prod le 2026-12-14.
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
--   from (values ('0b5e8250-a628-4565-97d0-deff65683c16'::uuid), ('1191f8d2-cba4-4dc0-accd-1d797842fac6'::uuid), ('11b25659-d4e4-4028-8c2e-9367604297fd'::uuid), ('35f4b5cb-42a2-4b99-bc94-782509b72ca1'::uuid), ('435230fc-81a6-40c8-bf00-7eb6246c5885'::uuid), ('5abb25f6-7132-4fde-bf29-7688edf5e604'::uuid), ('5acd7521-1d0e-4818-b290-20398fe2b4aa'::uuid), ('5f575123-1b0a-45e7-b97d-08880daa6353'::uuid), ('6dd778e0-81b8-444f-a1ac-a94699c06570'::uuid), ('89f3b8dd-9c38-4625-8b17-642b251be170'::uuid), ('9373d0ae-152a-457d-a00a-91f50b52c8d1'::uuid), ('95ff24a5-d546-4b2f-9e27-bce224a2c44b'::uuid), ('a24bb462-c1e6-4c65-aed2-c781300ed8bb'::uuid), ('ac665f1e-7fcc-43ce-874f-deab4af6782b'::uuid), ('b6f715bb-9dea-4b4f-ae79-94488e3251cc'::uuid), ('c30aba98-455d-47ba-9d7a-dcd875cb29a7'::uuid), ('cfa9e691-1114-4a4d-a5b9-2b40c9eb35cf'::uuid), ('e6efd998-3ac4-4e8f-9d3b-e63bd1b8cede'::uuid), ('fd7b5085-dee4-4169-b672-cab56779f27d'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('c30aba98-455d-47ba-9d7a-dcd875cb29a7'::uuid, '3-024'),
-- 	('fd7b5085-dee4-4169-b672-cab56779f27d'::uuid, '3-025'),
-- 	('9373d0ae-152a-457d-a00a-91f50b52c8d1'::uuid, '3-026'),
-- 	('1191f8d2-cba4-4dc0-accd-1d797842fac6'::uuid, '3-027'),
-- 	('6dd778e0-81b8-444f-a1ac-a94699c06570'::uuid, '3-024'),
-- 	('11b25659-d4e4-4028-8c2e-9367604297fd'::uuid, '3-024'),
-- 	('435230fc-81a6-40c8-bf00-7eb6246c5885'::uuid, '3-025'),
-- 	('5abb25f6-7132-4fde-bf29-7688edf5e604'::uuid, '3-025'),
-- 	('5acd7521-1d0e-4818-b290-20398fe2b4aa'::uuid, '3-026'),
-- 	('5f575123-1b0a-45e7-b97d-08880daa6353'::uuid, '3-026'),
-- 	('95ff24a5-d546-4b2f-9e27-bce224a2c44b'::uuid, '3-027'),
-- 	('e6efd998-3ac4-4e8f-9d3b-e63bd1b8cede'::uuid, '3-027'),
-- 	('a24bb462-c1e6-4c65-aed2-c781300ed8bb'::uuid, '3-024'),
-- 	('35f4b5cb-42a2-4b99-bc94-782509b72ca1'::uuid, '3-025'),
-- 	('b6f715bb-9dea-4b4f-ae79-94488e3251cc'::uuid, '3-026'),
-- 	('89f3b8dd-9c38-4625-8b17-642b251be170'::uuid, '3-027'),
-- 	('0b5e8250-a628-4565-97d0-deff65683c16'::uuid, '3-024'),
-- 	('ac665f1e-7fcc-43ce-874f-deab4af6782b'::uuid, '3-024'),
-- 	('cfa9e691-1114-4a4d-a5b9-2b40c9eb35cf'::uuid, '3-026')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('c30aba98-455d-47ba-9d7a-dcd875cb29a7'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('fd7b5085-dee4-4169-b672-cab56779f27d'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('9373d0ae-152a-457d-a00a-91f50b52c8d1'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('1191f8d2-cba4-4dc0-accd-1d797842fac6'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('6dd778e0-81b8-444f-a1ac-a94699c06570'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('11b25659-d4e4-4028-8c2e-9367604297fd'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('435230fc-81a6-40c8-bf00-7eb6246c5885'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('5abb25f6-7132-4fde-bf29-7688edf5e604'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('5acd7521-1d0e-4818-b290-20398fe2b4aa'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('5f575123-1b0a-45e7-b97d-08880daa6353'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('95ff24a5-d546-4b2f-9e27-bce224a2c44b'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('e6efd998-3ac4-4e8f-9d3b-e63bd1b8cede'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('a24bb462-c1e6-4c65-aed2-c781300ed8bb'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('35f4b5cb-42a2-4b99-bc94-782509b72ca1'::uuid, 'Géométrie', 'Vecteurs', 'égalité de vecteurs'::text),
-- 	('b6f715bb-9dea-4b4f-ae79-94488e3251cc'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('89f3b8dd-9c38-4625-8b17-642b251be170'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text),
-- 	('0b5e8250-a628-4565-97d0-deff65683c16'::uuid, 'Géométrie', 'Translations', 'frises et pavages'::text),
-- 	('ac665f1e-7fcc-43ce-874f-deab4af6782b'::uuid, 'Géométrie', 'Translations', null::text),
-- 	('cfa9e691-1114-4a4d-a5b9-2b40c9eb35cf'::uuid, 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'::text)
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
	('c30aba98-455d-47ba-9d7a-dcd875cb29a7', 'Géométrie', 'Translations', null),
	('fd7b5085-dee4-4169-b672-cab56779f27d', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('9373d0ae-152a-457d-a00a-91f50b52c8d1', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('1191f8d2-cba4-4dc0-accd-1d797842fac6', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('6dd778e0-81b8-444f-a1ac-a94699c06570', 'Géométrie', 'Translations', null),
	('11b25659-d4e4-4028-8c2e-9367604297fd', 'Géométrie', 'Translations', null),
	('435230fc-81a6-40c8-bf00-7eb6246c5885', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('5abb25f6-7132-4fde-bf29-7688edf5e604', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('5acd7521-1d0e-4818-b290-20398fe2b4aa', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('5f575123-1b0a-45e7-b97d-08880daa6353', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('95ff24a5-d546-4b2f-9e27-bce224a2c44b', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('e6efd998-3ac4-4e8f-9d3b-e63bd1b8cede', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('a24bb462-c1e6-4c65-aed2-c781300ed8bb', 'Géométrie', 'Translations', null),
	('35f4b5cb-42a2-4b99-bc94-782509b72ca1', 'Géométrie', 'Vecteurs', 'égalité de vecteurs'),
	('b6f715bb-9dea-4b4f-ae79-94488e3251cc', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('89f3b8dd-9c38-4625-8b17-642b251be170', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles'),
	('0b5e8250-a628-4565-97d0-deff65683c16', 'Géométrie', 'Translations', 'frises et pavages'),
	('ac665f1e-7fcc-43ce-874f-deab4af6782b', 'Géométrie', 'Translations', null),
	('cfa9e691-1114-4a4d-a5b9-2b40c9eb35cf', 'Géométrie', 'Vecteurs', 'somme et relation de Chasles');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('c30aba98-455d-47ba-9d7a-dcd875cb29a7', '3-024'),
	('fd7b5085-dee4-4169-b672-cab56779f27d', '3-025'),
	('9373d0ae-152a-457d-a00a-91f50b52c8d1', '3-026'),
	('1191f8d2-cba4-4dc0-accd-1d797842fac6', '3-027'),
	('6dd778e0-81b8-444f-a1ac-a94699c06570', '3-024'),
	('11b25659-d4e4-4028-8c2e-9367604297fd', '3-024'),
	('435230fc-81a6-40c8-bf00-7eb6246c5885', '3-025'),
	('5abb25f6-7132-4fde-bf29-7688edf5e604', '3-025'),
	('5acd7521-1d0e-4818-b290-20398fe2b4aa', '3-026'),
	('5f575123-1b0a-45e7-b97d-08880daa6353', '3-026'),
	('95ff24a5-d546-4b2f-9e27-bce224a2c44b', '3-027'),
	('e6efd998-3ac4-4e8f-9d3b-e63bd1b8cede', '3-027'),
	('a24bb462-c1e6-4c65-aed2-c781300ed8bb', '3-024'),
	('35f4b5cb-42a2-4b99-bc94-782509b72ca1', '3-025'),
	('b6f715bb-9dea-4b4f-ae79-94488e3251cc', '3-026'),
	('89f3b8dd-9c38-4625-8b17-642b251be170', '3-027'),
	('0b5e8250-a628-4565-97d0-deff65683c16', '3-024'),
	('ac665f1e-7fcc-43ce-874f-deab4af6782b', '3-024'),
	('cfa9e691-1114-4a4d-a5b9-2b40c9eb35cf', '3-026');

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
	if v_presents not in (0, 19) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 19', v_presents;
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
