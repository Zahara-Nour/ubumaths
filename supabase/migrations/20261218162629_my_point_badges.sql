-- ============================================================================
-- Badges des points en UNE demande : my_point_badges (chantier badges-legers, Q2)
-- ============================================================================
--
-- Pourquoi : chaque retour d'un élève à l'accueil calculait les badges de tout son
-- parcours en 10 à 30 paquets (tags des points, puis cartes de révision, par lots
-- de 100 ids) ; une classe entière revenant d'une course faisait ralentir la base
-- pour tout le monde (2026-12-18, écart V317). Cette fonction rend le badge de
-- L'ÉLÈVE CONNECTÉ pour une liste de points, en un appel.
--
-- Accès : qui pourra lire quoi, qu'il ne pouvait pas lire avant ? PERSONNE.
--   - `security invoker` : la fonction lit `question_template_points` et
--     `srs_card_stats` avec les droits de l'appelant, sous leur RLS actuelle ;
--   - elle ne lit que les cartes de `auth.uid()` (aucun paramètre d'élève) ;
--   - `anon` n'a pas le droit de l'exécuter ;
--   - liste bornée à 5 000 points (erreur 22023 au-delà).
--
-- Règle : copie de `templateToBadge` + `worstBadge`
-- (src/lib/server/srs/curriculum-point-badge.ts), prouvée identique par
-- tests/integration/badges-en-une-demande.test.ts. Priorité (la plus haute
-- l'emporte entre les modèles d'un point) :
--   5 a_remedier         — due ET state = 'relearning'
--   4 a_renforcer        — due (autre état que 'new')
--   3 en_apprentissage   — state = 'new', ou pas due ET state ≠ 'review'
--   2 acquise_en_memoire — pas due ET state = 'review'
-- Un point sans aucune carte de l'élève n'a PAS de ligne : le serveur le met en
-- « non commencée ».
--
-- Additive. Rollback :
--   drop function if exists public.my_point_badges(uuid[]);
-- ============================================================================

create function public.my_point_badges(p_point_ids uuid[])
returns table (point_id uuid, badge text)
language plpgsql
stable
security invoker
set search_path = ''
as $$
begin
	-- Borne de la liste (le serveur envoie 1 000 points au plus par appel) ;
	-- message sans accent : PostgREST rend un 500 sans code sur un message accentué
	if cardinality(p_point_ids) > 5000 then
		raise exception 'my_point_badges: too many points (max 5000)' using errcode = '22023';
	end if;

	return query
	with priorities as (
		select
			qtp.point_id,
			case
				when s.state = 'new' then 3
				when s.next_review <= now() and s.state = 'relearning' then 5
				when s.next_review <= now() then 4
				when s.state = 'review' then 2
				else 3
			end as priority
		from public.question_template_points qtp
		join public.srs_card_stats s
			on s.card_reference_id = qtp.template_id
			and s.card_reference_type = 'template'
			and s.user_id = (select auth.uid())
		where qtp.point_id = any (p_point_ids)
	)
	select
		p.point_id,
		case max(p.priority)
			when 5 then 'a_remedier'
			when 4 then 'a_renforcer'
			when 3 then 'en_apprentissage'
			else 'acquise_en_memoire'
		end as badge
	from priorities p
	group by p.point_id;
end;
$$;

comment on function public.my_point_badges(uuid[]) is
	'Badge FSRS de l''élève connecté pour chaque point de la liste ayant au moins une de ses cartes (règle de templateToBadge + worstBadge). security invoker : ne lit que ce que l''appelant lit déjà.';

revoke all on function public.my_point_badges(uuid[]) from public, anon;
grant execute on function public.my_point_badges(uuid[]) to authenticated;
