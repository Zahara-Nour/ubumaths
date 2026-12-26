-- ============================================================================
-- Points du programme des 15 modèles de chapitre de 5e
-- ============================================================================
--
-- Répartition validée par David le 2026-12-18 (chantier `cinquieme`) :
-- la rubrique du BO donne le chapitre ; trois rubriques sont coupées entre
-- deux chapitres (Opérations, Nombres relatifs, Calcul littéral), la pensée
-- informatique est répartie, et 5-033 (expression littérale avec une puissance)
-- passe au calcul littéral : table `exceptions`.
--
-- Les 15 modèles ont été créés à la main en prod (2026-12-18) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point `5` non archivé doit être
-- relié à exactement un des 15 modèles ; sinon la migration échoue entière.
--
-- Accès : aucune policy changée ; les liens ne sont lisibles que par l'auteur
-- des modèles et l'admin, comme avant.
--
-- Additive. Rollback (à jouer avant toute retouche manuelle des points de ces modèles,
-- sinon il effacerait aussi ces retouches) :
--   delete from public.chapter_template_points where template_id in (<les 15 identifiants ci-dessous>);

do $$
declare
	v_modeles int;
	v_points int;
	v_relies int;
	v_doublons int;
begin
	create temporary table chapitres (num int primary key, template_id uuid not null) on commit drop;
	insert into chapitres values
		(1,  '408d79e6-9957-4925-9077-c3815ef8d912'), -- priorités opératoires
		(2,  'da401496-75f6-4e56-b337-05c589fa5bba'), -- nombres relatifs
		(3,  'c1265c44-be1d-4490-830d-7f29c7c9dfe7'), -- symétrie centrale
		(4,  '14fc8659-c9c9-4a82-8028-5a3627fb067c'), -- addition et soustraction des relatifs
		(5,  'b1e8fdbd-da42-4e04-a6d6-e32867ec9289'), -- multiples et diviseurs
		(6,  'd54c9a30-cf75-4da0-9823-438ebad11eb3'), -- triangles
		(7,  '9fdd8984-fa1b-4662-93e1-5c26be7d421a'), -- fractions
		(8,  'a703e2b8-7f74-4138-bda0-3cdc2a49183b'), -- proportionnalité et pourcentages
		(9,  'deb56f6d-79a3-435c-b0ce-ba3adf1fa4af'), -- parallélogrammes
		(10, '6d31ea5a-b58e-4d68-8347-31c41253108a'), -- carrés et cubes
		(11, 'f9a03ec7-8286-4446-a991-322675913099'), -- calcul littéral
		(12, '033b3463-da20-4af4-ae33-d30e08a0f462'), -- statistiques et probabilités
		(13, '808c66f8-4726-4552-a0a8-7cd0a8d17ab6'), -- équations
		(14, '8637466b-6e87-4113-b3fc-de5164e6e1c6'), -- notion de fonction
		(15, 'e8148409-22ca-42ed-abc4-bc6bf2a772bf'); -- volumes

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 5e absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 15 then
		raise exception 'Modeles 5e : % trouves sur 15', v_modeles;
	end if;

	-- Rubriques entières.
	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Espace et géométrie > Repérage sur une droite et dans le plan', 2),
		('Espace et géométrie > Transformations', 3),
		('Espace et géométrie > Angles > Automatismes', 3),
		('Espace et géométrie > Angles', 3),
		('Espace et géométrie > Triangles', 6),
		('Nombres et calculs > Nombres rationnels', 7),
		('Proportionnalité, fonctions > Proportionnalité', 8),
		('Espace et géométrie > Parallélogrammes', 9),
		('Nombres et calculs > Puissances', 10),
		('Organisation et gestion de données et probabilités > Statistiques', 12),
		('Organisation et gestion de données et probabilités > Probabilités', 12),
		('Proportionnalité, fonctions > Fonctions', 14),
		('Espace et géométrie > Représentation de l''espace > Automatismes', 15),
		('Espace et géométrie > Représentation de l''espace', 15);

	-- Rubriques coupées, partie transversale et point déplacé : point par point.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- Opérations
		('5-001', 1), ('5-002', 1), ('5-003', 1), ('5-004', 1), ('5-005', 1), ('5-116', 1),
		('5-117', 1), ('5-006', 1), ('5-118', 1), ('5-007', 1), ('5-008', 1), ('5-011', 1),
		('5-009', 5), ('5-010', 5), ('5-119', 5),
		-- Nombres relatifs
		('5-012', 2), ('5-013', 2), ('5-120', 2), ('5-014', 2), ('5-015', 2), ('5-016', 2),
		('5-121', 2), ('5-017', 2), ('5-122', 2),
		('5-018', 4), ('5-019', 4), ('5-020', 4), ('5-021', 4), ('5-022', 4), ('5-023', 4),
		('5-024', 4),
		-- Calcul littéral et algébrique
		('5-034', 11), ('5-124', 11), ('5-035', 11), ('5-036', 11), ('5-037', 11), ('5-038', 11),
		('5-107', 11), ('5-039', 11), ('5-040', 11), ('5-041', 11), ('5-042', 11),
		('5-043', 13), ('5-044', 13), ('5-125', 13), ('5-045', 13), ('5-126', 13),
		-- Puissances : point déplacé
		('5-033', 11),  -- expression littérale avec une puissance (substitution au ch. 11)
		-- La pensée informatique
		('5-100', 1),   -- séquencer des instructions (programmes de calcul)
		('5-104', 1),   -- prévoir la valeur d'une expression (priorités)
		('5-105', 6),   -- modifier les paramètres d'un programme de tracé
		('5-106', 6),   -- boucle « répéter » (triangle équilatéral)
		('5-102', 11),  -- formules en blocs
		('5-103', 11),  -- calculer une formule par une suite d'instructions
		('5-101', 14);  -- entrées et sorties (« en fonction de »)

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '5' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '5' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '5' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 5e incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '5' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 5e : % points relies aux 15 modeles.', v_relies;
end;
$$;
