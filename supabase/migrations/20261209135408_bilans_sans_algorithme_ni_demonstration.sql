-- Un Bilan de chapitre ne contient ni algorithme ni démonstration (David, 2026-12-09).
-- Retire 8 modèles des séries Bilan déjà publiées dans les chapitres, comme le ferait
-- l'éditeur de séries : la liste des questions change, rien d'autre. Fichiers de séries
-- corrigés dans la PR #3804 (scripts/series/chapitres/1_SPE-suites.json, T_SPE-continuite.json).
--
-- Accès : aucun changement (ni policy ni fonction).
-- Ce qui part : la présence de ces 8 modèles dans 5 bilans. Les modèles, les séries
-- Algorithmes / Démonstrations et les résultats des élèves restent.
-- Base sans ces séries (locale, pile de test) : aucune ligne touchée.
-- Série verrouillée (évaluation commencée) : le trigger series_lock_guard refuse, la
-- migration échoue en entier (aucune ne l'était le 2026-12-09).
--
-- Retour arrière (positions d'origine, à jouer dans cet ordre) :
-- update public.series set items = jsonb_insert(jsonb_insert(items, '{17}', '{"delay":0,"quantity":1,"templateId":"31a77ba9-520c-4f35-82b3-066492b512c1"}'), '{18}', '{"delay":0,"quantity":1,"templateId":"e4eaaf16-407c-4a8b-9ba0-a93f28312fd6"}') where id = '90720971-a1fa-45ac-8d79-0913121277eb';
-- update public.series set items = jsonb_insert(jsonb_insert(items, '{19}', '{"delay":0,"quantity":1,"templateId":"a81c4c9f-7a25-48a4-89c4-d48cadf0fa1b"}'), '{20}', '{"delay":0,"quantity":1,"templateId":"5fbb9a04-d4c3-4810-b717-075493df916b"}') where id = 'ef783c82-2125-414a-bea8-df03bb44659d';
-- update public.series set items = jsonb_insert(jsonb_insert(items, '{19}', '{"delay":0,"quantity":1,"templateId":"acaeb02a-e934-43b6-99bc-46bb1ffb4f0f"}'), '{20}', '{"delay":0,"quantity":1,"templateId":"b554a47f-1b2e-4530-a979-44d785890adf"}') where id = 'ae229d1c-25a9-4d52-a822-af5f1a72886a';
-- update public.series set items = jsonb_insert(items, '{11}', '{"delay":0,"quantity":1,"templateId":"19961e67-88c4-43bf-a76b-6a2af61dedf3"}') where id = 'be9fb26f-ddfe-485c-9a82-01138a321536';
-- update public.series set items = jsonb_insert(items, '{9}', '{"delay":0,"quantity":1,"templateId":"857e8a44-8cb0-43b7-a301-ef53de360bdf"}') where id = 'bd102e55-1960-486f-8d1e-2258f3e65318';

with retraits(series_id, template_ids) as (
	values
		-- 1ère Spé · Généralités sur les suites · Bilan : 2 modèles Python
		('90720971-a1fa-45ac-8d79-0913121277eb'::uuid,
			array['31a77ba9-520c-4f35-82b3-066492b512c1', 'e4eaaf16-407c-4a8b-9ba0-a93f28312fd6']),
		-- 1ère Spé · Suites arithmétiques · Bilan : 2 démonstrations
		('ef783c82-2125-414a-bea8-df03bb44659d'::uuid,
			array['a81c4c9f-7a25-48a4-89c4-d48cadf0fa1b', '5fbb9a04-d4c3-4810-b717-075493df916b']),
		-- 1ère Spé · Suites géométriques · Bilan : 2 démonstrations
		('ae229d1c-25a9-4d52-a822-af5f1a72886a'::uuid,
			array['acaeb02a-e934-43b6-99bc-46bb1ffb4f0f', 'b554a47f-1b2e-4530-a979-44d785890adf']),
		-- 1ère Spé · Modéliser une évolution · Bilan : 1 modèle Python
		('be9fb26f-ddfe-485c-9a82-01138a321536'::uuid,
			array['19961e67-88c4-43bf-a76b-6a2af61dedf3']),
		-- Term Spé · Valeurs intermédiaires · Bilan : 1 algorithme (dichotomie)
		('bd102e55-1960-486f-8d1e-2258f3e65318'::uuid,
			array['857e8a44-8cb0-43b7-a301-ef53de360bdf'])
)
update public.series s
set items = coalesce(
	(
		select jsonb_agg(t.item order by t.ord)
		from jsonb_array_elements(s.items) with ordinality as t(item, ord)
		where not (t.item ->> 'templateId' = any (r.template_ids))
	),
	'[]'::jsonb
)
from retraits r
where s.id = r.series_id
	and s.series_type = 'review';
