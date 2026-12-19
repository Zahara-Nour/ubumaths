-- ============================================================================
-- Points du programme des 10 modèles de chapitre de Terminale maths complémentaires
-- ============================================================================
--
-- Répartition validée par David le 2026-12-12 (chantier `terminale-comp`) :
-- la rubrique du BO donne le chapitre, sauf les points de la table `exceptions`
-- (logarithme et loi géométrique sortis de leur rubrique, points transversaux).
--
-- Les 10 modèles ont été créés à la main en prod (2026-12-12) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point T_COMP non archivé doit être
-- relié à exactement un des 10 modèles ; sinon la migration échoue entière.
--
-- Additive. Rollback (exact tant qu'aucun lien n'a été ajouté à la main sur ces modèles) :
--   delete from public.chapter_template_points where template_id in (<les 10 identifiants ci-dessous>);

do $$
declare
	v_modeles int;
	v_points int;
	v_relies int;
	v_doublons int;
begin
	create temporary table chapitres (num int primary key, template_id uuid not null) on commit drop;
	insert into chapitres values
		(1,  '86b908f8-211e-4975-a4ed-423f13411646'), -- suites
		(2,  'd6391a1e-2620-49c9-8f44-c81f635d71cd'), -- continuité et variations
		(3,  '3d30a181-6516-4df1-b270-f18f78f6e98a'), -- loi binomiale
		(4,  '4d366932-a465-4c44-b969-b1fa00e60012'), -- logarithme
		(5,  '032b7a56-c274-4140-8dec-555f481c11e1'), -- ajustement
		(6,  '303246f0-9959-499e-8d56-c49d3db6dab4'), -- convexité
		(7,  'd9e62784-857e-4fb6-b455-2aed529e2000'), -- loi géométrique
		(8,  '2032997d-e3e6-412d-a564-581999ba2dca'), -- primitives et équations différentielles
		(9,  '9fc8063d-db6f-413f-bbc0-84f34174d333'), -- intégration
		(10, 'f8f6c2af-766d-4805-ac63-9feb46d737a5'); -- lois à densité

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles T_COMP absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 10 then
		raise exception 'Modeles T_COMP : % trouves sur 10', v_modeles;
	end if;

	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Analyse > Suites numériques, modèles discrets', 1),
		('Analyse > Fonctions : continuité, dérivabilité, limites, représentation graphique', 2),
		('Probabilités et statistique > Lois discrètes', 3),
		('Probabilités et statistique > Statistique à deux variables quantitatives', 5),
		('Analyse > Fonctions convexes', 6),
		('Analyse > Primitives et équations différentielles', 8),
		('Analyse > Intégration', 9),
		('Probabilités et statistique > Lois à densité', 10);

	-- Exceptions validées : le chapitre ne suit pas la rubrique.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- logarithme (rubrique Fonctions, coupée)
		('TCOMP-224', 4), ('TCOMP-225', 4), ('TCOMP-226', 4), ('TCOMP-227', 4), ('TCOMP-338', 4),
		('TCOMP-342', 4), ('TCOMP-236', 4), ('TCOMP-238', 4), ('TCOMP-345', 4), ('TCOMP-239', 4),
		('TCOMP-240', 4), ('TCOMP-346', 4), ('TCOMP-241', 4), ('TCOMP-242', 4), ('TCOMP-244', 4),
		-- loi géométrique (rubrique Lois discrètes, coupée)
		('TCOMP-293', 7), ('TCOMP-364', 7), ('TCOMP-365', 7), ('TCOMP-366', 7), ('TCOMP-294', 7),
		('TCOMP-368', 7), ('TCOMP-298', 7), ('TCOMP-301', 7), ('TCOMP-307', 7),
		-- n-uplets, produit cartésien (Vocabulaire) : schéma de Bernoulli
		('TCOMP-201', 3), ('TCOMP-330', 3),
		-- déciles, rapport interdécile (thème Répartition des richesses) : statistique
		('TCOMP-202', 5), ('TCOMP-331', 5);

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = 'T_COMP' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = 'T_COMP' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = 'T_COMP' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition T_COMP incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = 'T_COMP' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition T_COMP : % points relies aux 10 modeles.', v_relies;
end;
$$;
