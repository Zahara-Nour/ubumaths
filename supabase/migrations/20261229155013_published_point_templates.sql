-- ============================================================================
-- Modèles publiés des points en UNE demande : published_point_templates (V439)
-- ============================================================================
--
-- Pourquoi : à la fin de chaque série, le calcul des Mathoux lisait les modèles
-- publiés de tout le parcours de l'élève en 19 lectures simultanées (lots de 100
-- points), chacune relisant toute la table des modèles pour sa RLS. La base
-- saturait, et le « Retour au chapitre » cliqué au même moment attendait derrière
-- (prod, 2026-12-29 : environ 11 s). Cette fonction rend la même chose en un appel.
--
-- Accès : qui pourra lire quoi, qu'il ne pouvait pas lire avant ? PERSONNE.
--   - `security invoker` : lit `question_template_points` et `question_templates`
--     avec les droits de l'appelant, sous leur RLS actuelle ;
--   - ne rend que des modèles PUBLIÉS (identifiant et durée), même au prof, à qui
--     la RLS ouvre les brouillons ;
--   - `anon` n'a pas le droit de l'exécuter ;
--   - liste bornée à 5 000 points (erreur 22023 au-delà).
--
-- Rend un seul objet `{ "<point>": [["<modèle>", <durée ou null>], …], … }`, et
-- non des lignes : PostgREST tronquerait en silence à 1 000 lignes. Un point sans
-- modèle publié n'a pas d'entrée.
--
-- Prouvée par tests/integration/modeles-publies-des-points.test.ts.
--
-- Additive, à appliquer AVANT de mettre le code en ligne. Rollback, après être revenu
-- au code précédent (sinon la Chatterie est indisponible) :
--   drop function if exists public.published_point_templates(uuid[]);
-- ============================================================================

create function public.published_point_templates(p_point_ids uuid[])
returns jsonb
language plpgsql
stable
security invoker
set search_path = ''
as $$
begin
	-- Message sans accent : PostgREST rend un 500 sans code sur un message accentué
	if cardinality(p_point_ids) > 5000 then
		raise exception 'published_point_templates: too many points (max 5000)' using errcode = '22023';
	end if;

	-- Partir des points, puis de leurs tags, MATERIALIZED : avec
	-- `point_id = any (p_point_ids)`, Postgres peut relire toute la liste pour chaque
	-- modèle (mesuré à 2 288 points et 6 400 modèles : 800 ms au lieu de 40).
	return (
		with points as materialized (
			select distinct u.id from unnest(p_point_ids) as u(id)
		),
		tags as materialized (
			select qtp.point_id, qtp.template_id
			from points
			join public.question_template_points qtp on qtp.point_id = points.id
		),
		by_point as (
			select
				tags.point_id,
				jsonb_agg(jsonb_build_array(t.id, t.delay) order by t.id) as templates
			from tags
			join public.question_templates t on t.id = tags.template_id
			where t.status = 'published'
			group by tags.point_id
		)
		select coalesce(jsonb_object_agg(by_point.point_id, by_point.templates), '{}'::jsonb)
		from by_point
	);
end;
$$;

comment on function public.published_point_templates(uuid[]) is
	'Modèles publiés (identifiant, durée) de chaque point de la liste, en un objet jsonb. security invoker : ne lit que ce que l''appelant lit déjà.';

revoke all on function public.published_point_templates(uuid[]) from public, anon;
grant execute on function public.published_point_templates(uuid[]) to authenticated;
