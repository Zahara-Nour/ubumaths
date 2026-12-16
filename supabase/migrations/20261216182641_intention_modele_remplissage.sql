-- ============================================================================
-- Chantier « intention-modele » : remplir `options.intent` des modèles existants (ADR 0057)
-- ============================================================================
--   Chaque modèle (publié ou brouillon) qui n'a pas encore d'intention en reçoit une, déduite de
--   ses signes, du plus précis au plus vague (ADR 0057, décision 5, règle validée par David le
--   2026-12-16) :
--     1. les 3 modèles arbitrés par David (ci-dessous)               → algorithm ;
--     2. titre « Méthode : »                                         → method ;
--     3. carte de cours (type course_card)                           → course ;
--        (une carte n'a que Cours ou Méthode, comme dans l'éditeur et `readIntent`)
--     4. point du programme de type `demonstration`                  → proof ;
--     5. point de type `algorithme` : marqué cours SANS programme    → course,
--                                     sinon                          → algorithm ;
--     6. marqueur `courseQuestion` vrai, ou titre « Cours : »        → course ;
--     7. rien de tout cela : application, AUCUNE clé écrite.
--   Un « programme » = un bloc ```python ou ```blockly dans les variations ou le tronc commun.
--
-- Arbitrage des 7 conflits (relevé de la prod du 2026-12-16, journal
-- docs/wip/intention-modele-progress.md § 4), tranché par David le 2026-12-16 :
--     ee0bb30c Balayage : la condition d'arrêt de la boucle      → algorithm (règle : course)
--     2e131398 Scratch : compléter une simulation de deux dés    → algorithm (règle : course)
--     9f4ddef8 Scratch : que simule ce programme ?               → algorithm (règle : course)
--     6c0ffedf Cours : croissances comparées de l'exponentielle  → course (carte de cours, étape 3)
--   Les trois autres suivent la règle : les deux « Démontrer la somme… » → proof, « Méthode : trouver
--   un seuil… » → method.
--
-- Additive : `courseQuestion` est GARDÉ (le code en prod avant la PR 1 le lit encore ; son retrait
-- est la PR 3). Un modèle qui porte déjà `intent` (écrit par l'éditeur ou un script depuis la PR 1)
-- n'est pas touché. Ni le contenu, ni le statut, ni les tags ne changent : `updated_at` est PRÉSERVÉ.
-- Rejouable : un second passage ne change rien.
--
-- Ordre de mise en prod : APRÈS le `deploy:prod` qui livre la PR 1 (#4183). L'éditeur JSON du code
-- d'avant refuse une clé `intent` inconnue (schéma strict).
--
-- Données d'élèves : aucune. Effet pour les élèves (`isCourseQuestion` = Cours ou Méthode, ADR 0057) :
--   - une méthode qui n'était pas marquée cours sort du paquet de révision Programme ; elle reste dans
--     le paquet de son chapitre (relevé : les 267 sont toutes dans une série de chapitre) ;
--   - 5 modèles marqués cours qui deviennent Démonstration ou Algorithme (les 3 arbitrés, les 2
--     « Démontrer la somme… ») cessent d'être des questions de cours et ENTRENT dans ce paquet.
-- Relevé de la prod du 2026-12-16 : aucun titre « Méthode : » ou « Cours : » à espace insécable,
-- aucun `courseQuestion` en chaîne, aucune carte dont `type` et `courseCard` divergent.
--
-- Accès : personne ne gagne ni ne perd d'accès (ADR 0057, « Question d'accès ») : l'intention vit
-- dans `options`, déjà lisible avec le modèle. Aucune règle (policy) ne change.
--
-- Prouvée par tests/integration/intention-modele-remplissage.test.ts (modèles fictifs pour chaque
-- étape, copies des 4 identifiants arbitrés, rollback rejoué).
--
-- Rollback (aucune donnée d'élève). Il retire `intent` des modèles créés AVANT la PR 1
-- (2026-12-16 14:39 UTC) : aucun d'eux ne pouvait le porter autrement que par cette migration tant
-- que la PR 1 n'était pas en prod. Les modèles créés depuis gardent le leur. Sans `intent`, la
-- lecture retombe sur `courseQuestion` (gardé) : un cours reste un cours, une méthode non marquée,
-- une démonstration ou un algorithme redeviennent des applications. Valable jusqu'à la PR 3.
-- Limite : il efface aussi une intention choisie dans l'éditeur, après le `deploy:prod`, sur un
-- modèle créé avant la PR 1 ; l'éditeur ayant retiré son `courseQuestion`, ce modèle redevient une
-- application. Relever ces modèles avant de le jouer (`updated_at` postérieur au `db:migrate`).
-- À jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates set options = options - 'intent'
--  where options ? 'intent' and created_at < '2026-12-16 14:39:02+00';
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

alter table public.question_templates disable trigger update_question_templates_updated_at;

with signes as (
	select
		t.id,
		t.id = any (array[
			'ee0bb30c-5d44-4edb-9c64-6244751b0976',
			'2e131398-4d34-41a0-862c-b189b94c6e1d',
			'9f4ddef8-eac7-4aba-8789-0365acb0c435'
		]::uuid[]) as arbitre_algorithme,
		t.title like 'Méthode :%' as titre_methode,
		t.title like 'Cours :%' as titre_cours,
		t.type = 'course_card' as carte,
		coalesce(t.options ->> 'courseQuestion', '') = 'true' as marqueur_cours,
		(t.variations::text || coalesce(t.shared::text, '')) ~ '```(python|blockly)' as programme,
		exists (
			select 1 from public.question_template_points q
			  join public.curriculum_points c on c.id = q.point_id
			 where q.template_id = t.id and c.kind = 'demonstration'
		) as point_demonstration,
		exists (
			select 1 from public.question_template_points q
			  join public.curriculum_points c on c.id = q.point_id
			 where q.template_id = t.id and c.kind = 'algorithme'
		) as point_algorithme
	from public.question_templates t
	where not (coalesce(t.options, '{}'::jsonb) ? 'intent')
),
intentions as (
	select id,
		case
			when arbitre_algorithme then 'algorithm'
			when titre_methode then 'method'
			when carte then 'course'
			when point_demonstration then 'proof'
			when point_algorithme and marqueur_cours and not programme then 'course'
			when point_algorithme then 'algorithm'
			when marqueur_cours or titre_cours then 'course'
		end as intent
	from signes
)
update public.question_templates t
   set options = coalesce(t.options, '{}'::jsonb) || jsonb_build_object('intent', i.intent)
  from intentions i
 where i.id = t.id and i.intent is not null;

alter table public.question_templates enable trigger update_question_templates_updated_at;
