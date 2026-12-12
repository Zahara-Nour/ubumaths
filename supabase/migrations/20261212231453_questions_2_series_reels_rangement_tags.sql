-- ============================================================================
-- Lot 2-series-reels : nœud et tag de 19 modèle(s)
-- ============================================================================
--   cc02f2a9 « Cours : les symboles ∈, ⊂, ∅, ∩ et ∪ » (A1-cours-carte-symboles-ensembles.json) → 2-203, sur « Ensembles > Opérations sur les ensembles »
--   4364c29a « Cours : intersection ou réunion de deux ensembles » (A2-cours-intersection-ou-reunion.json) → 2-404, sur « Ensembles > Opérations sur les ensembles »
--   8e204c16 « Cours : les ensembles de nombres ℕ, ℤ, 𝔻, ℚ, ℝ » (B3-cours-carte-ensembles-de-nombres.json) → 2-243, sur « Ensembles > Ensembles de nombres > ℕ, ℤ, 𝔻, ℚ, ℝ »
--   efa6f449 « Cours : définitions d'un décimal, d'un rationnel, d'un irrationnel » (B4-cours-definitions-decimal-rationnel-irrationnel.json) → 2-247, sur « Ensembles > Ensembles de nombres > ℕ, ℤ, 𝔻, ℚ, ℝ »
--   2495a25f « Cours : vrai ou faux sur les ensembles de nombres » (B5-cours-vrai-faux-ensembles-de-nombres.json) → 2-248, sur « Ensembles > Ensembles de nombres > ℕ, ℤ, 𝔻, ℚ, ℝ »
--   e76a44f3 « Cours : écrire un intervalle de ℝ » (C6-cours-carte-intervalles.json) → 2-244, sur « Ensembles > Ensembles de nombres > intervalles »
--   6240931f « Cours : la bonne notation d'un intervalle » (C7-cours-notation-des-intervalles.json) → 2-407, sur « Ensembles > Ensembles de nombres > intervalles »
--   92f57b40 « Cours : valeur absolue et distance » (D8-cours-carte-valeur-absolue-distance.json) → 2-245, sur « Fonctions > Fonction valeur absolue > définition et distance »
--   ee7593cb « Cours : lire une valeur absolue comme une distance » (D9-cours-lire-une-valeur-absolue-comme-une-distance.json) → 2-420, sur « Fonctions > Fonction valeur absolue > définition et distance »
--   87f8412c « Méthode : résoudre une inéquation avec une valeur absolue par la distance » (E10-methode-resoudre-par-la-distance.json) → 2-246, sur « Fonctions > Fonction valeur absolue > équations et inéquations »
--   7af29344 « Méthode : les solutions sont-elles dans l'intervalle centré, ou en dehors ? » (E11-methode-dedans-ou-dehors.json) → 2-246, sur « Fonctions > Fonction valeur absolue > équations et inéquations »
--   6a8b8483 « Cours : encadrement décimal à 10⁻ⁿ près » (F12-cours-carte-encadrement-decimal.json) → 2-421, sur « Nombres et calculs > Décimaux : numération > encadrement »
--   dc69f96c « Cours : reconnaître l'amplitude d'un encadrement » (F13-cours-amplitude-d-un-encadrement.json) → 2-253, sur « Nombres et calculs > Décimaux : numération > encadrement »
--   0a92c8d4 « Cours : chiffres significatifs et valeurs approchées » (G14-cours-carte-chiffres-significatifs.json) → 2-254, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   ddce1451 « Cours : vrai ou faux sur les chiffres significatifs » (G15-cours-vrai-faux-chiffres-significatifs.json) → 2-254, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   22a0b1d5 « Méthode : choisir le nombre de chiffres significatifs d'un résultat » (H16-methode-chiffres-significatifs-a-garder.json) → 2-254, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   5f2ba24a « Méthode : contrôler un résultat de calculatrice » (H17-methode-controler-un-resultat.json) → 2-503, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   abdbdf17 « Problème : longueurs en géométrie, arrondies selon la précision de la mesure » (I18-probleme-arrondir-en-geometrie.json) → 2-254, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   da2446fe « Problème : grandeurs physiques, arrondies selon la précision des mesures » (I19-probleme-arrondir-en-physique.json) → 2-254, sur « Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/2-series-reels. État relevé en prod le 2026-12-12.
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
--   from (values ('0a92c8d4-443a-416d-800a-1a74935a93a4'::uuid), ('22a0b1d5-8f66-47e1-aa3e-fa94c08628bc'::uuid), ('2495a25f-ed4d-4dac-b9af-9cadce544438'::uuid), ('4364c29a-c61b-4d31-a511-bf6525635425'::uuid), ('5f2ba24a-ec18-4aa2-90bc-19c57ea5b6d3'::uuid), ('6240931f-d1c2-4a8c-a810-840a772b0a7c'::uuid), ('6a8b8483-74ed-420a-88ad-9fe41daf1a73'::uuid), ('7af29344-2a5e-4bb2-b32f-7d99873ed1ab'::uuid), ('87f8412c-f7f6-490e-ae7d-064aea58f90d'::uuid), ('8e204c16-ef47-41b4-8c81-1778b8087958'::uuid), ('92f57b40-46df-4a33-8b3f-8b28c22505f1'::uuid), ('abdbdf17-d90d-4ed6-9b62-02407936a7ab'::uuid), ('cc02f2a9-f06c-4ccf-b124-7af9b7ce1c85'::uuid), ('da2446fe-b705-4c50-84c8-4ffb31585c08'::uuid), ('dc69f96c-b59f-4a6a-8495-060ecc2cf60b'::uuid), ('ddce1451-e761-4fee-9497-a244ebe1b462'::uuid), ('e76a44f3-1aaf-4ae8-a14b-cb42657705e7'::uuid), ('ee7593cb-3880-49a3-937e-730d15324963'::uuid), ('efa6f449-93a6-45d5-9414-b2c8ad39e3f9'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('cc02f2a9-f06c-4ccf-b124-7af9b7ce1c85'::uuid, '2-203'),
-- 	('4364c29a-c61b-4d31-a511-bf6525635425'::uuid, '2-404'),
-- 	('8e204c16-ef47-41b4-8c81-1778b8087958'::uuid, '2-243'),
-- 	('efa6f449-93a6-45d5-9414-b2c8ad39e3f9'::uuid, '2-247'),
-- 	('2495a25f-ed4d-4dac-b9af-9cadce544438'::uuid, '2-248'),
-- 	('e76a44f3-1aaf-4ae8-a14b-cb42657705e7'::uuid, '2-244'),
-- 	('6240931f-d1c2-4a8c-a810-840a772b0a7c'::uuid, '2-407'),
-- 	('92f57b40-46df-4a33-8b3f-8b28c22505f1'::uuid, '2-245'),
-- 	('ee7593cb-3880-49a3-937e-730d15324963'::uuid, '2-420'),
-- 	('87f8412c-f7f6-490e-ae7d-064aea58f90d'::uuid, '2-246'),
-- 	('7af29344-2a5e-4bb2-b32f-7d99873ed1ab'::uuid, '2-246'),
-- 	('6a8b8483-74ed-420a-88ad-9fe41daf1a73'::uuid, '2-421'),
-- 	('dc69f96c-b59f-4a6a-8495-060ecc2cf60b'::uuid, '2-253'),
-- 	('0a92c8d4-443a-416d-800a-1a74935a93a4'::uuid, '2-254'),
-- 	('ddce1451-e761-4fee-9497-a244ebe1b462'::uuid, '2-254'),
-- 	('22a0b1d5-8f66-47e1-aa3e-fa94c08628bc'::uuid, '2-254'),
-- 	('5f2ba24a-ec18-4aa2-90bc-19c57ea5b6d3'::uuid, '2-503'),
-- 	('abdbdf17-d90d-4ed6-9b62-02407936a7ab'::uuid, '2-254'),
-- 	('da2446fe-b705-4c50-84c8-4ffb31585c08'::uuid, '2-254')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('cc02f2a9-f06c-4ccf-b124-7af9b7ce1c85'::uuid, 'Ensembles', 'Opérations sur les ensembles', null::text),
-- 	('4364c29a-c61b-4d31-a511-bf6525635425'::uuid, 'Ensembles', 'Opérations sur les ensembles', null::text),
-- 	('8e204c16-ef47-41b4-8c81-1778b8087958'::uuid, 'Ensembles', 'Ensembles de nombres', 'ℕ, ℤ, 𝔻, ℚ, ℝ'::text),
-- 	('efa6f449-93a6-45d5-9414-b2c8ad39e3f9'::uuid, 'Ensembles', 'Ensembles de nombres', 'ℕ, ℤ, 𝔻, ℚ, ℝ'::text),
-- 	('2495a25f-ed4d-4dac-b9af-9cadce544438'::uuid, 'Ensembles', 'Ensembles de nombres', 'ℕ, ℤ, 𝔻, ℚ, ℝ'::text),
-- 	('e76a44f3-1aaf-4ae8-a14b-cb42657705e7'::uuid, 'Ensembles', 'Ensembles de nombres', 'intervalles'::text),
-- 	('6240931f-d1c2-4a8c-a810-840a772b0a7c'::uuid, 'Ensembles', 'Ensembles de nombres', 'intervalles'::text),
-- 	('92f57b40-46df-4a33-8b3f-8b28c22505f1'::uuid, 'Fonctions', 'Fonction valeur absolue', 'définition et distance'::text),
-- 	('ee7593cb-3880-49a3-937e-730d15324963'::uuid, 'Fonctions', 'Fonction valeur absolue', 'définition et distance'::text),
-- 	('87f8412c-f7f6-490e-ae7d-064aea58f90d'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text),
-- 	('7af29344-2a5e-4bb2-b32f-7d99873ed1ab'::uuid, 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'::text),
-- 	('6a8b8483-74ed-420a-88ad-9fe41daf1a73'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'encadrement'::text),
-- 	('dc69f96c-b59f-4a6a-8495-060ecc2cf60b'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'encadrement'::text),
-- 	('0a92c8d4-443a-416d-800a-1a74935a93a4'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('ddce1451-e761-4fee-9497-a244ebe1b462'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('22a0b1d5-8f66-47e1-aa3e-fa94c08628bc'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('5f2ba24a-ec18-4aa2-90bc-19c57ea5b6d3'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('abdbdf17-d90d-4ed6-9b62-02407936a7ab'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text),
-- 	('da2446fe-b705-4c50-84c8-4ffb31585c08'::uuid, 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'::text)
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
	('cc02f2a9-f06c-4ccf-b124-7af9b7ce1c85', 'Ensembles', 'Opérations sur les ensembles', null),
	('4364c29a-c61b-4d31-a511-bf6525635425', 'Ensembles', 'Opérations sur les ensembles', null),
	('8e204c16-ef47-41b4-8c81-1778b8087958', 'Ensembles', 'Ensembles de nombres', 'ℕ, ℤ, 𝔻, ℚ, ℝ'),
	('efa6f449-93a6-45d5-9414-b2c8ad39e3f9', 'Ensembles', 'Ensembles de nombres', 'ℕ, ℤ, 𝔻, ℚ, ℝ'),
	('2495a25f-ed4d-4dac-b9af-9cadce544438', 'Ensembles', 'Ensembles de nombres', 'ℕ, ℤ, 𝔻, ℚ, ℝ'),
	('e76a44f3-1aaf-4ae8-a14b-cb42657705e7', 'Ensembles', 'Ensembles de nombres', 'intervalles'),
	('6240931f-d1c2-4a8c-a810-840a772b0a7c', 'Ensembles', 'Ensembles de nombres', 'intervalles'),
	('92f57b40-46df-4a33-8b3f-8b28c22505f1', 'Fonctions', 'Fonction valeur absolue', 'définition et distance'),
	('ee7593cb-3880-49a3-937e-730d15324963', 'Fonctions', 'Fonction valeur absolue', 'définition et distance'),
	('87f8412c-f7f6-490e-ae7d-064aea58f90d', 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'),
	('7af29344-2a5e-4bb2-b32f-7d99873ed1ab', 'Fonctions', 'Fonction valeur absolue', 'équations et inéquations'),
	('6a8b8483-74ed-420a-88ad-9fe41daf1a73', 'Nombres et calculs', 'Décimaux : numération', 'encadrement'),
	('dc69f96c-b59f-4a6a-8495-060ecc2cf60b', 'Nombres et calculs', 'Décimaux : numération', 'encadrement'),
	('0a92c8d4-443a-416d-800a-1a74935a93a4', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('ddce1451-e761-4fee-9497-a244ebe1b462', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('22a0b1d5-8f66-47e1-aa3e-fa94c08628bc', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('5f2ba24a-ec18-4aa2-90bc-19c57ea5b6d3', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('abdbdf17-d90d-4ed6-9b62-02407936a7ab', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur'),
	('da2446fe-b705-4c50-84c8-4ffb31585c08', 'Nombres et calculs', 'Décimaux : numération', 'arrondis et ordres de grandeur');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('cc02f2a9-f06c-4ccf-b124-7af9b7ce1c85', '2-203'),
	('4364c29a-c61b-4d31-a511-bf6525635425', '2-404'),
	('8e204c16-ef47-41b4-8c81-1778b8087958', '2-243'),
	('efa6f449-93a6-45d5-9414-b2c8ad39e3f9', '2-247'),
	('2495a25f-ed4d-4dac-b9af-9cadce544438', '2-248'),
	('e76a44f3-1aaf-4ae8-a14b-cb42657705e7', '2-244'),
	('6240931f-d1c2-4a8c-a810-840a772b0a7c', '2-407'),
	('92f57b40-46df-4a33-8b3f-8b28c22505f1', '2-245'),
	('ee7593cb-3880-49a3-937e-730d15324963', '2-420'),
	('87f8412c-f7f6-490e-ae7d-064aea58f90d', '2-246'),
	('7af29344-2a5e-4bb2-b32f-7d99873ed1ab', '2-246'),
	('6a8b8483-74ed-420a-88ad-9fe41daf1a73', '2-421'),
	('dc69f96c-b59f-4a6a-8495-060ecc2cf60b', '2-253'),
	('0a92c8d4-443a-416d-800a-1a74935a93a4', '2-254'),
	('ddce1451-e761-4fee-9497-a244ebe1b462', '2-254'),
	('22a0b1d5-8f66-47e1-aa3e-fa94c08628bc', '2-254'),
	('5f2ba24a-ec18-4aa2-90bc-19c57ea5b6d3', '2-503'),
	('abdbdf17-d90d-4ed6-9b62-02407936a7ab', '2-254'),
	('da2446fe-b705-4c50-84c8-4ffb31585c08', '2-254');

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
