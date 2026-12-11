-- Constructions de la bibliothèque : publication du lot 3
-- =======================================================
--
-- Chantier constructions-bibliotheque, lot 3 (journal
-- docs/wip/constructions-bibliotheque-progress.md § 12) : dans le même fichier,
-- 1. les 27 constructions arrivées en brouillon par 20261210124511 sont publiées d'un
--    coup, comme les lots 1 et 2 (David ne publie pas une à une dans l'éditeur) ;
-- 2. les 3 anciennes constructions converties qu'elles remplacent sont dépubliées
--    (décision de David du 2026-12-10, § 12 : « Axes de symétrie et construction d'un
--    carré » → carré inscrit, « Construction d'un parallélogramme » → parallélogramme
--    par ses diagonales, « Partage d'un segment en trois parts égales » → partage en
--    parts égales) ;
-- 3. « Image d'un point par une rotation » (lot 2, 3e) passe du rang 260 au rang 400,
--    pour laisser la place aux constructions de 4e (rangs 300 à 350) entre la 5e et
--    la 3e. Seulement si son rang est encore 260 : un rang changé par le prof dans
--    l'éditeur n'est pas écrasé.
--
-- Accès : aucune policy ne change. Tout le monde, visiteur sans compte compris, lit les
-- 27 constructions publiées par get_public_constructions / get_public_construction
-- (titre, description, script) ; les 3 anciennes ne sont plus lues que par le prof
-- (brouillons), leur adresse répond comme une construction non publiée. Aucune donnée
-- d'élève.
--
-- Données : seules les colonnes is_public (30 lignes au plus) et rank (1 ligne) changent ;
-- un identifiant absent ne fait rien.
--
-- Rollback :
--   update public.constructions set is_public = false where id in (<les 27 ci-dessous>);
--   update public.constructions set is_public = true where id in (<les 3 anciennes>);
--   update public.constructions set rank = 260
--   where id = '36652b8a-f24d-4fe0-bd90-445763bc4199' and rank = 400;

update public.constructions
set is_public = true
where id in (
	'112ea073-d594-45d8-a9c0-c79ff0b097ac', -- Distance d’un point à une droite
	'079a88c2-a7b9-4339-975e-c6c8f50ee9e0', -- Milieu d’un segment au compas
	'e695e12f-c4d4-4ee5-ba32-b4b7c70a7ecd', -- Symétrique d’un triangle par rapport à une droite
	'9b5a83d9-ba06-491d-b8bf-1fe14b01a44c', -- Parallélogramme par ses diagonales
	'8d6fde56-b369-41d1-8f2a-b1567f60f0a8', -- Losange par un côté et une diagonale
	'906a6a31-8296-40d7-bf1c-e3fa82c1bac6', -- Losange par ses deux diagonales
	'7d839705-4140-41e0-8413-adbb40b1fe68', -- Somme de deux angles au compas
	'9f41a264-08a5-4744-ba1c-9baea9c40d4b', -- Angles de 60°, 30°, 90° et 45° sans rapporteur
	'e45bb5d5-bfc8-4a20-97e1-157ad5b05ea9', -- Hexagone régulier inscrit dans un cercle
	'143c1c3d-8066-416a-a1c2-e3be601d75c5', -- Carré inscrit dans un cercle
	'4de69f13-9120-4dcb-89ea-5d6664ee9cdb', -- Pentagone régulier à la règle et au compas
	'1243357e-b83b-469b-b477-439b36b42d15', -- Orthocentre d’un triangle
	'8ac7ada9-c5f6-481b-aaea-2f23493f7fef', -- Centre de gravité d’un triangle
	'30e1deb6-a3d4-40f2-9c24-fcfbad95c1c3', -- Rectangle sans équerre
	'464e3a1f-f407-4421-ac39-b4fae52c5aca', -- Segment de longueur √5 cm (Pythagore)
	'6a0cf0c8-95cc-419f-998a-0a8803d4a0c5', -- Triangle rectangle inscrit dans un demi-cercle
	'03848c69-e774-4628-b4e7-fa7681eb9088', -- Cercle inscrit dans un triangle
	'1c3fd305-4478-453d-bef8-779643a57a9a', -- Tangente à un cercle en un point
	'2a958320-f195-44cf-bd76-cad2dc52a5dc', -- Tangentes à un cercle depuis un point extérieur
	'7c2e2294-0204-45c9-9d09-302400e50a06', -- Image d’un point par une translation
	'a10abb91-e1ae-4d84-b007-cb783b5b3cd2', -- Somme de deux vecteurs
	'5a543f63-7a6a-4c42-adb5-20a36a5cd92d', -- Agrandissement d’un triangle (homothétie)
	'9bf5411e-44e3-4484-9f69-f2a5605db85d', -- Partager un segment en parts égales (Thalès)
	'a25c2e41-ad57-485a-9ee8-5583a2f5095b', -- Placer un point qui partage un segment dans un rapport donné
	'58691140-de2f-4484-8e4f-00e1f40ca559', -- Quatrième proportionnelle
	'8efbfb66-2be3-493b-ad36-4eb440184a08', -- Octogone régulier
	'2380e2cc-ea59-4a80-bf07-db38f084f578' -- Dodécagone régulier et triangle équilatéral à partir de l’hexagone
);

update public.constructions
set is_public = false
where id in (
	'7687e832-0069-4299-b05e-c9eabff60bf0', -- Axes de symétrie et construction d'un carré
	'2a865958-dfa9-49aa-8157-9605df6efc2a', -- Construction d'un parallélogramme
	'aa5b18b9-64dd-4681-9152-39ddd04c3277' -- Partage d'un segment en trois parts égales
);

-- Image d’un point par une rotation
update public.constructions
set rank = 400
where id = '36652b8a-f24d-4fe0-bd90-445763bc4199'
	and rank = 260;
