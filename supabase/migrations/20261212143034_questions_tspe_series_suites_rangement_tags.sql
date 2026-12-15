-- ============================================================================
-- Lot tspe-series-suites : nœud et tag de 24 modèle(s)
-- ============================================================================
--   f90ca7ce « Cours : énoncer le principe de récurrence » (A1-cours-carte-principe-de-recurrence.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   9f7a0091 « Cours : initialiser une récurrence au bon rang » (A2-cours-initialiser-au-bon-rang.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   11afe257 « Cours : vrai ou faux sur le principe de récurrence » (A3-cours-vrai-faux-principe-de-recurrence.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   495d24d5 « Méthode : récurrence ou calcul direct ? » (B1-methode-recurrence-ou-pas.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   15be2464 « Méthode : rédiger une récurrence (étapes) » (B2-methode-rediger-une-recurrence-etapes.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   ff120ec5 « Méthode : hérédité d'une inégalité sur une suite récurrente » (B3-methode-heredite-d-une-inegalite.json) → TSPE-386, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   2e08ee45 « Récurrence : hérédité d'une divisibilité » (C1-application-recurrence-divisibilite.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   c9a2bbec « Récurrence : écrire la somme au rang k + 1 » (C2-application-recurrence-somme.json) → TSPE-304, sur « Suites > Raisonnement par récurrence > structure d'une récurrence »
--   3352c46f « Cours : énoncer la définition d'une suite qui tend vers l'infini » (D1-cours-carte-limite-infinie.json) → TSPE-378, sur « Suites > Limites de suites > définition »
--   ccd998ee « Cours : énoncer la définition d'une suite convergente » (D2-cours-carte-limite-finie.json) → TSPE-380, sur « Suites > Limites de suites > définition »
--   a761613b « Cours : reconnaître la définition d'une limite infinie » (D3-cours-reconnaitre-limite-infinie.json) → TSPE-378, sur « Suites > Limites de suites > définition »
--   510a040c « Cours : reconnaître la définition d'une suite convergente » (D4-cours-reconnaitre-limite-finie.json) → TSPE-380, sur « Suites > Limites de suites > définition »
--   1117fe7a « Cours : nier la définition d'une limite de suite » (D5-cours-negation-definition-limite.json) → TSPE-302, sur « Logique > Quantificateurs et négation > négation d'une proposition »
--   5359e896 « Cours : énoncer les formes indéterminées » (E1-cours-carte-formes-indeterminees.json) → TSPE-382, sur « Suites > Limites de suites > opérations »
--   14b0dac7 « Cours : énoncer la limite de qⁿ selon q » (F1-cours-carte-limite-de-q-puissance-n.json) → TSPE-383, sur « Suites > Limites de suites > suites géométriques »
--   77137730 « Cours : selon q, la suite qⁿ converge, tend vers 0 ou n'a pas de limite » (F2-cours-valeurs-de-q.json) → TSPE-383, sur « Suites > Limites de suites > suites géométriques »
--   2ed8e810 « Cours : énoncer les théorèmes de comparaison et des gendarmes » (G1-cours-carte-comparaison-et-gendarmes.json) → TSPE-381, sur « Suites > Limites de suites > comparaison et encadrement »
--   d1e0ea16 « Cours : énoncer le théorème de convergence monotone » (H1-cours-carte-convergence-monotone.json) → TSPE-384, sur « Suites > Limites de suites > convergence monotone »
--   89832f0d « Convergence monotone : encadrer la limite » (I1-application-encadrer-la-limite.json) → TSPE-384, sur « Suites > Limites de suites > convergence monotone »
--   bf6f2cb4 « Méthode : choisir comment étudier la limite d'une suite » (J1-methode-quelle-methode-pour-une-limite.json) → TSPE-385, sur « Suites > Limites de suites »
--   ed95b1fe « Méthode : montrer qu'une suite récurrente converge (étapes) » (J2-methode-convergence-suite-recurrente-etapes.json) → TSPE-385, sur « Suites > Limites de suites »
--   94ed5e96 « Méthode : montrer qu'une suite tend vers +∞ » (J3-methode-montrer-une-limite-infinie.json) → TSPE-385, sur « Suites > Limites de suites »
--   2be2fa38 « Évolution d'une population : interpréter une limite » (K1-probleme-interpreter-une-limite.json) → TSPE-387, sur « Suites > Modèles d'évolution »
--   71cf9063 « Somme géométrique en situation : limite de la somme » (K2-probleme-limite-d-une-somme-geometrique.json) → TSPE-387, sur « Suites > Modèles d'évolution »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-suites. État relevé en prod le 2026-12-12.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore SANS nœud et SANS aucun tag, chaque modèle qui
-- gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé, sinon une retouche faite depuis à la
-- main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent), rend les modèles sans nœud (gardé : seulement s'ils sont
-- encore sur le nœud posé ici), rend les niveaux d'avant (gardé : seulement si les niveaux sont
-- encore ceux posés ici). Bloc éprouvé par le test d'intégration, à
-- jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('1117fe7a-1ebb-4701-b67a-87ff678d50e3'::uuid), ('11afe257-e053-4c34-9aa2-410ddd788dc4'::uuid), ('14b0dac7-9685-49b8-8aed-8fffc5b4b449'::uuid), ('15be2464-118d-46ee-be4b-fff205179c5d'::uuid), ('2be2fa38-5adf-4cf9-bbb6-a73c62ec8f46'::uuid), ('2e08ee45-65d0-4fe1-a4b5-d9e9bd0f1205'::uuid), ('2ed8e810-b514-45b4-8765-5a5adf129c4b'::uuid), ('3352c46f-099b-4529-aff5-25092637dd9b'::uuid), ('495d24d5-c054-4848-9f5e-db86cdc1257b'::uuid), ('510a040c-c3df-4d4d-ac0c-f804a50421c3'::uuid), ('5359e896-4499-42f9-86fe-3b881bacec0b'::uuid), ('71cf9063-e0dc-40d1-a926-e9fe6b344848'::uuid), ('77137730-6914-4644-a097-3726446302ac'::uuid), ('89832f0d-66de-4782-9c80-e4c5b7cd5e5c'::uuid), ('94ed5e96-9186-45e1-9677-c7da3aaa5cd6'::uuid), ('9f7a0091-b38f-43ca-a1ab-73ccef4aed16'::uuid), ('a761613b-09c0-4960-9fcc-e1a54e362526'::uuid), ('bf6f2cb4-e52e-4c4a-ab97-4056ec04e5a5'::uuid), ('c9a2bbec-c5d3-41b2-95df-2130c3b841db'::uuid), ('ccd998ee-f709-40e0-8ffe-664b33034e6c'::uuid), ('d1e0ea16-dbf5-41f7-89f4-f9ac80151f0c'::uuid), ('ed95b1fe-a663-4c33-9c57-3ce3cada846f'::uuid), ('f90ca7ce-8a19-4829-a81e-27b4c67b3be9'::uuid), ('ff120ec5-e876-486f-b5cd-3f458288d225'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('f90ca7ce-8a19-4829-a81e-27b4c67b3be9'::uuid, 'TSPE-304'),
-- 	('9f7a0091-b38f-43ca-a1ab-73ccef4aed16'::uuid, 'TSPE-304'),
-- 	('11afe257-e053-4c34-9aa2-410ddd788dc4'::uuid, 'TSPE-304'),
-- 	('495d24d5-c054-4848-9f5e-db86cdc1257b'::uuid, 'TSPE-304'),
-- 	('15be2464-118d-46ee-be4b-fff205179c5d'::uuid, 'TSPE-304'),
-- 	('ff120ec5-e876-486f-b5cd-3f458288d225'::uuid, 'TSPE-386'),
-- 	('2e08ee45-65d0-4fe1-a4b5-d9e9bd0f1205'::uuid, 'TSPE-304'),
-- 	('c9a2bbec-c5d3-41b2-95df-2130c3b841db'::uuid, 'TSPE-304'),
-- 	('3352c46f-099b-4529-aff5-25092637dd9b'::uuid, 'TSPE-378'),
-- 	('ccd998ee-f709-40e0-8ffe-664b33034e6c'::uuid, 'TSPE-380'),
-- 	('a761613b-09c0-4960-9fcc-e1a54e362526'::uuid, 'TSPE-378'),
-- 	('510a040c-c3df-4d4d-ac0c-f804a50421c3'::uuid, 'TSPE-380'),
-- 	('1117fe7a-1ebb-4701-b67a-87ff678d50e3'::uuid, 'TSPE-302'),
-- 	('5359e896-4499-42f9-86fe-3b881bacec0b'::uuid, 'TSPE-382'),
-- 	('14b0dac7-9685-49b8-8aed-8fffc5b4b449'::uuid, 'TSPE-383'),
-- 	('77137730-6914-4644-a097-3726446302ac'::uuid, 'TSPE-383'),
-- 	('2ed8e810-b514-45b4-8765-5a5adf129c4b'::uuid, 'TSPE-381'),
-- 	('d1e0ea16-dbf5-41f7-89f4-f9ac80151f0c'::uuid, 'TSPE-384'),
-- 	('89832f0d-66de-4782-9c80-e4c5b7cd5e5c'::uuid, 'TSPE-384'),
-- 	('bf6f2cb4-e52e-4c4a-ab97-4056ec04e5a5'::uuid, 'TSPE-385'),
-- 	('ed95b1fe-a663-4c33-9c57-3ce3cada846f'::uuid, 'TSPE-385'),
-- 	('94ed5e96-9186-45e1-9677-c7da3aaa5cd6'::uuid, 'TSPE-385'),
-- 	('2be2fa38-5adf-4cf9-bbb6-a73c62ec8f46'::uuid, 'TSPE-387'),
-- 	('71cf9063-e0dc-40d1-a926-e9fe6b344848'::uuid, 'TSPE-387')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('f90ca7ce-8a19-4829-a81e-27b4c67b3be9'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('9f7a0091-b38f-43ca-a1ab-73ccef4aed16'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('11afe257-e053-4c34-9aa2-410ddd788dc4'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('495d24d5-c054-4848-9f5e-db86cdc1257b'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('15be2464-118d-46ee-be4b-fff205179c5d'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('ff120ec5-e876-486f-b5cd-3f458288d225'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('2e08ee45-65d0-4fe1-a4b5-d9e9bd0f1205'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('c9a2bbec-c5d3-41b2-95df-2130c3b841db'::uuid, 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'::text),
-- 	('3352c46f-099b-4529-aff5-25092637dd9b'::uuid, 'Suites', 'Limites de suites', 'définition'::text),
-- 	('ccd998ee-f709-40e0-8ffe-664b33034e6c'::uuid, 'Suites', 'Limites de suites', 'définition'::text),
-- 	('a761613b-09c0-4960-9fcc-e1a54e362526'::uuid, 'Suites', 'Limites de suites', 'définition'::text),
-- 	('510a040c-c3df-4d4d-ac0c-f804a50421c3'::uuid, 'Suites', 'Limites de suites', 'définition'::text),
-- 	('1117fe7a-1ebb-4701-b67a-87ff678d50e3'::uuid, 'Logique', 'Quantificateurs et négation', 'négation d''une proposition'::text),
-- 	('5359e896-4499-42f9-86fe-3b881bacec0b'::uuid, 'Suites', 'Limites de suites', 'opérations'::text),
-- 	('14b0dac7-9685-49b8-8aed-8fffc5b4b449'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('77137730-6914-4644-a097-3726446302ac'::uuid, 'Suites', 'Limites de suites', 'suites géométriques'::text),
-- 	('2ed8e810-b514-45b4-8765-5a5adf129c4b'::uuid, 'Suites', 'Limites de suites', 'comparaison et encadrement'::text),
-- 	('d1e0ea16-dbf5-41f7-89f4-f9ac80151f0c'::uuid, 'Suites', 'Limites de suites', 'convergence monotone'::text),
-- 	('89832f0d-66de-4782-9c80-e4c5b7cd5e5c'::uuid, 'Suites', 'Limites de suites', 'convergence monotone'::text),
-- 	('bf6f2cb4-e52e-4c4a-ab97-4056ec04e5a5'::uuid, 'Suites', 'Limites de suites', null::text),
-- 	('ed95b1fe-a663-4c33-9c57-3ce3cada846f'::uuid, 'Suites', 'Limites de suites', null::text),
-- 	('94ed5e96-9186-45e1-9677-c7da3aaa5cd6'::uuid, 'Suites', 'Limites de suites', null::text),
-- 	('2be2fa38-5adf-4cf9-bbb6-a73c62ec8f46'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('71cf9063-e0dc-40d1-a926-e9fe6b344848'::uuid, 'Suites', 'Modèles d''évolution', null::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` n'ouvre pas de bloc de transaction, et LOCK TABLE y
-- est refusé (25P01). Les verrous sont pris ligne par ligne.
set local lock_timeout = '5s';

-- ---- 1. Le lot, en table temporaire ------------------------------------------------
drop table if exists pg_temp._qr_modeles;
create temporary table _qr_modeles (
	id uuid primary key,
	branche text not null,
	notion text not null,
	sous_notion text
);
insert into _qr_modeles values
	('f90ca7ce-8a19-4829-a81e-27b4c67b3be9', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('9f7a0091-b38f-43ca-a1ab-73ccef4aed16', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('11afe257-e053-4c34-9aa2-410ddd788dc4', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('495d24d5-c054-4848-9f5e-db86cdc1257b', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('15be2464-118d-46ee-be4b-fff205179c5d', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('ff120ec5-e876-486f-b5cd-3f458288d225', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('2e08ee45-65d0-4fe1-a4b5-d9e9bd0f1205', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('c9a2bbec-c5d3-41b2-95df-2130c3b841db', 'Suites', 'Raisonnement par récurrence', 'structure d''une récurrence'),
	('3352c46f-099b-4529-aff5-25092637dd9b', 'Suites', 'Limites de suites', 'définition'),
	('ccd998ee-f709-40e0-8ffe-664b33034e6c', 'Suites', 'Limites de suites', 'définition'),
	('a761613b-09c0-4960-9fcc-e1a54e362526', 'Suites', 'Limites de suites', 'définition'),
	('510a040c-c3df-4d4d-ac0c-f804a50421c3', 'Suites', 'Limites de suites', 'définition'),
	('1117fe7a-1ebb-4701-b67a-87ff678d50e3', 'Logique', 'Quantificateurs et négation', 'négation d''une proposition'),
	('5359e896-4499-42f9-86fe-3b881bacec0b', 'Suites', 'Limites de suites', 'opérations'),
	('14b0dac7-9685-49b8-8aed-8fffc5b4b449', 'Suites', 'Limites de suites', 'suites géométriques'),
	('77137730-6914-4644-a097-3726446302ac', 'Suites', 'Limites de suites', 'suites géométriques'),
	('2ed8e810-b514-45b4-8765-5a5adf129c4b', 'Suites', 'Limites de suites', 'comparaison et encadrement'),
	('d1e0ea16-dbf5-41f7-89f4-f9ac80151f0c', 'Suites', 'Limites de suites', 'convergence monotone'),
	('89832f0d-66de-4782-9c80-e4c5b7cd5e5c', 'Suites', 'Limites de suites', 'convergence monotone'),
	('bf6f2cb4-e52e-4c4a-ab97-4056ec04e5a5', 'Suites', 'Limites de suites', null),
	('ed95b1fe-a663-4c33-9c57-3ce3cada846f', 'Suites', 'Limites de suites', null),
	('94ed5e96-9186-45e1-9677-c7da3aaa5cd6', 'Suites', 'Limites de suites', null),
	('2be2fa38-5adf-4cf9-bbb6-a73c62ec8f46', 'Suites', 'Modèles d''évolution', null),
	('71cf9063-e0dc-40d1-a926-e9fe6b344848', 'Suites', 'Modèles d''évolution', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('f90ca7ce-8a19-4829-a81e-27b4c67b3be9', 'TSPE-304'),
	('9f7a0091-b38f-43ca-a1ab-73ccef4aed16', 'TSPE-304'),
	('11afe257-e053-4c34-9aa2-410ddd788dc4', 'TSPE-304'),
	('495d24d5-c054-4848-9f5e-db86cdc1257b', 'TSPE-304'),
	('15be2464-118d-46ee-be4b-fff205179c5d', 'TSPE-304'),
	('ff120ec5-e876-486f-b5cd-3f458288d225', 'TSPE-386'),
	('2e08ee45-65d0-4fe1-a4b5-d9e9bd0f1205', 'TSPE-304'),
	('c9a2bbec-c5d3-41b2-95df-2130c3b841db', 'TSPE-304'),
	('3352c46f-099b-4529-aff5-25092637dd9b', 'TSPE-378'),
	('ccd998ee-f709-40e0-8ffe-664b33034e6c', 'TSPE-380'),
	('a761613b-09c0-4960-9fcc-e1a54e362526', 'TSPE-378'),
	('510a040c-c3df-4d4d-ac0c-f804a50421c3', 'TSPE-380'),
	('1117fe7a-1ebb-4701-b67a-87ff678d50e3', 'TSPE-302'),
	('5359e896-4499-42f9-86fe-3b881bacec0b', 'TSPE-382'),
	('14b0dac7-9685-49b8-8aed-8fffc5b4b449', 'TSPE-383'),
	('77137730-6914-4644-a097-3726446302ac', 'TSPE-383'),
	('2ed8e810-b514-45b4-8765-5a5adf129c4b', 'TSPE-381'),
	('d1e0ea16-dbf5-41f7-89f4-f9ac80151f0c', 'TSPE-384'),
	('89832f0d-66de-4782-9c80-e4c5b7cd5e5c', 'TSPE-384'),
	('bf6f2cb4-e52e-4c4a-ab97-4056ec04e5a5', 'TSPE-385'),
	('ed95b1fe-a663-4c33-9c57-3ce3cada846f', 'TSPE-385'),
	('94ed5e96-9186-45e1-9677-c7da3aaa5cd6', 'TSPE-385'),
	('2be2fa38-5adf-4cf9-bbb6-a73c62ec8f46', 'TSPE-387'),
	('71cf9063-e0dc-40d1-a926-e9fe6b344848', 'TSPE-387');

-- Verrous avant les gardes : le verrou consultatif par modèle que prennent les triggers des tags
-- (un tag ou un déplacement saisi pendant la migration attend sa fin), et les lignes des modèles.
select pg_advisory_xact_lock(hashtextextended('question_template_points:' || id::text, 0))
  from _qr_modeles order by id;
select 1 from public.question_templates where id in (select id from _qr_modeles) order by id for update;

-- ---- 2. Résolution STRICTE des chemins et des points ------------------------------------
-- Le nœud est la notion (sous_notion nulle) ou la sous-notion désignée ; chaque point est sur ce
-- nœud ou sur sa notion. Un chemin ne peut désigner qu'un nœud : l'index
-- classification_nodes_sibling_name_key rend le nom unique parmi les frères.
alter table _qr_modeles add column noeud uuid;
update _qr_modeles r set noeud = n.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = r.branche
   and n.name = r.notion and r.sous_notion is null;
update _qr_modeles r set noeud = s.id
  from public.classification_nodes b
  join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.archived_at is null
  join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.archived_at is null
 where b.kind = 'branch' and b.parent_id is null and b.archived_at is null and b.name = r.branche
   and n.name = r.notion and s.name = r.sous_notion;
update _qr_tags t set point_id = p.id
  from _qr_modeles r, public.curriculum_points p, public.classification_nodes x
 where r.id = t.id and x.id = r.noeud
   and p.code = t.code and p.archived_at is null
   and p.node_id in (r.noeud, case when x.kind = 'subnotion' then x.parent_id else x.id end);
do $resolution$
begin
	if exists (select 1 from _qr_modeles where noeud is null)
	   or exists (select 1 from _qr_tags where point_id is null) then
		raise exception 'chemins ou points introuvables : % nœud(s), % point(s)',
			(select count(*) from _qr_modeles where noeud is null),
			(select count(*) from _qr_tags where point_id is null);
	end if;
end $resolution$;

-- ---- 3. Gardes : présence TOUT ou RIEN, sans nœud, sans aucun tag ----------------------
do $garde$
declare v_presents integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 24) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 24', v_presents;
	end if;
	select count(*) into v_ranges from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.classification_node_id is not null;
	if v_ranges <> 0 then
		raise exception 'modèles déjà rangés depuis le relevé : %', v_ranges;
	end if;
	select count(*) into v_tags from public.question_template_points q
	  join _qr_modeles r on r.id = q.template_id;
	if v_tags <> 0 then
		raise exception 'modèles déjà tagués depuis le relevé : % tag(s)', v_tags;
	end if;
end $garde$;

-- ---- 4. Rangement, puis tags ---------------------------------------------------------
alter table public.question_templates disable trigger update_question_templates_updated_at;
update public.question_templates q set classification_node_id = r.noeud
  from _qr_modeles r
 where q.id = r.id;
alter table public.question_templates enable trigger update_question_templates_updated_at;

insert into public.question_template_points (template_id, point_id)
select t.id, t.point_id
  from _qr_tags t
  join public.question_templates q on q.id = t.id;

-- ---- 5. Vérifications : TOUT ou RIEN ------------------------------------------------
do $check$
declare v_presents integer; v_attendus integer; v_noeuds integer; v_total integer; v_tags integer;
begin
	select count(*) into v_presents
	  from _qr_modeles r join public.question_templates q on q.id = r.id;
	select count(*) into v_attendus
	  from _qr_tags t join public.question_templates q on q.id = t.id;
	select count(*) into v_noeuds from _qr_modeles r
	  join public.question_templates q on q.id = r.id and q.classification_node_id = r.noeud;
	select count(*), count(*) filter (where exists (select 1 from _qr_tags t
	                                                where t.id = q.template_id and t.point_id = q.point_id))
	  into v_total, v_tags
	  from public.question_template_points q
	  join _qr_modeles m on m.id = q.template_id;
	if v_noeuds <> v_presents or v_tags <> v_attendus or v_total <> v_attendus then
		raise exception 'lot incohérent : nœuds %/%, tags du lot %/%, tags en base %',
			v_noeuds, v_presents, v_tags, v_attendus, v_total;
	end if;
end $check$;

drop table _qr_tags;
drop table _qr_modeles;
