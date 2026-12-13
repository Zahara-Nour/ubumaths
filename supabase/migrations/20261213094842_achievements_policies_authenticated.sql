-- Écart L153 : catalogue des succès réservé aux comptes connectés.
--
-- « Admins can manage achievements » (FOR ALL, sans TO) s'appliquait aussi à
-- anon : sa sous-requête sur profiles, que anon ne peut pas lire, faisait
-- échouer toute lecture anonyme de achievements (« permission denied for table
-- profiles »). Question d'accès tranchée par David le 2026-12-13 (option a) :
-- les deux policies passent à `authenticated`. Un visiteur reçoit zéro ligne,
-- sans erreur ; les comptes connectés gardent exactement leurs droits.
--
-- Qui perd quel accès : personne (anon recevait une erreur, jamais de ligne).
-- Qui gagne quel accès : personne.
--
-- Test : tests/integration/achievements-anon-rls.test.ts
--
-- Rollback :
--   alter policy "Admins can manage achievements" on public.achievements to public;
--   alter policy "Anyone can view active achievements" on public.achievements to public;

alter policy "Admins can manage achievements" on public.achievements to authenticated;
alter policy "Anyone can view active achievements" on public.achievements to authenticated;
