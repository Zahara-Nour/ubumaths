-- Type de source « Épreuve anticipée » (annales de l'épreuve anticipée de mathématiques, 1re)
-- ============================================================================================
--
-- Pourquoi : David met en base des exercices d'annales de l'épreuve anticipée (DM de vacances
-- de 1re spécialité, script `scripts/create-dm-vacances-eam-1spe.ts`). La liste fermée des
-- types de source n'a que « Bac » et « Concours » ; ces exercices ne sont pas du Bac.
--
-- Accès : aucun changement. `source_types` est déjà en lecture publique (policy « Anyone can
-- read source types ») et en écriture admin ; on ajoute une ligne à une liste de noms, sans
-- donnée d'élève. Personne ne lit rien qu'il ne pouvait lire avant, sauf ce nouveau nom.
--
-- Additive et idempotente (rien si le nom existe déjà, casse ignorée, comme l'index unique).
--
-- Rollback (seulement si aucun exercice ne pointe vers ce type, la clé étrangère l'exige) :
--   delete from public.source_types where name = 'Épreuve anticipée';

insert into public.source_types (name, position)
select v.name, v.position from (values ('Épreuve anticipée', 3)) as v(name, position)
 where not exists (select 1 from public.source_types t where lower(t.name) = lower(v.name));
