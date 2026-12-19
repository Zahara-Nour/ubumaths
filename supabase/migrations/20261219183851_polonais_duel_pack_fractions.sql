-- ============================================================================
-- Le Polonais masqué : le duel accepte le pack des fractions (lot 4c du chantier
-- `qui-est-ce`, D29 du journal docs/wip/qui-est-ce-progress.md)
-- ============================================================================
--
-- La colonne `pack` existe depuis le lot 3a (`20261219143731_polonais_duel_base.sql`),
-- avec une seule valeur permise. On ajoute « fractions ». Les parties existantes
-- gardent `integers_2_99`, la valeur par défaut ne change pas.
--
-- ACCÈS : aucun changement. Ni table, ni policy, ni fonction : qui lit une partie
-- la lisait déjà ; on ne fait qu'accepter une valeur de plus dans une colonne que
-- seul le serveur (service_role) écrit.
--
-- Additive : aucune donnée perdue.
--
-- ROLLBACK (seulement s'il ne reste aucune partie de fractions) :
--   delete from public.polonais_duels where pack = 'fractions';
--   alter table public.polonais_duels drop constraint polonais_duels_pack_check;
--   alter table public.polonais_duels add constraint polonais_duels_pack_check
--     check (pack in ('integers_2_99'));

alter table public.polonais_duels drop constraint polonais_duels_pack_check;

alter table public.polonais_duels
	add constraint polonais_duels_pack_check check (pack in ('integers_2_99', 'fractions'));
