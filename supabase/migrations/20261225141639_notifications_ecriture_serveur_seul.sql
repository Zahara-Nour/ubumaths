-- Notifications : plus aucun compte n'écrit dans la table, le serveur seul (L268)
-- ==============================================================================
--
-- Les pages d'envoi à la main (prof, admin) sont supprimées depuis #4614, mais la
-- base acceptait encore ces écritures : une session prof ou admin volée pouvait
-- écrire à tous les élèves par l'API directe, sans limite de débit.
--
-- Question d'accès (tranchée par David le 2026-12-25) :
--   · le prof et l'admin ne peuvent plus créer, modifier ni masquer une
--     notification depuis leur session ;
--   · anon et authenticated perdent les droits d'écriture sur la table ;
--   · la lecture ne change pas ; personne ne gagne de droit.
--
-- Ce qui continue d'écrire : le client service (`insertSystemNotification`) et les
-- fonctions SQL SECURITY DEFINER (run_daily_summaries, run_weekly_rewards,
-- award_weekly_best_bonuses, create_error_report_notification, run_cleanup_all),
-- qui ne dépendent ni de ces policies ni de ces droits.
--
-- Usages dans le code au 2026-12-25 (`from('notifications')` dans src) : un INSERT
-- par le client service, deux lectures. Aucune ligne de donnée touchée.
--
-- Le trigger guard_notification_authorship_trg (Q77) reste, en seconde barrière si
-- un droit d'écriture était rouvert un jour.
--
-- ⚠️ À appliquer seulement quand #4614 est en production.
--
-- ROLLBACK :
--   grant insert, update, delete, references, trigger, maintain
--     on table public.notifications to anon, authenticated;  -- jamais TRUNCATE (20260910160000)
--   create policy "Admins can create any notification" on public.notifications
--     for insert to authenticated with check (
--       (select p.role::text from public.profiles p where p.id = auth.uid()) = 'admin');
--   create policy "Admins can delete any notification" on public.notifications
--     for update using (
--       (select p.role::text from public.profiles p where p.id = auth.uid()) = 'admin')
--     with check (
--       (select p.role::text from public.profiles p where p.id = auth.uid()) = 'admin');
--   create policy "Users can delete their own notifications" on public.notifications
--     for update using (created_by = auth.uid()) with check (created_by = auth.uid());
--   create policy "Teachers can create notifications for their classes" on
--     public.notifications for insert to authenticated : `with check` dans
--     20261205144955_notification_eleve_hors_classe.sql.

drop policy "Admins can create any notification" on public.notifications;
drop policy "Teachers can create notifications for their classes" on public.notifications;
drop policy "Admins can delete any notification" on public.notifications;
drop policy "Users can delete their own notifications" on public.notifications;

-- Tout retirer puis rendre la lecture : couvre aussi REFERENCES, TRIGGER et MAINTAIN.
revoke all on table public.notifications from anon, authenticated;
grant select on table public.notifications to anon, authenticated;
