-- ============================================================================
-- Chantier « intention-modele » : retirer la clé `options.courseQuestion` (ADR 0057, Q1 a)
-- ============================================================================
--   L'ancien marqueur « question de cours » a été remplacé par `options.intent` (remplissage :
--   20261216182641). Depuis la PR 3 (#4206, v0.155.0), plus aucun code ne le lit. Cette migration
--   le retire de `options`, et le schéma Zod strict le refuse ensuite (même PR).
--
-- DESTRUCTIVE (go de David requis) : la clé disparaît de 834 modèles en prod (relevé du
-- 2026-12-17 : toujours `true`, toujours à côté d'une `intent` : 669 course, 160 method,
-- 3 algorithm, 2 proof). Ce qui est perdu : la trace « ce modèle était marqué cours avant
-- l'ADR 0057 ». Elle n'a plus d'effet sur rien. Aucune autre colonne ni table ne la porte
-- (relevé : `variations`, `shared`, séries, séances, évaluations, réponses : zéro).
-- Le contenu, le statut, les tags et `intent` ne changent pas : `updated_at` est PRÉSERVÉ.
-- Rejouable : un second passage ne change rien.
--
-- Ordre de mise en prod : `db:migrate` aussitôt après le merge, AVANT le `deploy:prod` suivant
-- (le code de cette PR refuse la clé). Le code en prod (v0.155.0) ne la lit plus.
--
-- Données d'élèves : aucune. Accès : personne ne gagne ni ne perd d'accès ; aucune policy ne change.
--
-- Prouvée par tests/integration/intention-modele-retrait-cle.test.ts.
--
-- Rollback (aucune donnée d'élève), APPROCHÉ, comme validé par David (Q1) : la clé est remise
-- sur toutes les intentions `course`. Il ne la remet pas sur les 165 méthodes, algorithmes et
-- démonstrations qui la portaient, et l'ajoute aux cours créés sans elle. Sans conséquence :
-- aucune version du code depuis la PR 1 ne la lit (l'intention passe avant). MAIS le schéma strict
-- de cette PR la refuse (publication, `checkTemplate`) : ne jouer ce rollback qu'avec le code
-- d'avant cette PR en prod.
-- À jouer dans UNE transaction (`psql -1 -v ON_ERROR_STOP=1 -f`, ou l'éditeur SQL en un seul envoi) :
-- ROLLBACK:BEGIN
-- alter table public.question_templates disable trigger update_question_templates_updated_at;
-- update public.question_templates set options = options || '{"courseQuestion": true}'::jsonb
--  where options ->> 'intent' = 'course';
-- alter table public.question_templates enable trigger update_question_templates_updated_at;
-- ROLLBACK:END
-- ============================================================================

alter table public.question_templates disable trigger update_question_templates_updated_at;

update public.question_templates
   set options = options - 'courseQuestion'
 where options ? 'courseQuestion';

alter table public.question_templates enable trigger update_question_templates_updated_at;
