-- ============================================================================
-- Lot 2de_series_droites : nœud et tag de 14 modèle(s)
-- ============================================================================
--   396096fe « Cours : vecteur directeur et pente d'une droite » (C1-cours-carte-vecteur-directeur-et-pente.json) → 2-311, sur « Géométrie > Géométrie repérée > vecteur directeur »
--   52ee9f76 « Cours : vecteur directeur et pente, vrai ou faux » (C2-cours-vrai-faux-vecteur-directeur-et-pente.json) → 2-311, sur « Géométrie > Géométrie repérée > vecteur directeur »
--   c48be9fb « Cours : équations d'une droite » (C3-cours-carte-equations-d-une-droite.json) → 2-312, sur « Géométrie > Géométrie repérée > équations de droites »
--   be17584b « Cours : équations d'une droite, vrai ou faux » (C4-cours-vrai-faux-equations-d-une-droite.json) → 2-439, sur « Géométrie > Géométrie repérée > équations de droites »
--   062fb5ea « Cours : positions relatives de deux droites » (C5-cours-carte-positions-relatives-de-deux-droites.json) → 2-318, sur « Géométrie > Géométrie repérée > intersection de deux droites »
--   e973ff00 « Cours : positions relatives de deux droites, vrai ou faux » (C6-cours-vrai-faux-positions-relatives.json) → 2-318, sur « Géométrie > Géométrie repérée > intersection de deux droites »
--   4542a3e5 « Méthode : trouver la pente ou un vecteur directeur » (M1-methode-pente-ou-vecteur-directeur.json) → 2-442, sur « Géométrie > Géométrie repérée > vecteur directeur »
--   2b8bcfaf « Méthode : que faire avec une équation de droite ? » (M2-methode-que-faire-avec-une-equation-de-droite.json) → 2-316, sur « Géométrie > Géométrie repérée > équations de droites »
--   10b57514 « Méthode : quelle démarche pour une équation de droite ? » (M3-methode-demarche-equation-de-droite.json) → 2-314, sur « Géométrie > Géométrie repérée > équations de droites »
--   2fb4c1b9 « Méthode : équation de droite par deux points, les étapes » (M4-methode-equation-par-deux-points-ranger-les-etapes.json) → 2-314, sur « Géométrie > Géométrie repérée > équations de droites »
--   2533b84a « Méthode : trois points alignés, comment le savoir ? » (M5-methode-trois-points-alignes.json) → 2-317, sur « Géométrie > Vecteurs > colinéarité »
--   b1176362 « Méthode : parallèles, sécantes, point d'intersection » (M6-methode-paralleles-secantes-intersection.json) → 2-319, sur « Géométrie > Géométrie repérée > intersection de deux droites »
--   6d2e92c1 « Problème : une droite dans une situation » (P1-probleme-une-droite-dans-une-situation.json) → 2-314, sur « Géométrie > Géométrie repérée > équations de droites »
--   691d31b1 « Problème : quand deux droites se croisent » (P2-probleme-quand-deux-droites-se-croisent.json) → 2-319, sur « Géométrie > Géométrie repérée > intersection de deux droites »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-droites. État relevé en prod le 2026-12-15.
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
--   from (values ('062fb5ea-a772-40ed-9143-478071d97509'::uuid), ('10b57514-9f1f-4569-b0b7-97e1987ffa9a'::uuid), ('2533b84a-f1c2-4103-b000-c698a1cd16ab'::uuid), ('2b8bcfaf-667d-422d-bb6d-df3990fdf46e'::uuid), ('2fb4c1b9-b774-43cd-9ed6-43599c6977ba'::uuid), ('396096fe-fa69-4b85-b538-6f194227e976'::uuid), ('4542a3e5-7920-486f-a29d-0bfdefb5e392'::uuid), ('52ee9f76-b803-43f5-8a51-93b2292f4725'::uuid), ('691d31b1-b620-4598-b087-6a7f407059f6'::uuid), ('6d2e92c1-686b-4c3a-bef3-5965355d32a1'::uuid), ('b1176362-b26b-4d9c-867a-f67217e05ef0'::uuid), ('be17584b-3b72-4dae-b704-aef235bde05a'::uuid), ('c48be9fb-178f-49f1-8188-206a62d8175e'::uuid), ('e973ff00-abad-4893-8377-3583d8fd71d1'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('396096fe-fa69-4b85-b538-6f194227e976'::uuid, '2-311'),
-- 	('52ee9f76-b803-43f5-8a51-93b2292f4725'::uuid, '2-311'),
-- 	('c48be9fb-178f-49f1-8188-206a62d8175e'::uuid, '2-312'),
-- 	('be17584b-3b72-4dae-b704-aef235bde05a'::uuid, '2-439'),
-- 	('062fb5ea-a772-40ed-9143-478071d97509'::uuid, '2-318'),
-- 	('e973ff00-abad-4893-8377-3583d8fd71d1'::uuid, '2-318'),
-- 	('4542a3e5-7920-486f-a29d-0bfdefb5e392'::uuid, '2-442'),
-- 	('2b8bcfaf-667d-422d-bb6d-df3990fdf46e'::uuid, '2-316'),
-- 	('10b57514-9f1f-4569-b0b7-97e1987ffa9a'::uuid, '2-314'),
-- 	('2fb4c1b9-b774-43cd-9ed6-43599c6977ba'::uuid, '2-314'),
-- 	('2533b84a-f1c2-4103-b000-c698a1cd16ab'::uuid, '2-317'),
-- 	('b1176362-b26b-4d9c-867a-f67217e05ef0'::uuid, '2-319'),
-- 	('6d2e92c1-686b-4c3a-bef3-5965355d32a1'::uuid, '2-314'),
-- 	('691d31b1-b620-4598-b087-6a7f407059f6'::uuid, '2-319')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('396096fe-fa69-4b85-b538-6f194227e976'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur directeur'::text),
-- 	('52ee9f76-b803-43f5-8a51-93b2292f4725'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur directeur'::text),
-- 	('c48be9fb-178f-49f1-8188-206a62d8175e'::uuid, 'Géométrie', 'Géométrie repérée', 'équations de droites'::text),
-- 	('be17584b-3b72-4dae-b704-aef235bde05a'::uuid, 'Géométrie', 'Géométrie repérée', 'équations de droites'::text),
-- 	('062fb5ea-a772-40ed-9143-478071d97509'::uuid, 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'::text),
-- 	('e973ff00-abad-4893-8377-3583d8fd71d1'::uuid, 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'::text),
-- 	('4542a3e5-7920-486f-a29d-0bfdefb5e392'::uuid, 'Géométrie', 'Géométrie repérée', 'vecteur directeur'::text),
-- 	('2b8bcfaf-667d-422d-bb6d-df3990fdf46e'::uuid, 'Géométrie', 'Géométrie repérée', 'équations de droites'::text),
-- 	('10b57514-9f1f-4569-b0b7-97e1987ffa9a'::uuid, 'Géométrie', 'Géométrie repérée', 'équations de droites'::text),
-- 	('2fb4c1b9-b774-43cd-9ed6-43599c6977ba'::uuid, 'Géométrie', 'Géométrie repérée', 'équations de droites'::text),
-- 	('2533b84a-f1c2-4103-b000-c698a1cd16ab'::uuid, 'Géométrie', 'Vecteurs', 'colinéarité'::text),
-- 	('b1176362-b26b-4d9c-867a-f67217e05ef0'::uuid, 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'::text),
-- 	('6d2e92c1-686b-4c3a-bef3-5965355d32a1'::uuid, 'Géométrie', 'Géométrie repérée', 'équations de droites'::text),
-- 	('691d31b1-b620-4598-b087-6a7f407059f6'::uuid, 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'::text)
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
	('396096fe-fa69-4b85-b538-6f194227e976', 'Géométrie', 'Géométrie repérée', 'vecteur directeur'),
	('52ee9f76-b803-43f5-8a51-93b2292f4725', 'Géométrie', 'Géométrie repérée', 'vecteur directeur'),
	('c48be9fb-178f-49f1-8188-206a62d8175e', 'Géométrie', 'Géométrie repérée', 'équations de droites'),
	('be17584b-3b72-4dae-b704-aef235bde05a', 'Géométrie', 'Géométrie repérée', 'équations de droites'),
	('062fb5ea-a772-40ed-9143-478071d97509', 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'),
	('e973ff00-abad-4893-8377-3583d8fd71d1', 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'),
	('4542a3e5-7920-486f-a29d-0bfdefb5e392', 'Géométrie', 'Géométrie repérée', 'vecteur directeur'),
	('2b8bcfaf-667d-422d-bb6d-df3990fdf46e', 'Géométrie', 'Géométrie repérée', 'équations de droites'),
	('10b57514-9f1f-4569-b0b7-97e1987ffa9a', 'Géométrie', 'Géométrie repérée', 'équations de droites'),
	('2fb4c1b9-b774-43cd-9ed6-43599c6977ba', 'Géométrie', 'Géométrie repérée', 'équations de droites'),
	('2533b84a-f1c2-4103-b000-c698a1cd16ab', 'Géométrie', 'Vecteurs', 'colinéarité'),
	('b1176362-b26b-4d9c-867a-f67217e05ef0', 'Géométrie', 'Géométrie repérée', 'intersection de deux droites'),
	('6d2e92c1-686b-4c3a-bef3-5965355d32a1', 'Géométrie', 'Géométrie repérée', 'équations de droites'),
	('691d31b1-b620-4598-b087-6a7f407059f6', 'Géométrie', 'Géométrie repérée', 'intersection de deux droites');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('396096fe-fa69-4b85-b538-6f194227e976', '2-311'),
	('52ee9f76-b803-43f5-8a51-93b2292f4725', '2-311'),
	('c48be9fb-178f-49f1-8188-206a62d8175e', '2-312'),
	('be17584b-3b72-4dae-b704-aef235bde05a', '2-439'),
	('062fb5ea-a772-40ed-9143-478071d97509', '2-318'),
	('e973ff00-abad-4893-8377-3583d8fd71d1', '2-318'),
	('4542a3e5-7920-486f-a29d-0bfdefb5e392', '2-442'),
	('2b8bcfaf-667d-422d-bb6d-df3990fdf46e', '2-316'),
	('10b57514-9f1f-4569-b0b7-97e1987ffa9a', '2-314'),
	('2fb4c1b9-b774-43cd-9ed6-43599c6977ba', '2-314'),
	('2533b84a-f1c2-4103-b000-c698a1cd16ab', '2-317'),
	('b1176362-b26b-4d9c-867a-f67217e05ef0', '2-319'),
	('6d2e92c1-686b-4c3a-bef3-5965355d32a1', '2-314'),
	('691d31b1-b620-4598-b087-6a7f407059f6', '2-319');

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
	if v_presents not in (0, 14) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 14', v_presents;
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
