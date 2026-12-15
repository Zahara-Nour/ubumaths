-- ============================================================================
-- Points du programme des 14 modèles de chapitre de 3e
-- ============================================================================
--
-- Répartition validée par David le 2026-12-12 (chantier `troisieme`) :
-- la rubrique du BO donne le chapitre ; trois rubriques sont coupées entre
-- plusieurs chapitres (Triangles, Calcul littéral, Fonctions) et la pensée
-- informatique est répartie (table `exceptions`).
--
-- Les 14 modèles ont été créés à la main en prod (2026-12-12) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point `3` non archivé doit être
-- relié à exactement un des 14 modèles ; sinon la migration échoue entière.
--
-- Accès : aucune policy changée ; les liens ne sont lisibles que par l'auteur
-- des modèles et l'admin, comme avant.
--
-- Additive. Rollback (à jouer avant toute retouche manuelle des points de ces modèles,
-- sinon il effacerait aussi ces retouches) :
--   delete from public.chapter_template_points where template_id in (<les 14 identifiants ci-dessous>);

do $$
declare
	v_modeles int;
	v_points int;
	v_relies int;
	v_doublons int;
begin
	create temporary table chapitres (num int primary key, template_id uuid not null) on commit drop;
	insert into chapitres values
		(1,  '87b2f192-2acb-4780-93b8-39d086e98fbe'), -- fractions
		(2,  'b2604d73-b9ca-4269-9411-52d42af5529d'), -- puissances
		(3,  '983853af-9be7-4f33-9a36-ed038654229c'), -- théorème de Thalès
		(4,  'c2d943de-210c-49bc-9565-bb0b4ef21d4c'), -- développer et factoriser
		(5,  'c6382096-af98-4b72-8ddb-8f1befe9dd31'), -- notion de fonction
		(6,  '927de39e-4f5e-49e4-b068-3fa9a315002d'), -- médiane et quartiles
		(7,  '71427326-b72f-4693-9f11-c5a1740d8049'), -- fonctions linéaires
		(8,  'd5d46267-e9a6-4f60-97fe-01a31003d692'), -- équations et inéquations
		(9,  '8a50c265-45bf-4a78-830b-c321b00a7e70'), -- translations et vecteurs
		(10, '112d8ebb-68c8-4ca2-b96a-d6f2903632fd'), -- fonctions affines
		(11, '79ca9a2d-f16c-4677-926a-4f0f1ef474fd'), -- trigonométrie
		(12, '4cdc72a5-0938-48ea-93f0-d570232dfb8b'), -- racine carrée et fonction carré
		(13, '6ea00eac-5232-417d-8c4e-86231fa6843c'), -- probabilités
		(14, '6bb6a024-982b-4a1d-9e96-0790bbdb29e3'); -- sphère et sections

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 3e absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 14 then
		raise exception 'Modeles 3e : % trouves sur 14', v_modeles;
	end if;

	-- Rubriques entières.
	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Nombres et calculs > Nombres rationnels', 1),
		('Nombres et calculs > Multiples et diviseurs > Automatismes', 1),
		('Nombres et calculs > Puissances', 2),
		('Nombres et calculs > Calcul littéral et algébrique > Automatismes', 4),
		('Organisation et gestion de données et probabilités > Statistiques', 6),
		('Proportionnalité, fonctions > Proportionnalité > Automatismes', 7),
		('Proportionnalité, fonctions > Proportionnalité', 7),
		('Espace et géométrie > Translations et vecteurs', 9),
		('Nombres et calculs > Racine carrée', 12),
		('Organisation et gestion de données et probabilités > Probabilités', 13),
		('Espace et géométrie > Représentation de l''espace', 14);

	-- Rubriques coupées et partie transversale : point par point.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- Triangles
		('3-022', 3), ('3-059', 3), ('3-060', 3), ('3-055', 3),
		('3-023', 11), ('3-061', 11),
		-- Calcul littéral et algébrique
		('3-012', 4), ('3-013', 4), ('3-054', 4), ('3-016', 4), ('3-058', 4),
		('3-014', 8), ('3-057', 8), ('3-015', 8), ('3-017', 8),
		-- Fonctions
		('3-039', 5), ('3-040', 5),
		('3-041', 7), ('3-064', 7), ('3-042', 7), ('3-065', 7), ('3-043', 7),
		('3-044', 10), ('3-066', 10), ('3-045', 10), ('3-067', 10),
		('3-046', 12),
		-- La pensée informatique
		('3-047', 4),   -- variables
		('3-050', 5),   -- structurer des programmes
		('3-048', 8),   -- conditions composées
		('3-049', 12),  -- boucle conditionnelle (approcher √a)
		('3-051', 13);  -- programme pour un problème (simulation)

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '3' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '3' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '3' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 3e incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '3' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 3e : % points relies aux 14 modeles.', v_relies;
end;
$$;
