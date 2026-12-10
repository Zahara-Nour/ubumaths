-- Constructions de la bibliothèque : publication du lot 2
-- =======================================================
--
-- Chantier constructions-bibliotheque, PR C du lot 2 (journal
-- docs/wip/constructions-bibliotheque-progress.md § 8 et § 11) : les 13 constructions
-- arrivées en brouillon par 20261210054755 sont publiées d'un coup, comme le lot 1
-- (David ne publie pas une à une dans l'éditeur, décision du 2026-12-09).
--
-- ⚠️ Les scripts utilisent les gestes G1 à G4 (#3832) : à jouer en prod seulement
-- quand ce code y est (deploy:prod), sinon les pages publiques s'arrêtent en erreur.
--
-- Accès : aucune policy ne change. Tout le monde, visiteur sans compte compris, lit ces
-- 13 constructions par get_public_constructions / get_public_construction (titre,
-- description, script). Aucune donnée d'élève.
--
-- Données : seule la colonne is_public change, sur 13 lignes au plus ; un identifiant
-- absent ne fait rien.
--
-- Rollback :
--   update public.constructions set is_public = false where id in (<les 13 ci-dessous>);

update public.constructions
set is_public = true
where id in (
	'47a658d7-b55b-417b-8ffd-405cb61e300a', -- Segment de longueur donnée
	'57594049-2cd7-4190-8917-9202ca2e9034', -- Cercle de centre et de rayon donnés
	'b92e0f04-5487-4f7e-b8e7-75296e60a10a', -- Reporter une longueur au compas
	'ad63714a-3cb0-4108-bf2a-17ddf8f70898', -- Triangle rectangle (côtés de l’angle droit donnés)
	'72cb038a-9f5e-4801-886a-730085b0a1d0', -- Reporter les côtés d’un polygone bout à bout (périmètre)
	'fb6f5a28-fdc8-41fc-bb60-72927b818abc', -- Angle de mesure donnée au rapporteur
	'f20cd3cf-a67b-419a-b47c-8f90020c6728', -- Triangle connaissant ses trois longueurs
	'a66be89e-5473-421f-9539-8fe5c42bea72', -- Triangle isocèle (base et côtés égaux donnés)
	'59055e78-c068-4566-926a-268843734cdb', -- Symétrique d’un point à l’équerre
	'5fd68e30-ec60-486f-b21b-64869de5300f', -- Triangle : un angle et les deux côtés qui l’encadrent
	'6aaec69e-5380-40fa-837d-a94d3930ae06', -- Triangle : un côté et les deux angles adjacents
	'c2208533-7cf1-4d0b-ac3d-46ff210ec6f2', -- Polygone régulier au rapporteur (angle 360°/n)
	'36652b8a-f24d-4fe0-bd90-445763bc4199' -- Image d’un point par une rotation
);
