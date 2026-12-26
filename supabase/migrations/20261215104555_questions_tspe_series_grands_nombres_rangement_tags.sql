-- ============================================================================
-- Lot tspe-series-grands-nombres : nœud et tag de 14 modèle(s)
-- ============================================================================
--   4b044bbb « Cours : somme de variables aléatoires et linéarité de l'espérance (carte) » (N1-cours-carte-somme-linearite-esperance.json) → TSPE-519, sur « Probabilités > Sommes et concentration > espérance et variance d'une somme »
--   b527b6f1 « Cours : vrai ou faux sur l'inégalité de Bienaymé-Tchebychev » (N10-cours-vrai-faux-bienayme-tchebychev.json) → TSPE-530, sur « Probabilités > Sommes et concentration > Bienaymé-Tchebychev »
--   125c539f « Cours : l'inégalité de concentration (carte) » (N11-cours-carte-inegalite-de-concentration.json) → TSPE-531, sur « Probabilités > Sommes et concentration > inégalité de concentration »
--   b5fdf7c5 « Méthode : Bienaymé-Tchebychev ou concentration, quelle démarche ? » (N12-methode-bienayme-tchebychev-ou-concentration.json) → TSPE-533, sur « Probabilités > Sommes et concentration > inégalité de concentration »
--   5d1fe092 « Problème : taille d'échantillon en contexte » (N13-probleme-taille-echantillon-contexte.json) → TSPE-533, sur « Probabilités > Sommes et concentration > inégalité de concentration »
--   a4c87090 « Cours : la loi des grands nombres (carte) » (N14-cours-carte-loi-des-grands-nombres.json) → TSPE-532, sur « Probabilités > Sommes et concentration > loi des grands nombres »
--   02e88f5b « Méthode : quelle propriété pour l'espérance ou la variance d'une somme ? » (N2-methode-propriete-esperance-variance-somme.json) → TSPE-525, sur « Probabilités > Sommes et concentration > espérance et variance d'une somme »
--   77c07f9a « Cours : variance d'une somme de variables indépendantes (carte) » (N3-cours-carte-variance-somme-independantes.json) → TSPE-520, sur « Probabilités > Sommes et concentration > espérance et variance d'une somme »
--   067236d7 « Problème : espérance et écart type d'un total de variables indépendantes » (N4-probleme-esperance-ecart-type-total.json) → TSPE-527, sur « Probabilités > Sommes et concentration > espérance et variance d'une somme »
--   2fba5566 « Cours : espérance et variance de la loi binomiale (carte) » (N5-cours-carte-esperance-variance-binomiale.json) → TSPE-621, sur « Probabilités > Loi binomiale > espérance et variance »
--   6f6edeac « Problème : loi binomiale et transformation affine » (N6-probleme-binomiale-transformation-affine.json) → TSPE-522, sur « Probabilités > Loi binomiale > espérance et variance »
--   527419dd « Cours : échantillon de taille n, somme et moyenne (carte) » (N7-cours-carte-echantillon-somme-moyenne.json) → TSPE-622, sur « Probabilités > Sommes et concentration > échantillons »
--   044036b4 « Cours : vrai ou faux sur la somme et la moyenne d'un échantillon » (N8-cours-vrai-faux-somme-moyenne-echantillon.json) → TSPE-523, sur « Probabilités > Sommes et concentration > échantillons »
--   0a55c6be « Cours : l'inégalité de Bienaymé-Tchebychev (carte) » (N9-cours-carte-bienayme-tchebychev.json) → TSPE-530, sur « Probabilités > Sommes et concentration > Bienaymé-Tchebychev »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-grands-nombres. État relevé en prod le 2026-12-15.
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
--   from (values ('02e88f5b-6e4f-4084-bf07-e936805275dc'::uuid), ('044036b4-e0f1-41d2-80ec-f36e924d1cfe'::uuid), ('067236d7-ead2-47da-a120-703d0dfd8c25'::uuid), ('0a55c6be-932c-497b-9eb9-3a6f60d7a0db'::uuid), ('125c539f-ca26-43ca-8231-a0fb86bfaa50'::uuid), ('2fba5566-2036-4459-b02b-02aabdbae8d9'::uuid), ('4b044bbb-062c-408a-842c-54129b8c5300'::uuid), ('527419dd-b076-4e9b-8044-1b1a82410909'::uuid), ('5d1fe092-e5db-40aa-9d1a-b2101a1453c9'::uuid), ('6f6edeac-c87f-448d-b06e-71638a28141f'::uuid), ('77c07f9a-ee91-4437-902b-8e4f3218a4a5'::uuid), ('a4c87090-076b-4251-86c5-e08067a68ee4'::uuid), ('b527b6f1-2f33-4c37-8134-5bfc5e5752af'::uuid), ('b5fdf7c5-23ed-411e-9f83-8b6668b9f0be'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('4b044bbb-062c-408a-842c-54129b8c5300'::uuid, 'TSPE-519'),
-- 	('b527b6f1-2f33-4c37-8134-5bfc5e5752af'::uuid, 'TSPE-530'),
-- 	('125c539f-ca26-43ca-8231-a0fb86bfaa50'::uuid, 'TSPE-531'),
-- 	('b5fdf7c5-23ed-411e-9f83-8b6668b9f0be'::uuid, 'TSPE-533'),
-- 	('5d1fe092-e5db-40aa-9d1a-b2101a1453c9'::uuid, 'TSPE-533'),
-- 	('a4c87090-076b-4251-86c5-e08067a68ee4'::uuid, 'TSPE-532'),
-- 	('02e88f5b-6e4f-4084-bf07-e936805275dc'::uuid, 'TSPE-525'),
-- 	('77c07f9a-ee91-4437-902b-8e4f3218a4a5'::uuid, 'TSPE-520'),
-- 	('067236d7-ead2-47da-a120-703d0dfd8c25'::uuid, 'TSPE-527'),
-- 	('2fba5566-2036-4459-b02b-02aabdbae8d9'::uuid, 'TSPE-621'),
-- 	('6f6edeac-c87f-448d-b06e-71638a28141f'::uuid, 'TSPE-522'),
-- 	('527419dd-b076-4e9b-8044-1b1a82410909'::uuid, 'TSPE-622'),
-- 	('044036b4-e0f1-41d2-80ec-f36e924d1cfe'::uuid, 'TSPE-523'),
-- 	('0a55c6be-932c-497b-9eb9-3a6f60d7a0db'::uuid, 'TSPE-530')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('4b044bbb-062c-408a-842c-54129b8c5300'::uuid, 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'::text),
-- 	('b527b6f1-2f33-4c37-8134-5bfc5e5752af'::uuid, 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'::text),
-- 	('125c539f-ca26-43ca-8231-a0fb86bfaa50'::uuid, 'Probabilités', 'Sommes et concentration', 'inégalité de concentration'::text),
-- 	('b5fdf7c5-23ed-411e-9f83-8b6668b9f0be'::uuid, 'Probabilités', 'Sommes et concentration', 'inégalité de concentration'::text),
-- 	('5d1fe092-e5db-40aa-9d1a-b2101a1453c9'::uuid, 'Probabilités', 'Sommes et concentration', 'inégalité de concentration'::text),
-- 	('a4c87090-076b-4251-86c5-e08067a68ee4'::uuid, 'Probabilités', 'Sommes et concentration', 'loi des grands nombres'::text),
-- 	('02e88f5b-6e4f-4084-bf07-e936805275dc'::uuid, 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'::text),
-- 	('77c07f9a-ee91-4437-902b-8e4f3218a4a5'::uuid, 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'::text),
-- 	('067236d7-ead2-47da-a120-703d0dfd8c25'::uuid, 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'::text),
-- 	('2fba5566-2036-4459-b02b-02aabdbae8d9'::uuid, 'Probabilités', 'Loi binomiale', 'espérance et variance'::text),
-- 	('6f6edeac-c87f-448d-b06e-71638a28141f'::uuid, 'Probabilités', 'Loi binomiale', 'espérance et variance'::text),
-- 	('527419dd-b076-4e9b-8044-1b1a82410909'::uuid, 'Probabilités', 'Sommes et concentration', 'échantillons'::text),
-- 	('044036b4-e0f1-41d2-80ec-f36e924d1cfe'::uuid, 'Probabilités', 'Sommes et concentration', 'échantillons'::text),
-- 	('0a55c6be-932c-497b-9eb9-3a6f60d7a0db'::uuid, 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'::text)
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
	('4b044bbb-062c-408a-842c-54129b8c5300', 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'),
	('b527b6f1-2f33-4c37-8134-5bfc5e5752af', 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev'),
	('125c539f-ca26-43ca-8231-a0fb86bfaa50', 'Probabilités', 'Sommes et concentration', 'inégalité de concentration'),
	('b5fdf7c5-23ed-411e-9f83-8b6668b9f0be', 'Probabilités', 'Sommes et concentration', 'inégalité de concentration'),
	('5d1fe092-e5db-40aa-9d1a-b2101a1453c9', 'Probabilités', 'Sommes et concentration', 'inégalité de concentration'),
	('a4c87090-076b-4251-86c5-e08067a68ee4', 'Probabilités', 'Sommes et concentration', 'loi des grands nombres'),
	('02e88f5b-6e4f-4084-bf07-e936805275dc', 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'),
	('77c07f9a-ee91-4437-902b-8e4f3218a4a5', 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'),
	('067236d7-ead2-47da-a120-703d0dfd8c25', 'Probabilités', 'Sommes et concentration', 'espérance et variance d''une somme'),
	('2fba5566-2036-4459-b02b-02aabdbae8d9', 'Probabilités', 'Loi binomiale', 'espérance et variance'),
	('6f6edeac-c87f-448d-b06e-71638a28141f', 'Probabilités', 'Loi binomiale', 'espérance et variance'),
	('527419dd-b076-4e9b-8044-1b1a82410909', 'Probabilités', 'Sommes et concentration', 'échantillons'),
	('044036b4-e0f1-41d2-80ec-f36e924d1cfe', 'Probabilités', 'Sommes et concentration', 'échantillons'),
	('0a55c6be-932c-497b-9eb9-3a6f60d7a0db', 'Probabilités', 'Sommes et concentration', 'Bienaymé-Tchebychev');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('4b044bbb-062c-408a-842c-54129b8c5300', 'TSPE-519'),
	('b527b6f1-2f33-4c37-8134-5bfc5e5752af', 'TSPE-530'),
	('125c539f-ca26-43ca-8231-a0fb86bfaa50', 'TSPE-531'),
	('b5fdf7c5-23ed-411e-9f83-8b6668b9f0be', 'TSPE-533'),
	('5d1fe092-e5db-40aa-9d1a-b2101a1453c9', 'TSPE-533'),
	('a4c87090-076b-4251-86c5-e08067a68ee4', 'TSPE-532'),
	('02e88f5b-6e4f-4084-bf07-e936805275dc', 'TSPE-525'),
	('77c07f9a-ee91-4437-902b-8e4f3218a4a5', 'TSPE-520'),
	('067236d7-ead2-47da-a120-703d0dfd8c25', 'TSPE-527'),
	('2fba5566-2036-4459-b02b-02aabdbae8d9', 'TSPE-621'),
	('6f6edeac-c87f-448d-b06e-71638a28141f', 'TSPE-522'),
	('527419dd-b076-4e9b-8044-1b1a82410909', 'TSPE-622'),
	('044036b4-e0f1-41d2-80ec-f36e924d1cfe', 'TSPE-523'),
	('0a55c6be-932c-497b-9eb9-3a6f60d7a0db', 'TSPE-530');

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
