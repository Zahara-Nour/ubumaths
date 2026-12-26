-- Une distribution de fiche vise UNE classe, ou des élèves choisis, jamais les deux
-- (ADR 0054, points 4 et 5 ; chantier groupes-eleves, PR 1).
--
-- Question d'accès (David, 2026-12-11) : personne ne lit rien de nouveau. Cette migration ne
-- touche à aucune policy : elle refuse des écritures (deux classes sur une distribution, une
-- classe plus des élèves), que le formulaire ne produit plus (une distribution par classe cochée).
--
-- Données de prod (2026-12-11) : 12 distributions de fiches, toutes à une seule classe, aucune
-- avec des élèves nommés : rien à reprendre, l'index unique se crée sans conflit.
--
-- ROLLBACK :
-- drop trigger if exists worksheet_assignment_students_sans_classe on public.worksheet_assignment_students;
-- drop trigger if exists worksheet_assignment_classes_sans_eleves on public.worksheet_assignment_classes;
-- drop function if exists public.worksheet_assignment_classe_ou_eleves();
-- drop index if exists public.worksheet_assignment_classes_une_classe;

-- Une classe au plus par distribution
create unique index worksheet_assignment_classes_une_classe
	on public.worksheet_assignment_classes (assignment_id);

-- Une classe OU des élèves choisis. Le verrou sur la distribution sérialise deux écritures
-- concurrentes (une classe et un élève ajoutés en même temps passeraient chacune la vérification).
-- Message sans accent : PostgREST rend un 500 sans code sur un message accentué.
--
-- SECURITY INVOKER (audit du 2026-12-11) : un déclencheur BEFORE tourne avant le WITH CHECK de la
-- RLS ; en DEFINER, un élève qui insère lui-même dans une jonction apprendrait si une distribution
-- vise une classe (DG001) et poserait un verrou dessus. En INVOKER, il ne voit ni ne verrouille rien
-- (la RLS refuse ensuite) ; le créateur et l'admin voient toutes les lignes de jonction et ont
-- l'UPDATE qu'exige `for update` ; le service_role contourne la RLS.
create function public.worksheet_assignment_classe_ou_eleves()
returns trigger
language plpgsql
security invoker
set search_path = public, pg_temp
as $$
begin
	perform 1 from worksheet_assignments where id = new.assignment_id for update;

	if tg_table_name = 'worksheet_assignment_classes' then
		if exists (
			select 1 from worksheet_assignment_students where assignment_id = new.assignment_id
		) then
			raise exception 'a distribution targets one class or chosen students, not both'
				using errcode = 'DG001';
		end if;
	else
		if exists (
			select 1 from worksheet_assignment_classes where assignment_id = new.assignment_id
		) then
			raise exception 'a distribution targets one class or chosen students, not both'
				using errcode = 'DG001';
		end if;
	end if;
	return new;
end;
$$;

revoke all on function public.worksheet_assignment_classe_ou_eleves() from public, anon, authenticated;

create trigger worksheet_assignment_classes_sans_eleves
	before insert or update of assignment_id on public.worksheet_assignment_classes
	for each row execute function public.worksheet_assignment_classe_ou_eleves();

create trigger worksheet_assignment_students_sans_classe
	before insert or update of assignment_id on public.worksheet_assignment_students
	for each row execute function public.worksheet_assignment_classe_ou_eleves();
