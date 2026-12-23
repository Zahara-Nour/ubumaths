-- Lieu de trace `recreation`, réservé au serveur
-- ==============================================
--
-- Chantier `regles-reponses`, PR 3 (ADR 0060) : une réponse donnée en récréation compte comme
-- les autres. Premier jeu : les Comptes de Mère Ubu (`POST /api/games/comptes`), où le serveur
-- retire la grille et la rejuge avant d'écrire la trace au client service.
--
-- - CHECK `chk_trace_place_values` : une valeur de plus, `recreation`.
-- - Policy `skill_attempts_insert_own_student` : l'élève ne peut pas écrire ce lieu lui-même,
--   comme `evaluation`, `descente`, `grand_prix` et `czar`. Rien d'autre ne change.
--
-- Question d'accès : personne ne lit rien de plus qu'avant ; les traces de récréation ont les
-- mêmes lecteurs que les autres (l'élève, son professeur, l'admin). Aucune donnée touchée.
--
-- Rollback (les traces de récréation redeviennent sans lieu) :
--   begin;
--   update public.skill_attempts set place = null where place = 'recreation';
--   alter table public.skill_attempts drop constraint chk_trace_place_values;
--   alter table public.skill_attempts add constraint chk_trace_place_values check (
--     place is null
--     or place in ('flash_cards', 'typing', 'mock_test', 'number_race', 'review', 'evaluation',
--       'descente', 'grand_prix', 'czar')
--   );
--   alter policy "skill_attempts_insert_own_student" on public.skill_attempts
--     with check (
--       student_id = auth.uid()
--       and source = any (array['auto', 'srs', 'student_self'])
--       and code is null
--       and task_id is null
--       and (place is null or place not in ('evaluation', 'descente', 'grand_prix', 'czar'))
--     );
--   commit;
--
-- Tests : tests/integration/comptes-mere-ubu.test.ts

set local lock_timeout = '5s';

alter table public.skill_attempts drop constraint chk_trace_place_values;
alter table public.skill_attempts
	add constraint chk_trace_place_values check (
		place is null
		or place in (
			'flash_cards', 'typing', 'mock_test', 'number_race', 'review', 'evaluation', 'descente',
			'grand_prix', 'czar', 'recreation'
		)
	);

comment on column public.skill_attempts.place is
	'Lieu de la réponse : flash_cards, typing (Saisie), mock_test (Contrôle blanc), number_race (Course aux nombres), review (révision), evaluation (contrôle), descente (combat de la Descente de la Vistule), grand_prix (Grand Prix de Phynances), czar (Bataille contre le Czar), recreation (jeu de récréation : Comptes de Mère Ubu). NULL : trace antérieure à l''ADR 0038.';

alter policy "skill_attempts_insert_own_student" on public.skill_attempts
	with check (
		student_id = auth.uid()
		and source = any (array['auto', 'srs', 'student_self'])
		and code is null
		and task_id is null
		and (
			place is null
			or place not in ('evaluation', 'descente', 'grand_prix', 'czar', 'recreation')
		)
	);

comment on policy "skill_attempts_insert_own_student" on public.skill_attempts is
	'L''élève insère ses propres traces en source auto/srs/student_self, jamais une trace de contrôle (evaluation), de combat (descente), de Grand Prix (grand_prix), de Bataille contre le Czar (czar) ni de récréation (recreation) : écrites par le serveur (ADR 0038, Descente de la Vistule, ADR 0052, ADR 0056, ADR 0060). Famille B reste réservée au prof (skill_attempts_insert_teacher).';
