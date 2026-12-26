-- ============================================================================
-- Points du programme des 15 modèles de chapitre de 4e
-- ============================================================================
--
-- Répartition validée par David le 2026-12-18 (chantier `quatrieme`) :
-- la rubrique du BO donne le chapitre ; quatre rubriques sont coupées entre
-- deux chapitres (Nombres rationnels, Triangles, Calcul littéral,
-- Proportionnalité) et la pensée informatique est répartie (table `exceptions`).
--
-- Les 15 modèles ont été créés à la main en prod (2026-12-18) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point `4` non archivé doit être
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
		(1,  'd309350c-7716-4447-9b15-158a947ef82e'), -- relatifs
		(2,  '9a4fc290-6429-467e-ac4d-1baae392ac15'), -- multiplier des fractions
		(3,  '4d905b7d-ceaa-4317-a5b4-90860f5b98c9'), -- translation
		(4,  'b2e6aae7-5556-4825-bfb4-0649622e9d8b'), -- inverse, diviser des fractions
		(5,  'd1d3ccc6-a4dd-4e31-81aa-7bdb47cef369'), -- puissances
		(6,  'b95ee0da-4949-457f-9464-247fb935ad2e'), -- programmes de calcul
		(7,  'a0cd90ae-b8a5-4e48-a7d7-28f68abcf815'), -- Pythagore et racine carrée
		(8,  '80ac6ea5-c3cd-4dc5-8b40-c43dee7be090'), -- développer et factoriser
		(9,  '8aac489a-92a8-40c4-a6b0-0e21cc0d9b6f'), -- statistiques
		(10, '3e0374bf-1041-440b-a4ff-581188f879b6'), -- équations
		(11, '202454c5-e192-44c3-a71f-9e31fd5d17d6'), -- droite des milieux, cercle circonscrit
		(12, '526e6420-98d8-400d-9f8b-01b0e0ccb960'), -- ratios et grandeurs quotients
		(13, '15d159d6-b864-4c51-a3ca-3b0a578f899d'), -- pourcentages
		(14, '6cd052a2-227c-4c42-8364-21a46925bd2b'), -- probabilités
		(15, 'c29f19a2-13fb-497d-b161-4f466c49135f'); -- pyramides et cônes

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 4e absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 15 then
		raise exception 'Modeles 4e : % trouves sur 15', v_modeles;
	end if;

	-- Rubriques entières.
	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Nombres et calculs > Opérations sur les nombres relatifs > Automatismes', 1),
		('Nombres et calculs > Opérations sur les nombres relatifs', 1),
		('Espace et géométrie > Parallélogrammes et translations', 3),
		('Nombres et calculs > Puissances', 5),
		('Proportionnalité, fonctions > Fonctions', 6),
		('Nombres et calculs > Racine carrée', 7),
		('Organisation et gestion de données et probabilités > Statistiques', 9),
		('Organisation et gestion de données et probabilités > Probabilités', 14),
		('Espace et géométrie > Représentation de l''espace', 15);

	-- Rubriques coupées et partie transversale : point par point.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- Nombres rationnels
		('4-005', 2), ('4-006', 2), ('4-007', 2), ('4-008', 2), ('4-009', 2), ('4-074', 2),
		('4-010', 4), ('4-011', 4), ('4-012', 4), ('4-013', 4), ('4-014', 4),
		-- Triangles
		('4-034', 7), ('4-072', 7), ('4-035', 7),
		('4-033', 11), ('4-036', 11), ('4-037', 11), ('4-038', 11),
		-- Calcul littéral et algébrique
		('4-021', 8), ('4-075', 8), ('4-022', 8), ('4-070', 8), ('4-023', 8),
		('4-024', 10), ('4-025', 10), ('4-071', 10), ('4-026', 10),
		-- Proportionnalité
		('4-052', 12), ('4-053', 12), ('4-054', 12), ('4-055', 12), ('4-059', 12),
		('4-056', 13), ('4-057', 13), ('4-080', 13), ('4-058', 13),
		-- La pensée informatique
		('4-065', 1),   -- conditions simples (signe)
		('4-069', 3),   -- modifier un programme (translater un tracé)
		('4-067', 6),   -- manipuler une variable
		('4-066', 7),   -- instructions conditionnelles (réciproque de Pythagore)
		('4-068', 14);  -- programme pour un problème (simulation)

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '4' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '4' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '4' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 4e incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '4' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 4e : % points relies aux 15 modeles.', v_relies;
end;
$$;
