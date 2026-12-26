-- ============================================================================
-- Points du programme des 6 modèles de chapitre de 1re générale
-- ============================================================================
--
-- Répartition validée par David le 2026-12-15 (chantier `premiere-gen`) :
-- la rubrique du BO donne le chapitre ; la rubrique « Variation exponentielle »
-- est coupée entre les suites géométriques (4) et les fonctions exponentielles
-- (6), et les trois automatismes vont aux chapitres 1 et 3 : table `exceptions`.
--
-- Les 6 modèles ont été créés à la main en prod (2026-12-15) : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point `1_GEN` non archivé doit être
-- relié à exactement un des 6 modèles ; sinon la migration échoue entière.
--
-- Accès : aucune policy changée ; les liens ne sont lisibles que par l'auteur
-- des modèles et l'admin, comme avant.
--
-- Additive. Rollback (à jouer avant toute retouche manuelle des points de ces modèles,
-- sinon il effacerait aussi ces retouches) :
--   delete from public.chapter_template_points where template_id in (<les 6 identifiants ci-dessous>);

do $$
declare
	v_modeles int;
	v_points int;
	v_relies int;
	v_doublons int;
begin
	create temporary table chapitres (num int primary key, template_id uuid not null) on commit drop;
	insert into chapitres values
		(1, '33488b06-ef58-4d3c-9c89-6e6e63759c65'), -- variation linéaire
		(2, 'd2bf309e-47fa-4bb4-a7b5-f1a09ba978f5'), -- ajustement affine
		(3, '3c92b11e-8268-4bf6-9442-74ea904980f0'), -- second degré
		(4, 'c26b9e6b-1987-47a0-bb5f-8656d2a41e23'), -- suites géométriques
		(5, '2410d7cc-4c64-4937-b38f-fce28f6cb667'), -- indépendance
		(6, '3962d3c0-575d-4db0-af9f-369f490f87f5'); -- fonctions exponentielles

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 1_GEN absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 6 then
		raise exception 'Modeles 1_GEN : % trouves sur 6', v_modeles;
	end if;

	-- Rubriques entières.
	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Phénomènes d''évolution, modélisation par des fonctions > Variation linéaire', 1),
		('Analyse de l''information chiffrée', 2),
		('Phénomènes d''évolution, modélisation par des fonctions > Modélisation quadratique', 3),
		('Phénomènes aléatoires', 5);

	-- Automatismes et rubrique coupée : point par point.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- Automatismes
		('1GEN-063', 1), -- droite par un point et son coefficient directeur
		('1GEN-064', 1), -- coefficient directeur par deux points
		('1GEN-062', 3), -- signe d'une fonction lu sur la courbe
		-- Variation exponentielle → suites géométriques
		('1GEN-028', 4), ('1GEN-029', 4), ('1GEN-030', 4), ('1GEN-031', 4),
		('1GEN-039', 4), ('1GEN-057', 4), ('1GEN-041', 4), ('1GEN-058', 4),
		('1GEN-038', 4), ('1GEN-056', 4), ('1GEN-044', 4), ('1GEN-061', 4),
		-- Variation exponentielle → fonctions exponentielles
		('1GEN-032', 6), ('1GEN-033', 6), ('1GEN-034', 6), ('1GEN-035', 6),
		('1GEN-036', 6), ('1GEN-037', 6), ('1GEN-040', 6), ('1GEN-042', 6),
		('1GEN-059', 6), ('1GEN-043', 6), ('1GEN-060', 6);

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '1_GEN' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '1_GEN' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '1_GEN' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 1_GEN incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '1_GEN' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 1_GEN : % points relies aux 6 modeles.', v_relies;
end;
$$;
