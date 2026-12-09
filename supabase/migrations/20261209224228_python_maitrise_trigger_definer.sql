-- Soumissions des exercices Python : la maîtrise est écrite par le déclencheur
-- ==========================================================================
--
-- DÉFAUT. Le déclencheur `update_python_mastery_on_submission` (AFTER INSERT sur
-- `python_exercise_submissions`) était SECURITY INVOKER : il écrivait
-- `python_exercise_mastery` avec les droits de l'élève, et cette table n'a
-- aucune policy d'écriture. Toute soumission d'exercice Python échouait (42501),
-- pour tout élève : zéro soumission en production depuis l'origine. Défaut
-- signalé dans 20260912170000_archived_members_lose_python_access.
--
-- CORRECTIF (phase 0 validée par David le 2026-12-09). Le déclencheur passe en
-- SECURITY DEFINER ; AUCUNE policy n'est ajoutée à `python_exercise_mastery`.
--
-- QUESTION D'ACCÈS — qui peut lire ou écrire quoi, qu'il ne pouvait pas avant ?
--   - Lecture : personne ne gagne rien (policies SELECT inchangées).
--   - Écriture : aucun droit direct nouveau. La maîtrise n'est écrite que par
--     le déclencheur, pour `NEW.student_id` ; les deux policies INSERT de
--     `python_exercise_submissions` exigent déjà `student_id = auth.uid()`, et
--     la garde ci-dessous le revérifie pour un appelant `authenticated`/`anon`.
--   - Écarté : une policy INSERT/UPDATE élève sur sa ligne de maîtrise, qui lui
--     aurait permis de se déclarer « maîtrisé » sans rien rendre.
--
-- Non déclarée dans `DECLENCHEURS_DEFINER_VERIFIES` (garde-fou (d)) : ce
-- déclencheur sert les ÉLÈVES, la garde prof/admin exigée là ne s'applique pas.
-- Le garde-fou (c) (search_path terminé par pg_temp) la couvre.
--
-- Limite : « maîtrisé » ne naît que d'une soumission, mais l'exactitude d'une
-- soumission (`is_correct`) reste celle que calcule le client (Pyodide) ; la
-- revérification serveur (20260827120000) informe le prof et ne touche pas la
-- maîtrise. Ce correctif ne change rien à ce point connu.
--
-- ROLLBACK:START
-- create or replace function public.update_python_mastery_on_submission()
-- returns trigger language plpgsql security invoker
-- set search_path to 'public', 'extensions', 'pg_temp'
-- as $$
-- begin
--     if new.is_correct then
--         insert into python_exercise_mastery (student_id, exercise_id, status)
--         values (new.student_id, new.exercise_id, 'mastered')
--         on conflict (student_id, exercise_id)
--         do update set status = 'mastered'
--         where python_exercise_mastery.status != 'mastered';
--     else
--         insert into python_exercise_mastery (student_id, exercise_id, status)
--         values (new.student_id, new.exercise_id, 'needs_review')
--         on conflict (student_id, exercise_id) do nothing;
--     end if;
--     return new;
-- end;
-- $$;
-- ROLLBACK:END

create or replace function public.update_python_mastery_on_submission()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	-- Garde d'appelant : un élève ne fait naître de maîtrise que pour lui-même
	-- (la RLS de la soumission l'exige déjà, donc aucun test ne peut l'atteindre par
	-- PostgREST : défense en profondeur ; client service et scripts : auth.role() hors liste)
	if coalesce(auth.role(), '') in ('anon', 'authenticated')
		and new.student_id is distinct from auth.uid() then
		raise exception 'mastery write refused' using errcode = 'insufficient_privilege';
	end if;

	if new.is_correct then
		-- Première réussite, ou passage de « à revoir » à « maîtrisé ».
		-- Déjà « maîtrisé » : rien ne change (idempotent).
		insert into public.python_exercise_mastery (student_id, exercise_id, status)
		values (new.student_id, new.exercise_id, 'mastered')
		on conflict (student_id, exercise_id)
		do update set status = 'mastered'
		where public.python_exercise_mastery.status <> 'mastered';
	else
		-- Premier échec seulement ; un « maîtrisé » existant ne redescend jamais.
		insert into public.python_exercise_mastery (student_id, exercise_id, status)
		values (new.student_id, new.exercise_id, 'needs_review')
		on conflict (student_id, exercise_id) do nothing;
	end if;
	return new;
end;
$$;

alter function public.update_python_mastery_on_submission() owner to postgres;

-- Droits EXECUTE inchangés (PUBLIC et anon retirés par 20261001170000, que
-- `anon-option-b.test.ts` vérifie ; authenticated les garde) : une fonction de
-- déclencheur ne s'appelle pas en RPC (« can only be called as triggers »).
