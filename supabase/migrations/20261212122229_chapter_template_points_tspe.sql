-- ============================================================================
-- Points du programme des 14 modèles de chapitre de Terminale spécialité
-- ============================================================================
--
-- Répartition validée par David le 2026-12-12 (chantier `terminale-spe`) :
-- la rubrique du BO donne le chapitre, sauf cinq points (table `exceptions`).
--
-- Les 14 modèles ont été créés à la main en prod (2026-12-12) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point T_SPE non archivé doit être
-- relié à exactement un des 14 modèles ; sinon la migration échoue entière.
--
-- Additive. Rollback :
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
		(1,  'fa176f0d-28a1-41d5-afbb-7d201e75b371'), -- récurrence et limites de suites
		(2,  '7fdfdb25-592f-4fc5-98c9-8ebc574e9f97'), -- dénombrement
		(3,  'd3215410-a01f-49f6-9202-212a62113067'), -- limites de fonctions
		(4,  '504c0704-b722-4b20-a5e0-fe361f9a8fc1'), -- vecteurs de l'espace
		(5,  '05e90f1f-0310-4b18-b275-d3c76b8078ed'), -- convexité
		(6,  '361aad6a-afa7-4ac7-bfa1-23daad057502'), -- continuité
		(7,  '2012a7dd-eb5e-4dde-a42c-d2b23acc8e59'), -- logarithme
		(8,  '88ac2990-d8e7-4651-b875-940a5a558737'), -- produit scalaire
		(9,  '9af1f828-c0f4-4127-b89d-5efc607403e6'), -- loi binomiale
		(10, 'fa1c9ed9-0d46-4eea-858d-5b478e9a4296'), -- équations de l'espace
		(11, 'f5d83082-df19-423c-a660-ccfc4e3c8c0a'), -- sinus et cosinus
		(12, '31099b4b-89cc-4bb6-af7d-657a3c614333'), -- équations différentielles
		(13, '4ecf0a50-e202-435a-8f9a-262997142fb0'), -- calcul intégral
		(14, 'ca3db65f-d553-4971-af74-0c343696abc3'); -- loi des grands nombres

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles T_SPE absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 14 then
		raise exception 'Modeles T_SPE : % trouves sur 14', v_modeles;
	end if;

	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Analyse > Suites', 1),
		('Algèbre et géométrie > Combinatoire et dénombrement', 2),
		('Analyse > Limites des fonctions', 3),
		('Algèbre et géométrie > Manipulation des vecteurs, des droites et des plans de l''espace', 4),
		('Analyse > Compléments sur la dérivation', 5),
		('Analyse > Continuité des fonctions d''une variable réelle', 6),
		('Analyse > Fonction logarithme', 7),
		('Algèbre et géométrie > Orthogonalité et distances dans l''espace', 8),
		('Probabilités > Succession d''épreuves indépendantes, schéma de Bernoulli', 9),
		('Algèbre et géométrie > Représentations paramétriques et équations cartésiennes', 10),
		('Analyse > Fonctions sinus et cosinus', 11),
		('Analyse > Primitives, équations différentielles', 12),
		('Analyse > Calcul intégral', 13),
		('Probabilités > Sommes de variables aléatoires', 14),
		('Probabilités > Concentration, loi des grands nombres', 14);

	-- Exceptions validées : le chapitre ne suit pas la rubrique.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		('TSPE-391', 3),  -- limites de exp en ±∞ (rubrique Suites)
		('TSPE-304', 1),  -- démontrer par récurrence (Vocabulaire)
		('TSPE-302', 1),  -- négation avec quantificateurs (Vocabulaire)
		('TSPE-301', 2),  -- n-uplets (Vocabulaire)
		('TSPE-540', 2),  -- produit cartésien (Vocabulaire)
		('TSPE-303', 7);  -- raisonner par équivalence (Vocabulaire)

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = 'T_SPE' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = 'T_SPE' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = 'T_SPE' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition T_SPE incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = 'T_SPE' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition T_SPE : % points relies aux 14 modeles.', v_relies;
end;
$$;
