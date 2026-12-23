-- La date d'une réponse est posée par la base
-- ===========================================
--
-- `skill_attempts.created_at` avait une valeur par défaut, mais une insertion par l'API
-- pouvait en donner une autre. Depuis l'ADR 0060, un acquis demande des réussites sur deux
-- jours différents : la date ne peut pas venir du navigateur.
--
-- Trigger BEFORE INSERT, droits de l'appelant (SECURITY INVOKER) : une ligne écrite avec le
-- jeton d'un utilisateur (`authenticated`) reçoit la date du moment, quelle que soit celle
-- envoyée. Le serveur (`service_role`) et les fonctions SECURITY DEFINER gardent le droit de
-- dater. Aucun code de l'application n'envoie `created_at`.
--
-- Question d'accès : personne ne lit rien de plus ni de moins. Aucune donnée existante touchée.
--
-- Rollback :
--   drop trigger if exists trg_skill_attempts_set_date on public.skill_attempts;
--   drop function if exists public.skill_attempts_set_date();

set local lock_timeout = '5s';

create or replace function public.skill_attempts_set_date()
returns trigger
language plpgsql
security invoker
set search_path to 'public', 'pg_temp'
as $function$
begin
	if current_user = 'authenticated' then
		new.created_at := now();
	end if;
	return new;
end
$function$;

revoke all on function public.skill_attempts_set_date() from public, anon, authenticated;

create trigger trg_skill_attempts_set_date
	before insert on public.skill_attempts
	for each row execute function public.skill_attempts_set_date();
