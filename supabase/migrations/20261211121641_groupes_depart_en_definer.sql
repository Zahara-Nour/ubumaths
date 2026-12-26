-- Un élève qui quitte la classe sort de ses groupes : le nettoyage passe en SECURITY DEFINER
-- (chantier groupes-eleves, PR 2 ; corrige 20261211115426 avant sa mise en prod).
--
-- Pourquoi : supprimer un compte élève (auth.users) efface ses adhésions en cascade SOUS LE RÔLE
-- `supabase_auth_admin`, qui n'a aucun droit sur `class_group_members`. En INVOKER, le déclencheur
-- `class_member_quitte_ses_groupes` levait « permission denied » et TOUTE la suppression du compte
-- échouait (« Database error deleting user », vu en CI le 2026-12-11).
--
-- Question d'accès : personne ne lit rien de nouveau. La fonction n'est appelable que comme
-- déclencheur (EXECUTE retiré), ne lit rien et n'efface que les lignes de groupe de l'adhésion qui
-- vient de quitter la classe (OLD), ce que tout auteur de ce départ a déjà le droit de provoquer.
-- Pas de garde d'appelant : aucun paramètre, aucune donnée rendue (même forme que
-- `cleanup_kanban_assignees_on_move`).
--
-- ROLLBACK (remet la version INVOKER, qui casse la suppression d'un compte en groupe) :
-- alter function public.class_member_quitte_ses_groupes() security invoker;

create or replace function public.class_member_quitte_ses_groupes()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
	delete from public.class_group_members
	where class_id = old.class_id
		and student_id = old.student_id;
	return null;
end;
$$;

alter function public.class_member_quitte_ses_groupes() owner to postgres;
revoke all on function public.class_member_quitte_ses_groupes() from public, anon, authenticated;
