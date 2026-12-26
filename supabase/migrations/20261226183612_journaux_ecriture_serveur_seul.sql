-- Journaux des gains : plus aucun compte n'y écrit directement, le serveur seul (D65)
-- ====================================================================================
--
-- `gidouilles_activity`, `reward_events` et `vip_cards_activity` n'ont pas de policy
-- d'écriture pour les comptes connectés, mais `authenticated` gardait INSERT, UPDATE
-- et DELETE hérités du schéma initial : une policy trop large ajoutée un jour aurait
-- suffi à laisser un élève écrire dans son journal.
--
-- Question d'accès (tranchée par David le 2026-12-26) :
--   · élèves, prof et admin perdent le droit d'écrire directement dans ces trois tables ;
--   · la lecture ne change pas ; personne ne gagne de droit.
--
-- Ce qui continue d'écrire : les fonctions SQL SECURITY DEFINER et les triggers
-- `log_*_to_events` (propriétaire postgres), et le client service. Aucun ne dépend des
-- droits de `authenticated`.
--
-- Usages dans src au 2026-12-26 (`from('<table>')`) : des lectures seulement.
-- `anon` n'a déjà plus aucun droit sur ces tables (20261001170000) : rien à lui rendre.
-- Aucune ligne de donnée touchée.
--
-- ROLLBACK :
--   grant insert, update, delete, references, trigger, maintain
--     on table public.gidouilles_activity, public.reward_events, public.vip_cards_activity
--     to authenticated;  -- jamais TRUNCATE (20260910160000)

-- Tout retirer puis rendre la lecture : couvre aussi REFERENCES, TRIGGER et MAINTAIN.
revoke all on table public.gidouilles_activity, public.reward_events, public.vip_cards_activity
	from authenticated;
grant select on table public.gidouilles_activity, public.reward_events, public.vip_cards_activity
	to authenticated;
