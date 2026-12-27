-- Accents des descriptions de cinq styles de fiche (écart V424)
-- ==============================================================================
--
-- Les descriptions des styles de Chiphre s'affichent sous le menu « Style » de la
-- fiche. Cinq étaient écrites sans accents (« informations eleve »…). Le code
-- (`src/lib/typst/templates/default-templates.ts`) porte les mêmes textes, corrigés
-- dans la même PR ; `tests/integration/styles-de-fiche.test.ts` les veut égaux.
--
-- QUI POURRA LIRE QUOI, QU'IL NE POUVAIT PAS LIRE AVANT : personne, rien. Aucune
-- policy, aucun droit, aucune donnée de personne : cinq textes d'interface.
--
-- Seules les lignes de Chiphre (`owner_id is null`) encore à l'ancien texte changent.
--
-- ROLLBACK:BEGIN
-- update public.worksheet_styles as s
-- set description = v.old_description
-- from (values
-- 	('00000000-0000-4000-8000-000000000001'::uuid, 'Mise en page basique avec titre, informations eleve et exercices', 'Mise en page basique avec titre, informations élève et exercices'),
-- 	('00000000-0000-4000-8000-000000000003'::uuid, 'Mise en page officielle d''examen avec en-tete, consignes et ligne de signature', 'Mise en page officielle d''examen avec en-tête, consignes et ligne de signature'),
-- 	('00000000-0000-4000-8000-000000000004'::uuid, 'Mise en page simple pour devoirs a la maison', 'Mise en page simple pour devoirs à la maison'),
-- 	('00000000-0000-4000-8000-000000000005'::uuid, 'Format quiz rapide avec questions numerotees', 'Format quiz rapide avec questions numérotées'),
-- 	('00000000-0000-4000-8000-000000000006'::uuid, 'Mise en page epuree et minimaliste', 'Mise en page épurée et minimaliste')
-- ) as v (id, old_description, new_description)
-- where s.id = v.id
-- 	and s.owner_id is null
-- 	and s.description = v.new_description;
-- ROLLBACK:END

update public.worksheet_styles as s
set description = v.new_description
from (values
	('00000000-0000-4000-8000-000000000001'::uuid, 'Mise en page basique avec titre, informations eleve et exercices', 'Mise en page basique avec titre, informations élève et exercices'),
	('00000000-0000-4000-8000-000000000003'::uuid, 'Mise en page officielle d''examen avec en-tete, consignes et ligne de signature', 'Mise en page officielle d''examen avec en-tête, consignes et ligne de signature'),
	('00000000-0000-4000-8000-000000000004'::uuid, 'Mise en page simple pour devoirs a la maison', 'Mise en page simple pour devoirs à la maison'),
	('00000000-0000-4000-8000-000000000005'::uuid, 'Format quiz rapide avec questions numerotees', 'Format quiz rapide avec questions numérotées'),
	('00000000-0000-4000-8000-000000000006'::uuid, 'Mise en page epuree et minimaliste', 'Mise en page épurée et minimaliste')
) as v (id, old_description, new_description)
where s.id = v.id
	and s.owner_id is null
	and s.description = v.old_description;
