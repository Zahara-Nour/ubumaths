-- ============================================================================
-- Classement de 161 exercices de 1re spé (ADR 0058, annales-bac, PR 7, lot 7c, première moitié)
-- ============================================================================
--
-- Même méthode que les lots 7a (`20261223065731`) et 7b (`20261223091032`) : pose, par exercice
-- (désigné par son `slug`), ses points du programme, ses thèmes et les nœuds de l'arbre qui lui
-- manquent ; le format « Vrai ou faux » de cinq exercices et « QCM » de quatre ; le titre et le
-- sujet de deux annales de l'épreuve anticipée. Sujets couverts : calcul, second degré, dérivation,
-- exponentielle, fonctions, suites, automatismes. La seconde moitié (géométrie, trigonométrie,
-- optimisation, probabilités, variables aléatoires) suit dans une autre migration.
--
-- Points de tous les programmes de 1re qui couvrent tout l'exercice : 1re spé, et parfois 1re
-- technologique ou 1re générale. Un exercice dont tout le contenu se voit en 2nde ne reçoit que des
-- points de 2nde ou de collège : son niveau calculé devient 2nde (9 exercices).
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
-- Prouvée par tests/integration/exercices-classement-premiere-1.test.ts.
--
-- Rollback (tout le bloc d'un seul envoi, entre `begin;` et `commit;`) : retire TOUS les points et
-- thèmes de ces exercices et les nœuds absents du relevé, y compris ceux ajoutés depuis à la main.
-- Tardif : comparer d'abord les nœuds actuels à la liste (un nœud renommé n'y serait plus reconnu).
-- Il remet aussi format, titre et source d'avant, même retouchés depuis (`updated_at` n'est pas rendu).
-- Après `db:migrate` : compter 161 exercices avec points ET thèmes (un `slug` absent passe en silence).
-- ROLLBACK:BEGIN
-- create temp table _rb_slugs as select unnest(array[
-- 	'calcul-e64dqtj8', 'calcul-2hk6cbfu', 'calcul-vdj6t6md', 'calcul-te7brb9g', 'calcul-t8s7njqw',
-- 	'calcul-qfkxvhr7', 'calcul-jjccg6pw', 'calcul-z2guvu3d', 'calcul-hum6gbqv', 'calcul-sd62b6v6',
-- 	'calcul-dfg4nhdj', 'calcul-zkzczv9q', 'calcul-b572a694', 'b9kxfw6a', 'calcul-xw7a5rf5',
-- 	'calcul-fane3ga6', 'calcul-vyjt4g2r', 'calcul-mrhtvpfn', 'calcul-9kjdde53', 'calcul-f4hwecak',
-- 	'calcul-venxwrrx', 'calcul-sd8mcbdc', 'calcul-nps43faj', 'calcul-sc6eg4w2', 'calcul-nr7ga92g',
-- 	'calcul-esyawq5b', 'calcul-x2jr6gkm', 'calcul-gtu2by8h', 'calcul-xh8ubnq3', 'calcul-89tducv8',
-- 	'calcul-pg6933qm', 'calcul-ps5rx5nw', 'calcul-78nkyjaf', 'calcul-fun84s4n', 'calcul-erbmqs6r',
-- 	'calcul-x8rqr6u2', 'calcul-e6sm47db', 'calcul-usmurgdr', '6mj7h7hh', 'calcul-4d3p8usn',
-- 	'calcul-bft274su', 'calcul-jhbc6nhc', 'calcul-2hscaakt', 'calcul-my6ds9cg', 'calcul-bv3btjb3',
-- 	'equations-2ebx2uxp', 'inequations-89t6m48c', 'nombres-jnedqj4z', 'second-degre-x62ewkem', 'second-degre-de25zaxc',
-- 	'second-degre-3qwzd4pb', 'second-degre-6qasqc89', 'second-degre-b3jwq5qf', 'second-degre-fsnhdbnt', 'second-degre-8wgbt2vu',
-- 	'second-degre-67uwf4mh', 'second-degre-n7ug5vcx', 'second-degre-5b545thv', 'second-degre-e2rxv64y', 'second-degre-krg99hbd',
-- 	'second-degre-w22z5yja', 'second-degre-stmf2hmg', 'derivation-hxb3tkwk', 'derivation-8v9gvt5d', 'derivation-42fday66',
-- 	'derivation-e2nbh5je', 'derivation-m6ssu73x', 'derivation-m5uc9aga', 'derivation-kw83neef', 'derivation-w83qfyya',
-- 	'derivation-8mgnjhm7', 'derivation-mh8uy3qb', 'derivation-rckkhmj6', 'derivation-uny2c6zf', 'derivation-9wzkjdxa',
-- 	'derivation-dq2yadkv', 'derivation-2j86srpb', 'derivation-ue4xnxng', 'derivation-7hqnwpmb', 'derivation-fzngpx83',
-- 	'derivation-aahjquvh', 'derivation-55ppwep7', 'derivation-h6s5ud8e', 'fonction-exponentielle-xa2y9bz3', 'fonction-exponentielle-vbqtggtk',
-- 	'fonction-exponentielle-4xrrus3k', 'fonction-exponentielle-hswbfb8c', 'fonction-exponentielle-nrgxwav3', 'fonction-exponentielle-3jfmnkhb', 'fonction-exponentielle-6w437p5q',
-- 	'fonction-exponentielle-vzfsg8ue', 'fonction-exponentielle-fdba3uft', 'fonction-exponentielle-5admxs2n', 'fonction-exponentielle-ekewwgty', 'fonction-exponentielle-vjqrbntf',
-- 	'fonction-exponentielle-pr2ha97s', 'fonction-exponentielle-vzfx65hu', 'fonction-exponentielle-pmd2mdhd', 'fonction-exponentielle-93x65ada', 'fonction-exponentielle-xesn4att',
-- 	'fonction-exponentielle-bksqknqk', 'fonction-exponentielle-rj4p8gdf', 'fonction-exponentielle-h8dzt7ta', 'fonction-exponentielle-7w3wa3bm', 'fonction-exponentielle-sxyym64m',
-- 	'fonction-exponentielle-3mvcm6p2', 'fonction-exponentielle-qvrxe9en', 'fonctions-a5qwdsj9', 'fonctions-yxv7w7jx', 'fonctions-4demmyu7',
-- 	'mqn7cs87', 'fonctions-s3xf9u6c', 'fonctions-3rfm2ujx', 'fonctions-2hz4w555', 'suites-yq4mgpv7',
-- 	'suites-mpmecdf5', 'suites-39weyew4', 'suites-9z2cvjv7', 'suites-hjhk692s', 'suites-jm7uypx8',
-- 	'suites-stjrxpea', 'suites-b7c3hfjz', 'suites-wqp9abzy', 'suites-myxd6jgv', 'suites-rdtddc5n',
-- 	'suites-p4he8tga', 'suites-npye435m', 'suites-5ge3ydtc', 'suites-nytdf7e6', 'suites-b33kvzvw',
-- 	'suites-7ugxq7vu', 'suites-d7gcpbqh', 'suites-7p4uj934', 'suites-xefcx3sd', 'suites-yjdyq2nd',
-- 	'suites-ux48u7jq', 'suites-58cmgxkk', 'suites-v9u3rjth', 'suites-hgxprm3e', 'suites-nxctwwap',
-- 	'suites-kz694z5d', 'suites-wkrsy8mp', 'suites-yxrqbm2n', 'suites-wrtd2gur', 'suites-jr3c46tn',
-- 	'suites-eg8metp3', 'suites-4bkavrwv', 'suites-eyu2dsaq', 'suites-2bebbc45', 'automatismes-s4rwf63r',
-- 	'automatismes-9zmmfu5k', 'automatismes-jvp545qa', 'automatismes-nwfnxvtb', 'automatismes-sk57aat6', 'automatismes-rz7ekahk',
-- 	'automatismes-3w6tqrg8', 'automatismes-6k2dvj33', 'automatismes-b7np3vpf', 'automatismes-5yxxt7r5', 'automatismes-6zgdcjw7',
-- 	'automatismes-28fwsamw'
-- ]) as slug;
-- create temp table _rb_avant (slug text, chemin text);
-- insert into _rb_avant (slug, chemin) values
-- 	('calcul-e64dqtj8', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-2hk6cbfu', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-vdj6t6md', 'Algèbre › Équations : second degré › discriminant'),
-- 	('calcul-te7brb9g', 'Fonctions › Second degré › racines'),
-- 	('calcul-t8s7njqw', 'Fonctions › Second degré › formes'),
-- 	('calcul-qfkxvhr7', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-jjccg6pw', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-jjccg6pw', 'Fonctions › Dérivation › nombre dérivé'),
-- 	('calcul-z2guvu3d', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-hum6gbqv', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-sd62b6v6', 'Algèbre › Calcul littéral › réduction'),
-- 	('calcul-sd62b6v6', 'Fonctions › Dérivation › opérations sur les dérivées'),
-- 	('calcul-dfg4nhdj', 'Algèbre › Calcul littéral › réduction'),
-- 	('calcul-dfg4nhdj', 'Fonctions › Dérivation › opérations sur les dérivées'),
-- 	('calcul-zkzczv9q', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-b572a694', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('b9kxfw6a', 'Fonctions › Dérivation › variations et extremums'),
-- 	('calcul-xw7a5rf5', 'Fonctions › Dérivation › variations et extremums'),
-- 	('calcul-fane3ga6', 'Fonctions › Dérivation › variations et extremums'),
-- 	('calcul-vyjt4g2r', 'Algèbre › Calcul littéral › factorisation'),
-- 	('calcul-vyjt4g2r', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-mrhtvpfn', 'Algèbre › Calcul littéral › factorisation'),
-- 	('calcul-mrhtvpfn', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-9kjdde53', 'Algèbre › Calcul littéral › identités remarquables'),
-- 	('calcul-f4hwecak', 'Algèbre › Équations : produit et quotient › x² = a'),
-- 	('calcul-venxwrrx', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('calcul-sd8mcbdc', 'Algèbre › Calcul littéral › factorisation'),
-- 	('calcul-sd8mcbdc', 'Algèbre › Calcul littéral › identités remarquables'),
-- 	('calcul-nps43faj', 'Fonctions › Second degré › formes'),
-- 	('calcul-sc6eg4w2', 'Fonctions › Second degré › formes'),
-- 	('calcul-nr7ga92g', 'Fonctions › Second degré › formes'),
-- 	('calcul-esyawq5b', 'Fonctions › Second degré › formes'),
-- 	('calcul-x2jr6gkm', 'Fonctions › Second degré › formes'),
-- 	('calcul-x2jr6gkm', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('calcul-gtu2by8h', 'Fonctions › Second degré › formes'),
-- 	('calcul-gtu2by8h', 'Fonctions › Second degré › signe'),
-- 	('calcul-xh8ubnq3', 'Algèbre › Inéquations : second degré'),
-- 	('calcul-89tducv8', 'Algèbre › Inéquations : second degré'),
-- 	('calcul-pg6933qm', 'Fonctions › Dérivation › nombre dérivé'),
-- 	('calcul-pg6933qm', 'Fonctions › Dérivation › tangente'),
-- 	('calcul-ps5rx5nw', 'Fonctions › Dérivation › nombre dérivé'),
-- 	('calcul-ps5rx5nw', 'Fonctions › Dérivation › tangente'),
-- 	('calcul-78nkyjaf', 'Fonctions › Second degré › racines'),
-- 	('calcul-fun84s4n', 'Algèbre › Équations : second degré › discriminant'),
-- 	('calcul-erbmqs6r', 'Fonctions › Second degré › signe'),
-- 	('calcul-x8rqr6u2', 'Fonctions › Second degré › signe'),
-- 	('calcul-e6sm47db', 'Fonctions › Second degré › formes'),
-- 	('calcul-e6sm47db', 'Fonctions › Second degré › parabole'),
-- 	('calcul-usmurgdr', 'Fonctions › Second degré › formes'),
-- 	('calcul-usmurgdr', 'Fonctions › Second degré › parabole'),
-- 	('6mj7h7hh', 'Fonctions › Second degré › formes'),
-- 	('6mj7h7hh', 'Fonctions › Second degré › parabole'),
-- 	('calcul-4d3p8usn', 'Algèbre › Inéquations : second degré'),
-- 	('calcul-4d3p8usn', 'Fonctions › Dérivation › variations et extremums'),
-- 	('calcul-bft274su', 'Nombres et calculs › Puissances : calculs'),
-- 	('calcul-jhbc6nhc', 'Algèbre › Équations : second degré › discriminant'),
-- 	('calcul-jhbc6nhc', 'Fonctions › Second degré › racines'),
-- 	('calcul-2hscaakt', 'Algèbre › Équations : second degré › discriminant'),
-- 	('calcul-2hscaakt', 'Fonctions › Second degré › racines'),
-- 	('calcul-my6ds9cg', 'Algèbre › Équations : second degré › discriminant'),
-- 	('calcul-my6ds9cg', 'Fonctions › Second degré › racines'),
-- 	('calcul-bv3btjb3', 'Algèbre › Équations : second degré › se ramener au second degré'),
-- 	('calcul-bv3btjb3', 'Géométrie › Géométrie repérée › équation de cercle'),
-- 	('equations-2ebx2uxp', 'Fonctions › Fonction exponentielle › équations et inéquations'),
-- 	('inequations-89t6m48c', 'Fonctions › Fonction exponentielle › équations et inéquations'),
-- 	('nombres-jnedqj4z', 'Fonctions › Dérivation › position relative de deux courbes'),
-- 	('nombres-jnedqj4z', 'Fonctions › Fonction exponentielle › variations'),
-- 	('second-degre-x62ewkem', 'Fonctions › Second degré'),
-- 	('second-degre-de25zaxc', 'Algèbre › Équations : second degré › discriminant'),
-- 	('second-degre-3qwzd4pb', 'Fonctions › Second degré › formes'),
-- 	('second-degre-6qasqc89', 'Fonctions › Second degré › formes'),
-- 	('second-degre-b3jwq5qf', 'Fonctions › Dérivation › position relative de deux courbes'),
-- 	('second-degre-b3jwq5qf', 'Fonctions › Second degré'),
-- 	('second-degre-fsnhdbnt', 'Fonctions › Second degré › signe'),
-- 	('second-degre-8wgbt2vu', 'Fonctions › Second degré › variations'),
-- 	('second-degre-67uwf4mh', 'Fonctions › Second degré › formes'),
-- 	('second-degre-n7ug5vcx', 'Fonctions › Second degré › formes'),
-- 	('second-degre-5b545thv', 'Fonctions › Second degré › formes'),
-- 	('second-degre-e2rxv64y', 'Algèbre › Équations : second degré'),
-- 	('second-degre-krg99hbd', 'Algèbre › Inéquations : second degré'),
-- 	('second-degre-w22z5yja', 'Fonctions › Second degré › formes'),
-- 	('second-degre-w22z5yja', 'Fonctions › Second degré › racines'),
-- 	('second-degre-stmf2hmg', 'Fonctions › Second degré'),
-- 	('derivation-hxb3tkwk', 'Fonctions › Dérivation › taux de variation'),
-- 	('derivation-hxb3tkwk', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-8v9gvt5d', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-42fday66', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-e2nbh5je', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-m6ssu73x', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-m5uc9aga', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('derivation-kw83neef', 'Fonctions › Dérivation › fonctions dérivées'),
-- 	('derivation-w83qfyya', 'Fonctions › Dérivation › fonctions composées'),
-- 	('derivation-8mgnjhm7', 'Fonctions › Dérivation › tangente'),
-- 	('derivation-mh8uy3qb', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-rckkhmj6', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-uny2c6zf', 'Fonctions › Dérivation › nombre dérivé'),
-- 	('derivation-9wzkjdxa', 'Fonctions › Dérivation › tangente'),
-- 	('derivation-dq2yadkv', 'Fonctions › Dérivation › tangente'),
-- 	('derivation-2j86srpb', 'Fonctions › Dérivation › tangente'),
-- 	('derivation-ue4xnxng', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-7hqnwpmb', 'Fonctions › Dérivation › nombre dérivé'),
-- 	('derivation-7hqnwpmb', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-fzngpx83', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-aahjquvh', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-55ppwep7', 'Fonctions › Dérivation › variations et extremums'),
-- 	('derivation-h6s5ud8e', 'Fonctions › Dérivation'),
-- 	('fonction-exponentielle-xa2y9bz3', 'Fonctions › Fonction exponentielle › dérivée'),
-- 	('fonction-exponentielle-xa2y9bz3', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonction-exponentielle-vbqtggtk', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-4xrrus3k', 'Fonctions › Dérivation › position relative de deux courbes'),
-- 	('fonction-exponentielle-4xrrus3k', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonction-exponentielle-hswbfb8c', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-nrgxwav3', 'Fonctions › Fonction exponentielle › dérivée'),
-- 	('fonction-exponentielle-3jfmnkhb', 'Fonctions › Dérivation › tangente'),
-- 	('fonction-exponentielle-3jfmnkhb', 'Fonctions › Fonction exponentielle › dérivée'),
-- 	('fonction-exponentielle-6w437p5q', 'Fonctions › Fonction exponentielle › propriétés algébriques'),
-- 	('fonction-exponentielle-vzfsg8ue', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-fdba3uft', 'Algèbre › Inéquations : produit et quotient › tableau de signes'),
-- 	('fonction-exponentielle-fdba3uft', 'Fonctions › Fonction exponentielle'),
-- 	('fonction-exponentielle-5admxs2n', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonction-exponentielle-ekewwgty', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-ekewwgty', 'Suites › Suites géométriques'),
-- 	('fonction-exponentielle-vjqrbntf', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-pr2ha97s', 'Fonctions › Fonction exponentielle › dérivée'),
-- 	('fonction-exponentielle-pr2ha97s', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonction-exponentielle-vzfx65hu', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-pmd2mdhd', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-93x65ada', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-xesn4att', 'Fonctions › Dérivation › variations et extremums'),
-- 	('fonction-exponentielle-xesn4att', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-bksqknqk', 'Fonctions › Fonction exponentielle › équations et inéquations'),
-- 	('fonction-exponentielle-rj4p8gdf', 'Fonctions › Fonction exponentielle › équations et inéquations'),
-- 	('fonction-exponentielle-h8dzt7ta', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-7w3wa3bm', 'Fonctions › Fonction exponentielle › propriétés algébriques'),
-- 	('fonction-exponentielle-sxyym64m', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-3mvcm6p2', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonction-exponentielle-qvrxe9en', 'Fonctions › Fonction exponentielle › propriétés algébriques'),
-- 	('fonctions-a5qwdsj9', 'Fonctions › Dérivation › variations et extremums'),
-- 	('fonctions-a5qwdsj9', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonctions-yxv7w7jx', 'Fonctions › Convexité › inégalités de convexité'),
-- 	('fonctions-yxv7w7jx', 'Fonctions › Fonction exponentielle › propriétés algébriques'),
-- 	('fonctions-4demmyu7', 'Fonctions › Fonction exponentielle › dérivée'),
-- 	('mqn7cs87', 'Fonctions › Fonction exponentielle › courbe'),
-- 	('mqn7cs87', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonctions-s3xf9u6c', 'Fonctions › Fonction exponentielle › courbe'),
-- 	('fonctions-3rfm2ujx', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('fonctions-3rfm2ujx', 'Fonctions › Fonction exponentielle › variations'),
-- 	('fonctions-2hz4w555', 'Fonctions › Fonction exponentielle › propriétés algébriques'),
-- 	('suites-yq4mgpv7', 'Suites › Modèles d''évolution'),
-- 	('suites-yq4mgpv7', 'Suites › Suites géométriques'),
-- 	('suites-mpmecdf5', 'Suites › Suites arithmétiques'),
-- 	('suites-39weyew4', 'Suites › Généralités sur les suites › explicite ou par récurrence'),
-- 	('suites-9z2cvjv7', 'Suites › Généralités sur les suites › explicite ou par récurrence'),
-- 	('suites-hjhk692s', 'Suites › Modèles d''évolution'),
-- 	('suites-hjhk692s', 'Suites › Suites géométriques'),
-- 	('suites-jm7uypx8', 'Suites › Modèles d''évolution'),
-- 	('suites-jm7uypx8', 'Suites › Suites arithmétiques'),
-- 	('suites-jm7uypx8', 'Suites › Suites géométriques'),
-- 	('suites-stjrxpea', 'Suites › Suites arithmético-géométriques › suite auxiliaire'),
-- 	('suites-b7c3hfjz', 'Suites › Modèles d''évolution'),
-- 	('suites-b7c3hfjz', 'Suites › Suites arithmético-géométriques › suite auxiliaire'),
-- 	('suites-wqp9abzy', 'Suites › Modèles d''évolution'),
-- 	('suites-wqp9abzy', 'Suites › Suites arithmétiques › somme des termes'),
-- 	('suites-myxd6jgv', 'Suites › Généralités sur les suites › sens de variation'),
-- 	('suites-rdtddc5n', 'Suites › Modèles d''évolution'),
-- 	('suites-rdtddc5n', 'Suites › Suites arithmétiques'),
-- 	('suites-p4he8tga', 'Fonctions › Fonction exponentielle › croissance et décroissance exponentielles'),
-- 	('suites-p4he8tga', 'Suites › Suites géométriques › définition'),
-- 	('suites-npye435m', 'Suites › Suites arithmétiques › terme général'),
-- 	('suites-b33kvzvw', 'Suites › Modèles d''évolution'),
-- 	('suites-7ugxq7vu', 'Suites › Suites géométriques › somme des termes'),
-- 	('suites-d7gcpbqh', 'Suites › Modèles d''évolution'),
-- 	('suites-d7gcpbqh', 'Suites › Modèles d''évolution › seuil'),
-- 	('suites-7p4uj934', 'Suites › Modèles d''évolution'),
-- 	('suites-7p4uj934', 'Suites › Suites arithmético-géométriques'),
-- 	('suites-xefcx3sd', 'Suites › Suites arithmétiques › somme des termes'),
-- 	('suites-yjdyq2nd', 'Suites › Suites arithmétiques › définition'),
-- 	('suites-yjdyq2nd', 'Suites › Suites géométriques › définition'),
-- 	('suites-v9u3rjth', 'Suites › Suites arithmétiques › somme des termes'),
-- 	('suites-hgxprm3e', 'Suites › Suites géométriques › somme des termes'),
-- 	('suites-wrtd2gur', 'Suites › Modèles d''évolution'),
-- 	('suites-wrtd2gur', 'Suites › Suites arithmético-géométriques'),
-- 	('suites-jr3c46tn', 'Suites › Suites arithmétiques › terme général'),
-- 	('suites-eg8metp3', 'Suites › Suites géométriques › terme général'),
-- 	('suites-4bkavrwv', 'Suites › Suites arithmético-géométriques › suite auxiliaire'),
-- 	('suites-4bkavrwv', 'Suites › Suites géométriques'),
-- 	('suites-eyu2dsaq', 'Suites › Généralités sur les suites › sens de variation'),
-- 	('suites-eyu2dsaq', 'Suites › Suites arithmétiques'),
-- 	('suites-eyu2dsaq', 'Suites › Suites géométriques'),
-- 	('suites-2bebbc45', 'Suites › Généralités sur les suites'),
-- 	('automatismes-sk57aat6', 'Proportionnalité › Évolutions › variations en pourcentage'),
-- 	('automatismes-rz7ekahk', 'Proportionnalité › Évolutions › variations en pourcentage');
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
--  where slug in ('calcul-gtu2by8h', 'derivation-h6s5ud8e', 'fonction-exponentielle-qvrxe9en', 'second-degre-stmf2hmg', 'suites-2bebbc45',
-- 	'b9kxfw6a', 'calcul-e6sm47db', 'calcul-fane3ga6', 'calcul-xw7a5rf5');
-- update public.exercises e
--    set title = r.titre, source = r.source, exam_paper_id = null, exam_exercise_number = null
--   from (values
-- 	('suites-stjrxpea', 'EAM Sujet 0 (2025) Ex 2', 'EAM Sujet 0 (2025)'),
-- 	('second-degre-b3jwq5qf', 'EAM Septembre 2026 Antilles Ex 1', 'EAM Septembre 2026 Antilles')
--   ) as r(slug, titre, source)
--  where e.slug = r.slug;
-- delete from public.exam_papers p using public.source_types st, (values
-- 	(2025, 6, null, 'sujet-zero'),
-- 	(2026, 9, 'Antilles', null)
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
	('calcul-e64dqtj8', '{1SPE-393,1SPE-394,1SPE-396,1SPE-395}', '{derivation}'),
	('calcul-2hk6cbfu', '{1SPE-266,1SPE-265}', '{derivation}'),
	('calcul-vdj6t6md', '{1SPE-248}', '{second-degre}'),
	('calcul-te7brb9g', '{1SPE-255,1SPE-386}', '{second-degre}'),
	('calcul-t8s7njqw', '{1SPE-246,1SPE-243}', '{second-degre,calcul-litteral}'),
	('calcul-qfkxvhr7', '{1SPE-266,1SPE-265,1SPE-274}', '{derivation}'),
	('calcul-jjccg6pw', '{1SPE-266,1SPE-265,1SPE-274}', '{derivation}'),
	('calcul-z2guvu3d', '{1SPE-396,1SPE-274}', '{derivation}'),
	('calcul-hum6gbqv', '{1SPE-396,1SPE-274}', '{derivation}'),
	('calcul-sd62b6v6', '{1SPE-396,1SPE-274,2-262}', '{derivation,calcul-litteral}'),
	('calcul-dfg4nhdj', '{1SPE-396,1SPE-274,2-262}', '{derivation,calcul-litteral}'),
	('calcul-zkzczv9q', '{1SPE-395,1SPE-274}', '{derivation}'),
	('calcul-b572a694', '{1SPE-395,1SPE-274}', '{derivation}'),
	('b9kxfw6a', '{1SPE-281,1TECHNO-075,1TECHNO-076}', '{derivation}'),
	('calcul-xw7a5rf5', '{1SPE-281,1TECHNO-075,1TECHNO-076}', '{derivation}'),
	('calcul-fane3ga6', '{1SPE-281,1TECHNO-075,1TECHNO-076}', '{derivation}'),
	('calcul-vyjt4g2r', '{1SPE-395,1SPE-274,1SPE-253}', '{derivation,second-degre}'),
	('calcul-mrhtvpfn', '{1SPE-395,1SPE-274,1SPE-253}', '{derivation,second-degre}'),
	('calcul-9kjdde53', '{3-016,2-271}', '{calcul-litteral}'),
	('calcul-f4hwecak', '{2-281}', '{equations-inequations}'),
	('calcul-venxwrrx', '{1SPE-394,1SPE-396,1SPE-395,1SPE-265}', '{derivation}'),
	('calcul-sd8mcbdc', '{3-058,2-271}', '{calcul-litteral}'),
	('calcul-nps43faj', '{1SPE-246}', '{second-degre}'),
	('calcul-sc6eg4w2', '{1SPE-246}', '{second-degre}'),
	('calcul-nr7ga92g', '{1SPE-246}', '{second-degre}'),
	('calcul-esyawq5b', '{1SPE-246}', '{second-degre}'),
	('calcul-x2jr6gkm', '{1SPE-333,1SPE-419,1SPE-246}', '{geometrie-plane,geometrie-avec-coordonnees,second-degre}'),
	('calcul-gtu2by8h', '{1SPE-246,1SPE-249,2-215}', '{second-degre,logique-raisonnement}'),
	('calcul-xh8ubnq3', '{1SPE-250,1SPE-249}', '{second-degre,equations-inequations}'),
	('calcul-89tducv8', '{1SPE-250,1SPE-249}', '{second-degre,equations-inequations}'),
	('calcul-pg6933qm', '{1SPE-270,1TECHNO-077}', '{derivation}'),
	('calcul-ps5rx5nw', '{1SPE-270,1TECHNO-077}', '{derivation}'),
	('calcul-78nkyjaf', '{1SPE-255,1SPE-386}', '{second-degre}'),
	('calcul-fun84s4n', '{1SPE-248}', '{second-degre}'),
	('calcul-erbmqs6r', '{1SPE-249,1SPE-248,2-215}', '{second-degre,logique-raisonnement}'),
	('calcul-x8rqr6u2', '{1SPE-249,1SPE-248,2-215}', '{second-degre,logique-raisonnement}'),
	('calcul-e6sm47db', '{1SPE-246,1SPE-247,1SPE-403}', '{second-degre}'),
	('calcul-usmurgdr', '{1SPE-246,1SPE-247,1SPE-403}', '{second-degre}'),
	('6mj7h7hh', '{1SPE-246,1SPE-247,1SPE-403}', '{second-degre}'),
	('calcul-4d3p8usn', '{1SPE-274,1SPE-396,1SPE-395,1SPE-250,2-326}', '{derivation,second-degre,equations-inequations}'),
	('calcul-bft274su', '{2-260,2-270}', '{calcul-numerique}'),
	('calcul-jhbc6nhc', '{1SPE-248}', '{second-degre}'),
	('calcul-2hscaakt', '{1SPE-248}', '{second-degre}'),
	('calcul-my6ds9cg', '{1SPE-248,1SPE-250}', '{second-degre}'),
	('calcul-bv3btjb3', '{1SPE-329,1SPE-248,1SPE-250}', '{second-degre,equations-inequations,geometrie-plane,geometrie-avec-coordonnees}'),
	('equations-2ebx2uxp', '{1SPE-405,1SPE-294,1SPE-255,2-267}', '{exponentielle,equations-inequations}'),
	('inequations-89t6m48c', '{1SPE-405,1SPE-292,1SPE-294,2-450}', '{exponentielle,equations-inequations}'),
	('nombres-jnedqj4z', '{1SPE-299,1SPE-285,1SPE-294,2-227}', '{exponentielle,derivation}'),
	('second-degre-x62ewkem', '{1SPE-255,1SPE-253,1SPE-249,1SPE-250,1SPE-246,1SPE-254,1SPE-247}', '{second-degre}'),
	('second-degre-de25zaxc', '{1SPE-248}', '{second-degre}'),
	('second-degre-3qwzd4pb', '{1SPE-246,1SPE-254,1SPE-247,1SPE-253,1SPE-249}', '{second-degre}'),
	('second-degre-6qasqc89', '{1SPE-246,1SPE-247}', '{second-degre}'),
	('second-degre-b3jwq5qf', '{1SPE-247,1SPE-244,1SPE-249,1SPE-286}', '{second-degre,generalites-fonctions}'),
	('second-degre-fsnhdbnt', '{1SPE-249}', '{second-degre}'),
	('second-degre-8wgbt2vu', '{1SPE-247,1SPE-246,1SPE-254,1SPE-403}', '{second-degre}'),
	('second-degre-67uwf4mh', '{1SPE-253,1SPE-385}', '{second-degre}'),
	('second-degre-n7ug5vcx', '{1SPE-243}', '{second-degre}'),
	('second-degre-5b545thv', '{1SPE-243,1SPE-246,1SPE-244,1SPE-385}', '{second-degre,calcul-litteral}'),
	('second-degre-e2rxv64y', '{1SPE-255,1SPE-386}', '{second-degre,equations-inequations}'),
	('second-degre-krg99hbd', '{1SPE-250,1SPE-249}', '{second-degre,equations-inequations}'),
	('second-degre-w22z5yja', '{1SPE-252,1SPE-244,1SPE-246}', '{second-degre}'),
	('second-degre-stmf2hmg', '{1SPE-248,1SPE-249,1SPE-244,1SPE-247,1SPE-403,2-212}', '{second-degre,logique-raisonnement}'),
	('derivation-hxb3tkwk', '{1SPE-268,1SPE-393,1SPE-394,1SPE-274,1SPE-283,1SPE-272,1SPE-285}', '{derivation}'),
	('derivation-8v9gvt5d', '{1SPE-284,1SPE-283,1SPE-274,1TECHNO-143,1TECHNO-080,1TECHNO-081,1TECHNO-133}', '{derivation,optimisation}'),
	('derivation-42fday66', '{1SPE-283,1SPE-401,1SPE-396,1SPE-272,1SPE-269,1SPE-250}', '{derivation,optimisation}'),
	('derivation-e2nbh5je', '{1SPE-284,1SPE-283,1SPE-269,1SPE-274,1TECHNO-143,1TECHNO-080,1TECHNO-081,1TECHNO-133}', '{derivation,optimisation}'),
	('derivation-m6ssu73x', '{1SPE-284,1SPE-283,1SPE-269,1SPE-396,1SPE-398,1SPE-274}', '{derivation,optimisation}'),
	('derivation-m5uc9aga', '{1SPE-266,1SPE-392,1SPE-393,1SPE-274}', '{derivation}'),
	('derivation-kw83neef', '{1SPE-394,1SPE-393,1SPE-274}', '{derivation}'),
	('derivation-w83qfyya', '{1SPE-274,1SPE-393,1SPE-272}', '{derivation}'),
	('derivation-8mgnjhm7', '{1SPE-272,1SPE-389,1SPE-274}', '{derivation}'),
	('derivation-mh8uy3qb', '{1SPE-285,1SPE-283,1SPE-274}', '{derivation}'),
	('derivation-rckkhmj6', '{1SPE-284,1SPE-283,1SPE-392,1SPE-274}', '{derivation,optimisation}'),
	('derivation-uny2c6zf', '{1SPE-260,1SPE-268,1SPE-277,1SPE-398}', '{derivation}'),
	('derivation-9wzkjdxa', '{1SPE-272,1SPE-286}', '{derivation}'),
	('derivation-dq2yadkv', '{1SPE-272,1SPE-264,1SPE-255,1SPE-383}', '{derivation,second-degre}'),
	('derivation-2j86srpb', '{1SPE-272,1SPE-261,1SPE-274,1SPE-255}', '{derivation}'),
	('derivation-ue4xnxng', '{1SPE-284,1SPE-283,1SPE-392,1SPE-274,1SPE-250}', '{derivation,optimisation}'),
	('derivation-7hqnwpmb', '{1SPE-269,1SPE-283,1SPE-401,1SPE-274,1SPE-250}', '{derivation,optimisation}'),
	('derivation-fzngpx83', '{1SPE-284,1SPE-283,1SPE-274,1TECHNO-143,1TECHNO-080,1TECHNO-081,1TECHNO-133}', '{derivation,optimisation}'),
	('derivation-aahjquvh', '{1SPE-283,1SPE-401,1SPE-274,1TECHNO-080,1TECHNO-081,1TECHNO-133}', '{derivation}'),
	('derivation-55ppwep7', '{1SPE-283,1SPE-401,1SPE-396,1SPE-253,2-326}', '{derivation}'),
	('derivation-h6s5ud8e', '{1SPE-282,1SPE-281,1SPE-276,1SPE-274,1SPE-272,1SPE-401,2-212}', '{derivation,logique-raisonnement}'),
	('fonction-exponentielle-xa2y9bz3', '{1SPE-283,1SPE-394,1SPE-289,1SPE-292,1SPE-272}', '{exponentielle,derivation}'),
	('fonction-exponentielle-vbqtggtk', '{1SPE-297,1SPE-295,1SPE-283,1SPE-292,1SPE-272}', '{exponentielle,derivation}'),
	('fonction-exponentielle-4xrrus3k', '{1SPE-283,1SPE-285,1SPE-405}', '{exponentielle,derivation}'),
	('fonction-exponentielle-hswbfb8c', '{1SPE-297,1SPE-295,1SPE-294}', '{exponentielle}'),
	('fonction-exponentielle-nrgxwav3', '{1SPE-295,1SPE-394,1SPE-396}', '{exponentielle,derivation}'),
	('fonction-exponentielle-3jfmnkhb', '{1SPE-272,1SPE-289,1SPE-394}', '{exponentielle,derivation}'),
	('fonction-exponentielle-6w437p5q', '{1SPE-294,1SPE-404}', '{exponentielle,calcul-litteral}'),
	('fonction-exponentielle-vzfsg8ue', '{1SPE-297,1SPE-294}', '{exponentielle}'),
	('fonction-exponentielle-fdba3uft', '{1SPE-292,1SPE-405,2-330}', '{exponentielle,equations-inequations}'),
	('fonction-exponentielle-5admxs2n', '{1SPE-283,1SPE-394,1SPE-292}', '{exponentielle,derivation}'),
	('fonction-exponentielle-ekewwgty', '{1SPE-293,1SPE-374,1SPE-216,1SPE-227}', '{exponentielle,suites}'),
	('fonction-exponentielle-vjqrbntf', '{1SPE-297,1SPE-293,1SPE-374,1SPE-216,1SPE-237}', '{exponentielle,suites,pourcentages-evolutions}'),
	('fonction-exponentielle-pr2ha97s', '{1SPE-295,1SPE-405,1SPE-294}', '{exponentielle,derivation}'),
	('fonction-exponentielle-vzfx65hu', '{1SPE-297,1SPE-295,1SPE-294}', '{exponentielle}'),
	('fonction-exponentielle-pmd2mdhd', '{1SPE-295,1SPE-395,1SPE-283,1SPE-292}', '{exponentielle,derivation}'),
	('fonction-exponentielle-93x65ada', '{1SPE-297,1SPE-295,1SPE-283,1SPE-292,2-227}', '{exponentielle,derivation}'),
	('fonction-exponentielle-xesn4att', '{1SPE-284,1SPE-283,1SPE-295,1SPE-394,1SPE-269}', '{exponentielle,derivation,optimisation}'),
	('fonction-exponentielle-bksqknqk', '{1SPE-405,1SPE-294,1SPE-255}', '{exponentielle,equations-inequations}'),
	('fonction-exponentielle-rj4p8gdf', '{1SPE-405,1SPE-294,1SPE-292}', '{exponentielle,equations-inequations}'),
	('fonction-exponentielle-h8dzt7ta', '{1SPE-283,1SPE-401,1SPE-295,1SPE-394}', '{exponentielle,derivation,optimisation}'),
	('fonction-exponentielle-7w3wa3bm', '{1SPE-294,1SPE-291}', '{exponentielle}'),
	('fonction-exponentielle-sxyym64m', '{1SPE-283,1SPE-401,1SPE-295,1SPE-394}', '{exponentielle,derivation,optimisation}'),
	('fonction-exponentielle-3mvcm6p2', '{1SPE-297,1SPE-295,1SPE-292,1SPE-269}', '{exponentielle,derivation}'),
	('fonction-exponentielle-qvrxe9en', '{1SPE-292,1SPE-290,1SPE-404,1SPE-405,1SPE-295,1SPE-272,2-212}', '{exponentielle,logique-raisonnement}'),
	('fonctions-a5qwdsj9', '{1SPE-284,1SPE-283,1SPE-394,1SPE-292,2-350,2-336,2-448}', '{exponentielle,derivation,optimisation}'),
	('fonctions-yxv7w7jx', '{1SPE-294,2-276,2-302,3-058}', '{exponentielle,calcul-litteral}'),
	('fonctions-4demmyu7', '{1SPE-289,1SPE-295,1SPE-394,1SPE-396}', '{exponentielle,derivation}'),
	('mqn7cs87', '{1SPE-280,1SPE-399,1SPE-295,1SPE-283,1SPE-294,1SPE-286}', '{exponentielle,generalites-fonctions,derivation}'),
	('fonctions-s3xf9u6c', '{1SPE-280,1SPE-399,1SPE-295,1SPE-283,1SPE-294,1SPE-286}', '{exponentielle,generalites-fonctions,derivation}'),
	('fonctions-3rfm2ujx', '{1SPE-297,1SPE-295,1SPE-283,1SPE-396,1SPE-292,2-336}', '{exponentielle,derivation}'),
	('fonctions-2hz4w555', '{1SPE-294,1SPE-291}', '{exponentielle}'),
	('suites-yq4mgpv7', '{1SPE-216,1SPE-225,1SPE-227,1SPE-379,1SPE-237,1TECHNO-036,1TECHNO-038,1TECHNO-120,1TECHNO-142,1TECHNO-052}', '{suites}'),
	('suites-mpmecdf5', '{1SPE-213,1SPE-377,1SPE-224,1SPE-228,1SPE-226,1SPE-237}', '{suites}'),
	('suites-39weyew4', '{1SPE-223,1SPE-211,1TECHNO-043}', '{suites}'),
	('suites-9z2cvjv7', '{1SPE-377,1SPE-368,1TECHNO-118}', '{suites}'),
	('suites-hjhk692s', '{1SPE-216,1SPE-217,1SPE-225,1SPE-229,1SPE-379,1SPE-237,2-227,1TECHNO-036,1TECHNO-038,1TECHNO-049,1TECHNO-142,1TECHNO-052}', '{suites}'),
	('suites-jm7uypx8', '{1SPE-213,1SPE-216,1SPE-224,1SPE-225,1SPE-226,1SPE-227,1SPE-230,1SPE-379,1SPE-237,1TECHNO-035,1TECHNO-036,1TECHNO-037,1TECHNO-038,1TECHNO-120,1TECHNO-142,1TECHNO-122}', '{suites}'),
	('suites-stjrxpea', '{1SPE-377,1SPE-216,1SPE-225,1SPE-237}', '{suites}'),
	('suites-b7c3hfjz', '{1SPE-377,1SPE-216,1SPE-225,1SPE-237}', '{suites}'),
	('suites-wqp9abzy', '{1SPE-213,1SPE-224,1SPE-226,1SPE-230,1SPE-250,1SPE-237}', '{suites,second-degre}'),
	('suites-myxd6jgv', '{1SPE-219,1TECHNO-033}', '{suites}'),
	('suites-rdtddc5n', '{1SPE-213,1SPE-224,1SPE-226,1SPE-230,1SPE-237,1TECHNO-035,1TECHNO-037,1TECHNO-120,1TECHNO-142,1TECHNO-052}', '{suites}'),
	('suites-p4he8tga', '{1SPE-216,1SPE-227,1SPE-293,1SPE-374,1SPE-294}', '{suites,exponentielle}'),
	('suites-npye435m', '{1SPE-213,1SPE-224,1SPE-226,1SPE-222,1SPE-237,1TECHNO-035,1TECHNO-037,1TECHNO-120,1TECHNO-142,1TECHNO-052}', '{suites}'),
	('suites-5ge3ydtc', '{1SPE-211,1SPE-223,1SPE-222,1SPE-380}', '{suites}'),
	('suites-nytdf7e6', '{1SPE-211,1SPE-377,1SPE-222,1SPE-380}', '{suites}'),
	('suites-b33kvzvw', '{1SPE-213,1SPE-216,1SPE-224,1SPE-225,1SPE-230,1SPE-379,1SPE-237,1TECHNO-035,1TECHNO-036,1TECHNO-037,1TECHNO-038,1TECHNO-142,1TECHNO-052,1GEN-013,1GEN-014,1GEN-028,1GEN-029,1GEN-048,1GEN-056,1GEN-061}', '{suites,pourcentages-evolutions}'),
	('suites-7ugxq7vu', '{1SPE-216,1SPE-227,1SPE-379}', '{suites}'),
	('suites-d7gcpbqh', '{1SPE-378,1SPE-216,1SPE-225,1SPE-237,2-227,1TECHNO-036,1TECHNO-038,1TECHNO-052}', '{suites}'),
	('suites-7p4uj934', '{1SPE-376,1SPE-377,1SPE-216,1SPE-225,1SPE-219,1SPE-237}', '{suites}'),
	('suites-xefcx3sd', '{1SPE-215,1SPE-370,1SPE-237,1SPE-255}', '{suites,second-degre}'),
	('suites-yjdyq2nd', '{1SPE-213,1SPE-216,1TECHNO-046,1TECHNO-047}', '{suites}'),
	('suites-ux48u7jq', '{1SPE-219,1SPE-221,1TECHNO-033,1TECHNO-119}', '{suites}'),
	('suites-58cmgxkk', '{1SPE-219,1SPE-221,1TECHNO-033,1TECHNO-119}', '{suites}'),
	('suites-v9u3rjth', '{1SPE-215,1SPE-226}', '{suites}'),
	('suites-hgxprm3e', '{1SPE-218,1SPE-227}', '{suites}'),
	('suites-nxctwwap', '{1SPE-213,1SPE-224,1SPE-228,1SPE-230,1TECHNO-035,1TECHNO-037,1TECHNO-048,1TECHNO-142,1GEN-013,1GEN-014,1GEN-015,1GEN-048}', '{suites}'),
	('suites-kz694z5d', '{1SPE-213,1SPE-224,1SPE-228,1SPE-230,1TECHNO-035,1TECHNO-037,1TECHNO-048,1TECHNO-142,1GEN-013,1GEN-014,1GEN-015,1GEN-048}', '{suites}'),
	('suites-wkrsy8mp', '{1SPE-216,1SPE-217,1SPE-229}', '{suites}'),
	('suites-yxrqbm2n', '{1SPE-216,1SPE-217,1SPE-229}', '{suites}'),
	('suites-wrtd2gur', '{1SPE-376,1SPE-377,1SPE-216,1SPE-225,1SPE-219,1SPE-231,1SPE-237}', '{suites}'),
	('suites-jr3c46tn', '{1SPE-224,1SPE-371,1TECHNO-037,1GEN-014}', '{suites}'),
	('suites-eg8metp3', '{1SPE-225,1SPE-373,1TECHNO-038,1GEN-029}', '{suites}'),
	('suites-4bkavrwv', '{1SPE-377,1SPE-216,1SPE-225}', '{suites}'),
	('suites-eyu2dsaq', '{1SPE-228,1SPE-229}', '{suites}'),
	('suites-2bebbc45', '{1SPE-228,1SPE-229,1SPE-213,1SPE-216,1SPE-219,1SPE-215,1SPE-218,2-212}', '{suites,logique-raisonnement}'),
	('automatismes-s4rwf63r', '{1SPE-251,2-267,2-328,2-330,2-268,2-450,1TECHNO-066,1GEN-027}', '{equations-inequations}'),
	('automatismes-9zmmfu5k', '{1SPE-438,3-013,3-016,3-058}', '{calcul-litteral}'),
	('automatismes-jvp545qa', '{1SPE-434,1SPE-433,2-442,2-315,2-316,2-439,2-318,1TECHNO-141,1TECHNO-140,1GEN-064,1GEN-063}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('automatismes-nwfnxvtb', '{1SPE-434,1SPE-433,2-315,2-439,2-441,2-314,2-316,2-318,1TECHNO-141,1TECHNO-140,1GEN-064,1GEN-063}', '{geometrie-plane,geometrie-avec-coordonnees}'),
	('automatismes-sk57aat6', '{2-366,2-377,2-379,2-378}', '{pourcentages-evolutions}'),
	('automatismes-rz7ekahk', '{2-366,2-377,2-379,2-378}', '{pourcentages-evolutions}'),
	('automatismes-3w6tqrg8', '{1SPE-432,2-491,2-492,2-448,2-350,2-349,2-338,1TECHNO-139,1GEN-062}', '{generalites-fonctions}'),
	('automatismes-6k2dvj33', '{1SPE-432,2-491,2-492,2-345,2-448,2-453,2-349,2-462,1TECHNO-139,1GEN-062}', '{generalites-fonctions,fonctions-reference}'),
	('automatismes-b7np3vpf', '{2-386,2-487,2-500,2-396,2-395}', '{probabilites-simples,probabilites-conditionnelles}'),
	('automatismes-5yxxt7r5', '{1SPE-340,2-393,2-397,2-399,2-400,2-395,1TECHNO-092}', '{probabilites-conditionnelles}'),
	('automatismes-6zgdcjw7', '{2-372,2-375,3-062,2-481,3-056,2-370,2-385}', '{statistiques}'),
	('automatismes-28fwsamw', '{2-480,3-062,3-030,2-369,3-029,2-382,2-486}', '{statistiques}');

create temp table _cl_annales (
	slug text primary key, titre text not null, titre_avant text not null, source_avant text not null,
	annee smallint not null, mois smallint not null, centre text, variante text, numero smallint not null
);
insert into _cl_annales (slug, titre, titre_avant, source_avant, annee, mois, centre, variante, numero) values
	('suites-stjrxpea', 'Une ville qui s''agrandit', 'EAM Sujet 0 (2025) Ex 2', 'EAM Sujet 0 (2025)', 2025, 6, null, 'sujet-zero', 2),
	('second-degre-b3jwq5qf', 'Position d''une parabole et d''une droite', 'EAM Septembre 2026 Antilles Ex 1', 'EAM Septembre 2026 Antilles', 2026, 9, 'Antilles', null, 1);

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
	 where slug in ('calcul-gtu2by8h', 'derivation-h6s5ud8e', 'fonction-exponentielle-qvrxe9en', 'second-degre-stmf2hmg', 'suites-2bebbc45',
	                'b9kxfw6a', 'calcul-e6sm47db', 'calcul-fane3ga6', 'calcul-xw7a5rf5')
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
 where slug in ('calcul-gtu2by8h', 'derivation-h6s5ud8e', 'fonction-exponentielle-qvrxe9en', 'second-degre-stmf2hmg', 'suites-2bebbc45');
update public.exercises set format = 'mcq'
 where slug in ('b9kxfw6a', 'calcul-e6sm47db', 'calcul-fane3ga6', 'calcul-xw7a5rf5');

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
