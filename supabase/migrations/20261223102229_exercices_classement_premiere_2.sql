-- ============================================================================
-- Classement de 134 exercices de 1re spé (ADR 0058, annales-bac, PR 7, lot 7c, seconde moitié)
-- ============================================================================
--
-- Même méthode que la première moitié (`20261223095425`) : pose, par exercice (désigné par son
-- `slug`), ses points du programme, ses thèmes et les nœuds de l'arbre qui lui manquent ; le format
-- « Vrai ou faux » d'un exercice ; le titre et le sujet d'une annale de l'épreuve anticipée. Sujets
-- couverts : produit scalaire, géométrie repérée, trigonométrie, optimisation, probabilités,
-- variables aléatoires. Avec ce lot, tous les exercices sont classés, sauf « debug ».
--
-- Points de tous les programmes de 1re qui couvrent tout l'exercice : 1re spé, et parfois 1re
-- technologique ou 1re générale. Un exercice dont tout le contenu se voit en 2nde ne reçoit que des
-- points de 2nde ou de collège : son niveau calculé devient 2nde (5 exercices).
-- Équations, inéquations et périodicité en trigonométrie : points de Terminale seulement ; ces
-- exercices de 1re reçoivent les points du cercle trigonométrique, qui suffisent à les résoudre.
-- Nœuds : le nœud d'un point est ajouté quand aucun nœud ne le couvre. Aucun nœud existant retiré.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Aucune règle ne change ; thèmes, nœuds, points et sujet se lisent quand on lit l'exercice
--   (validé par David, PR 2 à 4). Aucune donnée d'élève. Énoncés, corrections, `slug`, catégorie,
--   `topic` et `grades` inchangés.
--
-- Les exercices n'existent qu'en production (une copie partielle en base locale) : un `slug` absent
-- est ignoré. Gardes : un exercice qui a déjà un point ou un thème, un format ou une annale changés
-- à la main, un code ou un thème introuvable arrêtent tout.
--
-- Prouvée par tests/integration/exercices-classement-premiere-2.test.ts.
--
-- Rollback (tout le bloc d'un seul envoi, entre `begin;` et `commit;`) : retire TOUS les points et
-- thèmes de ces exercices et les nœuds absents du relevé, y compris ceux ajoutés depuis à la main.
-- Tardif : comparer d'abord les nœuds actuels à la liste (un nœud renommé n'y serait plus reconnu).
-- Il remet aussi format, titre et source d'avant, même retouchés depuis (`updated_at` n'est pas rendu).
-- Après `db:migrate` : compter 134 exercices avec points ET thèmes (un `slug` absent passe en silence).
-- ROLLBACK:BEGIN
-- create temp table _rb_slugs as select unnest(array[
-- 	'fonctions-trigonometriques-2d9dn5hs', 'fonctions-trigonometriques-2vcdsmqk', 'fonctions-trigonometriques-6e77yrut', 'fonctions-trigonometriques-6gyt92fz', 'fonctions-trigonometriques-c3h52r2c',
-- 	'fonctions-trigonometriques-e76atxn9', 'fonctions-trigonometriques-f3an6g8y', 'fonctions-trigonometriques-g3ages6n', 'fonctions-trigonometriques-hgunefud', 'fonctions-trigonometriques-jqu7j7jn',
-- 	'fonctions-trigonometriques-mnnd57gm', 'fonctions-trigonometriques-mz68c2hs', 'fonctions-trigonometriques-nt2f5aqs', 'fonctions-trigonometriques-pek9n8md', 'fonctions-trigonometriques-qgt8n4ua',
-- 	'fonctions-trigonometriques-r5td3pg5', 'fonctions-trigonometriques-s6wjgy6d', 'fonctions-trigonometriques-u6dzgmde', 'fonctions-trigonometriques-v9xec3hm', 'fonctions-trigonometriques-x5t5v4r3',
-- 	'geometrie-455y3qdw', 'geometrie-5jg5hvsk', 'geometrie-6e6d25bk', 'geometrie-6ea5bvpn', 'geometrie-6kr4dr7c',
-- 	'geometrie-76ujm5u5', 'geometrie-8dq729x9', 'geometrie-e58m48sh', 'geometrie-ees2ynuj', 'geometrie-fy96vsy5',
-- 	'geometrie-gfnsqaag', 'geometrie-hehuuubx', 'geometrie-mapyv8pa', 'geometrie-n96wjgmw', 'geometrie-p3uccqkv',
-- 	'geometrie-pwpa7tyv', 'geometrie-rvgmtge3', 'geometrie-s69z48na', 'geometrie-sap4d8ak', 'geometrie-skg56gtg',
-- 	'geometrie-srfedqma', 'geometrie-uw3a3h54', 'geometrie-wezymz5c', 'geometrie-xcdryvwy', 'geometrie-xu82tjgu',
-- 	'geometrie-yffs4rwy', 'geometrie-zh5qgpeh', 'geometrie-zk4ww9tb', 'geometrie-reperee-3v25kajr', 'geometrie-reperee-5ffte3z4',
-- 	'geometrie-reperee-8ncpwnxf', 'geometrie-reperee-arnbhak3', 'geometrie-reperee-epby2mz6', 'geometrie-reperee-jkxmctvr', 'geometrie-reperee-mp8rcu2r',
-- 	'geometrie-reperee-nbkkyzzt', 'geometrie-reperee-p5gpfq3k', 'geometrie-reperee-q4r7g36x', 'geometrie-reperee-qhfs42nz', 'geometrie-reperee-su3rjh2c',
-- 	'geometrie-reperee-vcq34xn3', 'geometrie-reperee-w3ked5zz', 'geometrie-reperee-wuxnkkv6', 'geometrie-reperee-wxbnzebr', 'geometrie-reperee-z646srhf',
-- 	'geometrie-reperee-zcnsskrt', 'kqzh9gve', 'optimisation-5bxcedj4', 'optimisation-6ahh4947', 'optimisation-82cmvnsg',
-- 	'optimisation-a9mj6a7j', 'optimisation-agbrxb7a', 'optimisation-dhzpq4cc', 'optimisation-fct9g4bd', 'optimisation-gah5skzn',
-- 	'optimisation-gj85n6au', 'optimisation-j8zmhxzk', 'optimisation-n9de4ech', 'optimisation-p8nygyvs', 'optimisation-rgv6dpsp',
-- 	'optimisation-sd72zuez', 'optimisation-zt9q7f2y', 'probabilites-2kvbb7hh', 'probabilites-495xdqcm', 'probabilites-5kbhwznb',
-- 	'probabilites-5krfwba4', 'probabilites-753ncehh', 'probabilites-987eb535', 'probabilites-98rjkcdw', 'probabilites-aj2zbf4w',
-- 	'probabilites-ba6z5haz', 'probabilites-ckqqywvf', 'probabilites-d8e738md', 'probabilites-dqw6eh9e', 'probabilites-e9w8gnwk',
-- 	'probabilites-edrfxvby', 'probabilites-ejzaaasc', 'probabilites-fsbt6tgr', 'probabilites-haxzkcgd', 'probabilites-n97v4zqg',
-- 	'probabilites-nr3xtjza', 'probabilites-qfpjseuc', 'probabilites-trnxbxuz', 'probabilites-z39wwetb', 'probabilites-zemf53fp',
-- 	'variables-aleatoires-25v7urmm', 'variables-aleatoires-46vny39j', 'variables-aleatoires-4yee3scz', 'variables-aleatoires-63dxsqwh', 'variables-aleatoires-6pnafv3g',
-- 	'variables-aleatoires-6zstmr2c', 'variables-aleatoires-7a9mhzaz', 'variables-aleatoires-85peyr4q', 'variables-aleatoires-979c94y7', 'variables-aleatoires-ahtn9c2s',
-- 	'variables-aleatoires-auz4hggm', 'variables-aleatoires-b8ykh8r4', 'variables-aleatoires-denzckaz', 'variables-aleatoires-g4ep3bsr', 'variables-aleatoires-jfs94spf',
-- 	'variables-aleatoires-qjwvsfvs', 'variables-aleatoires-rupju366', 'variables-aleatoires-spt436dt', 'variables-aleatoires-sqxjsphx', 'variables-aleatoires-sx8xpqwb',
-- 	'variables-aleatoires-v3hvmb7t', 'variables-aleatoires-v9437c38', 'variables-aleatoires-vvwrec7g', 'variables-aleatoires-wbxd6cp3', 'variables-aleatoires-x6acxqch',
-- 	'variables-aleatoires-xqpr2dh5', 'variables-aleatoires-y5h43ze2', 'variables-aleatoires-yejep2p6', 'variables-aleatoires-zkwtrutb'
-- ]) as slug;
-- create temp table _rb_avant (slug text, chemin text);
-- insert into _rb_avant (slug, chemin) values
-- 	('fonctions-trigonometriques-2d9dn5hs', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
-- 	('fonctions-trigonometriques-2d9dn5hs', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
-- 	('fonctions-trigonometriques-2vcdsmqk', 'Fonctions › Fonctions trigonométriques › parité et périodicité'),
-- 	('fonctions-trigonometriques-6e77yrut', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
-- 	('fonctions-trigonometriques-6gyt92fz', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
-- 	('fonctions-trigonometriques-c3h52r2c', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
-- 	('fonctions-trigonometriques-e76atxn9', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
-- 	('fonctions-trigonometriques-f3an6g8y', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
-- 	('fonctions-trigonometriques-g3ages6n', 'Fonctions › Fonctions trigonométriques'),
-- 	('fonctions-trigonometriques-hgunefud', 'Fonctions › Fonctions trigonométriques › équations'),
-- 	('fonctions-trigonometriques-jqu7j7jn', 'Fonctions › Fonctions trigonométriques › équations'),
-- 	('fonctions-trigonometriques-mnnd57gm', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
-- 	('fonctions-trigonometriques-mz68c2hs', 'Fonctions › Fonctions trigonométriques'),
-- 	('fonctions-trigonometriques-nt2f5aqs', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
-- 	('fonctions-trigonometriques-pek9n8md', 'Fonctions › Fonctions trigonométriques › équations'),
-- 	('fonctions-trigonometriques-qgt8n4ua', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
-- 	('fonctions-trigonometriques-r5td3pg5', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
-- 	('fonctions-trigonometriques-s6wjgy6d', 'Fonctions › Fonctions trigonométriques › angles associés'),
-- 	('fonctions-trigonometriques-u6dzgmde', 'Fonctions › Fonctions trigonométriques'),
-- 	('fonctions-trigonometriques-v9xec3hm', 'Fonctions › Fonctions trigonométriques › inéquations'),
-- 	('fonctions-trigonometriques-x5t5v4r3', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
-- 	('geometrie-455y3qdw', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-5jg5hvsk', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-6e6d25bk', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-6ea5bvpn', 'Géométrie › Produit scalaire › lieux de points'),
-- 	('geometrie-6kr4dr7c', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-76ujm5u5', 'Géométrie › Produit scalaire › angles et longueurs'),
-- 	('geometrie-8dq729x9', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-e58m48sh', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-ees2ynuj', 'Géométrie › Produit scalaire › angles et longueurs'),
-- 	('geometrie-fy96vsy5', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-gfnsqaag', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-hehuuubx', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-mapyv8pa', 'Géométrie › Produit scalaire › angles et longueurs'),
-- 	('geometrie-n96wjgmw', 'Géométrie › Produit scalaire › angles et longueurs'),
-- 	('geometrie-p3uccqkv', 'Géométrie › Produit scalaire › lieux de points'),
-- 	('geometrie-pwpa7tyv', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-rvgmtge3', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-s69z48na', 'Géométrie › Géométrie repérée › projeté orthogonal'),
-- 	('geometrie-sap4d8ak', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-skg56gtg', 'Géométrie › Produit scalaire › lieux de points'),
-- 	('geometrie-skg56gtg', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-srfedqma', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-uw3a3h54', 'Géométrie › Produit scalaire › angles et longueurs'),
-- 	('geometrie-wezymz5c', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-xcdryvwy', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-xu82tjgu', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-yffs4rwy', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-zh5qgpeh', 'Géométrie › Produit scalaire › expressions du produit scalaire'),
-- 	('geometrie-zk4ww9tb', 'Géométrie › Produit scalaire › propriétés'),
-- 	('geometrie-reperee-3v25kajr', 'Géométrie › Géométrie repérée › projeté orthogonal'),
-- 	('geometrie-reperee-5ffte3z4', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-8ncpwnxf', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-arnbhak3', 'Géométrie › Géométrie repérée › équations de droites'),
-- 	('geometrie-reperee-arnbhak3', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-arnbhak3', 'Géométrie › Géométrie repérée › milieu et distance'),
-- 	('geometrie-reperee-epby2mz6', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-jkxmctvr', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-mp8rcu2r', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-nbkkyzzt', 'Géométrie › Géométrie repérée › projeté orthogonal'),
-- 	('geometrie-reperee-nbkkyzzt', 'Géométrie › Géométrie repérée › équations de droites'),
-- 	('geometrie-reperee-p5gpfq3k', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-p5gpfq3k', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-q4r7g36x', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-q4r7g36x', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-qhfs42nz', 'Géométrie › Géométrie repérée'),
-- 	('geometrie-reperee-su3rjh2c', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-su3rjh2c', 'Fonctions › Second degré › parabole'),
-- 	('geometrie-reperee-vcq34xn3', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-w3ked5zz', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-wuxnkkv6', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('geometrie-reperee-wxbnzebr', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-z646srhf', 'Géométrie › Géométrie repérée › équations de droites'),
-- 	('geometrie-reperee-z646srhf', 'Géométrie › Géométrie repérée › vecteur normal et équation de droite'),
-- 	('geometrie-reperee-zcnsskrt', 'Géométrie › Géométrie repérée › milieu et distance'),
-- 	('kqzh9gve', 'Fonctions › Second degré › variations'),
-- 	('kqzh9gve', 'Fonctions › Dérivation › variations et extremums'),
-- 	('kqzh9gve', 'Algèbre › Inéquations : second degré'),
-- 	('optimisation-6ahh4947', 'Fonctions › Dérivation › variations et extremums'),
-- 	('optimisation-82cmvnsg', 'Fonctions › Second degré › parabole'),
-- 	('optimisation-a9mj6a7j', 'Fonctions › Second degré › variations'),
-- 	('optimisation-a9mj6a7j', 'Fonctions › Dérivation › variations et extremums'),
-- 	('optimisation-agbrxb7a', 'Fonctions › Second degré › variations'),
-- 	('optimisation-agbrxb7a', 'Fonctions › Second degré › racines'),
-- 	('optimisation-dhzpq4cc', 'Fonctions › Second degré › variations'),
-- 	('optimisation-dhzpq4cc', 'Fonctions › Second degré › racines'),
-- 	('optimisation-gah5skzn', 'Algèbre › Équations : second degré'),
-- 	('optimisation-gah5skzn', 'Fonctions › Second degré'),
-- 	('optimisation-gj85n6au', 'Fonctions › Second degré › variations'),
-- 	('optimisation-gj85n6au', 'Fonctions › Dérivation › variations et extremums'),
-- 	('optimisation-n9de4ech', 'Fonctions › Second degré › variations'),
-- 	('optimisation-n9de4ech', 'Fonctions › Dérivation › variations et extremums'),
-- 	('optimisation-p8nygyvs', 'Fonctions › Second degré › variations'),
-- 	('optimisation-p8nygyvs', 'Fonctions › Dérivation › variations et extremums'),
-- 	('optimisation-rgv6dpsp', 'Fonctions › Second degré › variations'),
-- 	('optimisation-rgv6dpsp', 'Fonctions › Dérivation › variations et extremums'),
-- 	('optimisation-sd72zuez', 'Fonctions › Second degré › variations'),
-- 	('optimisation-sd72zuez', 'Fonctions › Dérivation › variations et extremums'),
-- 	('probabilites-2kvbb7hh', 'Probabilités › Probabilités conditionnelles › épreuves indépendantes successives'),
-- 	('probabilites-2kvbb7hh', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-495xdqcm', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-495xdqcm', 'Probabilités › Probabilités conditionnelles › indépendance'),
-- 	('probabilites-5kbhwznb', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-5krfwba4', 'Probabilités › Probabilités conditionnelles'),
-- 	('probabilites-5krfwba4', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-753ncehh', 'Probabilités › Probabilités conditionnelles › épreuves indépendantes successives'),
-- 	('probabilites-98rjkcdw', 'Probabilités › Probabilités conditionnelles › indépendance'),
-- 	('probabilites-aj2zbf4w', 'Probabilités › Probabilités conditionnelles'),
-- 	('probabilites-ba6z5haz', 'Probabilités › Probabilités conditionnelles'),
-- 	('probabilites-ckqqywvf', 'Probabilités › Probabilités conditionnelles'),
-- 	('probabilites-ckqqywvf', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-dqw6eh9e', 'Probabilités › Probabilités conditionnelles › épreuves indépendantes successives'),
-- 	('probabilites-edrfxvby', 'Probabilités › Probabilités conditionnelles › tableaux croisés'),
-- 	('probabilites-ejzaaasc', 'Probabilités › Probabilités conditionnelles › tableaux croisés'),
-- 	('probabilites-ejzaaasc', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-haxzkcgd', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-n97v4zqg', 'Probabilités › Probabilités conditionnelles › arbres pondérés'),
-- 	('probabilites-nr3xtjza', 'Probabilités › Probabilités conditionnelles › indépendance'),
-- 	('probabilites-qfpjseuc', 'Probabilités › Probabilités conditionnelles › indépendance'),
-- 	('probabilites-trnxbxuz', 'Statistiques › Échantillonnage › simulation'),
-- 	('probabilites-trnxbxuz', 'Intégration › Intégrale et aire › aire algébrique'),
-- 	('probabilites-z39wwetb', 'Probabilités › Probabilités conditionnelles › tableaux croisés'),
-- 	('probabilites-zemf53fp', 'Probabilités › Probabilités conditionnelles › probabilités totales'),
-- 	('probabilites-zemf53fp', 'Probabilités › Variables aléatoires › loi d''une variable aléatoire'),
-- 	('variables-aleatoires-25v7urmm', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-4yee3scz', 'Probabilités › Variables aléatoires › loi d''une variable aléatoire'),
-- 	('variables-aleatoires-63dxsqwh', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-85peyr4q', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-ahtn9c2s', 'Algorithmique › Listes › parcourir une liste'),
-- 	('variables-aleatoires-ahtn9c2s', 'Statistiques › Représenter des données › effectifs et fréquences'),
-- 	('variables-aleatoires-auz4hggm', 'Probabilités › Variables aléatoires › loi d''une variable aléatoire'),
-- 	('variables-aleatoires-b8ykh8r4', 'Statistiques › Échantillonnage › fluctuation'),
-- 	('variables-aleatoires-b8ykh8r4', 'Statistiques › Échantillonnage › simulation'),
-- 	('variables-aleatoires-denzckaz', 'Probabilités › Variables aléatoires › variance et écart-type'),
-- 	('variables-aleatoires-jfs94spf', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-qjwvsfvs', 'Probabilités › Variables aléatoires › variance et écart-type'),
-- 	('variables-aleatoires-qjwvsfvs', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-spt436dt', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-spt436dt', 'Statistiques › Échantillonnage › simulation'),
-- 	('variables-aleatoires-sqxjsphx', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-sx8xpqwb', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-v9437c38', 'Probabilités › Variables aléatoires › loi d''une variable aléatoire'),
-- 	('variables-aleatoires-wbxd6cp3', 'Probabilités › Variables aléatoires › variance et écart-type'),
-- 	('variables-aleatoires-x6acxqch', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-xqpr2dh5', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-yejep2p6', 'Probabilités › Variables aléatoires › espérance'),
-- 	('variables-aleatoires-zkwtrutb', 'Probabilités › Variables aléatoires › espérance');
-- delete from public.exercise_curriculum_points c using public.exercises e, _rb_slugs s
--  where e.slug = s.slug and c.exercise_id = e.id;
-- delete from public.exercise_theme_links l using public.exercises e, _rb_slugs s
--  where e.slug = s.slug and l.exercise_id = e.id;
-- delete from public.exercise_classifications c using public.exercises e, _rb_slugs s
--  where e.slug = s.slug and c.exercise_id = e.id
--    and not exists (
-- 	select 1 from _rb_avant a
-- 	  join public.classification_nodes n on n.id = c.node_id
-- 	  left join public.classification_nodes p on p.id = n.parent_id
-- 	  left join public.classification_nodes g on g.id = p.parent_id
-- 	 where a.slug = s.slug and a.chemin = concat_ws(' › ', g.name, p.name, n.name));
-- update public.exercises set format = 'classic'
--  where slug = 'fonctions-trigonometriques-mz68c2hs';
-- update public.exercises e
--    set title = r.titre, source = r.source, exam_paper_id = null, exam_exercise_number = null
--   from (values
-- 	('probabilites-zemf53fp', 'EAM Juin 2026 Antilles Ex 2', 'EAM Juin 2026 Antilles')
--   ) as r(slug, titre, source)
--  where e.slug = r.slug;
-- delete from public.exam_papers p using public.source_types st, (values
-- 	(2026, 6, 'Antilles', null)
--   ) as r(annee, mois, centre, precision_sujet)
--  where st.id = p.source_type_id and st.name = 'Épreuve anticipée' and p.year = r.annee and p.month = r.mois
--    and p.centre is not distinct from r.centre and p.day is null
--    and p.variant is not distinct from r.precision_sujet
--    and not exists (select 1 from public.exercises e where e.exam_paper_id = p.id);
-- drop table _rb_slugs, _rb_avant;
-- ROLLBACK:END
-- ============================================================================

create temp table _cl_exercices (slug text primary key, points text[] not null, themes text[] not null);
insert into _cl_exercices (slug, points, themes) values
	('fonctions-trigonometriques-2d9dn5hs', '{1SPE-304,1SPE-306,1SPE-410,1SPE-307,1SPE-280,1SPE-399}', '{cercle-trigonometrique,fonctions-trigonometriques}'),
	('fonctions-trigonometriques-2vcdsmqk', '{1SPE-280,1SPE-399,1SPE-304}', '{fonctions-trigonometriques}'),
	('fonctions-trigonometriques-6e77yrut', '{1SPE-305}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-6gyt92fz', '{1SPE-409,1SPE-408}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-c3h52r2c', '{1SPE-408,1SPE-409}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-e76atxn9', '{1SPE-411,1SPE-308,1SPE-305}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-f3an6g8y', '{1SPE-409,1SPE-408}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-g3ages6n', '{1SPE-304,1SPE-410,1SPE-307,1SPE-280,1SPE-399}', '{fonctions-trigonometriques}'),
	('fonctions-trigonometriques-hgunefud', '{1SPE-410,1SPE-307,1SPE-306}', '{fonctions-trigonometriques,cercle-trigonometrique}'),
	('fonctions-trigonometriques-jqu7j7jn', '{1SPE-410,1SPE-307,1SPE-386}', '{fonctions-trigonometriques,cercle-trigonometrique}'),
	('fonctions-trigonometriques-mnnd57gm', '{1SPE-309,1SPE-305,2-227}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-mz68c2hs', '{1SPE-307,1SPE-280,1SPE-304,1SPE-305,1SPE-409,2-212}', '{cercle-trigonometrique,fonctions-trigonometriques,logique-raisonnement}'),
	('fonctions-trigonometriques-nt2f5aqs', '{1SPE-410,1SPE-306,1SPE-307}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-pek9n8md', '{1SPE-304,1SPE-305,1SPE-410,1SPE-307}', '{fonctions-trigonometriques,cercle-trigonometrique}'),
	('fonctions-trigonometriques-qgt8n4ua', '{1SPE-305,1SPE-304,1SPE-410,1SPE-307}', '{fonctions-trigonometriques}'),
	('fonctions-trigonometriques-r5td3pg5', '{1SPE-304,1SPE-306}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-s6wjgy6d', '{1SPE-307,1SPE-410}', '{cercle-trigonometrique}'),
	('fonctions-trigonometriques-u6dzgmde', '{1SPE-305,1SPE-304,1SPE-410,1SPE-307}', '{fonctions-trigonometriques}'),
	('fonctions-trigonometriques-v9xec3hm', '{1SPE-410,1SPE-307,1SPE-306}', '{fonctions-trigonometriques,cercle-trigonometrique}'),
	('fonctions-trigonometriques-x5t5v4r3', '{1SPE-307,1SPE-305}', '{cercle-trigonometrique}'),
	('geometrie-455y3qdw', '{1SPE-415,1SPE-313,1SPE-386}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-5jg5hvsk', '{1SPE-310,1SPE-321}', '{geometrie-plane,geometrie-sans-coordonnees}'),
	('geometrie-6e6d25bk', '{1SPE-315,1SPE-416,1SPE-318,1SPE-312,1SPE-319,1SPE-436}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-configurations,geometrie-mesures}'),
	('geometrie-6ea5bvpn', '{1SPE-323,1SPE-317,1SPE-310,1SPE-333,1SPE-419}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-6kr4dr7c', '{1SPE-310}', '{geometrie-plane,geometrie-sans-coordonnees}'),
	('geometrie-76ujm5u5', '{1SPE-412,1SPE-319}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-8dq729x9', '{1SPE-313,1SPE-414,1SPE-319,2-294}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-mesures}'),
	('geometrie-e58m48sh', '{1SPE-313,1SPE-415,1SPE-318,2-267}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-ees2ynuj', '{1SPE-316,1SPE-319,1SPE-320}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-fy96vsy5', '{1SPE-313,2-294}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-gfnsqaag', '{1SPE-315,1SPE-416,1SPE-321,1SPE-319}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-hehuuubx', '{1SPE-310,1SPE-321}', '{geometrie-plane,geometrie-sans-coordonnees}'),
	('geometrie-mapyv8pa', '{1SPE-316,1SPE-320,1SPE-319}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-n96wjgmw', '{1SPE-316,1SPE-320,1SPE-319,3-061}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-p3uccqkv', '{1SPE-310,1SPE-317,1SPE-312}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-pwpa7tyv', '{1SPE-318,1SPE-415,1SPE-313,2-294}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-rvgmtge3', '{1SPE-317,1SPE-312,1SPE-319,1SPE-320}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-s69z48na', '{1SPE-331,1SPE-328,1SPE-318}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-mesures}'),
	('geometrie-sap4d8ak', '{1SPE-310}', '{geometrie-plane,geometrie-sans-coordonnees}'),
	('geometrie-skg56gtg', '{1SPE-317,1SPE-312}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-configurations}'),
	('geometrie-srfedqma', '{1SPE-310,1SPE-313,1SPE-318,1SPE-319,1SPE-316,1SPE-315,1SPE-317}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations,geometrie-mesures}'),
	('geometrie-uw3a3h54', '{1SPE-322,1SPE-316,1SPE-312,1SPE-319,1SPE-320}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-wezymz5c', '{1SPE-325,1SPE-318,1SPE-312,2-319}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-xcdryvwy', '{1SPE-412,1SPE-321,1SPE-319}', '{geometrie-plane,geometrie-sans-coordonnees}'),
	('geometrie-xu82tjgu', '{1SPE-415,1SPE-311,1SPE-318,1SPE-436}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-yffs4rwy', '{1SPE-412,1SPE-312,1SPE-313,1SPE-414}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-zh5qgpeh', '{1SPE-318,1SPE-436}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-configurations}'),
	('geometrie-zk4ww9tb', '{1SPE-312,1SPE-413,1SPE-315,1SPE-416,1SPE-319}', '{geometrie-plane,geometrie-sans-coordonnees,geometrie-mesures}'),
	('geometrie-reperee-3v25kajr', '{1SPE-331,1SPE-328,1SPE-330,1SPE-327,2-319,2-301}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-mesures}'),
	('geometrie-reperee-5ffte3z4', '{1SPE-327,1SPE-417,1SPE-415,2-443}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-reperee-8ncpwnxf', '{1SPE-335,1SPE-420,1SPE-418,1SPE-419}', '{geometrie-plane,geometrie-avec-coordonnees,second-degre}'),
	('geometrie-reperee-arnbhak3', '{1SPE-331,1SPE-328,1SPE-330,1SPE-437,2-440,2-301}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-mesures}'),
	('geometrie-reperee-epby2mz6', '{1SPE-333,1SPE-419}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-reperee-jkxmctvr', '{1SPE-330,1SPE-327,1SPE-437,2-319,1SPE-318}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-reperee-mp8rcu2r', '{1SPE-332,1SPE-418,1SPE-335}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-reperee-nbkkyzzt', '{1SPE-331,1SPE-330,1SPE-437,2-319,2-302,2-301}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-transformations,geometrie-mesures,optimisation}'),
	('geometrie-reperee-p5gpfq3k', '{1SPE-332,1SPE-418,1SPE-330,1SPE-437,2-302}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-reperee-q4r7g36x', '{1SPE-419,1SPE-333,1SPE-330,2-318}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-reperee-qhfs42nz', '{1SPE-327,1SPE-417,1SPE-330,1SPE-331,1SPE-332,1SPE-335}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-mesures}'),
	('geometrie-reperee-su3rjh2c', '{1SPE-335,1SPE-420,1SPE-332,1SPE-246,1SPE-247}', '{geometrie-plane,geometrie-avec-coordonnees,second-degre}'),
	('geometrie-reperee-vcq34xn3', '{1SPE-330,1SPE-327,1SPE-332,2-302}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-reperee-w3ked5zz', '{1SPE-323,1SPE-333,1SPE-419,1SPE-335,1SPE-415}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations}'),
	('geometrie-reperee-wuxnkkv6', '{1SPE-332,1SPE-418,1SPE-335}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-reperee-wxbnzebr', '{1SPE-330,1SPE-417}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-reperee-z646srhf', '{1SPE-417,1SPE-330,1SPE-415,2-318}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('geometrie-reperee-zcnsskrt', '{1SPE-334,1SPE-328,1SPE-420,1SPE-247,1SPE-384}', '{geometrie-plane,geometrie-avec-coordonnees,geometrie-configurations,second-degre}'),
	('kqzh9gve', '{1SPE-284,1SPE-247,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-5bxcedj4', '{1SPE-252,1SPE-246,1SPE-254,1SPE-247,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-6ahh4947', '{1SPE-284,1SPE-283,1SPE-396,1SPE-274,2-273}', '{derivation,optimisation}'),
	('optimisation-82cmvnsg', '{1SPE-252,1SPE-384,1SPE-247,2-281,1TECHNO-061,1TECHNO-123,1TECHNO-124,1GEN-024,1GEN-052,1GEN-053}', '{second-degre}'),
	('optimisation-a9mj6a7j', '{1SPE-247,1SPE-386,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-agbrxb7a', '{1SPE-247,1SPE-386}', '{second-degre,optimisation}'),
	('optimisation-dhzpq4cc', '{1SPE-247,1SPE-386,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-fct9g4bd', '{1SPE-246,1SPE-247,1SPE-254,1SPE-250,1SPE-284}', '{second-degre,optimisation}'),
	('optimisation-gah5skzn', '{1SPE-386,1SPE-250}', '{second-degre,equations-inequations}'),
	('optimisation-gj85n6au', '{1SPE-246,1SPE-247,1SPE-386}', '{second-degre,optimisation}'),
	('optimisation-j8zmhxzk', '{1SPE-284,1SPE-247,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-n9de4ech', '{1SPE-247,1SPE-386,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-p8nygyvs', '{1SPE-284,1SPE-247,1SPE-386,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-rgv6dpsp', '{1SPE-250,1SPE-386}', '{second-degre,equations-inequations}'),
	('optimisation-sd72zuez', '{1SPE-284,1SPE-247,1SPE-250}', '{second-degre,optimisation}'),
	('optimisation-zt9q7f2y', '{1SPE-284,1SPE-247,1SPE-384,1SPE-251,1TECHNO-058,1TECHNO-062,1TECHNO-066,1TECHNO-124,1TECHNO-126,1GEN-023,1GEN-025,1GEN-027,1GEN-053,1GEN-055}', '{second-degre,optimisation}'),
	('probabilites-2kvbb7hh', '{1SPE-346,1SPE-342,1SPE-343,1SPE-426}', '{probabilites-conditionnelles}'),
	('probabilites-495xdqcm', '{1SPE-340,1SPE-424,1SPE-338,1SPE-342,2-393,2-397,1TECHNO-092,1TECHNO-094,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-5kbhwznb', '{1SPE-340,1SPE-337,1SPE-421,2-393,2-399,1TECHNO-090,1TECHNO-092}', '{probabilites-conditionnelles}'),
	('probabilites-5krfwba4', '{1SPE-340,1SPE-337,2-393,2-395,2-397,2-400,1TECHNO-090,1TECHNO-092}', '{probabilites-conditionnelles}'),
	('probabilites-753ncehh', '{1SPE-339,1SPE-343,1SPE-426,1TECHNO-093,1TECHNO-094,1TECHNO-135,1GEN-010,1GEN-011,1GEN-046}', '{probabilites-conditionnelles}'),
	('probabilites-987eb535', '{1SPE-421,1SPE-340,1SPE-336,1SPE-341,1SPE-424,2-390,3-033,1TECHNO-089,1TECHNO-090,1TECHNO-091,1TECHNO-092,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-98rjkcdw', '{1SPE-338,1SPE-342,1SPE-425,1SPE-423,2-500}', '{probabilites-conditionnelles}'),
	('probabilites-aj2zbf4w', '{1SPE-340,1SPE-337,2-393,2-397,2-400,1TECHNO-090,1TECHNO-092}', '{probabilites-conditionnelles}'),
	('probabilites-ba6z5haz', '{1SPE-340,1SPE-424,1SPE-339,1SPE-343,1SPE-426,2-393,2-396,2-397,1TECHNO-092,1TECHNO-094,1TECHNO-134,1TECHNO-135}', '{probabilites-conditionnelles}'),
	('probabilites-ckqqywvf', '{1SPE-340,1SPE-339,1SPE-343,1SPE-426,2-393,2-397,2-400,1TECHNO-092,1TECHNO-094,1TECHNO-135}', '{probabilites-conditionnelles}'),
	('probabilites-d8e738md', '{1SPE-340,1SPE-424,2-393,2-395,2-397,1TECHNO-092,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-dqw6eh9e', '{1SPE-339,1SPE-426,1TECHNO-093,1TECHNO-135,1GEN-010,1GEN-046}', '{probabilites-conditionnelles}'),
	('probabilites-e9w8gnwk', '{1SPE-421,1SPE-340,1SPE-336,1SPE-341,1SPE-424,2-390,3-033,1TECHNO-089,1TECHNO-090,1TECHNO-091,1TECHNO-092,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-edrfxvby', '{2-396,2-395,2-488,2-386,2-500,3-033}', '{probabilites-conditionnelles}'),
	('probabilites-ejzaaasc', '{1SPE-340,2-393,2-394,2-396,2-397,1TECHNO-092}', '{probabilites-conditionnelles}'),
	('probabilites-fsbt6tgr', '{1SPE-340,1SPE-424,2-393,2-395,2-397,1TECHNO-092,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-haxzkcgd', '{1SPE-340,2-397,2-400,1TECHNO-092}', '{probabilites-conditionnelles}'),
	('probabilites-n97v4zqg', '{2-393,2-391,2-398,2-399,2-395}', '{probabilites-conditionnelles}'),
	('probabilites-nr3xtjza', '{1SPE-338,1SPE-425,1SPE-424,1SPE-339,1SPE-426,2-500,1TECHNO-093,1TECHNO-134,1TECHNO-135,1GEN-010,1GEN-046,1GEN-047}', '{probabilites-conditionnelles,probabilites-simples}'),
	('probabilites-qfpjseuc', '{1SPE-336,1SPE-424,1SPE-341,1SPE-340,2-396,3-033,1TECHNO-089,1TECHNO-091,1TECHNO-092,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-trnxbxuz', '{1SPE-344,1SPE-427,2-234,2-392}', '{echantillonnage}'),
	('probabilites-z39wwetb', '{1SPE-424,1SPE-340,1SPE-337,2-395,2-396,2-488,1TECHNO-090,1TECHNO-092,1TECHNO-134}', '{probabilites-conditionnelles}'),
	('probabilites-zemf53fp', '{1SPE-340,1SPE-355,1SPE-356,2-393,2-395,2-397,1TECHNO-092,1TECHNO-095,1TECHNO-099,1TECHNO-138}', '{probabilites-conditionnelles,variables-aleatoires}'),
	('variables-aleatoires-25v7urmm', '{1SPE-355,1SPE-428,1SPE-430,1SPE-356,1SPE-351,1SPE-358}', '{variables-aleatoires}'),
	('variables-aleatoires-46vny39j', '{1SPE-356,1SPE-357,1SPE-350,1SPE-352}', '{variables-aleatoires}'),
	('variables-aleatoires-4yee3scz', '{1SPE-354,1SPE-355,1SPE-428,2-393,2-400,1TECHNO-095,1TECHNO-137}', '{variables-aleatoires,probabilites-conditionnelles}'),
	('variables-aleatoires-63dxsqwh', '{1SPE-355,1SPE-356,1SPE-358,1TECHNO-095,1TECHNO-099,1TECHNO-138}', '{variables-aleatoires}'),
	('variables-aleatoires-6pnafv3g', '{1SPE-351,1SPE-356,1SPE-358}', '{variables-aleatoires}'),
	('variables-aleatoires-6zstmr2c', '{2-386,2-395,2-498,2-500,3-033}', '{probabilites-simples}'),
	('variables-aleatoires-7a9mhzaz', '{1SPE-348,1SPE-355,1TECHNO-095}', '{variables-aleatoires}'),
	('variables-aleatoires-85peyr4q', '{1SPE-356,1SPE-349,1SPE-355,1SPE-358,1TECHNO-095,1TECHNO-096,1TECHNO-099,1TECHNO-137,1TECHNO-138}', '{variables-aleatoires}'),
	('variables-aleatoires-979c94y7', '{1SPE-355,1SPE-356,1SPE-428,1TECHNO-095,1TECHNO-099,1TECHNO-137}', '{variables-aleatoires}'),
	('variables-aleatoires-ahtn9c2s', '{1SPE-360,1SPE-359,1SPE-210,1SPE-355,1SPE-356}', '{variables-aleatoires}'),
	('variables-aleatoires-auz4hggm', '{1SPE-355,1SPE-354,1SPE-347,1SPE-428,1TECHNO-095,1TECHNO-137}', '{variables-aleatoires}'),
	('variables-aleatoires-b8ykh8r4', '{1SPE-365,1SPE-364,1SPE-363,1SPE-362,1SPE-356,1SPE-357,1SPE-352}', '{echantillonnage,variables-aleatoires}'),
	('variables-aleatoires-denzckaz', '{1SPE-357,1SPE-352,1SPE-355,1SPE-356,1SPE-358}', '{variables-aleatoires}'),
	('variables-aleatoires-g4ep3bsr', '{1SPE-428,1SPE-429,1SPE-430,1TECHNO-098,1TECHNO-137}', '{variables-aleatoires}'),
	('variables-aleatoires-jfs94spf', '{1SPE-355,1SPE-356,1SPE-351,1SPE-358,1SPE-357,1SPE-352}', '{variables-aleatoires}'),
	('variables-aleatoires-qjwvsfvs', '{1SPE-359,1SPE-431,1SPE-357,1SPE-352}', '{variables-aleatoires}'),
	('variables-aleatoires-rupju366', '{2-498,2-500,3-033}', '{probabilites-simples}'),
	('variables-aleatoires-spt436dt', '{1SPE-362,1SPE-363,1SPE-364,1SPE-355,1SPE-356}', '{echantillonnage,variables-aleatoires}'),
	('variables-aleatoires-sqxjsphx', '{1SPE-351,1SPE-356,1SPE-355,1SPE-357,1SPE-352}', '{variables-aleatoires}'),
	('variables-aleatoires-sx8xpqwb', '{1SPE-354,1SPE-355,1SPE-428,1SPE-356,1SPE-358,1SPE-351}', '{variables-aleatoires}'),
	('variables-aleatoires-v3hvmb7t', '{2-498,2-500,3-033}', '{probabilites-simples}'),
	('variables-aleatoires-v9437c38', '{1SPE-353,1SPE-429,1SPE-430,1SPE-428,1TECHNO-098,1TECHNO-137}', '{variables-aleatoires}'),
	('variables-aleatoires-vvwrec7g', '{1SPE-356,1SPE-351,1SPE-358,1SPE-357,1SPE-430}', '{variables-aleatoires}'),
	('variables-aleatoires-wbxd6cp3', '{1SPE-357,1SPE-350,1SPE-352,1SPE-356,1SPE-361}', '{variables-aleatoires}'),
	('variables-aleatoires-x6acxqch', '{1SPE-354,1SPE-355,1SPE-356,1SPE-351,1SPE-358,1SPE-340,2-393}', '{variables-aleatoires,probabilites-conditionnelles}'),
	('variables-aleatoires-xqpr2dh5', '{1SPE-355,1SPE-354,1SPE-430,1SPE-356,1SPE-351,1SPE-358}', '{variables-aleatoires}'),
	('variables-aleatoires-y5h43ze2', '{1SPE-355,1SPE-356,1SPE-351,1SPE-358,1SPE-357,1SPE-352}', '{variables-aleatoires}'),
	('variables-aleatoires-yejep2p6', '{1SPE-361,1SPE-356,1SPE-351,1SPE-357}', '{variables-aleatoires,second-degre}'),
	('variables-aleatoires-zkwtrutb', '{1SPE-355,1SPE-356,1SPE-358,1SPE-351}', '{variables-aleatoires}');

create temp table _cl_annales (
	slug text primary key, titre text not null, titre_avant text not null, source_avant text not null,
	annee smallint not null, mois smallint not null, centre text, variante text, numero smallint not null
);
insert into _cl_annales (slug, titre, titre_avant, source_avant, annee, mois, centre, variante, numero) values
	('probabilites-zemf53fp', 'Jeunes et abonnés au cinéma', 'EAM Juin 2026 Antilles Ex 2', 'EAM Juin 2026 Antilles', 2026, 6, 'Antilles', null, 2);

-- ---- 1. Gardes -------------------------------------------------------------
do $garde$
declare v_liste text;
begin
	select string_agg(c.code, ', ') into v_liste
	  from (select distinct unnest(points) as code from _cl_exercices) c
	 where not exists (
		select 1 from public.curriculum_points p
		 where p.code = c.code and p.archived_at is null and p.node_id is not null);
	if v_liste is not null then
		raise exception 'points introuvables, archives ou sans noeud : %', v_liste;
	end if;

	select string_agg(t.cle, ', ') into v_liste
	  from (select distinct unnest(themes) as cle from _cl_exercices) t
	 where not exists (select 1 from public.exercise_themes x where x.key = t.cle and x.archived_at is null);
	if v_liste is not null then
		raise exception 'themes introuvables ou archives : %', v_liste;
	end if;

	select string_agg(e.slug, ', ') into v_liste
	  from _cl_exercices c join public.exercises e on e.slug = c.slug
	 where exists (select 1 from public.exercise_curriculum_points p where p.exercise_id = e.id)
	    or exists (select 1 from public.exercise_theme_links l where l.exercise_id = e.id);
	if v_liste is not null then
		raise exception 'exercices deja classes depuis le releve : %', v_liste;
	end if;

	select string_agg(slug, ', ') into v_liste from public.exercises
	 where slug = 'fonctions-trigonometriques-mz68c2hs'
	   and format <> 'classic';
	if v_liste is not null then
		raise exception 'formats changes a la main depuis le releve : %', v_liste;
	end if;

	select string_agg(e.slug, ', ') into v_liste
	  from _cl_annales a join public.exercises e on e.slug = a.slug
	 where e.title is distinct from a.titre_avant or e.source is distinct from a.source_avant
	    or e.exam_paper_id is not null;
	if v_liste is not null then
		raise exception 'annales retouchees depuis le releve : %', v_liste;
	end if;
end $garde$;

-- ---- 2. Nœuds manquants, puis points et thèmes -----------------------------
with voulus as (
	select e.id as exercise_id, p.node_id, min(u.rang) as rang
	  from _cl_exercices c
	  join public.exercises e on e.slug = c.slug
	 cross join lateral unnest(c.points) with ordinality as u(code, rang)
	  join public.curriculum_points p on p.code = u.code
	 group by e.id, p.node_id
), poses as (
	select exercise_id, node_id from public.exercise_classifications
	union
	select exercise_id, node_id from voulus
), manquants as (
	-- Un nœud déjà posé, ou une notion dont une sous-notion est (ou sera) posée, ne s'ajoute pas.
	select v.* from voulus v
	 where not exists (
		select 1 from public.exercise_classifications c
		 where c.exercise_id = v.exercise_id and c.node_id = v.node_id)
	   and not exists (
		select 1 from poses x join public.classification_nodes n on n.id = x.node_id
		 where x.exercise_id = v.exercise_id and n.parent_id = v.node_id)
), avant as (
	select exercise_id, max(position) as derniere, bool_or(is_primary) as principal
	  from public.exercise_classifications group by exercise_id
), ranges as (
	select m.*, row_number() over (partition by m.exercise_id order by m.rang) as n from manquants m
)
insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
select r.exercise_id, r.node_id, r.n = 1 and not coalesce(a.principal, false), coalesce(a.derniere, -1) + r.n
  from ranges r left join avant a on a.exercise_id = r.exercise_id;

insert into public.exercise_curriculum_points (exercise_id, point_id)
select e.id, p.id
  from _cl_exercices c
  join public.exercises e on e.slug = c.slug
  join public.curriculum_points p on p.code = any (c.points);

insert into public.exercise_theme_links (exercise_id, theme_id)
select e.id, t.id
  from _cl_exercices c
  join public.exercises e on e.slug = c.slug
  join public.exercise_themes t on t.key = any (c.themes);

-- ---- 3. Format -------------------------------------------------------------
update public.exercises set format = 'true_false'
 where slug = 'fonctions-trigonometriques-mz68c2hs';

-- ---- 4. Annales : sujets, titres -------------------------------------------
insert into public.exam_papers (source_type_id, year, month, centre, variant)
select distinct st.id, a.annee, a.mois, a.centre, a.variante
  from _cl_annales a
  join public.exercises e on e.slug = a.slug
  join public.source_types st on st.name = 'Épreuve anticipée'
on conflict do nothing;

-- Le texte de `source` est écrit par le trigger `exercises_exam_source`.
update public.exercises e
   set title = a.titre, exam_paper_id = p.id, exam_exercise_number = a.numero
  from _cl_annales a
  join public.source_types st on st.name = 'Épreuve anticipée'
  join public.exam_papers p on p.source_type_id = st.id
   and p.year = a.annee and p.month = a.mois and p.day is null
   and lower(coalesce(p.centre, '')) = lower(coalesce(a.centre, ''))
   and p.variant is not distinct from a.variante
 where e.slug = a.slug;

-- ---- 5. Vérifications ------------------------------------------------------
do $check$
declare v_liste text;
begin
	select string_agg(e.slug, ', ') into v_liste
	  from _cl_exercices c join public.exercises e on e.slug = c.slug
	  join public.exercise_levels l on l.exercise_id = e.id
	 where cardinality(l.computed_grades) = 0 or l.basis is distinct from 'points'
	    or (select count(*) from public.exercise_curriculum_points p where p.exercise_id = e.id)
	       <> cardinality(c.points)
	    or (select count(*) from public.exercise_theme_links t where t.exercise_id = e.id)
	       <> cardinality(c.themes);
	if v_liste is not null then
		raise exception 'classement incomplet : %', v_liste;
	end if;

	select string_agg(e.slug, ', ') into v_liste
	  from _cl_annales a join public.exercises e on e.slug = a.slug
	 where e.exam_paper_id is null;
	if v_liste is not null then
		raise exception 'annales sans leur sujet : %', v_liste;
	end if;
end $check$;

drop table _cl_annales;
drop table _cl_exercices;
