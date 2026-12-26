-- ============================================================================
-- Cache-cache (code `polonais-masque`) : le duel accepte le pack des figures
-- (lot 5c du chantier `qui-est-ce`, D29 du journal docs/wip/qui-est-ce-progress.md)
-- ============================================================================
--
-- Comme pour les fractions (`20261219183851_polonais_duel_pack_fractions.sql`), on
-- ajoute une valeur permise à la colonne `pack`. Les parties existantes gardent
-- leur pack, la valeur par défaut (`integers_2_99`) ne change pas.
--
-- ACCÈS : aucun changement. Ni table, ni policy, ni fonction : qui lit une partie
-- la lisait déjà ; on ne fait qu'accepter une valeur de plus dans une colonne que
-- seul le serveur (service_role) écrit.
--
-- Additive : aucune donnée perdue.
--
-- ROLLBACK (seulement s'il ne reste aucune partie de figures) :
--   delete from public.polonais_duels where pack = 'figures';
--   alter table public.polonais_duels drop constraint polonais_duels_pack_check;
--   alter table public.polonais_duels add constraint polonais_duels_pack_check
--     check (pack in ('integers_2_99', 'fractions'));

alter table public.polonais_duels drop constraint polonais_duels_pack_check;

alter table public.polonais_duels
	add constraint polonais_duels_pack_check
	check (pack in ('integers_2_99', 'fractions', 'figures'));
