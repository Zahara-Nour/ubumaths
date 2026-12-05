-- ============================================================================
-- Dictionnaire : le prof l'écrit, l'admin n'y touche plus (écart D43, ADR 0022 amendé)
-- ============================================================================
-- Décision de David (2026-12-05, « je valide ») : le dictionnaire est du contenu
-- pédagogique ; il passe dans l'espace prof, sans élévation, et la page d'admin est
-- retirée. Même schéma que les constructions (20261024120100) : is_teacher(), l'admin
-- n'écrit plus.
--
-- Qui gagne quoi : le prof ajoute et modifie les entrées, les masque et les réaffiche,
-- lit les entrées masquées et l'historique (versions précédentes).
-- Qui perd quoi : l'admin perd ces mêmes accès (écriture, lecture des masquées, lecture
-- de l'historique). Élèves et visiteurs : rien ne change (lecture des entrées visibles).
-- Mesuré en prod le 2026-12-05 : 675 entrées et 66 versions, toutes écrites par des
-- migrations (aucun auteur) ; aucune entrée masquée → personne ne perd rien qu'il
-- utilise.
--
-- Le trigger d'historique garde son principe (seule voie d'écriture des versions,
-- auteur = auth.uid()) ; seule sa garde d'appelant passe de is_admin() à is_teacher().
-- Une migration (auth.role() NULL) passe toujours.
--
-- Aucune donnée touchée (fonction et policies seulement).
-- Prouvé par tests/integration/dictionnaire-en-base.test.ts et dictionnaire-prof.test.ts.
--
-- ROLLBACK :
--   drop policy "Teacher can read hidden dictionary entries" on public.dictionary_entries;
--   create policy "Admins can read hidden dictionary entries" on public.dictionary_entries
--     for select to authenticated using ((select public.is_admin()));
--   drop policy "Teacher can insert dictionary entries" on public.dictionary_entries;
--   create policy "Admins can insert dictionary entries" on public.dictionary_entries
--     for insert to authenticated with check ((select public.is_admin()));
--   drop policy "Teacher can update dictionary entries" on public.dictionary_entries;
--   create policy "Admins can update dictionary entries" on public.dictionary_entries
--     for update to authenticated
--     using ((select public.is_admin())) with check ((select public.is_admin()));
--   drop policy "Teacher can read dictionary history" on public.dictionary_entry_versions;
--   create policy "Admins can read dictionary history" on public.dictionary_entry_versions
--     for select to authenticated using ((select public.is_admin()));
--   create or replace function public.dictionary_entries_keep_version()
--   returns trigger language plpgsql security definer set search_path = public, pg_temp as $$
--   begin
--     if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_admin() then
--       raise exception 'Écriture refusée : droits insuffisants.' using errcode = 'insufficient_privilege';
--     end if;
--     if tg_op = 'UPDATE' then
--       insert into public.dictionary_entry_versions (entry_id, entry, saved_by)
--       values (old.id, to_jsonb(old), auth.uid());
--       new.created_at := old.created_at;
--     else
--       new.created_at := now();
--     end if;
--     new.updated_at := now();
--     new.updated_by := auth.uid();
--     return new;
--   end;
--   $$;
--   alter function public.dictionary_entries_keep_version() owner to postgres;
--   revoke execute on function public.dictionary_entries_keep_version() from public, anon, authenticated;
-- ============================================================================

-- 1. Trigger d'historique : garde d'appelant prof
create or replace function public.dictionary_entries_keep_version()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	-- Garde d'appelant, avant toute lecture : session anonyme ou non prof → refus neutre (42501)
	if coalesce(auth.role(), '') in ('anon', 'authenticated') and not public.is_teacher() then
		raise exception 'Écriture refusée : droits insuffisants.' using errcode = 'insufficient_privilege';
	end if;
	if tg_op = 'UPDATE' then
		insert into public.dictionary_entry_versions (entry_id, entry, saved_by)
		values (old.id, to_jsonb(old), auth.uid());
		new.created_at := old.created_at;
	else
		new.created_at := now();
	end if;
	new.updated_at := now();
	new.updated_by := auth.uid();
	return new;
end;
$$;

alter function public.dictionary_entries_keep_version() owner to postgres;
revoke execute on function public.dictionary_entries_keep_version() from public, anon, authenticated;

-- 2. Policies : is_admin() → is_teacher() (la lecture des entrées visibles ne change pas)
drop policy "Admins can read hidden dictionary entries" on public.dictionary_entries;
create policy "Teacher can read hidden dictionary entries"
	on public.dictionary_entries for select
	to authenticated
	using ((select public.is_teacher()));

drop policy "Admins can insert dictionary entries" on public.dictionary_entries;
create policy "Teacher can insert dictionary entries"
	on public.dictionary_entries for insert
	to authenticated
	with check ((select public.is_teacher()));

drop policy "Admins can update dictionary entries" on public.dictionary_entries;
create policy "Teacher can update dictionary entries"
	on public.dictionary_entries for update
	to authenticated
	using ((select public.is_teacher()))
	with check ((select public.is_teacher()));

drop policy "Admins can read dictionary history" on public.dictionary_entry_versions;
create policy "Teacher can read dictionary history"
	on public.dictionary_entry_versions for select
	to authenticated
	using ((select public.is_teacher()));
