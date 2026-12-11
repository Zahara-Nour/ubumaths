-- Constructions de la bibliothèque : publication du lot 1
-- =======================================================
--
-- Décision de David (2026-12-09, journal docs/wip/constructions-bibliotheque-progress.md) :
-- - les 25 constructions classiques arrivées en brouillon par 20261209175744 sont publiées
--   d'un coup (David ne veut pas les publier une à une dans l'éditeur) ;
-- - deux anciennes constructions converties sont dépubliées, comme décidé au § 2 :
--   « Symétrie axiale au compas » (réécrite : « Symétrique d'un point au compas ») et
--   « Segment avec marque » (dépubliée à la sortie du lot 1). Elles restent en base, en
--   brouillon. Les trois autres anciennes (parallélogramme, partage en trois, axes de symétrie
--   et carré) restent publiées : leur réécriture n'est pas encore en ligne.
--
-- Accès : aucune policy ne change. Tout le monde, visiteur sans compte compris, lit les 25
-- constructions par get_public_constructions / get_public_construction (titre, description,
-- script) ; plus personne d'autre que le prof ne lit les deux anciennes. Aucune donnée d'élève.
--
-- Données : seule la colonne is_public change, sur 27 lignes au plus ; un identifiant absent
-- (pile de test, base locale) ne fait rien.
--
-- Rollback :
--   update public.constructions set is_public = false where id in (<les 25 ci-dessous>);
--   update public.constructions set is_public = true
--   where id in ('89b21e2c-ed1b-4196-a0be-0ad35f84abf6', 'b050247a-9257-4852-8fd8-b51a6c2a22f8');

update public.constructions
set is_public = true
where id in (
	'4bba7f7d-4686-4621-b46c-3564a6c5b531', -- Milieu d’un segment à la règle graduée
	'6d4d2b3d-22d1-4940-a05c-290a87d7825f', -- Cercle de centre O passant par A
	'ae175c26-e5e0-447e-965a-eef3e98f98db', -- Perpendiculaire à l’équerre
	'6d07626f-67fa-4618-b8a2-f589a2084efd', -- Carré de côté donné
	'256db0d4-7c34-4c69-99f7-2c2956ac8a21', -- Rectangle de dimensions données
	'c91893ae-6f23-454d-a945-c58da29aff3d', -- Parallèle à l’équerre (en faisant glisser)
	'06c45311-bf7f-4e58-9d36-b43fc11049c7', -- Parallèle par deux perpendiculaires, à l’équerre
	'1a791b3d-a984-4bef-a4a9-e3f8e29abc5f', -- Médiatrice à la règle graduée et à l’équerre
	'db7ad6cc-83fa-448d-b87a-36f4d6d4133a', -- Médiatrice au compas (arcs égaux)
	'3c118b05-6ea1-442f-bb3f-dfc40a19324c', -- Bissectrice au rapporteur
	'a57ebd52-501f-46b0-8c85-944cc3b3de22', -- Triangle équilatéral au compas
	'260f44db-fc9f-4450-9d2b-ed6a8c0fc45f', -- Symétrique d’un point au compas
	'b31a7631-f7eb-4826-924d-7215e5670a33', -- Perpendiculaire au compas (arcs égaux)
	'f483023a-61f2-44a1-a536-c0707da561e0', -- Perpendiculaire au compas (rayon libre)
	'a567c282-cc76-4e23-a164-a95bca99cb97', -- Parallèle par deux perpendiculaires, au compas
	'f48b6417-ae44-419e-9714-37f485106fe0', -- Parallèle au compas (parallélogramme)
	'e2c2f66c-695a-49a6-a8ae-55b27a018ef7', -- Médiatrice au compas (cercles de rayon AB)
	'6296e855-aa7d-49bd-b8ee-413ccfbaaab0', -- Bissectrice au compas (arcs égaux)
	'4fb7ae5c-770c-4c1a-8e0d-bb6cca28328b', -- Bissectrice au compas (arc et milieu)
	'5db9823c-b1cb-419c-a460-081974a98e65', -- Reporter un angle au compas
	'604633bf-8a22-4d1e-a03b-145e7018c6a4', -- Symétrique d’un point par rapport à un point
	'4472e248-9617-4e70-8c9b-cb6a2663f7d3', -- Hauteur d’un triangle (dont la hauteur extérieure)
	'2fb791a3-8b63-4dc3-ab30-9b53e90bfa10', -- Médiane d’un triangle
	'232afba3-a271-436b-a847-85d234163418', -- Cercle circonscrit à un triangle
	'a7f5aad2-5d8c-417f-8791-53b738cdf08c' -- Retrouver le centre d’un cercle
);

update public.constructions
set is_public = false
where id in (
	'89b21e2c-ed1b-4196-a0be-0ad35f84abf6', -- Symétrie axiale au compas
	'b050247a-9257-4852-8fd8-b51a6c2a22f8' -- Segment avec marque
);
