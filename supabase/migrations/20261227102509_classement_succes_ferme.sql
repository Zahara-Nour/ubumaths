-- ============================================================================
-- Classement des succès : fermé aux comptes connectés
-- ============================================================================
--
-- Question d'accès (David, 2026-12-27) : plus aucun compte connecté (élève, prof, admin) ne peut
-- appeler `get_achievement_leaderboard`. Aucune page ne la lit ; elle ne se bornait pas à
-- l'école. Le serveur (`service_role`) garde le droit. Personne ne gagne d'accès.
--
-- La fonction et les succès restent en place : rien n'est effacé. Pour rouvrir ce classement un
-- jour, d'abord le borner à `my_school()` et à `has_full_access()`.
--
-- Preuve : tests/integration/classement-succes-ferme.test.ts
--
-- ROLLBACK :
--   GRANT EXECUTE ON FUNCTION public.get_achievement_leaderboard(integer, text) TO authenticated;
-- ============================================================================

REVOKE EXECUTE ON FUNCTION public.get_achievement_leaderboard(integer, text)
  FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.get_achievement_leaderboard(integer, text) TO service_role;
