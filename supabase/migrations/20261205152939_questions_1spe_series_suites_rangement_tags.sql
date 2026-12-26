-- ============================================================================
-- Lot 1spe-series-suites : nœud et tag de 24 modèle(s)
-- ============================================================================
--   9e029e35 « Méthode : calculer un terme éloigné d'une suite » (01-methode-calculer-un-terme-lointain.json) → 1SPE-211, sur « Suites > Généralités sur les suites > explicite ou par récurrence »
--   37c78d5e « Méthode : relation de récurrence ou formule explicite ? » (02-methode-traduire-un-enonce.json) → 1SPE-375, sur « Suites > Généralités sur les suites > explicite ou par récurrence »
--   9cbe0e49 « Méthode : suite définie par un motif » (03-methode-suite-definie-par-un-motif.json) → 1SPE-370, sur « Suites > Généralités sur les suites »
--   2b9ee139 « Cours : définition d'une suite croissante, décroissante » (04-cours-definition-suite-croissante.json) → 1SPE-219, sur « Suites > Généralités sur les suites > sens de variation »
--   9371f836 « Méthode : étudier le sens de variation (étapes) » (05-methode-sens-de-variation-etapes.json) → 1SPE-219, sur « Suites > Généralités sur les suites > sens de variation »
--   97ef3367 « Sens de variation d'une suite par la fonction associée » (06-sens-de-variation-par-la-fonction-associee.json) → 1SPE-219, sur « Suites > Généralités sur les suites > sens de variation »
--   ba77e306 « Cours : tend vers +∞, converge vers ℓ » (07-carte-limite-d-une-suite.json) → 1SPE-220, sur « Suites > Limites de suites > définition »
--   494426b8 « Conjecturer la limite d'une suite d'après des valeurs » (08-conjecturer-une-limite-d-apres-des-valeurs.json) → 1SPE-231, sur « Suites > Limites de suites > définition »
--   2e6b5733 « Méthode : montrer qu'une suite n'est pas arithmétique » (09-methode-montrer-qu-une-suite-n-est-pas-arithmetique.json) → 1SPE-213, sur « Suites > Suites arithmétiques > définition »
--   d60b13b6 « Cours : terme général d'une suite arithmétique (carte) » (10-carte-terme-general-arithmetique.json) → 1SPE-371, sur « Suites > Suites arithmétiques > terme général »
--   d3e06ee8 « Cours : vrai ou faux sur le terme général d'une suite arithmétique » (11-cours-vrai-faux-terme-general-arithmetique.json) → 1SPE-371, sur « Suites > Suites arithmétiques > terme général »
--   d5f82a95 « Cours : quelle formule pour une somme de termes d'une suite arithmétique ? » (12-cours-somme-termes-consecutifs-arithmetique.json) → 1SPE-226, sur « Suites > Suites arithmétiques > somme des termes »
--   87a4c384 « Somme de termes d'une suite arithmétique en situation » (13-somme-en-situation-arithmetique.json) → 1SPE-226, sur « Suites > Suites arithmétiques > somme des termes »
--   e5bcf304 « Méthode : montrer qu'une suite n'est pas géométrique » (14-methode-montrer-qu-une-suite-n-est-pas-geometrique.json) → 1SPE-216, sur « Suites > Suites géométriques > définition »
--   f39405e8 « Cours : terme général d'une suite géométrique (carte) » (15-carte-terme-general-geometrique.json) → 1SPE-373, sur « Suites > Suites géométriques > terme général »
--   bce85a8f « Cours : vrai ou faux sur le terme général d'une suite géométrique » (16-cours-vrai-faux-terme-general-geometrique.json) → 1SPE-373, sur « Suites > Suites géométriques > terme général »
--   df2538e5 « Cours : quelle formule pour une somme de termes d'une suite géométrique ? » (17-cours-somme-termes-consecutifs-geometrique.json) → 1SPE-227, sur « Suites > Suites géométriques > somme des termes »
--   81fd9797 « Somme de termes d'une suite géométrique en situation » (18-somme-en-situation-geometrique.json) → 1SPE-227, sur « Suites > Suites géométriques > somme des termes »
--   bb7ea1ae « Cours : croissance linéaire ou exponentielle » (19-cours-croissance-lineaire-ou-exponentielle.json) → 1SPE-379, sur « Suites > Modèles d'évolution »
--   01c36f90 « Cours : accroissement constant, taux constant » (20-carte-accroissement-ou-taux-constant.json) → 1SPE-230, sur « Suites > Modèles d'évolution »
--   70ace26c « Méthode : modéliser des relevés, différences ou quotients ? » (21-methode-differences-ou-quotients.json) → 1SPE-379, sur « Suites > Modèles d'évolution »
--   54a012bf « Méthode : modéliser une situation par une suite (étapes) » (22-methode-modeliser-une-situation-etapes.json) → 1SPE-230, sur « Suites > Modèles d'évolution »
--   8222c89c « Méthode : trouver un seuil, par le calcul ou par un algorithme ? » (23-methode-trouver-un-seuil.json) → 1SPE-237, sur « Suites > Modèles d'évolution > seuil »
--   4057b985 « Comparer une évolution linéaire et une évolution exponentielle » (24-comparer-deux-evolutions.json) → 1SPE-379, sur « Suites > Modèles d'évolution »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/1spe-series-suites. État relevé en prod le 2026-12-05.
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
--   from (values ('01c36f90-5c4b-4ea4-9fb0-d2de97122c2f'::uuid), ('2b9ee139-76cc-41c5-a696-bce1d08aa07e'::uuid), ('2e6b5733-11ef-4cc8-bb4e-576e1c29bf17'::uuid), ('37c78d5e-347c-46ba-a70c-21d99917d75e'::uuid), ('4057b985-53e1-4849-bca2-005881e0c74b'::uuid), ('494426b8-f625-45d4-bac6-972a78a3e758'::uuid), ('54a012bf-b4ca-4248-aee0-010159e1fefe'::uuid), ('70ace26c-f114-484c-96f2-9030d39cd923'::uuid), ('81fd9797-4e4d-4551-947d-1bfac58a45fa'::uuid), ('8222c89c-aadc-44d4-8d61-3cb179e45638'::uuid), ('87a4c384-1de1-4430-959b-c654a58c43dc'::uuid), ('9371f836-a871-4e6a-9c6e-aecb38696229'::uuid), ('97ef3367-7ad6-4955-8e6e-979722e34c89'::uuid), ('9cbe0e49-5c2d-41cd-96bc-586a894803b8'::uuid), ('9e029e35-4f9a-4f0d-99a3-9c64839a749f'::uuid), ('ba77e306-c810-4150-98a8-c9649423c4cc'::uuid), ('bb7ea1ae-e8dc-4ada-8305-384584d81e71'::uuid), ('bce85a8f-b47b-4f16-ad84-13c83e9a0f1b'::uuid), ('d3e06ee8-c863-46ab-834a-573c5e03d730'::uuid), ('d5f82a95-cfa5-4c8e-94ac-b43002221657'::uuid), ('d60b13b6-ad3d-430e-8fd6-96058a616b10'::uuid), ('df2538e5-7d2f-4474-83f1-c139f4719981'::uuid), ('e5bcf304-ea9f-4add-971f-21678964a97b'::uuid), ('f39405e8-e6e7-41c2-8ee0-0cdc7e4affe4'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('9e029e35-4f9a-4f0d-99a3-9c64839a749f'::uuid, '1SPE-211'),
-- 	('37c78d5e-347c-46ba-a70c-21d99917d75e'::uuid, '1SPE-375'),
-- 	('9cbe0e49-5c2d-41cd-96bc-586a894803b8'::uuid, '1SPE-370'),
-- 	('2b9ee139-76cc-41c5-a696-bce1d08aa07e'::uuid, '1SPE-219'),
-- 	('9371f836-a871-4e6a-9c6e-aecb38696229'::uuid, '1SPE-219'),
-- 	('97ef3367-7ad6-4955-8e6e-979722e34c89'::uuid, '1SPE-219'),
-- 	('ba77e306-c810-4150-98a8-c9649423c4cc'::uuid, '1SPE-220'),
-- 	('494426b8-f625-45d4-bac6-972a78a3e758'::uuid, '1SPE-231'),
-- 	('2e6b5733-11ef-4cc8-bb4e-576e1c29bf17'::uuid, '1SPE-213'),
-- 	('d60b13b6-ad3d-430e-8fd6-96058a616b10'::uuid, '1SPE-371'),
-- 	('d3e06ee8-c863-46ab-834a-573c5e03d730'::uuid, '1SPE-371'),
-- 	('d5f82a95-cfa5-4c8e-94ac-b43002221657'::uuid, '1SPE-226'),
-- 	('87a4c384-1de1-4430-959b-c654a58c43dc'::uuid, '1SPE-226'),
-- 	('e5bcf304-ea9f-4add-971f-21678964a97b'::uuid, '1SPE-216'),
-- 	('f39405e8-e6e7-41c2-8ee0-0cdc7e4affe4'::uuid, '1SPE-373'),
-- 	('bce85a8f-b47b-4f16-ad84-13c83e9a0f1b'::uuid, '1SPE-373'),
-- 	('df2538e5-7d2f-4474-83f1-c139f4719981'::uuid, '1SPE-227'),
-- 	('81fd9797-4e4d-4551-947d-1bfac58a45fa'::uuid, '1SPE-227'),
-- 	('bb7ea1ae-e8dc-4ada-8305-384584d81e71'::uuid, '1SPE-379'),
-- 	('01c36f90-5c4b-4ea4-9fb0-d2de97122c2f'::uuid, '1SPE-230'),
-- 	('70ace26c-f114-484c-96f2-9030d39cd923'::uuid, '1SPE-379'),
-- 	('54a012bf-b4ca-4248-aee0-010159e1fefe'::uuid, '1SPE-230'),
-- 	('8222c89c-aadc-44d4-8d61-3cb179e45638'::uuid, '1SPE-237'),
-- 	('4057b985-53e1-4849-bca2-005881e0c74b'::uuid, '1SPE-379')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('9e029e35-4f9a-4f0d-99a3-9c64839a749f'::uuid, 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'::text),
-- 	('37c78d5e-347c-46ba-a70c-21d99917d75e'::uuid, 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'::text),
-- 	('9cbe0e49-5c2d-41cd-96bc-586a894803b8'::uuid, 'Suites', 'Généralités sur les suites', null::text),
-- 	('2b9ee139-76cc-41c5-a696-bce1d08aa07e'::uuid, 'Suites', 'Généralités sur les suites', 'sens de variation'::text),
-- 	('9371f836-a871-4e6a-9c6e-aecb38696229'::uuid, 'Suites', 'Généralités sur les suites', 'sens de variation'::text),
-- 	('97ef3367-7ad6-4955-8e6e-979722e34c89'::uuid, 'Suites', 'Généralités sur les suites', 'sens de variation'::text),
-- 	('ba77e306-c810-4150-98a8-c9649423c4cc'::uuid, 'Suites', 'Limites de suites', 'définition'::text),
-- 	('494426b8-f625-45d4-bac6-972a78a3e758'::uuid, 'Suites', 'Limites de suites', 'définition'::text),
-- 	('2e6b5733-11ef-4cc8-bb4e-576e1c29bf17'::uuid, 'Suites', 'Suites arithmétiques', 'définition'::text),
-- 	('d60b13b6-ad3d-430e-8fd6-96058a616b10'::uuid, 'Suites', 'Suites arithmétiques', 'terme général'::text),
-- 	('d3e06ee8-c863-46ab-834a-573c5e03d730'::uuid, 'Suites', 'Suites arithmétiques', 'terme général'::text),
-- 	('d5f82a95-cfa5-4c8e-94ac-b43002221657'::uuid, 'Suites', 'Suites arithmétiques', 'somme des termes'::text),
-- 	('87a4c384-1de1-4430-959b-c654a58c43dc'::uuid, 'Suites', 'Suites arithmétiques', 'somme des termes'::text),
-- 	('e5bcf304-ea9f-4add-971f-21678964a97b'::uuid, 'Suites', 'Suites géométriques', 'définition'::text),
-- 	('f39405e8-e6e7-41c2-8ee0-0cdc7e4affe4'::uuid, 'Suites', 'Suites géométriques', 'terme général'::text),
-- 	('bce85a8f-b47b-4f16-ad84-13c83e9a0f1b'::uuid, 'Suites', 'Suites géométriques', 'terme général'::text),
-- 	('df2538e5-7d2f-4474-83f1-c139f4719981'::uuid, 'Suites', 'Suites géométriques', 'somme des termes'::text),
-- 	('81fd9797-4e4d-4551-947d-1bfac58a45fa'::uuid, 'Suites', 'Suites géométriques', 'somme des termes'::text),
-- 	('bb7ea1ae-e8dc-4ada-8305-384584d81e71'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('01c36f90-5c4b-4ea4-9fb0-d2de97122c2f'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('70ace26c-f114-484c-96f2-9030d39cd923'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('54a012bf-b4ca-4248-aee0-010159e1fefe'::uuid, 'Suites', 'Modèles d''évolution', null::text),
-- 	('8222c89c-aadc-44d4-8d61-3cb179e45638'::uuid, 'Suites', 'Modèles d''évolution', 'seuil'::text),
-- 	('4057b985-53e1-4849-bca2-005881e0c74b'::uuid, 'Suites', 'Modèles d''évolution', null::text)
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
	('9e029e35-4f9a-4f0d-99a3-9c64839a749f', 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'),
	('37c78d5e-347c-46ba-a70c-21d99917d75e', 'Suites', 'Généralités sur les suites', 'explicite ou par récurrence'),
	('9cbe0e49-5c2d-41cd-96bc-586a894803b8', 'Suites', 'Généralités sur les suites', null),
	('2b9ee139-76cc-41c5-a696-bce1d08aa07e', 'Suites', 'Généralités sur les suites', 'sens de variation'),
	('9371f836-a871-4e6a-9c6e-aecb38696229', 'Suites', 'Généralités sur les suites', 'sens de variation'),
	('97ef3367-7ad6-4955-8e6e-979722e34c89', 'Suites', 'Généralités sur les suites', 'sens de variation'),
	('ba77e306-c810-4150-98a8-c9649423c4cc', 'Suites', 'Limites de suites', 'définition'),
	('494426b8-f625-45d4-bac6-972a78a3e758', 'Suites', 'Limites de suites', 'définition'),
	('2e6b5733-11ef-4cc8-bb4e-576e1c29bf17', 'Suites', 'Suites arithmétiques', 'définition'),
	('d60b13b6-ad3d-430e-8fd6-96058a616b10', 'Suites', 'Suites arithmétiques', 'terme général'),
	('d3e06ee8-c863-46ab-834a-573c5e03d730', 'Suites', 'Suites arithmétiques', 'terme général'),
	('d5f82a95-cfa5-4c8e-94ac-b43002221657', 'Suites', 'Suites arithmétiques', 'somme des termes'),
	('87a4c384-1de1-4430-959b-c654a58c43dc', 'Suites', 'Suites arithmétiques', 'somme des termes'),
	('e5bcf304-ea9f-4add-971f-21678964a97b', 'Suites', 'Suites géométriques', 'définition'),
	('f39405e8-e6e7-41c2-8ee0-0cdc7e4affe4', 'Suites', 'Suites géométriques', 'terme général'),
	('bce85a8f-b47b-4f16-ad84-13c83e9a0f1b', 'Suites', 'Suites géométriques', 'terme général'),
	('df2538e5-7d2f-4474-83f1-c139f4719981', 'Suites', 'Suites géométriques', 'somme des termes'),
	('81fd9797-4e4d-4551-947d-1bfac58a45fa', 'Suites', 'Suites géométriques', 'somme des termes'),
	('bb7ea1ae-e8dc-4ada-8305-384584d81e71', 'Suites', 'Modèles d''évolution', null),
	('01c36f90-5c4b-4ea4-9fb0-d2de97122c2f', 'Suites', 'Modèles d''évolution', null),
	('70ace26c-f114-484c-96f2-9030d39cd923', 'Suites', 'Modèles d''évolution', null),
	('54a012bf-b4ca-4248-aee0-010159e1fefe', 'Suites', 'Modèles d''évolution', null),
	('8222c89c-aadc-44d4-8d61-3cb179e45638', 'Suites', 'Modèles d''évolution', 'seuil'),
	('4057b985-53e1-4849-bca2-005881e0c74b', 'Suites', 'Modèles d''évolution', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('9e029e35-4f9a-4f0d-99a3-9c64839a749f', '1SPE-211'),
	('37c78d5e-347c-46ba-a70c-21d99917d75e', '1SPE-375'),
	('9cbe0e49-5c2d-41cd-96bc-586a894803b8', '1SPE-370'),
	('2b9ee139-76cc-41c5-a696-bce1d08aa07e', '1SPE-219'),
	('9371f836-a871-4e6a-9c6e-aecb38696229', '1SPE-219'),
	('97ef3367-7ad6-4955-8e6e-979722e34c89', '1SPE-219'),
	('ba77e306-c810-4150-98a8-c9649423c4cc', '1SPE-220'),
	('494426b8-f625-45d4-bac6-972a78a3e758', '1SPE-231'),
	('2e6b5733-11ef-4cc8-bb4e-576e1c29bf17', '1SPE-213'),
	('d60b13b6-ad3d-430e-8fd6-96058a616b10', '1SPE-371'),
	('d3e06ee8-c863-46ab-834a-573c5e03d730', '1SPE-371'),
	('d5f82a95-cfa5-4c8e-94ac-b43002221657', '1SPE-226'),
	('87a4c384-1de1-4430-959b-c654a58c43dc', '1SPE-226'),
	('e5bcf304-ea9f-4add-971f-21678964a97b', '1SPE-216'),
	('f39405e8-e6e7-41c2-8ee0-0cdc7e4affe4', '1SPE-373'),
	('bce85a8f-b47b-4f16-ad84-13c83e9a0f1b', '1SPE-373'),
	('df2538e5-7d2f-4474-83f1-c139f4719981', '1SPE-227'),
	('81fd9797-4e4d-4551-947d-1bfac58a45fa', '1SPE-227'),
	('bb7ea1ae-e8dc-4ada-8305-384584d81e71', '1SPE-379'),
	('01c36f90-5c4b-4ea4-9fb0-d2de97122c2f', '1SPE-230'),
	('70ace26c-f114-484c-96f2-9030d39cd923', '1SPE-379'),
	('54a012bf-b4ca-4248-aee0-010159e1fefe', '1SPE-230'),
	('8222c89c-aadc-44d4-8d61-3cb179e45638', '1SPE-237'),
	('4057b985-53e1-4849-bca2-005881e0c74b', '1SPE-379');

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
