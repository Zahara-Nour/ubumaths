-- ============================================================================
-- automatismes-lycee-geometrie : niveau du brouillon du lot
-- ============================================================================
-- Niveau (ordre d'affichage dans la sous-notion) du seul brouillon du lot, créé au niveau 1 le
-- 2026-12-01 : il prend le premier niveau après les modèles déjà rangés sur son nœud (relevé MCP
-- du 2026-12-01, brouillons compris : « calcul de longueurs » n'a que 1e018c93, au niveau 1).
-- `create-questions` crée au niveau 1 et `--mettre-a-jour` ne change pas le niveau, d'où cette
-- migration (couvrir-un-niveau.md § 9). Le fichier
-- scripts/questions/automatismes-lycee-geometrie-neufs/n1-longueur-exacte-angle-remarquable.json
-- porte le même niveau.
--   b30c4428 Longueur exacte avec un angle remarquable  calcul de longueurs  1 → 2
-- Ni le contenu, ni le nœud, ni les tags, ni le statut, ni les niveaux scolaires (`grades`) ne
-- changent ; `updated_at` est PRÉSERVÉ. Nœuds et tags : migration générée
-- 20261201161232_questions_automatismes_lycee_geometrie_rangement_tags (jouée avant).
-- ============================================================================
-- Chantier `automatismes-lycee-geometrie` (journal docs/wip/automatismes-lycee-geometrie-progress.md ;
-- fiches docs/wip/automatismes-lycee-geometrie-fiches.md).
--
-- Le modèle n'existe qu'en production : en base locale, la migration ne touche rien et ses
-- vérifications le tolèrent. Elle est prouvée par
-- tests/integration/questions-automatismes-lycee-geometrie-niveaux.test.ts, qui fabrique des
-- copies portant les vrais identifiants, dans l'état relevé, puis rejoue CE fichier.
--
-- Gardes : modèles présents tous ou aucun (aucun = base locale) ; chaque modèle présent est un
-- brouillon au niveau 1 (relevé du 2026-12-01), déjà rangé sur un nœud. Sinon : exception, rien
-- n'est écrit.
--
-- Données d'élèves : aucune n'est modifiée (cartes, tentatives, devoirs non touchés).
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Le modèle
-- reste un brouillon, invisible des élèves ; seul son ordre dans l'admin change.
--
-- Rollback (aucune donnée d'élève). Il rend le niveau 1. À jouer AVANT celui du rangement
-- (20261201161232), qui remet le nœud à null sans toucher au niveau. Garde : il refuse si un modèle n'est plus
-- au niveau posé par la migration ou n'est plus un brouillon.
-- Bloc éprouvé par le test d'intégration, à jouer dans UNE transaction
-- (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- drop table if exists pg_temp._alg_niveaux;
-- create temporary table _alg_niveaux (id uuid primary key, avant integer not null, apres integer not null);
-- insert into _alg_niveaux values
-- 	('b30c4428-70ef-42e1-9f18-39202a380b41', 1, 2);
-- select 1 from public.question_templates where id in (select id from _alg_niveaux) order by id for update;
-- do $garde_rollback$
-- declare v_presents integer; v_conformes integer;
-- begin
-- 	select count(*) into v_presents from _alg_niveaux r join public.question_templates q on q.id = r.id;
-- 	select count(*) into v_conformes from _alg_niveaux r
-- 	  join public.question_templates q on q.id = r.id and q.level = r.apres and q.status = 'draft';
-- 	if v_conformes <> v_presents then
-- 		raise exception 'rollback refusé : niveaux changés depuis la migration (% sur %)', v_conformes, v_presents;
-- 	end if;
-- end $garde_rollback$;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates q set level = r.avant from _alg_niveaux r where q.id = r.id;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- drop table _alg_niveaux;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les lignes des modèles sont verrouillées après l'étape 1.
set local lock_timeout = '5s';

-- ---- 1. Le lot, en table temporaire -----------------------------------------------------
drop table if exists pg_temp._alg_niveaux;
create temporary table _alg_niveaux (
	id uuid primary key,
	avant integer not null,
	apres integer not null
);
insert into _alg_niveaux values
	('b30c4428-70ef-42e1-9f18-39202a380b41', 1, 2);

select 1 from public.question_templates
 where id in (select id from _alg_niveaux)
 order by id
   for update;

-- ---- 2. Gardes : état du relevé ------------------------------------------------------------
do $garde$
declare v_presents integer; v_conformes integer;
begin
	-- présence TOUT ou RIEN (rien = base locale)
	select count(*) into v_presents from _alg_niveaux r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 1) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 1', v_presents;
	end if;

	-- brouillons au niveau relevé, déjà rangés (le niveau est un ordre DANS le nœud : la migration
	-- de rangement 20261201161232 doit être passée)
	select count(*) into v_conformes from _alg_niveaux r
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
  from _alg_niveaux r
 where q.id = r.id;
alter table public.question_templates enable trigger update_question_templates_updated_at;

-- ---- 4. Vérification ----------------------------------------------------------------------------
do $check$
declare v_presents integer; v_conformes integer;
begin
	select count(*) into v_presents from _alg_niveaux r join public.question_templates q on q.id = r.id;
	select count(*) into v_conformes from _alg_niveaux r
	  join public.question_templates q on q.id = r.id and q.level = r.apres and q.status = 'draft';
	if v_conformes <> v_presents then
		raise exception 'lot incohérent : niveaux % sur %', v_conformes, v_presents;
	end if;
end $check$;

drop table _alg_niveaux;
