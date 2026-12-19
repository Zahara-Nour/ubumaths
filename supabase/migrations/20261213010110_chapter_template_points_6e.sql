-- ============================================================================
-- Points du programme des 15 modèles de chapitre de 6e
-- ============================================================================
--
-- Répartition validée par David le 2026-12-13 (chantier `sixieme`) :
-- la rubrique du BO donne le chapitre ; trois rubriques sont coupées entre
-- plusieurs chapitres (Entiers et décimaux, Fractions, Configurations planes),
-- la pensée informatique est répartie, et trois points changent de chapitre
-- (6-105, 6-106 → pourcentages ; 6-112 → fractions) : table `exceptions`.
--
-- Les 15 modèles ont été créés à la main en prod (2026-12-13) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point `6` non archivé doit être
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
		(1,  '43097a09-d04c-47d1-b52d-becd26386393'), -- nombres décimaux
		(2,  'e4e551f6-c9a3-4b9c-97ac-cd47e321a602'), -- opérations sur les décimaux
		(3,  '8f1859d2-1577-4b24-b6be-e87e2c4a160b'), -- cercle
		(4,  'b4817adc-7ae3-4f6c-b9e6-04fd00c67251'), -- division
		(5,  '7ee146b4-a51b-4436-8032-e03871d7ac9d'), -- fractions
		(6,  '8a3f30d6-80d2-4111-a4b1-65d44c485150'), -- angles
		(7,  '11034122-b23d-4abd-b109-c49c6d21d34d'), -- proportionnalité
		(8,  '5a022c1f-1ca8-4c19-8430-22ef04eee701'), -- fractions et pourcentages
		(9,  '83723d23-7e58-4882-905b-e78916866a9a'), -- médiatrice et symétrie axiale
		(10, 'd0300d34-8947-4454-82ea-350ec8423009'), -- périmètres et aires
		(11, '86186bbc-e4c4-44c4-9286-0e20be399acc'), -- schémas en barre et motifs
		(12, '87350288-4554-4b59-8749-ea25ba527b62'), -- triangles
		(13, '4d84b36f-8e75-42d5-91ed-219b241e626b'), -- horaires et durées
		(14, 'f6b65087-fd5c-4ab2-99b6-66b4b69598c0'), -- données et probabilités
		(15, 'b613d126-0b5b-45e2-9dd9-9eed42becbf1'); -- cubes et volumes

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 6e absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 15 then
		raise exception 'Modeles 6e : % trouves sur 15', v_modeles;
	end if;

	-- Rubriques entières.
	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('La proportionnalité > Automatismes', 7),
		('La proportionnalité', 7),
		('Grandeurs et mesures > Les longueurs > Automatismes', 10),
		('Grandeurs et mesures > Les longueurs', 10),
		('Grandeurs et mesures > Les aires', 10),
		('Nombres, calcul et résolution de problèmes > Algèbre', 11),
		('Grandeurs et mesures > Le repérage dans le temps et les durées > Automatismes', 13),
		('Grandeurs et mesures > Le repérage dans le temps et les durées', 13),
		('Organisation et gestion de données et probabilités > Organisation et gestion de données', 14),
		('Organisation et gestion de données et probabilités > Les probabilités', 14),
		('Espace et géométrie > La vision dans l''espace', 15),
		('Grandeurs et mesures > Les volumes', 15);

	-- Rubriques coupées, partie transversale et points déplacés : point par point.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- Les nombres entiers et décimaux
		('6-101', 1), ('6-102', 1), ('6-103', 1), ('6-104', 1), ('6-107', 1), ('6-108', 1),
		('6-109', 1), ('6-110', 1), ('6-111', 1), ('6-113', 1), ('6-202', 1),
		('6-114', 2), ('6-198', 2), ('6-115', 2), ('6-116', 2), ('6-117', 2), ('6-118', 2),
		('6-119', 2), ('6-120', 2),
		('6-121', 4), ('6-122', 4), ('6-123', 4), ('6-124', 4),
		('6-112', 5),   -- arrondi de nombres non décimaux (1/3, 2/7)
		('6-105', 8),   -- définition d'un pourcentage
		('6-106', 8),   -- écritures d'un décimal, pourcentage compris
		-- Les fractions
		('6-125', 5), ('6-126', 5), ('6-127', 5), ('6-128', 5), ('6-129', 5), ('6-130', 5),
		('6-132', 5), ('6-133', 5), ('6-203', 5), ('6-134', 5), ('6-204', 5),
		('6-131', 8), ('6-135', 8), ('6-205', 8), ('6-136', 8), ('6-137', 8), ('6-138', 8),
		('6-139', 8), ('6-140', 8), ('6-141', 8),
		-- Étude de configurations planes
		('6-160', 3), ('6-161', 3), ('6-162', 3), ('6-163', 3), ('6-164', 3),
		('6-168', 6), ('6-169', 6), ('6-170', 6), ('6-171', 6), ('6-172', 6),
		('6-165', 9), ('6-166', 9), ('6-167', 9), ('6-179', 9), ('6-180', 9),
		('6-173', 12), ('6-174', 12), ('6-175', 12), ('6-176', 12), ('6-177', 12),
		('6-178', 12), ('6-207', 12),
		-- Initiation à la pensée informatique
		('6-194', 2),   -- identifier une instruction (programmes de calcul)
		('6-195', 2),   -- exécuter une séquence
		('6-210', 2),   -- produire une séquence
		('6-196', 11),  -- répéter une séquence (motifs évolutifs)
		('6-197', 6);   -- programmer un chemin (tourner d'un angle)

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '6' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '6' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '6' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 6e incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '6' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 6e : % points relies aux 15 modeles.', v_relies;
end;
$$;
