-- =============================================================================
-- Trace : une révision corrigée par l'application, répondue en QCM
-- (chantier `objectifs-chapitre`, David, 2026-12-27)
-- =============================================================================
--
-- Migration ADDITIVE (élargit une règle de cohérence, ne retire rien) : une
-- révision en saisie ou en QCM est corrigée par l'application ; sa trace s'écrit
-- désormais `source = 'auto'` (« corrigé ») au lieu de `student_self`. Or le
-- CHECK `chk_trace_answered_as_choice_place` (migration 20261217094730)
-- n'accepte « répondu en QCM » au lieu `review` que pour `student_self` : sans
-- cette migration, la trace d'une révision en QCM serait refusée (23514) et
-- manquerait au suivi. À appliquer AVANT de déployer le code qui l'écrit.
--
-- Accès : aucune policy touchée. Personne ne lit une ligne qu'il ne lisait pas
-- avant ; l'élève pouvait déjà écrire une trace `auto` au lieu `review`.
--
-- Toujours refusé : Flash-cards, combat de la Descente, une trace sans lieu, une
-- trace auto-évaluée hors révision.
--
-- Rollback (refusera de s'appliquer s'il existe déjà une révision `auto` en QCM ;
-- la repasser en `student_self` d'abord) :
--   alter table public.skill_attempts
--     drop constraint chk_trace_answered_as_choice_place,
--     add constraint chk_trace_answered_as_choice_place check (
--       not answered_as_choice
--       or (
--         source = 'auto'
--         and coalesce(place in ('typing', 'mock_test', 'number_race', 'evaluation'), false)
--       )
--       or (source = 'student_self' and coalesce(place = 'review', false))
--     );
-- =============================================================================

-- Ne pas bloquer les réponses des élèves derrière une longue transaction
set local lock_timeout = '5s';

alter table public.skill_attempts
	drop constraint chk_trace_answered_as_choice_place,
	add constraint chk_trace_answered_as_choice_place check (
		not answered_as_choice
		or (
			source = 'auto'
			and coalesce(
				place in ('typing', 'mock_test', 'number_race', 'evaluation', 'review'),
				false
			)
		)
		or (source = 'student_self' and coalesce(place = 'review', false))
	);
