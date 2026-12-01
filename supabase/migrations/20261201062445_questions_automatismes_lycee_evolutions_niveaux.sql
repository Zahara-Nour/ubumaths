-- ============================================================================
-- automatismes-lycee-evolutions : niveaux des brouillons du lot
-- ============================================================================
-- Niveaux (ordre d'affichage dans la sous-notion) des trois brouillons du lot, créés au niveau 1
-- le 2026-12-01 : chacun prend le premier niveau après les modèles déjà rangés sur son nœud
-- (relevé MCP du 2026-12-01, brouillons compris : aucun autre brouillon sur ces nœuds).
-- `create-questions` crée au niveau 1 et `--mettre-a-jour` ne change pas le niveau, d'où cette
-- migration (couvrir-un-niveau.md § 9). Les fichiers
-- scripts/questions/automatismes-lycee-evolutions-neufs/*.json portent les mêmes niveaux.
--   8dbdf966 Reconnaître les calculs d'une évolution en pourcentage  variations en pourcentage ........ 1 → 14
--   eb0a9cb2 Reconnaître le calcul de deux évolutions successives .. évolutions successives et réciproque 1 → 12
--   2b2fe947 Deux évolutions : plus haut, égal ou plus bas ? ....... évolutions successives et réciproque 1 → 13
-- Ni le contenu, ni le nœud, ni les tags, ni le statut, ni les niveaux scolaires (`grades`) ne
-- changent ; `updated_at` est PRÉSERVÉ. Nœuds et tags : migration générée
-- 20261201062427_questions_automatismes_lycee_evolutions_neufs_rangement_tags (jouée avant).
-- ============================================================================
-- Chantier `automatismes-lycee-evolutions` (journal docs/wip/automatismes-lycee-evolutions-progress.md ;
-- fiches docs/wip/automatismes-lycee-evolutions-fiches.md).
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche rien et ses
-- vérifications le tolèrent. Elle est prouvée par
-- tests/integration/questions-automatismes-lycee-evolutions-niveaux.test.ts, qui fabrique des
-- copies portant les vrais identifiants, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes : modèles présents tous ou aucun (aucun = base locale) ; chaque modèle présent est un
-- brouillon au niveau 1 (relevé du 2026-12-01), déjà rangé sur un nœud. Sinon : exception, rien
-- n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Les modèles
-- restent des brouillons, invisibles des élèves ; seul leur ordre dans l'admin change.
--
-- Rollback (aucune donnée d'élève). Il rend le niveau 1. Garde : il refuse si un modèle n'est plus
-- au niveau posé par la migration ou n'est plus un brouillon.
-- Bloc éprouvé par le test d'intégration, à jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._ale_niveaux;
-- create temporary table _ale_niveaux (id uuid primary key, avant integer not null, apres integer not null);
-- insert into _ale_niveaux values
-- 	('8dbdf966-4bb8-4e7b-aac8-1333172cfb8f', 1, 14),
-- 	('eb0a9cb2-9fef-4a82-b6bc-e46650710da9', 1, 12),
-- 	('2b2fe947-9b44-432e-bfcb-38868a9da9c6', 1, 13);
-- select 1 from public.question_templates where id in (select id from _ale_niveaux) order by id for update;
-- do $garde_rollback$
-- declare v_presents integer; v_conformes integer;
-- begin
-- 	select count(*) into v_presents from _ale_niveaux r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _ale_niveaux r
-- 	  join public.question_templates q on q.id = r.id and q.level = r.apres and q.status = 'draft';
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback refusé : niveaux changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_rollback$;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set level = r.avant from _ale_niveaux r where q.id = r.id;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- drop table _ale_niveaux;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les lignes des modèles sont verrouillées après l'étape 1.
set local lock_timeout = '5s';

-- ---- 1. Le lot, en table temporaire -----------------------------------------------------
drop table if exists pg_temp._ale_niveaux;
create temporary table _ale_niveaux (
	id uuid primary key,
	avant integer not null,
	apres integer not null
);
insert into _ale_niveaux values
	('8dbdf966-4bb8-4e7b-aac8-1333172cfb8f', 1, 14),
	('eb0a9cb2-9fef-4a82-b6bc-e46650710da9', 1, 12),
	('2b2fe947-9b44-432e-bfcb-38868a9da9c6', 1, 13);

select 1 from public.question_templates
 where id in (select id from _ale_niveaux)
 order by id
   for update;

-- ---- 2. Gardes : état du relevé ------------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer;
begin
	-- présence TOUT ou RIEN (rien = base locale)
	select count(*) into v_presents from _ale_niveaux r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 3) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 3', v_presents;
	end if;

	-- brouillons au niveau relevé, déjà rangés (le niveau est un ordre DANS le nœud : la migration
	-- de rangement 20261201062427 doit être passée)
	select count(*) into v_conformes from _ale_niveaux r
	  join public.question_templates q on q.id = r.id and q.level = r.avant and q.status = 'draft'
	                                  and q.classification_node_id is not null;
	if v_conformes <> v_presents then
		raise exception 'niveaux différents du relevé : % sur % conformes', v_conformes, v_presents;
	end if;
end $garde$;

-- ---- 3. Niveaux ------------------------------------------------------------------------------
-- (en base locale, aucun modèle : la jointure ne rend rien et rien n'est écrit)
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set level = r.apres
  from _ale_niveaux r
 where q.id = r.id;
alter table public.question_templates enable trigger update_question_templates_updated_at;

-- ---- 4. Vérification ----------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer;
begin
	select count(*) into v_presents from _ale_niveaux r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _ale_niveaux r
	  join public.question_templates q on q.id = r.id and q.level = r.apres and q.status = 'draft';
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : niveaux % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _ale_niveaux;
