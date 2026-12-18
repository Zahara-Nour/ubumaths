-- ============================================================================
-- Lot 1gen-series-exponentielles : nœud et tag de 11 modèle(s)
-- ============================================================================
--   7f919ccc « Cours : la fonction x ↦ aˣ, vrai ou faux » (C1-cours-la-fonction-x-a-puissance-x-vrai-ou-faux.json) → 1GEN-033, sur « Fonctions > Fonction exponentielle > fonctions x ↦ aˣ »
--   60daa561 « Cours : sens de variation et courbe de x ↦ aˣ » (C2-cours-sens-de-variation-et-courbe-de-x-a-puissance-x.json) → 1GEN-034, sur « Fonctions > Fonction exponentielle > fonctions x ↦ aˣ »
--   39a4089d « Cours : l'exposant 1/n, vrai ou faux » (C3-cours-l-exposant-1-sur-n-vrai-ou-faux.json) → 1GEN-036, sur « Fonctions > Fonction exponentielle > fonctions x ↦ aˣ »
--   62b31d20 « Cours : taux d'évolution moyen, vrai ou faux » (C4-cours-taux-d-evolution-moyen-vrai-ou-faux.json) → 1GEN-037, sur « Proportionnalité > Évolutions > taux d'évolution moyen »
--   0f0ecaf9 « Cours : croissance exponentielle, discret ou continu » (C5-cours-croissance-exponentielle-discret-ou-continu.json) → 1GEN-056, sur « Fonctions > Fonction exponentielle > croissance et décroissance exponentielles »
--   ad60c921 « Carte : la fonction x ↦ aˣ (1re G) » (K1-carte-la-fonction-x-a-puissance-x.json) → 1GEN-032, sur « Fonctions > Fonction exponentielle > fonctions x ↦ aˣ »
--   67cb7665 « Méthode : quelle règle pour écrire sous une seule puissance (exposants réels) ? » (M1-methode-quelle-regle-pour-une-seule-puissance-exposants-reels.json) → 1GEN-033, sur « Fonctions > Fonction exponentielle > fonctions x ↦ aˣ »
--   0105b434 « Méthode : que lire sur la courbe de x ↦ aˣ ? » (M2-methode-que-lire-sur-la-courbe-de-x-a-puissance-x.json) → 1GEN-059, sur « Fonctions > Fonction exponentielle > fonctions x ↦ aˣ »
--   a2feb844 « Méthode : quel calcul pour un taux d'évolution moyen ? » (M3-methode-quel-calcul-pour-un-taux-d-evolution-moyen.json) → 1GEN-040, sur « Proportionnalité > Évolutions > taux d'évolution moyen »
--   bfbe4db5 « Méthode : suite géométrique ou fonction x ↦ k × aˣ ? » (M4-methode-suite-geometrique-ou-fonction-k-a-puissance-x.json) → 1GEN-038, sur « Fonctions > Fonction exponentielle > croissance et décroissance exponentielles »
--   34a48107 « Méthode : seuil sur la courbe d'une fonction exponentielle (étapes) » (M5-methode-seuil-sur-la-courbe-d-une-fonction-exponentielle-etapes.json) → 1GEN-060, sur « Suites > Modèles d'évolution > seuil »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1gen-series-exponentielles. État relevé en prod le 2026-12-18.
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
--   from (values ('0105b434-4680-4eef-9185-e19774863bd6'::uuid), ('0f0ecaf9-2ae3-4ac9-af9b-4f1acd0e3b59'::uuid), ('34a48107-64c2-49a5-9880-dd4030852c54'::uuid), ('39a4089d-b767-4e97-be87-3efee934c20b'::uuid), ('60daa561-ac1b-49ca-a49f-bb455ba27989'::uuid), ('62b31d20-b166-45ec-a4c9-b022307fa12a'::uuid), ('67cb7665-bbc1-47d0-a47d-f335281a8306'::uuid), ('7f919ccc-bd47-4d1d-b813-9c5455686512'::uuid), ('a2feb844-03c2-46ba-81cb-fcde80a72c45'::uuid), ('ad60c921-81b1-44d5-9f53-0bc4b6a5ecac'::uuid), ('bfbe4db5-2bdc-4f5d-aacb-dc113cce0362'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('7f919ccc-bd47-4d1d-b813-9c5455686512'::uuid, '1GEN-033'),
-- 	('60daa561-ac1b-49ca-a49f-bb455ba27989'::uuid, '1GEN-034'),
-- 	('39a4089d-b767-4e97-be87-3efee934c20b'::uuid, '1GEN-036'),
-- 	('62b31d20-b166-45ec-a4c9-b022307fa12a'::uuid, '1GEN-037'),
-- 	('0f0ecaf9-2ae3-4ac9-af9b-4f1acd0e3b59'::uuid, '1GEN-056'),
-- 	('ad60c921-81b1-44d5-9f53-0bc4b6a5ecac'::uuid, '1GEN-032'),
-- 	('67cb7665-bbc1-47d0-a47d-f335281a8306'::uuid, '1GEN-033'),
-- 	('0105b434-4680-4eef-9185-e19774863bd6'::uuid, '1GEN-059'),
-- 	('a2feb844-03c2-46ba-81cb-fcde80a72c45'::uuid, '1GEN-040'),
-- 	('bfbe4db5-2bdc-4f5d-aacb-dc113cce0362'::uuid, '1GEN-038'),
-- 	('34a48107-64c2-49a5-9880-dd4030852c54'::uuid, '1GEN-060')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('7f919ccc-bd47-4d1d-b813-9c5455686512'::uuid, 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'::text),
-- 	('60daa561-ac1b-49ca-a49f-bb455ba27989'::uuid, 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'::text),
-- 	('39a4089d-b767-4e97-be87-3efee934c20b'::uuid, 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'::text),
-- 	('62b31d20-b166-45ec-a4c9-b022307fa12a'::uuid, 'Proportionnalité', 'Évolutions', 'taux d''évolution moyen'::text),
-- 	('0f0ecaf9-2ae3-4ac9-af9b-4f1acd0e3b59'::uuid, 'Fonctions', 'Fonction exponentielle', 'croissance et décroissance exponentielles'::text),
-- 	('ad60c921-81b1-44d5-9f53-0bc4b6a5ecac'::uuid, 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'::text),
-- 	('67cb7665-bbc1-47d0-a47d-f335281a8306'::uuid, 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'::text),
-- 	('0105b434-4680-4eef-9185-e19774863bd6'::uuid, 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'::text),
-- 	('a2feb844-03c2-46ba-81cb-fcde80a72c45'::uuid, 'Proportionnalité', 'Évolutions', 'taux d''évolution moyen'::text),
-- 	('bfbe4db5-2bdc-4f5d-aacb-dc113cce0362'::uuid, 'Fonctions', 'Fonction exponentielle', 'croissance et décroissance exponentielles'::text),
-- 	('34a48107-64c2-49a5-9880-dd4030852c54'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text)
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
	('7f919ccc-bd47-4d1d-b813-9c5455686512', 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'),
	('60daa561-ac1b-49ca-a49f-bb455ba27989', 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'),
	('39a4089d-b767-4e97-be87-3efee934c20b', 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'),
	('62b31d20-b166-45ec-a4c9-b022307fa12a', 'Proportionnalité', 'Évolutions', 'taux d''évolution moyen'),
	('0f0ecaf9-2ae3-4ac9-af9b-4f1acd0e3b59', 'Fonctions', 'Fonction exponentielle', 'croissance et décroissance exponentielles'),
	('ad60c921-81b1-44d5-9f53-0bc4b6a5ecac', 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'),
	('67cb7665-bbc1-47d0-a47d-f335281a8306', 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'),
	('0105b434-4680-4eef-9185-e19774863bd6', 'Fonctions', 'Fonction exponentielle', 'fonctions x ↦ aˣ'),
	('a2feb844-03c2-46ba-81cb-fcde80a72c45', 'Proportionnalité', 'Évolutions', 'taux d''évolution moyen'),
	('bfbe4db5-2bdc-4f5d-aacb-dc113cce0362', 'Fonctions', 'Fonction exponentielle', 'croissance et décroissance exponentielles'),
	('34a48107-64c2-49a5-9880-dd4030852c54', 'Suites', 'Modèles d''évolution', 'seuil');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('7f919ccc-bd47-4d1d-b813-9c5455686512', '1GEN-033'),
	('60daa561-ac1b-49ca-a49f-bb455ba27989', '1GEN-034'),
	('39a4089d-b767-4e97-be87-3efee934c20b', '1GEN-036'),
	('62b31d20-b166-45ec-a4c9-b022307fa12a', '1GEN-037'),
	('0f0ecaf9-2ae3-4ac9-af9b-4f1acd0e3b59', '1GEN-056'),
	('ad60c921-81b1-44d5-9f53-0bc4b6a5ecac', '1GEN-032'),
	('67cb7665-bbc1-47d0-a47d-f335281a8306', '1GEN-033'),
	('0105b434-4680-4eef-9185-e19774863bd6', '1GEN-059'),
	('a2feb844-03c2-46ba-81cb-fcde80a72c45', '1GEN-040'),
	('bfbe4db5-2bdc-4f5d-aacb-dc113cce0362', '1GEN-038'),
	('34a48107-64c2-49a5-9880-dd4030852c54', '1GEN-060');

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
	if v_presents not in (0, 11) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 11', v_presents;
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
