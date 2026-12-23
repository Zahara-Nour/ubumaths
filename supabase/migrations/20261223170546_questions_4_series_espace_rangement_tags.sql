-- ============================================================================
-- Lot 4_series_espace : nœud et tag de 18 modèle(s)
-- ============================================================================
--   622694ce « Cours : la pyramide et le cône de révolution » (01-C1-carte-pyramide-et-cone.json) → 4-027, sur « Géométrie > Solides > propriétés »
--   e9cef509 « Cours : la hauteur d'une pyramide, d'un cône » (02-C2-carte-hauteur.json) → 4-027, sur « Géométrie > Solides > propriétés »
--   56221301 « Cours : vrai ou faux sur la pyramide et le cône » (03-C3-vrai-faux-pyramide-et-cone.json) → 4-027, sur « Géométrie > Solides > propriétés »
--   697f94e8 « Cours : dessiner une pyramide, un cône en perspective cavalière » (04-C4-carte-perspective.json) → 4-028, sur « Géométrie > Solides > perspective cavalière »
--   1ffab111 « Cours : le patron d'une pyramide, d'un cône » (05-C5-carte-patron.json) → 4-028, sur « Géométrie > Solides > perspective cavalière »
--   9df857ea « Cours : vrai ou faux sur les dessins de pyramides et de cônes » (06-C6-vrai-faux-dessins.json) → 4-028, sur « Géométrie > Solides > perspective cavalière »
--   e0f8bbb0 « Méthode : dessiner une pyramide, préparer un patron » (07-M1-methode-dessin-et-patron.json) → 4-028, sur « Géométrie > Solides > perspective cavalière »
--   4c71dff0 « Patron d'une pyramide ou d'un cône » (08-A1-patron-pyramide-ou-cone.json) → 4-028, sur « Géométrie > Solides > perspective cavalière »
--   c1c8f6ee « Cours : le volume d'une pyramide » (09-C7-carte-volume-pyramide.json) → 4-029, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   a482a502 « Cours : vrai ou faux sur le volume d'une pyramide » (10-C8-vrai-faux-volume-pyramide.json) → 4-029, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   f0e6fee8 « Méthode : volume d'une pyramide » (11-M2-methode-volume-pyramide.json) → 4-029, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   44fe6657 « Retrouver une longueur d'une pyramide » (12-A2-retrouver-longueur-pyramide.json) → 4-029, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   70d4c0d5 « Problème : pyramide du Louvre, tour et tente » (13-P1-louvre-tour-tente.json) → 4-029, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   659aa541 « Cours : le volume d'un cône » (14-C9-carte-volume-cone.json) → 4-076, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   0cd7b1a9 « Cours : vrai ou faux sur le volume d'un cône » (15-C10-vrai-faux-volume-cone.json) → 4-076, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   2d0716f1 « Méthode : volume d'un cône » (16-M3-methode-volume-cone.json) → 4-076, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   429e0dc2 « Retrouver une longueur d'un cône » (17-A3-retrouver-longueur-cone.json) → 4-076, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   653a5adc « Problème : cornet, verre et tas de sable » (18-P2-cornet-verre-tas-de-sable.json) → 4-076, sur « Grandeurs et mesures > Volumes > pyramide et cône »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/4e-series-espace. État relevé en prod le 2026-12-23.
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
--   from (values ('0cd7b1a9-6f94-4b0e-88dd-36d1c8ce9b98'::uuid), ('1ffab111-f2b4-4b2b-b2ab-a0b548bcc61a'::uuid), ('2d0716f1-ea2f-4822-9a75-da854f904e71'::uuid), ('429e0dc2-c7e3-425a-9551-68ea30fdb2d3'::uuid), ('44fe6657-61ae-4457-b8ce-db734ac17b76'::uuid), ('4c71dff0-c4a2-45d8-9bf6-2c74eae54047'::uuid), ('56221301-afd2-4daa-9393-efee58acf4eb'::uuid), ('622694ce-c191-4ed6-9821-07cd5b2d0c32'::uuid), ('653a5adc-bdf8-40b6-9a3d-9317f40de674'::uuid), ('659aa541-4ed8-4ea9-95fc-c487fc39be17'::uuid), ('697f94e8-414d-445c-aec9-b43f8d2d386a'::uuid), ('70d4c0d5-b3df-4072-9d46-73d9643ec72b'::uuid), ('9df857ea-c52b-4b68-a8c2-0fdf5c5b3472'::uuid), ('a482a502-b69f-411f-9491-bb0d1b0b7ba4'::uuid), ('c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e'::uuid), ('e0f8bbb0-8381-4051-b8b2-e2e071e5f632'::uuid), ('e9cef509-961d-4204-a6a4-1b9ae98af4b3'::uuid), ('f0e6fee8-40d0-4cc7-880e-b5938852a492'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('0cd7b1a9-6f94-4b0e-88dd-36d1c8ce9b98', '1ffab111-f2b4-4b2b-b2ab-a0b548bcc61a', '2d0716f1-ea2f-4822-9a75-da854f904e71', '429e0dc2-c7e3-425a-9551-68ea30fdb2d3', '44fe6657-61ae-4457-b8ce-db734ac17b76', '4c71dff0-c4a2-45d8-9bf6-2c74eae54047', '56221301-afd2-4daa-9393-efee58acf4eb', '622694ce-c191-4ed6-9821-07cd5b2d0c32', '653a5adc-bdf8-40b6-9a3d-9317f40de674', '659aa541-4ed8-4ea9-95fc-c487fc39be17', '697f94e8-414d-445c-aec9-b43f8d2d386a', '70d4c0d5-b3df-4072-9d46-73d9643ec72b', '9df857ea-c52b-4b68-a8c2-0fdf5c5b3472', 'a482a502-b69f-411f-9491-bb0d1b0b7ba4', 'c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e', 'e0f8bbb0-8381-4051-b8b2-e2e071e5f632', 'e9cef509-961d-4204-a6a4-1b9ae98af4b3', 'f0e6fee8-40d0-4cc7-880e-b5938852a492') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('622694ce-c191-4ed6-9821-07cd5b2d0c32'::uuid, '4-027', 'draft'),
-- 	('e9cef509-961d-4204-a6a4-1b9ae98af4b3'::uuid, '4-027', 'draft'),
-- 	('56221301-afd2-4daa-9393-efee58acf4eb'::uuid, '4-027', 'draft'),
-- 	('697f94e8-414d-445c-aec9-b43f8d2d386a'::uuid, '4-028', 'draft'),
-- 	('1ffab111-f2b4-4b2b-b2ab-a0b548bcc61a'::uuid, '4-028', 'draft'),
-- 	('9df857ea-c52b-4b68-a8c2-0fdf5c5b3472'::uuid, '4-028', 'draft'),
-- 	('e0f8bbb0-8381-4051-b8b2-e2e071e5f632'::uuid, '4-028', 'draft'),
-- 	('4c71dff0-c4a2-45d8-9bf6-2c74eae54047'::uuid, '4-028', 'draft'),
-- 	('c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e'::uuid, '4-029', 'draft'),
-- 	('a482a502-b69f-411f-9491-bb0d1b0b7ba4'::uuid, '4-029', 'draft'),
-- 	('f0e6fee8-40d0-4cc7-880e-b5938852a492'::uuid, '4-029', 'draft'),
-- 	('44fe6657-61ae-4457-b8ce-db734ac17b76'::uuid, '4-029', 'draft'),
-- 	('70d4c0d5-b3df-4072-9d46-73d9643ec72b'::uuid, '4-029', 'draft'),
-- 	('659aa541-4ed8-4ea9-95fc-c487fc39be17'::uuid, '4-076', 'draft'),
-- 	('0cd7b1a9-6f94-4b0e-88dd-36d1c8ce9b98'::uuid, '4-076', 'draft'),
-- 	('2d0716f1-ea2f-4822-9a75-da854f904e71'::uuid, '4-076', 'draft'),
-- 	('429e0dc2-c7e3-425a-9551-68ea30fdb2d3'::uuid, '4-076', 'draft'),
-- 	('653a5adc-bdf8-40b6-9a3d-9317f40de674'::uuid, '4-076', 'draft')
--  ) as r(id, code, statut)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = r.statut;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('622694ce-c191-4ed6-9821-07cd5b2d0c32'::uuid, 'Géométrie', 'Solides', 'propriétés'::text),
-- 	('e9cef509-961d-4204-a6a4-1b9ae98af4b3'::uuid, 'Géométrie', 'Solides', 'propriétés'::text),
-- 	('56221301-afd2-4daa-9393-efee58acf4eb'::uuid, 'Géométrie', 'Solides', 'propriétés'::text),
-- 	('697f94e8-414d-445c-aec9-b43f8d2d386a'::uuid, 'Géométrie', 'Solides', 'perspective cavalière'::text),
-- 	('1ffab111-f2b4-4b2b-b2ab-a0b548bcc61a'::uuid, 'Géométrie', 'Solides', 'perspective cavalière'::text),
-- 	('9df857ea-c52b-4b68-a8c2-0fdf5c5b3472'::uuid, 'Géométrie', 'Solides', 'perspective cavalière'::text),
-- 	('e0f8bbb0-8381-4051-b8b2-e2e071e5f632'::uuid, 'Géométrie', 'Solides', 'perspective cavalière'::text),
-- 	('4c71dff0-c4a2-45d8-9bf6-2c74eae54047'::uuid, 'Géométrie', 'Solides', 'perspective cavalière'::text),
-- 	('c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('a482a502-b69f-411f-9491-bb0d1b0b7ba4'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('f0e6fee8-40d0-4cc7-880e-b5938852a492'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('44fe6657-61ae-4457-b8ce-db734ac17b76'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('70d4c0d5-b3df-4072-9d46-73d9643ec72b'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('659aa541-4ed8-4ea9-95fc-c487fc39be17'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('0cd7b1a9-6f94-4b0e-88dd-36d1c8ce9b98'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('2d0716f1-ea2f-4822-9a75-da854f904e71'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('429e0dc2-c7e3-425a-9551-68ea30fdb2d3'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text),
-- 	('653a5adc-bdf8-40b6-9a3d-9317f40de674'::uuid, 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'::text)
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
	('622694ce-c191-4ed6-9821-07cd5b2d0c32', 'Géométrie', 'Solides', 'propriétés'),
	('e9cef509-961d-4204-a6a4-1b9ae98af4b3', 'Géométrie', 'Solides', 'propriétés'),
	('56221301-afd2-4daa-9393-efee58acf4eb', 'Géométrie', 'Solides', 'propriétés'),
	('697f94e8-414d-445c-aec9-b43f8d2d386a', 'Géométrie', 'Solides', 'perspective cavalière'),
	('1ffab111-f2b4-4b2b-b2ab-a0b548bcc61a', 'Géométrie', 'Solides', 'perspective cavalière'),
	('9df857ea-c52b-4b68-a8c2-0fdf5c5b3472', 'Géométrie', 'Solides', 'perspective cavalière'),
	('e0f8bbb0-8381-4051-b8b2-e2e071e5f632', 'Géométrie', 'Solides', 'perspective cavalière'),
	('4c71dff0-c4a2-45d8-9bf6-2c74eae54047', 'Géométrie', 'Solides', 'perspective cavalière'),
	('c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('a482a502-b69f-411f-9491-bb0d1b0b7ba4', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('f0e6fee8-40d0-4cc7-880e-b5938852a492', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('44fe6657-61ae-4457-b8ce-db734ac17b76', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('70d4c0d5-b3df-4072-9d46-73d9643ec72b', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('659aa541-4ed8-4ea9-95fc-c487fc39be17', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('0cd7b1a9-6f94-4b0e-88dd-36d1c8ce9b98', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('2d0716f1-ea2f-4822-9a75-da854f904e71', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('429e0dc2-c7e3-425a-9551-68ea30fdb2d3', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône'),
	('653a5adc-bdf8-40b6-9a3d-9317f40de674', 'Grandeurs et mesures', 'Volumes', 'pyramide et cône');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('622694ce-c191-4ed6-9821-07cd5b2d0c32', '4-027'),
	('e9cef509-961d-4204-a6a4-1b9ae98af4b3', '4-027'),
	('56221301-afd2-4daa-9393-efee58acf4eb', '4-027'),
	('697f94e8-414d-445c-aec9-b43f8d2d386a', '4-028'),
	('1ffab111-f2b4-4b2b-b2ab-a0b548bcc61a', '4-028'),
	('9df857ea-c52b-4b68-a8c2-0fdf5c5b3472', '4-028'),
	('e0f8bbb0-8381-4051-b8b2-e2e071e5f632', '4-028'),
	('4c71dff0-c4a2-45d8-9bf6-2c74eae54047', '4-028'),
	('c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e', '4-029'),
	('a482a502-b69f-411f-9491-bb0d1b0b7ba4', '4-029'),
	('f0e6fee8-40d0-4cc7-880e-b5938852a492', '4-029'),
	('44fe6657-61ae-4457-b8ce-db734ac17b76', '4-029'),
	('70d4c0d5-b3df-4072-9d46-73d9643ec72b', '4-029'),
	('659aa541-4ed8-4ea9-95fc-c487fc39be17', '4-076'),
	('0cd7b1a9-6f94-4b0e-88dd-36d1c8ce9b98', '4-076'),
	('2d0716f1-ea2f-4822-9a75-da854f904e71', '4-076'),
	('429e0dc2-c7e3-425a-9551-68ea30fdb2d3', '4-076'),
	('653a5adc-bdf8-40b6-9a3d-9317f40de674', '4-076');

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
	if v_presents not in (0, 18) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 18', v_presents;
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
