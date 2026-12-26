-- Libellés en base : modèles système du tableau blanc et thèmes du dictionnaire (V302, V314)
-- ===========================================================================================
--
-- Migration de DONNÉES (aucun schéma touché), validée par David le 2026-12-19.
--
-- 1. Les modèles système du tableau blanc (semés en 2026-01, sans accents) prennent leurs
--    accents : « Papier pointe » → « Papier pointé », « Repere orthonorme » → « Repère
--    orthonormé »… Seuls les anciens noms EXACTS des modèles système sont visés : un modèle de
--    prof n'est jamais touché, et un nom déjà corrigé à la main reste tel quel.
-- 2. Trois thèmes du dictionnaire écrits sous leur nom technique sur /glossaire deviennent
--    lisibles : `operations` → `opérations`, `calcul-littéral` → `calcul littéral`,
--    `racines-carrees` → `racines carrées`. Le trigger `dictionary_entries_keep_version` garde
--    l'ancienne version de chaque entrée modifiée dans `dictionary_entry_versions`.
--
-- Question d'accès : personne ne gagne ni ne perd de lecture ; seuls des noms changent.
--
-- Rollback (il remet les anciens noms ; les versions gardées par le trigger restent). Il vise
-- tout nom accentué, même posé à la main avant ou après la migration : réversible, pas exact au
-- doublon près. Bloc éprouvé par le test d'intégration, à jouer dans une transaction :
-- ROLLBACK:BEGIN
-- update public.whiteboard_templates t set name = v.old_name
--   from (values
--     ('Papier pointé', 'Papier pointe'),
--     ('Papier ligné', 'Papier ligne'),
--     ('Repère orthonormé', 'Repere orthonorme'),
--     ('Papier isométrique', 'Papier isometrique'),
--     ('Fond crème', 'Fond creme')
--   ) as v(new_name, old_name)
--   where t.is_system and t.name = v.new_name;
-- update public.dictionary_entries
--   set tags = array_replace(array_replace(array_replace(tags,
--     'opérations', 'operations'), 'calcul littéral', 'calcul-littéral'),
--     'racines carrées', 'racines-carrees')
--   where tags && array['opérations', 'calcul littéral', 'racines carrées'];
-- ROLLBACK:END

update public.whiteboard_templates t
set name = v.new_name
from (
	values
		('Papier pointe', 'Papier pointé'),
		('Papier ligne', 'Papier ligné'),
		('Repere orthonorme', 'Repère orthonormé'),
		('Papier isometrique', 'Papier isométrique'),
		('Fond creme', 'Fond crème')
) as v (old_name, new_name)
where t.is_system and t.name = v.old_name;

-- ⚠️ Sans doublon : une entrée qui portait déjà les deux écritures (`operations` et
-- `opérations`, ajoutée à la main par le prof) aurait deux fois le même thème, et la page de
-- l'entrée (`{#each tags as tag (tag)}`) planterait. On garde la première place de chaque thème.
update public.dictionary_entries
set tags = (
	select array_agg(s.tag order by s.first_place)
	from (
		select u.tag, min(u.place) as first_place
		from unnest(
			array_replace(
				array_replace(
					array_replace(tags, 'operations', 'opérations'),
					'calcul-littéral',
					'calcul littéral'
				),
				'racines-carrees',
				'racines carrées'
			)
		) with ordinality as u (tag, place)
		group by u.tag
	) as s
)
where tags && array['operations', 'calcul-littéral', 'racines-carrees'];
