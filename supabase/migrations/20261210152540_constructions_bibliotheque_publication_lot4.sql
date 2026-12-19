-- Constructions de la bibliothèque : publication du lot 4
-- =======================================================
--
-- Chantier constructions-bibliotheque, lot 4 (journal
-- docs/wip/constructions-bibliotheque-progress.md § 14) : les 21 constructions arrivées
-- en brouillon par 20261210152524 (art, curiosités, constructions rares) sont publiées
-- d'un coup, comme les lots 1 à 3 (David ne publie pas une à une dans l'éditeur).
-- Seize sont hors programme (niveau vide) : /constructions les range sous « Pour aller
-- plus loin ».
--
-- Accès : aucune policy ne change. Tout le monde, visiteur sans compte compris, lit les
-- 21 constructions publiées par get_public_constructions / get_public_construction
-- (titre, description, script). Aucune donnée d'élève.
--
-- Données : seule la colonne is_public change (21 lignes au plus) ; un identifiant absent
-- ne fait rien.
--
-- Rollback :
--   update public.constructions set is_public = false where id in (<les 21 ci-dessous>);

update public.constructions
set is_public = true
where id in (
	'aa8b0631-44d4-48f7-930e-fb70e2ef0cd9', -- Rosace à six pétales
	'5ef5f17e-afa3-4f7c-bf33-c7a158f66b51', -- Ogive (arc brisé équilatéral)
	'faa9449e-b5e8-48bb-8ef0-217e3d62d723', -- Rosace trilobée
	'e6cb88ce-ed68-4737-bc5c-35954de0059f', -- Triangle de Reuleaux
	'd160231d-45d9-4791-a80c-43d567326482', -- Entrelacs : pavage de rosaces hexagonales
	'2f123457-4069-45dc-a993-0ff16c8a8b54', -- Racine carrée d’une longueur
	'77aed3aa-5ea5-4ad7-b5e3-56dd75fad7c4', -- Spirale de Théodore
	'1de5ee03-88d3-4fcc-8be7-27e2fa642d2e', -- Spirale à quatre centres
	'7cce1553-84ec-42eb-b60f-95c6006d77cb', -- Ovale à quatre centres
	'3b62daaf-e64a-4150-ba33-ae0b372dcb74', -- Section dorée d’un segment et rectangle d’or
	'ce183c4f-b796-4635-92ba-1d2862519a9c', -- Spirale d’or
	'e6315759-2974-4764-b42b-701f770ec8b6', -- Heptagone approché de Dürer
	'72dc9b58-cfa3-4764-8472-0983f3e523ec', -- Pentagone dans un cercle (Ptolémée)
	'040949e2-d53f-47d6-8359-e57343ea6c04', -- Reporter une longueur avec un compas qui se ferme
	'5d06f06c-6a3d-430b-b883-71b6d3131d24', -- Milieu d’un segment au compas seul
	'373eaac4-54bd-4d08-88af-db7ad6db66fe', -- Droite d’Euler
	'e1faacaa-dad0-4608-aba3-620ea1e1c186', -- Cercle des neuf points
	'fa37a435-352b-451f-83d8-893a9ce1f5e9', -- Arc capable
	'094bcb53-ed3e-41fe-bf65-5c6ce3f623b5', -- Cercle d’Apollonius
	'ae3cf8d4-79af-4bf5-869a-a817dd05ee90', -- Tangentes communes à deux cercles
	'1edb1e12-b4e0-4fa9-8340-9d9b71ac6174' -- Point de Fermat et triangle de Napoléon
);
