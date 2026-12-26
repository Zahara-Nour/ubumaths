-- Réponse tapée admise au lieu `descente` (V361)
-- ===============================================
--
-- Le combat de la Descente envoie la réponse case par case depuis l'étape 3, mais
-- `chk_trace_answer_by_place` (20261111092522) ne l'admettait qu'en Saisie, Contrôle blanc et
-- Course aux nombres : la trace entière était refusée (23514), la réponse ne comptait pas dans
-- le suivi des points.
--
-- Question d'accès (tranchée par David le 2026-12-24) : le prof lit ce que ses élèves tapent en
-- combat, comme en Saisie. Lecteurs : l'élève, son prof, l'admin ; aucun autre élève. Aucune
-- policy touchée : l'élève n'écrit toujours pas lui-même une trace `descente`. La purge de fin
-- d'année (`purge_trace_answers`) ne filtre pas le lieu : elle couvre ces réponses.
--
-- Additive : la contrainte s'élargit, toute ligne existante la respecte déjà.
--
-- Rollback (⚠️ EFFACE les réponses tapées en combat ; réussi / raté restent) :
--   begin;
--   update public.skill_attempts set answer_parts = null, part_verdicts = null
--     where place = 'descente';
--   alter table public.skill_attempts
--     drop constraint chk_trace_answer_by_place,
--     add constraint chk_trace_answer_by_place check (
--       answer_parts is null
--       or coalesce(place in ('typing', 'mock_test', 'number_race'), false)
--     );
--   comment on column public.skill_attempts.answer_parts is
--     'Réponse de l''élève, une chaîne par case (50 cases, 2 000 caractères par case, 10 000 en tout au plus). Saisie, Contrôle blanc, Course aux nombres seulement. Purgée en fin d''année scolaire.';
--   commit;
--
-- Tests : tests/integration/descente-combat.test.ts, traces-lieu-durees-reponses.test.ts

set local lock_timeout = '5s';

alter table public.skill_attempts
	drop constraint chk_trace_answer_by_place,
	add constraint chk_trace_answer_by_place check (
		answer_parts is null
		or coalesce(place in ('typing', 'mock_test', 'number_race', 'descente'), false)
	);

comment on column public.skill_attempts.answer_parts is
	'Réponse de l''élève, une chaîne par case (50 cases, 2 000 caractères par case, 10 000 en tout au plus). Saisie, Contrôle blanc, Course aux nombres, combat de la Descente seulement. Purgée en fin d''année scolaire.';
