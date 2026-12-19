-- ============================================================================
-- Lancer une série par son lien : `get_series_items_for_launch(p_series_id)`
-- ============================================================================
-- Chantier cahier-de-texte, PR 1b (docs/wip/cahier-de-texte-progress.md,
-- décision 17). Une série citée dans le cahier de texte devient un lien
-- `/automaths/serie/<id>` : la page relit la série EN BASE au clic (version à
-- jour) et lance l'entraînement en Saisie.
--
-- ── QUESTION D'ACCÈS (tranchée par David, 2026-12-08, décision 17) ──────────
-- « Toute série se lance par son lien, d'où qu'elle vienne » : élève, visiteur
-- du lien public, et donc quiconque a l'identifiant.
--   · Accès NOUVEAU : la COMPOSITION (`series.items` : modèles, nombre de
--     questions, durée, variations) d'une série, lue PAR SON IDENTIFIANT, par
--     anon et authenticated.
--   · Rien d'autre : ni titre, ni description (notes du prof), ni auteur, ni
--     niveau. La table `series` garde sa RLS : personne ne LISTE les séries
--     qu'il ne lisait pas déjà. Un identifiant (uuid v4) ne se devine pas.
--   · Aucune donnée d'élève : une composition ne cite que des modèles, dont le
--     catalogue d'Automaths est déjà public. Elle finit d'ailleurs en clair dans
--     l'adresse de l'entraînement (`/automaths/test?modeles=…`).
--
-- SECURITY DEFINER parce que la RLS de `series` refuse anon et l'élève sans
-- lien avec la série ; la fonction ne lit qu'UNE ligne, par sa clé, et ne rend
-- qu'une colonne. `search_path` avec `pg_temp` (garde CI des DEFINER).
--
-- ── ADDITIVE ────────────────────────────────────────────────────────────────
-- Une fonction neuve ; aucune table, aucune donnée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- drop function if exists public.get_series_items_for_launch(uuid);
-- ============================================================================

create or replace function public.get_series_items_for_launch(p_series_id uuid)
	returns jsonb
	language plpgsql
	stable
	security definer
	set search_path to 'public', 'pg_temp'
as $function$
declare
	v_items jsonb;
begin
	select s.items into v_items
	from public.series s
	where s.id = p_series_id;

	if not found then
		return null;
	end if;

	-- La base ne contraint que « tableau non vide » : la fonction PROJETTE
	-- elle-même les clés d'une ligne de série (`seriesItemSchema`). Une clé
	-- posée à la main (PostgREST, compte prof) ne sort jamais vers anon.
	if jsonb_typeof(v_items) is distinct from 'array' then
		return '[]'::jsonb;
	end if;

	return coalesce(
		(
			select jsonb_agg(
				jsonb_strip_nulls(
					jsonb_build_object(
						'templateId', x.e -> 'templateId',
						'quantity', x.e -> 'quantity',
						'delay', x.e -> 'delay',
						'variations', x.e -> 'variations',
						'choiceVariations', x.e -> 'choiceVariations'
					)
				)
				order by x.ord
			)
			from jsonb_array_elements(v_items) with ordinality as x(e, ord)
			where jsonb_typeof(x.e) = 'object'
		),
		'[]'::jsonb
	);
end;
$function$;

comment on function public.get_series_items_for_launch(uuid) is
	'Composition (items) d''une série, par son identifiant, pour le lien /automaths/serie/<id> (décision 17 du chantier cahier-de-texte). Seules les clés templateId, quantity, delay, variations, choiceVariations de chaque ligne ; null si la série n''existe pas.';

revoke all on function public.get_series_items_for_launch(uuid) from public;
grant execute on function public.get_series_items_for_launch(uuid) to anon, authenticated;
