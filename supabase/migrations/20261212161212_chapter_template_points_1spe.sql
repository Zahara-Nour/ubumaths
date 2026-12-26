-- ============================================================================
-- Points du programme des 8 modèles de chapitre de 1re spécialité
-- ============================================================================
--
-- Répartition validée par David le 2026-12-12 (chantier `premiere-spe`) :
-- la rubrique du BO donne le chapitre ; les rubriques transversales
-- (listes, expérimentations) vont à un chapitre entier, et deux d'entre elles
-- (vocabulaire et logique, automatismes) sont partagées point par point
-- (table `exceptions`).
--
-- Les 8 modèles sont en prod (4 existants, 4 créés à la main le 2026-12-12) :
-- ils sont visés par leur identifiant. En local et sur la pile de test, ils
-- n'existent pas et la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point 1_SPE non archivé doit être
-- relié à exactement un des 8 modèles ; sinon la migration échoue entière.
--
-- Accès (question tranchée par David le 2026-12-12) : les liens se lisent par
-- les policies de chapter_template_points (prof auteur du modèle, admin) ;
-- personne ne gagne ni ne perd de lecture.
--
-- Additive. Rollback (à jouer avant toute retouche manuelle des points de ces modèles,
-- sinon il effacerait aussi ces retouches) :
--   delete from public.chapter_template_points where template_id in (<les 8 identifiants ci-dessous>);

do $$
declare
	v_modeles int;
	v_points int;
	v_relies int;
	v_doublons int;
begin
	create temporary table chapitres (num int primary key, template_id uuid not null) on commit drop;
	insert into chapitres values
		(1, '0be4f7e7-9e33-48b8-857c-417dcc974dae'), -- second degré
		(2, '8a9cb8f3-8f01-467f-ae02-67f90f3bc9e1'), -- suites
		(3, 'ce84363c-18c1-43ac-a4da-fca91a9326c8'), -- dérivation
		(4, 'c7546180-0422-4526-a2ec-bf0470f3acfe'), -- probabilités
		(5, 'fe5096cf-8370-41c8-bb80-0e95e7dbdb06'), -- trigonométrie
		(6, 'e1405a47-2aeb-46a5-891f-9cdf6a6a209c'), -- fonction exponentielle
		(7, '62cbc583-86ab-46a9-8d85-83194574a28c'), -- produit scalaire
		(8, 'aa4c302c-bfd1-4ba3-b970-f155074f486f'); -- géométrie repérée

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 1_SPE absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 8 then
		raise exception 'Modeles 1_SPE : % trouves sur 8', v_modeles;
	end if;

	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Algèbre > Équations, fonctions polynômes du second degré', 1),
		('Algèbre > Suites numériques, modèles discrets', 2),
		('Algorithmique et programmation > Notion de liste', 2),
		('Analyse > Dérivation', 3),
		('Analyse > Variations et courbes représentatives des fonctions', 3),
		('Probabilités et statistiques > Probabilités conditionnelles et indépendance', 4),
		('Probabilités et statistiques > Variables aléatoires réelles', 4),
		('Probabilités et statistiques > Expérimentations', 4),
		('Analyse > Trigonométrie', 5),
		('Analyse > Fonction exponentielle', 6),
		('Géométrie > Calcul vectoriel et produit scalaire', 7),
		('Géométrie > Géométrie repérée', 8);

	-- Rubriques partagées point par point (vocabulaire et logique, automatismes).
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		('1SPE-201', 1),  -- condition nécessaire, condition suffisante
		('1SPE-202', 1),  -- statut des égalités
		('1SPE-366', 1),  -- statut des lettres
		('1SPE-205', 1),  -- raisonnement par contraposée
		('1SPE-203', 2),  -- quantifications implicites
		('1SPE-204', 2),  -- négation de propositions quantifiées
		('1SPE-438', 1),  -- développer, factoriser, réduire
		('1SPE-432', 1),  -- signe d'une fonction lu sur un graphique
		('1SPE-433', 3),  -- tracer une droite (point, coefficient directeur)
		('1SPE-434', 3);  -- coefficient directeur par deux points

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '1_SPE' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '1_SPE' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '1_SPE' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 1_SPE incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '1_SPE' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 1_SPE : % points relies aux 8 modeles.', v_relies;
end;
$$;
