-- =============================================================================
-- Trace : « répondu en QCM » permis en révision (chantier `revision-qcm`)
-- =============================================================================
--
-- Migration ADDITIVE (élargit une règle de cohérence, ne retire rien) : le CHECK
-- `chk_trace_answered_as_choice_place` (migration 20261121234509) n'acceptait
-- « répondu en QCM » que pour une réponse corrigée par l'application
-- (`source = 'auto'`) en Saisie, Contrôle blanc, Course aux nombres ou contrôle.
-- Il accepte désormais aussi une RÉVISION (`source = 'student_self'`, lieu
-- `review`) : depuis « Lancer en QCM » (2026-12-17), l'élève y répond en QCM, et
-- la trace doit le dire comme en série. Le serveur ramène déjà la note à
-- « Difficile » (demi-réussite).
--
-- Pourquoi : sans elle, l'INSERT de la trace d'une révision en QCM est refusé
-- (23514) : la réponse manque au suivi des points du programme et la carte
-- n'entre pas au Programme.
--
-- Accès (Q6, tranchée par David le 2026-12-17) : aucune policy touchée. Personne
-- ne lit une ligne qu'il ne lisait pas avant ; seule une valeur de plus devient
-- possible dans une colonne que l'élève écrit déjà sur SES traces. Un élève qui
-- l'écrit directement par PostgREST ne fait que se déclarer en QCM (la note FSRS
-- est écrite par le serveur, pas par cette ligne).
--
-- Toujours refusé : Flash-cards, combat de la Descente, une trace sans lieu, une
-- révision déclarée `auto`, une trace auto-évaluée hors révision.
--
-- Rollback (refusera de s'appliquer s'il existe déjà une trace de révision en
-- QCM ; la remettre à faux d'abord) :
--   alter table public.skill_attempts
--     drop constraint chk_trace_answered_as_choice_place,
--     add constraint chk_trace_answered_as_choice_place check (
--       not answered_as_choice
--       or (
--         source = 'auto'
--         and coalesce(place in ('typing', 'mock_test', 'number_race', 'evaluation'), false)
--       )
--     );
-- =============================================================================

alter table public.skill_attempts
	drop constraint chk_trace_answered_as_choice_place,
	add constraint chk_trace_answered_as_choice_place check (
		not answered_as_choice
		or (
			source = 'auto'
			and coalesce(place in ('typing', 'mock_test', 'number_race', 'evaluation'), false)
		)
		or (source = 'student_self' and coalesce(place = 'review', false))
	);

comment on column public.skill_attempts.answered_as_choice is
	'Vrai si l''élève a répondu en QCM à une case posée en QCM (bonne réponse et erreurs prévues). Saisie, Contrôle blanc, Course aux nombres, contrôle, révision seulement. Faux : réponse tapée, ou trace antérieure.';
