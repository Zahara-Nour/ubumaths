-- ============================================================================
-- Points du programme des 14 modèles de chapitre de Seconde
-- ============================================================================
--
-- Répartition validée par David le 2026-12-12 (chantier `seconde`) : la
-- rubrique du BO donne le chapitre (table `rubriques`) ; trois rubriques sont
-- coupées entre plusieurs chapitres, et les parties transversales (vocabulaire
-- et logique, algorithmique, automatismes) sont partagées point par point
-- (table `exceptions`, qui l'emporte sur la rubrique).
--
-- Les 14 modèles ont été créés à la main en prod le 2026-12-12 : ils sont visés
-- par leur identifiant. En local et sur la pile de test, ils n'existent pas et
-- la migration ne fait rien.
--
-- Garde : quand les modèles existent, chaque point 2 non archivé doit être
-- relié à exactement un des 14 modèles ; sinon la migration échoue entière.
--
-- Accès (question tranchée par David le 2026-12-12) : les liens se lisent par
-- les policies de chapter_template_points (prof auteur du modèle, admin) ;
-- personne ne gagne ni ne perd de lecture.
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
		(1, 'ce0c5746-a661-42fa-9cd2-9e5f38aaec5e'), -- nombres réels
		(2, 'cba078c0-df82-4a8c-bc3f-8be528108081'), -- notion de fonction
		(3, 'f7cfea35-469c-49f7-b233-4d374430abf6'), -- multiples et diviseurs
		(4, 'b84ee4d9-a6f8-4549-992a-9708bfeb47f4'), -- calcul algébrique
		(5, '35bbd2f5-fc0d-48f7-a1df-c6549c407873'), -- information chiffrée
		(6, '9eb23326-de05-4de3-9adf-12c17027565a'), -- vecteurs
		(7, '4b91988c-8224-46e6-9072-4cc6b6d30bb3'), -- équations et inéquations
		(8, 'c7424f00-a538-4254-a08b-74c2fdd5f73d'), -- variations et extrémums
		(9, 'ed666574-7068-4e80-bc6e-d5007aea392a'), -- statistiques
		(10, 'aef53772-76b8-44d2-a2a4-0bd695ced66c'), -- fonctions de référence
		(11, '468e3166-e709-4c7e-b4bb-65d96d25670f'), -- équations de droites
		(12, 'c68283e0-744f-4f6a-8db3-6f38ce7b080f'), -- tableaux de signes
		(13, '2bd7ed41-9e2d-4a0f-af85-c648ecf52208'), -- tableaux croisés
		(14, 'bdd185ce-4efd-42dd-8d02-ee05c68b4548'); -- probabilités conditionnelles

	select count(*) into v_modeles
	  from chapitres c join public.chapter_templates t on t.id = c.template_id;
	if v_modeles = 0 then
		raise notice 'Modèles 2 absents (base locale ou de test) : rien à relier.';
		return;
	end if;
	if v_modeles <> 14 then
		raise exception 'Modeles 2 : % trouves sur 14', v_modeles;
	end if;

	create temporary table rubriques (rubrique text primary key, num int not null) on commit drop;
	insert into rubriques values
		('Nombres et calculs, algèbre > Nombres réels', 1),
		('Nombres et calculs, algèbre > Arithmétique', 3),
		('Nombres et calculs, algèbre > Algèbre', 7),
		('Fonctions > Représentation algébrique et graphique des fonctions', 10),
		('Statistiques et probabilités > Information chiffrée et statistique descriptive', 5),
		('Géométrie > Vecteurs et problèmes de géométrie', 6),
		('Fonctions > Variations et extrémums d''une fonction', 8),
		('Géométrie > Droites du plan', 11),
		('Statistiques et probabilités > Croisement de deux variables qualitatives', 13),
		('Statistiques et probabilités > Probabilités', 14);

	-- Points qui ne suivent pas leur rubrique : rubriques coupées, transversales.
	create temporary table exceptions (code text primary key, num int not null) on commit drop;
	insert into exceptions values
		-- Algèbre : calcul (défaut de la rubrique : ch. 7) → ch. 4
		('2-260', 4), ('2-261', 4), ('2-423', 4), ('2-262', 4), ('2-270', 4), ('2-271', 4), ('2-272', 4), ('2-273', 4), ('2-274', 4), ('2-275', 4), ('2-282', 4), ('2-283', 4), ('2-284', 4), ('2-285', 4),
		-- Algèbre : comparaisons additive et multiplicative → ch. 5
		('2-264', 5), ('2-425', 5), ('2-276', 5), ('2-427', 5), ('2-277', 5), ('2-428', 5),
		-- Algèbre : signe d'un produit, d'un quotient, équation quotient → ch. 12
		('2-268', 12), ('2-426', 12), ('2-269', 12),
		-- Représentation des fonctions : notion (défaut : ch. 10) → ch. 2
		('2-325', 2), ('2-326', 2), ('2-327', 2), ('2-331', 2), ('2-447', 2), ('2-495', 2), ('2-336', 2), ('2-448', 2), ('2-338', 2), ('2-452', 2), ('2-453', 2), ('2-454', 2),
		-- Représentation des fonctions : f(x) = k pour une fonction affine → ch. 8
		('2-339', 8), ('2-455', 8), ('2-456', 8), ('2-457', 8),
		-- Représentation des fonctions : signe, tableaux de signes → ch. 12
		('2-328', 12), ('2-330', 12), ('2-446', 12), ('2-337', 12), ('2-449', 12), ('2-450', 12), ('2-451', 12),
		-- Information chiffrée et statistique : statistiques (défaut : ch. 5) → ch. 9
		('2-369', 9), ('2-370', 9), ('2-371', 9), ('2-479', 9), ('2-372', 9), ('2-480', 9), ('2-380', 9), ('2-481', 9), ('2-381', 9), ('2-482', 9), ('2-382', 9), ('2-483', 9), ('2-484', 9),
		-- Variations : fonctions de référence → ch. 10
		('2-475', 10), ('2-354', 10), ('2-476', 10), ('2-355', 10), ('2-359', 10), ('2-360', 10), ('2-358', 10), ('2-363', 10), ('2-356', 10), ('2-477', 10),
		-- Vocabulaire et logique → ch. 1
		('2-201', 1), ('2-403', 1), ('2-202', 1), ('2-404', 1), ('2-405', 1), ('2-203', 1), ('2-204', 1), ('2-407', 1), ('2-210', 1), ('2-408', 1), ('2-217', 1),
		-- Vocabulaire et logique → ch. 2
		('2-205', 2),
		-- Vocabulaire et logique → ch. 3
		('2-208', 3), ('2-209', 3), ('2-211', 3), ('2-212', 3), ('2-214', 3), ('2-411', 3), ('2-215', 3), ('2-412', 3), ('2-216', 3),
		-- Vocabulaire et logique → ch. 7
		('2-213', 7), ('2-409', 7), ('2-410', 7),
		-- Vocabulaire et logique → ch. 14
		('2-406', 14), ('2-206', 14), ('2-207', 14),
		-- Algorithmique : variables et instructions → ch. 3
		('2-221', 3), ('2-415', 3),
		-- Algorithmique : variables et instructions → ch. 4
		('2-218', 4), ('2-223', 4), ('2-219', 4), ('2-224', 4), ('2-220', 4), ('2-414', 4), ('2-225', 4),
		-- Algorithmique : variables et instructions → ch. 5
		('2-222', 5), ('2-226', 5),
		-- Algorithmique : variables et instructions → ch. 8
		('2-413', 8), ('2-227', 8),
		-- Algorithmique : variables et instructions → ch. 14
		('2-228', 14),
		-- Algorithmique : notion de fonction → ch. 2
		('2-229', 2), ('2-231', 2), ('2-416', 2), ('2-232', 2),
		-- Algorithmique : notion de fonction → ch. 9
		('2-233', 9), ('2-417', 9),
		-- Algorithmique : notion de fonction → ch. 14
		('2-230', 14), ('2-234', 14),
		-- Automatismes → ch. 1
		('2-502', 1), ('2-503', 1),
		-- Automatismes → ch. 2
		('2-491', 2), ('2-492', 2),
		-- Automatismes → ch. 4
		('2-489', 4), ('2-496', 4),
		-- Automatismes → ch. 5
		('2-501', 5), ('2-490', 5),
		-- Automatismes → ch. 6
		('2-401', 6),
		-- Automatismes → ch. 9
		('2-402', 9),
		-- Automatismes → ch. 14
		('2-497', 14), ('2-498', 14), ('2-499', 14), ('2-500', 14);

	insert into public.chapter_template_points (template_id, point_id)
	select c.template_id, p.id
	  from public.curriculum_points p
	  left join exceptions e on e.code = p.code
	  left join rubriques r on r.rubrique = p.rubrique
	  join chapitres c on c.num = coalesce(e.num, r.num)
	 where p.grade = '2' and p.archived_at is null
	on conflict do nothing;

	select count(*) into v_points
	  from public.curriculum_points where grade = '2' and archived_at is null;
	select count(distinct ctp.point_id), count(*) - count(distinct ctp.point_id)
	  into v_relies, v_doublons
	  from public.chapter_template_points ctp
	  join chapitres c on c.template_id = ctp.template_id
	  join public.curriculum_points p on p.id = ctp.point_id
	 where p.grade = '2' and p.archived_at is null;

	if v_relies <> v_points or v_doublons <> 0 then
		raise exception 'Repartition 2 incomplete : % points relies sur %, % doublons ; sans chapitre : %',
			v_relies, v_points, v_doublons,
			(select string_agg(p.code, ', ' order by p.code)
			   from public.curriculum_points p
			  where p.grade = '2' and p.archived_at is null
			    and not exists (
			        select 1 from public.chapter_template_points ctp
			          join chapitres c on c.template_id = ctp.template_id
			         where ctp.point_id = p.id));
	end if;
	raise notice 'Repartition 2 : % points relies aux 14 modeles.', v_relies;
end;
$$;
