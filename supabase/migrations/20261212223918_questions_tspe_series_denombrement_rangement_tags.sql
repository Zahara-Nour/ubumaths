-- ============================================================================
-- Lot tspe-series-denombrement : nœud et tag de 21 modèle(s)
-- ============================================================================
--   469b3b9b « Cours : principe additif et principe multiplicatif » (A1-cours-carte-principes-additif-multiplicatif.json) → TSPE-305, sur « Dénombrement > Principes de dénombrement > principes additif et multiplicatif »
--   e2467b24 « Cours : quand ajouter les cardinaux de deux ensembles » (A2-cours-quand-ajouter-les-cardinaux.json) → TSPE-305, sur « Dénombrement > Principes de dénombrement > principes additif et multiplicatif »
--   21822e75 « Cours : éléments et cardinal d'un produit cartésien » (A3-cours-elements-du-produit-cartesien.json) → TSPE-540, sur « Ensembles > Cardinal et produit cartésien > produit cartésien »
--   bf7c214c « Cours : nombre de k-uplets et de parties d'un ensemble » (B1-cours-carte-k-uplets-et-parties.json) → TSPE-307, sur « Dénombrement > Principes de dénombrement > k-uplets »
--   8ea76767 « Cours : associer les parties d'un ensemble à des mots binaires » (B2-cours-parties-mots-binaires-chemins.json) → TSPE-544, sur « Dénombrement > Principes de dénombrement > parties d'un ensemble »
--   55847c37 « Cours : k-uplets d'éléments distincts et permutations » (C1-cours-carte-k-uplets-distincts-permutations.json) → TSPE-309, sur « Dénombrement > Arrangements et permutations > arrangements »
--   290ace67 « Cours : la formule des k-uplets d'éléments distincts » (C2-cours-formule-k-uplets-distincts.json) → TSPE-309, sur « Dénombrement > Arrangements et permutations > arrangements »
--   ec108a57 « Cours : permutations d'un ensemble et 0! » (C3-cours-permutations-et-zero-factorielle.json) → TSPE-311, sur « Dénombrement > Arrangements et permutations > permutations »
--   7d645e1a « Cours : combinaisons et formule du coefficient binomial » (D1-cours-carte-combinaisons.json) → TSPE-312, sur « Dénombrement > Combinaisons > combinaisons »
--   ff26099d « Cours : combinaison ou liste ordonnée (vrai ou faux) » (D2-cours-vrai-faux-ordre-et-combinaisons.json) → TSPE-312, sur « Dénombrement > Combinaisons > combinaisons »
--   a764137a « Cours : représenter une combinaison par un mot ou un chemin » (D3-cours-combinaison-mot-ou-chemin.json) → TSPE-545, sur « Dénombrement > Combinaisons > combinaisons »
--   c65d8590 « Cours : valeurs, symétrie et relation de Pascal des coefficients binomiaux » (E1-cours-carte-coefficients-binomiaux-pascal.json) → TSPE-547, sur « Dénombrement > Combinaisons > triangle de Pascal »
--   9b11c40f « Cours : reconnaître la relation de Pascal » (E2-cours-relation-de-pascal.json) → TSPE-316, sur « Dénombrement > Combinaisons > triangle de Pascal »
--   cbe5b289 « Cours : symétrie des coefficients binomiaux » (E3-cours-symetrie-coefficients-binomiaux.json) → TSPE-315, sur « Dénombrement > Combinaisons > coefficients binomiaux »
--   e3ec30cc « Démontrer que la somme des coefficients binomiaux vaut 2 puissance n » (F1-demonstration-somme-des-coefficients-binomiaux.json) → TSPE-320, sur « Dénombrement > Principes de dénombrement > parties d'un ensemble »
--   e2ccbd07 « Méthode : dénombrer avec « au moins un » » (G1-methode-au-moins-un.json) → TSPE-318, sur « Dénombrement > Problèmes de dénombrement »
--   c923756d « Méthode : dénombrer avec « exactement » dans deux groupes » (G2-methode-exactement-k-produit-de-combinaisons.json) → TSPE-318, sur « Dénombrement > Problèmes de dénombrement »
--   ded7cf3a « Méthode : choisir un arbre, un tableau ou un diagramme » (G3-methode-arbre-tableau-ou-diagramme.json) → TSPE-317, sur « Dénombrement > Problèmes de dénombrement »
--   6af4b7a4 « Dénombrer en informatique : mots binaires et mots de passe » (H1-probleme-denombrer-en-informatique.json) → TSPE-319, sur « Dénombrement > Problèmes de dénombrement »
--   be10397e « Dénombrer en génétique : séquences de bases » (H2-probleme-denombrer-en-genetique.json) → TSPE-319, sur « Dénombrement > Problèmes de dénombrement »
--   d3d0a901 « Dénombrer dans les jeux : tournois et mains de cartes » (H3-probleme-denombrer-dans-les-jeux.json) → TSPE-319, sur « Dénombrement > Problèmes de dénombrement »
--   Chaque modèle porte au plus UN point par programme (ADR 0020), posé sur son nœud ou sur la
--   notion de ce nœud (question_template_points_check_rules). Ni le contenu, ni le statut ne changent :
--   `updated_at` est PRÉSERVÉ.
-- ============================================================================
-- Fichier GÉNÉRÉ par scripts/questions/migration-rangement.ts — ne pas éditer à la main.
-- Source : scripts/questions/tspe-series-denombrement. État relevé en prod le 2026-12-12.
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
--   from (values ('21822e75-6946-4fd5-a2df-4b2227f511d6'::uuid), ('290ace67-1df4-490d-9e21-ee2b81e7a7c5'::uuid), ('469b3b9b-039b-4b0f-855d-61292672e26c'::uuid), ('55847c37-ee59-4744-8584-07daf70c90ec'::uuid), ('6af4b7a4-0e98-4d3b-9b10-cf8976379eaf'::uuid), ('7d645e1a-2899-44ce-b701-1741a4b8e4cf'::uuid), ('8ea76767-ec2e-466c-8426-7d45dc0e7386'::uuid), ('9b11c40f-2f6f-4247-afc9-313d489d720a'::uuid), ('a764137a-2de4-4ff1-b297-084399ee19ad'::uuid), ('be10397e-5cd9-44b2-bebd-0cefd53a2d76'::uuid), ('bf7c214c-5096-4fe3-9cc7-1b4edac9fd33'::uuid), ('c65d8590-caea-4a3d-b3b2-49c4769d32b9'::uuid), ('c923756d-838e-4614-ba1f-450018e81209'::uuid), ('cbe5b289-b2f9-495c-9439-fbd5f5642bef'::uuid), ('d3d0a901-15fc-4fea-ac7f-ffdd47d8e13f'::uuid), ('ded7cf3a-0385-4858-818d-8a32a0bca68b'::uuid), ('e2467b24-30bc-4a7c-88cb-bed6bd879492'::uuid), ('e2ccbd07-a7b9-4d80-83f5-04eb9f1bf482'::uuid), ('e3ec30cc-58ee-430e-bb8a-2d2e1dae87dc'::uuid), ('ec108a57-d8bd-41e9-9c2f-6460063efb05'::uuid), ('ff26099d-e693-46bf-a24e-966ee05d0a64'::uuid)) as r(id)
--  order by r.id;
-- delete from public.question_template_points q
--  using public.curriculum_points p, (values
-- 	('469b3b9b-039b-4b0f-855d-61292672e26c'::uuid, 'TSPE-305'),
-- 	('e2467b24-30bc-4a7c-88cb-bed6bd879492'::uuid, 'TSPE-305'),
-- 	('21822e75-6946-4fd5-a2df-4b2227f511d6'::uuid, 'TSPE-540'),
-- 	('bf7c214c-5096-4fe3-9cc7-1b4edac9fd33'::uuid, 'TSPE-307'),
-- 	('8ea76767-ec2e-466c-8426-7d45dc0e7386'::uuid, 'TSPE-544'),
-- 	('55847c37-ee59-4744-8584-07daf70c90ec'::uuid, 'TSPE-309'),
-- 	('290ace67-1df4-490d-9e21-ee2b81e7a7c5'::uuid, 'TSPE-309'),
-- 	('ec108a57-d8bd-41e9-9c2f-6460063efb05'::uuid, 'TSPE-311'),
-- 	('7d645e1a-2899-44ce-b701-1741a4b8e4cf'::uuid, 'TSPE-312'),
-- 	('ff26099d-e693-46bf-a24e-966ee05d0a64'::uuid, 'TSPE-312'),
-- 	('a764137a-2de4-4ff1-b297-084399ee19ad'::uuid, 'TSPE-545'),
-- 	('c65d8590-caea-4a3d-b3b2-49c4769d32b9'::uuid, 'TSPE-547'),
-- 	('9b11c40f-2f6f-4247-afc9-313d489d720a'::uuid, 'TSPE-316'),
-- 	('cbe5b289-b2f9-495c-9439-fbd5f5642bef'::uuid, 'TSPE-315'),
-- 	('e3ec30cc-58ee-430e-bb8a-2d2e1dae87dc'::uuid, 'TSPE-320'),
-- 	('e2ccbd07-a7b9-4d80-83f5-04eb9f1bf482'::uuid, 'TSPE-318'),
-- 	('c923756d-838e-4614-ba1f-450018e81209'::uuid, 'TSPE-318'),
-- 	('ded7cf3a-0385-4858-818d-8a32a0bca68b'::uuid, 'TSPE-317'),
-- 	('6af4b7a4-0e98-4d3b-9b10-cf8976379eaf'::uuid, 'TSPE-319'),
-- 	('be10397e-5cd9-44b2-bebd-0cefd53a2d76'::uuid, 'TSPE-319'),
-- 	('d3d0a901-15fc-4fea-ac7f-ffdd47d8e13f'::uuid, 'TSPE-319')
--  ) as r(id, code)
--  where q.template_id = r.id and p.id = q.point_id and p.code = r.code;
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates t set classification_node_id = null
--   from (values
-- 	('469b3b9b-039b-4b0f-855d-61292672e26c'::uuid, 'Dénombrement', 'Principes de dénombrement', 'principes additif et multiplicatif'::text),
-- 	('e2467b24-30bc-4a7c-88cb-bed6bd879492'::uuid, 'Dénombrement', 'Principes de dénombrement', 'principes additif et multiplicatif'::text),
-- 	('21822e75-6946-4fd5-a2df-4b2227f511d6'::uuid, 'Ensembles', 'Cardinal et produit cartésien', 'produit cartésien'::text),
-- 	('bf7c214c-5096-4fe3-9cc7-1b4edac9fd33'::uuid, 'Dénombrement', 'Principes de dénombrement', 'k-uplets'::text),
-- 	('8ea76767-ec2e-466c-8426-7d45dc0e7386'::uuid, 'Dénombrement', 'Principes de dénombrement', 'parties d''un ensemble'::text),
-- 	('55847c37-ee59-4744-8584-07daf70c90ec'::uuid, 'Dénombrement', 'Arrangements et permutations', 'arrangements'::text),
-- 	('290ace67-1df4-490d-9e21-ee2b81e7a7c5'::uuid, 'Dénombrement', 'Arrangements et permutations', 'arrangements'::text),
-- 	('ec108a57-d8bd-41e9-9c2f-6460063efb05'::uuid, 'Dénombrement', 'Arrangements et permutations', 'permutations'::text),
-- 	('7d645e1a-2899-44ce-b701-1741a4b8e4cf'::uuid, 'Dénombrement', 'Combinaisons', 'combinaisons'::text),
-- 	('ff26099d-e693-46bf-a24e-966ee05d0a64'::uuid, 'Dénombrement', 'Combinaisons', 'combinaisons'::text),
-- 	('a764137a-2de4-4ff1-b297-084399ee19ad'::uuid, 'Dénombrement', 'Combinaisons', 'combinaisons'::text),
-- 	('c65d8590-caea-4a3d-b3b2-49c4769d32b9'::uuid, 'Dénombrement', 'Combinaisons', 'triangle de Pascal'::text),
-- 	('9b11c40f-2f6f-4247-afc9-313d489d720a'::uuid, 'Dénombrement', 'Combinaisons', 'triangle de Pascal'::text),
-- 	('cbe5b289-b2f9-495c-9439-fbd5f5642bef'::uuid, 'Dénombrement', 'Combinaisons', 'coefficients binomiaux'::text),
-- 	('e3ec30cc-58ee-430e-bb8a-2d2e1dae87dc'::uuid, 'Dénombrement', 'Principes de dénombrement', 'parties d''un ensemble'::text),
-- 	('e2ccbd07-a7b9-4d80-83f5-04eb9f1bf482'::uuid, 'Dénombrement', 'Problèmes de dénombrement', null::text),
-- 	('c923756d-838e-4614-ba1f-450018e81209'::uuid, 'Dénombrement', 'Problèmes de dénombrement', null::text),
-- 	('ded7cf3a-0385-4858-818d-8a32a0bca68b'::uuid, 'Dénombrement', 'Problèmes de dénombrement', null::text),
-- 	('6af4b7a4-0e98-4d3b-9b10-cf8976379eaf'::uuid, 'Dénombrement', 'Problèmes de dénombrement', null::text),
-- 	('be10397e-5cd9-44b2-bebd-0cefd53a2d76'::uuid, 'Dénombrement', 'Problèmes de dénombrement', null::text),
-- 	('d3d0a901-15fc-4fea-ac7f-ffdd47d8e13f'::uuid, 'Dénombrement', 'Problèmes de dénombrement', null::text)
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
	('469b3b9b-039b-4b0f-855d-61292672e26c', 'Dénombrement', 'Principes de dénombrement', 'principes additif et multiplicatif'),
	('e2467b24-30bc-4a7c-88cb-bed6bd879492', 'Dénombrement', 'Principes de dénombrement', 'principes additif et multiplicatif'),
	('21822e75-6946-4fd5-a2df-4b2227f511d6', 'Ensembles', 'Cardinal et produit cartésien', 'produit cartésien'),
	('bf7c214c-5096-4fe3-9cc7-1b4edac9fd33', 'Dénombrement', 'Principes de dénombrement', 'k-uplets'),
	('8ea76767-ec2e-466c-8426-7d45dc0e7386', 'Dénombrement', 'Principes de dénombrement', 'parties d''un ensemble'),
	('55847c37-ee59-4744-8584-07daf70c90ec', 'Dénombrement', 'Arrangements et permutations', 'arrangements'),
	('290ace67-1df4-490d-9e21-ee2b81e7a7c5', 'Dénombrement', 'Arrangements et permutations', 'arrangements'),
	('ec108a57-d8bd-41e9-9c2f-6460063efb05', 'Dénombrement', 'Arrangements et permutations', 'permutations'),
	('7d645e1a-2899-44ce-b701-1741a4b8e4cf', 'Dénombrement', 'Combinaisons', 'combinaisons'),
	('ff26099d-e693-46bf-a24e-966ee05d0a64', 'Dénombrement', 'Combinaisons', 'combinaisons'),
	('a764137a-2de4-4ff1-b297-084399ee19ad', 'Dénombrement', 'Combinaisons', 'combinaisons'),
	('c65d8590-caea-4a3d-b3b2-49c4769d32b9', 'Dénombrement', 'Combinaisons', 'triangle de Pascal'),
	('9b11c40f-2f6f-4247-afc9-313d489d720a', 'Dénombrement', 'Combinaisons', 'triangle de Pascal'),
	('cbe5b289-b2f9-495c-9439-fbd5f5642bef', 'Dénombrement', 'Combinaisons', 'coefficients binomiaux'),
	('e3ec30cc-58ee-430e-bb8a-2d2e1dae87dc', 'Dénombrement', 'Principes de dénombrement', 'parties d''un ensemble'),
	('e2ccbd07-a7b9-4d80-83f5-04eb9f1bf482', 'Dénombrement', 'Problèmes de dénombrement', null),
	('c923756d-838e-4614-ba1f-450018e81209', 'Dénombrement', 'Problèmes de dénombrement', null),
	('ded7cf3a-0385-4858-818d-8a32a0bca68b', 'Dénombrement', 'Problèmes de dénombrement', null),
	('6af4b7a4-0e98-4d3b-9b10-cf8976379eaf', 'Dénombrement', 'Problèmes de dénombrement', null),
	('be10397e-5cd9-44b2-bebd-0cefd53a2d76', 'Dénombrement', 'Problèmes de dénombrement', null),
	('d3d0a901-15fc-4fea-ac7f-ffdd47d8e13f', 'Dénombrement', 'Problèmes de dénombrement', null);
-- Les points du lot : un par programme, aucun pour un modèle rangé sans tag
drop table if exists pg_temp._qr_tags;
create temporary table _qr_tags (
	id uuid not null references _qr_modeles (id),
	code text not null,
	point_id uuid,
	primary key (id, code)
);
insert into _qr_tags (id, code) values
	('469b3b9b-039b-4b0f-855d-61292672e26c', 'TSPE-305'),
	('e2467b24-30bc-4a7c-88cb-bed6bd879492', 'TSPE-305'),
	('21822e75-6946-4fd5-a2df-4b2227f511d6', 'TSPE-540'),
	('bf7c214c-5096-4fe3-9cc7-1b4edac9fd33', 'TSPE-307'),
	('8ea76767-ec2e-466c-8426-7d45dc0e7386', 'TSPE-544'),
	('55847c37-ee59-4744-8584-07daf70c90ec', 'TSPE-309'),
	('290ace67-1df4-490d-9e21-ee2b81e7a7c5', 'TSPE-309'),
	('ec108a57-d8bd-41e9-9c2f-6460063efb05', 'TSPE-311'),
	('7d645e1a-2899-44ce-b701-1741a4b8e4cf', 'TSPE-312'),
	('ff26099d-e693-46bf-a24e-966ee05d0a64', 'TSPE-312'),
	('a764137a-2de4-4ff1-b297-084399ee19ad', 'TSPE-545'),
	('c65d8590-caea-4a3d-b3b2-49c4769d32b9', 'TSPE-547'),
	('9b11c40f-2f6f-4247-afc9-313d489d720a', 'TSPE-316'),
	('cbe5b289-b2f9-495c-9439-fbd5f5642bef', 'TSPE-315'),
	('e3ec30cc-58ee-430e-bb8a-2d2e1dae87dc', 'TSPE-320'),
	('e2ccbd07-a7b9-4d80-83f5-04eb9f1bf482', 'TSPE-318'),
	('c923756d-838e-4614-ba1f-450018e81209', 'TSPE-318'),
	('ded7cf3a-0385-4858-818d-8a32a0bca68b', 'TSPE-317'),
	('6af4b7a4-0e98-4d3b-9b10-cf8976379eaf', 'TSPE-319'),
	('be10397e-5cd9-44b2-bebd-0cefd53a2d76', 'TSPE-319'),
	('d3d0a901-15fc-4fea-ac7f-ffdd47d8e13f', 'TSPE-319');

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
	if v_presents not in (0, 21) then
		raise exception 'identifiants partiellement présents : % modèle(s) sur 21', v_presents;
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
