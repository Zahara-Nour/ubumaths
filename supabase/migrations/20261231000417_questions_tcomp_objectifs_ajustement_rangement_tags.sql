-- ============================================================================
-- Lot tcomp-objectifs-ajustement : nœud et tag de 18 modèle(s)
-- ============================================================================
--   8edc033d « Déterminer un coefficient de corrélation » (tcomp-objectifs-ajustement-correlation/O05-a-la-calculatrice.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   4c6c7760 « Associer un nuage à son coefficient de corrélation » (tcomp-objectifs-ajustement-correlation/O06-nuage-et-valeur.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   5815f81c « Interpréter un coefficient de corrélation : cas 1 » (tcomp-objectifs-ajustement-correlation/O07a-ce-que-dit-r.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   c5dd9724 « Interpréter un coefficient de corrélation : cas 2 » (tcomp-objectifs-ajustement-correlation/O07b-comparer-des-series.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   a23661ce « Distinguer une corrélation d'un lien de cause à effet » (tcomp-objectifs-ajustement-correlation/O08-correlation-ou-cause.json) → TCOMP-322, sur « Statistiques > Statistique à deux variables > coefficient de corrélation »
--   1240da66 « Calculer la somme des carrés des écarts » (tcomp-objectifs-ajustement-droite/O09-somme-des-carres.json) → TCOMP-321, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   851a971f « Choisir la meilleure droite au sens des moindres carrés » (tcomp-objectifs-ajustement-droite/O10-la-meilleure-droite.json) → TCOMP-321, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   1d8631fd « Déterminer la droite des moindres carrés » (tcomp-objectifs-ajustement-droite/O11-droite-des-moindres-carres.json) → TCOMP-327, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   dde855b2 « Déterminer la droite des moindres carrés, puis prévoir » (tcomp-objectifs-ajustement-droite/O18-ajuster-puis-prevoir.json) → TCOMP-328, sur « Statistiques > Statistique à deux variables > ajustement affine »
--   8fd29e7f « Choisir un changement de variable : cas 1 » (tcomp-objectifs-ajustement-variable/O19a-trois-nuages.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   0ebfc047 « Choisir un changement de variable : cas 2 » (tcomp-objectifs-ajustement-variable/O19b-quatre-coefficients.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   afdbbe31 « Calculer les valeurs d'une nouvelle variable » (tcomp-objectifs-ajustement-variable/O20-nouvelle-variable.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   a2386441 « Exprimer y en fonction de x après un ajustement de ln(y) » (tcomp-objectifs-ajustement-variable/O21-revenir-a-y.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   68efae3b « Estimer une valeur après un changement de variable : cas 1 » (tcomp-objectifs-ajustement-variable/O22a-logarithme.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   e1fb2d2d « Estimer une valeur après un changement de variable : cas 2 » (tcomp-objectifs-ajustement-variable/O22b-carre-ou-inverse.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   b0dacd94 « Déterminer quand une valeur est dépassée, ajustement exponentiel : cas 1 » (tcomp-objectifs-ajustement-variable/O23a-quantite-qui-augmente.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   9531f2c0 « Déterminer quand une valeur est dépassée, ajustement exponentiel : cas 2 » (tcomp-objectifs-ajustement-variable/O23b-quantite-qui-diminue.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   3ce041ef « Déterminer un ajustement exponentiel, puis prévoir » (tcomp-objectifs-ajustement-variable/O24-ajustement-exponentiel.json) → TCOMP-323, sur « Statistiques > Statistique à deux variables > changement de variable »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tcomp-objectifs-ajustement-correlation, scripts/questions/tcomp-objectifs-ajustement-droite, scripts/questions/tcomp-objectifs-ajustement-variable. État relevé en prod le 2026-12-31.
--
-- Les modèles n'existent qu'en production : en base locale, la migration ne touche aucun modèle
-- et ses vérifications le tolèrent ; elle exige TOUT ou RIEN. Prouvée par
-- tests/integration/migrations-rangement-tags.test.ts, qui rejoue CE fichier sur des copies
-- portant les vrais identifiants (fixture rangement-tags/).
--
-- Gardes : chaque modèle à ranger doit être encore en BROUILLON, SANS nœud et SANS aucun tag,
-- chaque modèle qui gagne un niveau doit avoir EXACTEMENT les niveaux du relevé, chaque modèle qui gagne un tag
-- EXACTEMENT les tags du relevé (et, dans les deux cas, le statut du relevé), sinon une retouche
-- faite depuis à la main serait écrasée. Nœud désigné par son chemin, résolu STRICTEMENT.
--
-- Accès : aucune règle (policy) ne change ; personne ne gagne ni ne perd d'accès. Un brouillon
-- rangé apparaît sous son nœud dans l'admin, les élèves ne voient rien avant sa publication ; un
-- modèle publié qui gagne un niveau est aussi proposé dans ce niveau, celui qui gagne un tag compte
-- aussi pour ce point du programme. Données d'élèves : aucune.
--
-- Rollback : retire les tags posés (ceux d'avant restent) et rend les modèles sans nœud (gardé :
-- un modèle rangé ici puis déplacé à la main, ou qui a reçu un autre tag à la main, garde son
-- nœud ET tous ses tags), rend les niveaux
-- d'avant (gardé : seulement si les niveaux sont encore ceux posés ici). Un modèle dont le statut
-- a changé depuis (publié : les élèves le voient) n'est PAS touché : le défaire à la main. Bloc éprouvé par le test d'intégration.
-- ⚠️ Coller TOUT le bloc, d'un seul envoi, entre `begin;` et `commit;` (ou `psql -1 -v
-- ON_ERROR_STOP=1 -f`). Le bloc éteint puis rallume le trigger `updated_at` : joué en partie, il
-- le laisserait éteint. Il ne porte pas lui-même `begin`/`commit` : les tests le jouent dans leur
-- propre transaction (tests/helpers/database/migration-rollback.ts).
-- ROLLBACK:BEGIN
-- set local lock_timeout = '5s';
-- select pg_advisory_xact_lock(hashtextextended('question_template_points:' || r.id::text, 0))
--   from (values ('0ebfc047-2008-4ba3-ad78-524d1a645eab'::uuid), ('1240da66-86ce-4300-a96a-121ff4217832'::uuid), ('1d8631fd-870a-4ea7-a857-da3553deb16e'::uuid), ('3ce041ef-8ed4-4e71-a13c-c051e2443252'::uuid), ('4c6c7760-586f-4f91-ac55-804a934f8daf'::uuid), ('5815f81c-57f8-4acf-a984-ad0ceaf5f949'::uuid), ('68efae3b-f6dd-4c78-a093-6a9b11c6e457'::uuid), ('851a971f-22f6-45dd-920b-208a8e97fca2'::uuid), ('8edc033d-18be-4297-bdb2-10a8a826860e'::uuid), ('8fd29e7f-cccb-4297-bb68-3768de2d4b4d'::uuid), ('9531f2c0-fc31-427c-ac3f-2f8ab9ef3e75'::uuid), ('a23661ce-76bd-4a9f-abdb-551ce68eeb4b'::uuid), ('a2386441-d64d-4704-a851-0f78616c85db'::uuid), ('afdbbe31-e342-4db5-85d2-2d0cc9f1f844'::uuid), ('b0dacd94-7a59-44dd-89db-cf91816160c5'::uuid), ('c5dd9724-a1be-410e-aeb8-c5904b0300fc'::uuid), ('dde855b2-29bf-4fba-a29c-13f827c68faf'::uuid), ('e1fb2d2d-f9f6-4cb0-bf58-d5ea84b67be8'::uuid)) as r(id)
--  order by r.id;
-- select 1 from public.question_templates
--  where id in ('0ebfc047-2008-4ba3-ad78-524d1a645eab', '1240da66-86ce-4300-a96a-121ff4217832', '1d8631fd-870a-4ea7-a857-da3553deb16e', '3ce041ef-8ed4-4e71-a13c-c051e2443252', '4c6c7760-586f-4f91-ac55-804a934f8daf', '5815f81c-57f8-4acf-a984-ad0ceaf5f949', '68efae3b-f6dd-4c78-a093-6a9b11c6e457', '851a971f-22f6-45dd-920b-208a8e97fca2', '8edc033d-18be-4297-bdb2-10a8a826860e', '8fd29e7f-cccb-4297-bb68-3768de2d4b4d', '9531f2c0-fc31-427c-ac3f-2f8ab9ef3e75', 'a23661ce-76bd-4a9f-abdb-551ce68eeb4b', 'a2386441-d64d-4704-a851-0f78616c85db', 'afdbbe31-e342-4db5-85d2-2d0cc9f1f844', 'b0dacd94-7a59-44dd-89db-cf91816160c5', 'c5dd9724-a1be-410e-aeb8-c5904b0300fc', 'dde855b2-29bf-4fba-a29c-13f827c68faf', 'e1fb2d2d-f9f6-4cb0-bf58-d5ea84b67be8') order by id for update;
-- delete from public.question_template_points q
--  using public.curriculum_points p, public.question_templates t, (values
-- 	('8edc033d-18be-4297-bdb2-10a8a826860e'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text, 'TCOMP-322', array['TCOMP-322']::text[]),
-- 	('4c6c7760-586f-4f91-ac55-804a934f8daf'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text, 'TCOMP-322', array['TCOMP-322']::text[]),
-- 	('5815f81c-57f8-4acf-a984-ad0ceaf5f949'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text, 'TCOMP-322', array['TCOMP-322']::text[]),
-- 	('c5dd9724-a1be-410e-aeb8-c5904b0300fc'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text, 'TCOMP-322', array['TCOMP-322']::text[]),
-- 	('a23661ce-76bd-4a9f-abdb-551ce68eeb4b'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text, 'TCOMP-322', array['TCOMP-322']::text[]),
-- 	('1240da66-86ce-4300-a96a-121ff4217832'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text, 'TCOMP-321', array['TCOMP-321']::text[]),
-- 	('851a971f-22f6-45dd-920b-208a8e97fca2'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text, 'TCOMP-321', array['TCOMP-321']::text[]),
-- 	('1d8631fd-870a-4ea7-a857-da3553deb16e'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text, 'TCOMP-327', array['TCOMP-327']::text[]),
-- 	('dde855b2-29bf-4fba-a29c-13f827c68faf'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text, 'TCOMP-328', array['TCOMP-328']::text[]),
-- 	('8fd29e7f-cccb-4297-bb68-3768de2d4b4d'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('0ebfc047-2008-4ba3-ad78-524d1a645eab'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('afdbbe31-e342-4db5-85d2-2d0cc9f1f844'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('a2386441-d64d-4704-a851-0f78616c85db'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('68efae3b-f6dd-4c78-a093-6a9b11c6e457'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('e1fb2d2d-f9f6-4cb0-bf58-d5ea84b67be8'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('b0dacd94-7a59-44dd-89db-cf91816160c5'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('9531f2c0-fc31-427c-ac3f-2f8ab9ef3e75'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[]),
-- 	('3ce041ef-8ed4-4e71-a13c-c051e2443252'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text, 'TCOMP-323', array['TCOMP-323']::text[])
--  ) as r(id, branche, notion, sous_notion, code, poses)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code
--    and t.id = r.id and t.status = 'draft'
--    and not exists (select 1 from public.question_template_points a
--                      join public.curriculum_points c on c.id = a.point_id
--                     where a.template_id = r.id and (c.code = any (r.poses)) is not true)
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('8edc033d-18be-4297-bdb2-10a8a826860e'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('4c6c7760-586f-4f91-ac55-804a934f8daf'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('5815f81c-57f8-4acf-a984-ad0ceaf5f949'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('c5dd9724-a1be-410e-aeb8-c5904b0300fc'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('a23661ce-76bd-4a9f-abdb-551ce68eeb4b'::uuid, 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'::text),
-- 	('1240da66-86ce-4300-a96a-121ff4217832'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('851a971f-22f6-45dd-920b-208a8e97fca2'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('1d8631fd-870a-4ea7-a857-da3553deb16e'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('dde855b2-29bf-4fba-a29c-13f827c68faf'::uuid, 'Statistiques', 'Statistique à deux variables', 'ajustement affine'::text),
-- 	('8fd29e7f-cccb-4297-bb68-3768de2d4b4d'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('0ebfc047-2008-4ba3-ad78-524d1a645eab'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('afdbbe31-e342-4db5-85d2-2d0cc9f1f844'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('a2386441-d64d-4704-a851-0f78616c85db'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('68efae3b-f6dd-4c78-a093-6a9b11c6e457'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('e1fb2d2d-f9f6-4cb0-bf58-d5ea84b67be8'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('b0dacd94-7a59-44dd-89db-cf91816160c5'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('9531f2c0-fc31-427c-ac3f-2f8ab9ef3e75'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text),
-- 	('3ce041ef-8ed4-4e71-a13c-c051e2443252'::uuid, 'Statistiques', 'Statistique à deux variables', 'changement de variable'::text)
--  ) as r(id, branche, notion, sous_notion)
--   join public.classification_nodes b on b.kind = 'branch' and b.parent_id is null and b.name = r.branche
--   join public.classification_nodes n on n.parent_id = b.id and n.kind = 'notion' and n.name = r.notion
--   left join public.classification_nodes s on s.parent_id = n.id and s.kind = 'subnotion' and s.name = r.sous_notion
--  where t.id = r.id
--    and t.status = 'draft'
--    and not exists (select 1 from public.question_template_points a where a.template_id = t.id)
--    and t.classification_node_id = case when r.sous_notion is null then n.id else s.id end;
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

-- Pas de `lock table` : `supabase db push` joue le fichier dans une transaction IMPLICITE, sans
-- bloc explicite : LOCK TABLE y est refusé (25P01). C'est cette transaction qui rend le fichier
-- atomique (TOUT ou RIEN) et qui borne `set local` et les verrous. Les verrous sont pris ligne
-- par ligne.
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
	('8edc033d-18be-4297-bdb2-10a8a826860e', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('4c6c7760-586f-4f91-ac55-804a934f8daf', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('5815f81c-57f8-4acf-a984-ad0ceaf5f949', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('c5dd9724-a1be-410e-aeb8-c5904b0300fc', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('a23661ce-76bd-4a9f-abdb-551ce68eeb4b', 'Statistiques', 'Statistique à deux variables', 'coefficient de corrélation'),
	('1240da66-86ce-4300-a96a-121ff4217832', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('851a971f-22f6-45dd-920b-208a8e97fca2', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('1d8631fd-870a-4ea7-a857-da3553deb16e', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('dde855b2-29bf-4fba-a29c-13f827c68faf', 'Statistiques', 'Statistique à deux variables', 'ajustement affine'),
	('8fd29e7f-cccb-4297-bb68-3768de2d4b4d', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('0ebfc047-2008-4ba3-ad78-524d1a645eab', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('afdbbe31-e342-4db5-85d2-2d0cc9f1f844', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('a2386441-d64d-4704-a851-0f78616c85db', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('68efae3b-f6dd-4c78-a093-6a9b11c6e457', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('e1fb2d2d-f9f6-4cb0-bf58-d5ea84b67be8', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('b0dacd94-7a59-44dd-89db-cf91816160c5', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('9531f2c0-fc31-427c-ac3f-2f8ab9ef3e75', 'Statistiques', 'Statistique à deux variables', 'changement de variable'),
	('3ce041ef-8ed4-4e71-a13c-c051e2443252', 'Statistiques', 'Statistique à deux variables', 'changement de variable');
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('8edc033d-18be-4297-bdb2-10a8a826860e', 'TCOMP-322'),
	('4c6c7760-586f-4f91-ac55-804a934f8daf', 'TCOMP-322'),
	('5815f81c-57f8-4acf-a984-ad0ceaf5f949', 'TCOMP-322'),
	('c5dd9724-a1be-410e-aeb8-c5904b0300fc', 'TCOMP-322'),
	('a23661ce-76bd-4a9f-abdb-551ce68eeb4b', 'TCOMP-322'),
	('1240da66-86ce-4300-a96a-121ff4217832', 'TCOMP-321'),
	('851a971f-22f6-45dd-920b-208a8e97fca2', 'TCOMP-321'),
	('1d8631fd-870a-4ea7-a857-da3553deb16e', 'TCOMP-327'),
	('dde855b2-29bf-4fba-a29c-13f827c68faf', 'TCOMP-328'),
	('8fd29e7f-cccb-4297-bb68-3768de2d4b4d', 'TCOMP-323'),
	('0ebfc047-2008-4ba3-ad78-524d1a645eab', 'TCOMP-323'),
	('afdbbe31-e342-4db5-85d2-2d0cc9f1f844', 'TCOMP-323'),
	('a2386441-d64d-4704-a851-0f78616c85db', 'TCOMP-323'),
	('68efae3b-f6dd-4c78-a093-6a9b11c6e457', 'TCOMP-323'),
	('e1fb2d2d-f9f6-4cb0-bf58-d5ea84b67be8', 'TCOMP-323'),
	('b0dacd94-7a59-44dd-89db-cf91816160c5', 'TCOMP-323'),
	('9531f2c0-fc31-427c-ac3f-2f8ab9ef3e75', 'TCOMP-323'),
	('3ce041ef-8ed4-4e71-a13c-c051e2443252', 'TCOMP-323');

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

-- ---- 3. Gardes : présence TOUT ou RIEN, brouillon, sans nœud, sans aucun tag --------------
do $garde$
declare v_presents integer; v_publies integer; v_ranges integer; v_tags integer;
begin
	select count(*) into v_presents from _qr_modeles r join public.question_templates q on q.id = r.id;
	if v_presents not in (0, 18) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 18', v_presents;
	end if;
	-- Publié entre le relevé et db:migrate : les élèves le verraient déjà, le ranger change ce
	-- qu'ils voient. Il se range alors à la main.
	select count(*) into v_publies from _qr_modeles r
	  join public.question_templates q on q.id = r.id
	 where q.status <> 'draft';
	if v_publies <> 0 then
		raise exception 'modèles plus en brouillon depuis le relevé : %', v_publies;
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
