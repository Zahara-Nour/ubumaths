-- Changement de version d'une affectation : la version quittée garde ses réglages de correction
-- ============================================================================================
--
-- Écart L242, lot ecarts-fiches-corrections-2. Le déclencheur de 20261204055137 DÉPLAÇAIT les
-- réglages « correction visible » vers la nouvelle version. Un ancien membre de la classe relit la
-- version du jour de son départ (ADR 0050, Q30) : sans réglage, une correction que le professeur
-- avait masquée retombait sur le défaut « visible ».
--
-- Désormais les réglages sont RECOPIÉS sur la ligne de même référence fixe (`line_id`) ; ceux de
-- la version quittée restent tels qu'ils étaient ce jour-là. Un exercice absent de la nouvelle
-- version n'y a pas de réglage ; revenu dans une version suivante, il reprend le défaut (Q14).
-- Retour à une version déjà servie : les réglages actuels remplacent ceux des mêmes exercices, et
-- une correction masquée d'un exercice absent entre-temps reste masquée.
--
-- Question d'accès (« qui pourra lire quoi, qu'il ne pouvait pas lire avant ? »), validée par
-- David le 2026-12-23 : PERSONNE. En miroir : l'ancien membre ne lit plus une correction masquée
-- avant le changement de version. Les réglages déjà déplacés ne sont pas reconstitués.
--
-- Additive (une fonction remplacée, aucune donnée touchée). Droits de l'appelant, comme avant.
--
-- Rollback : retire les réglages gardés sur les versions quittées (la fonction d'avant les
-- déplacerait en double), puis remet la fonction d'avant.
--
-- ROLLBACK:BEGIN
-- delete from public.worksheet_assignment_exercise_settings s
-- using public.worksheet_exercises l, public.worksheet_assignments a
-- where l.id = s.worksheet_exercise_id
-- 	and a.id = s.assignment_id
-- 	and l.worksheet_version_id <> a.worksheet_version_id;
-- create or replace function public.worksheet_assignment_move_settings()
-- returns trigger
-- language plpgsql
-- set search_path = public, pg_temp
-- as $$
-- begin
-- 	delete from public.worksheet_assignment_exercise_settings s
-- 	using public.worksheet_exercises ancienne
-- 	where s.assignment_id = new.id
-- 		and ancienne.id = s.worksheet_exercise_id
-- 		and ancienne.worksheet_version_id <> new.worksheet_version_id
-- 		and not exists (
-- 			select 1 from public.worksheet_exercises nouvelle
-- 			where nouvelle.worksheet_version_id = new.worksheet_version_id
-- 				and nouvelle.line_id = ancienne.line_id
-- 		);
-- 	update public.worksheet_assignment_exercise_settings s
-- 	set worksheet_exercise_id = nouvelle.id, updated_at = now()
-- 	from public.worksheet_exercises ancienne, public.worksheet_exercises nouvelle
-- 	where s.assignment_id = new.id
-- 		and ancienne.id = s.worksheet_exercise_id
-- 		and ancienne.worksheet_version_id <> new.worksheet_version_id
-- 		and nouvelle.worksheet_version_id = new.worksheet_version_id
-- 		and nouvelle.line_id = ancienne.line_id;
-- 	return null;
-- end $$;
--
-- comment on function public.worksheet_assignment_move_settings() is
-- 	'Changement de version d''une affectation : reglages de correction deplaces vers la ligne de meme line_id, effaces si elle n''existe pas (ADR 0050, Q14).';
-- ROLLBACK:END

create or replace function public.worksheet_assignment_move_settings()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
	insert into public.worksheet_assignment_exercise_settings
		(assignment_id, worksheet_exercise_id, show_correction)
	select new.id, nouvelle.id, s.show_correction
	from public.worksheet_assignment_exercise_settings s
	join public.worksheet_exercises ancienne on ancienne.id = s.worksheet_exercise_id
	join public.worksheet_exercises nouvelle on nouvelle.line_id = ancienne.line_id
	where s.assignment_id = new.id
		and ancienne.worksheet_version_id = old.worksheet_version_id
		and nouvelle.worksheet_version_id = new.worksheet_version_id
	on conflict (assignment_id, worksheet_exercise_id)
	do update set show_correction = excluded.show_correction, updated_at = now();
	return null;
end;
$$;

comment on function public.worksheet_assignment_move_settings() is
	'Changement de version d''une affectation : reglages de correction recopies vers la ligne de meme line_id ; la version quittee garde les siens pour les anciens membres (ADR 0050, L242).';
