-- ============================================================================
-- Presques évaluations : les règles du stockage entrent au dépôt (écart L255)
-- ============================================================================
-- Les quatre règles d'accès du bucket `parody-evaluations` existent en prod, mais
-- côté dépôt seulement dans `supabase/migrations_archive/` (jamais rejouée). Sur
-- une base recréée depuis le dépôt (base locale, pile de test), le prof ne
-- pouvait ni déposer un PDF, ni le retirer.
--
-- Accès : AUCUN changement en prod. Les règles ci-dessous sont celles de la prod,
-- relues le 2026-12-24 dans `pg_policies` (lecture seule), recopiées telles
-- quelles :
--   - tout le monde lit (le bucket est public, la page l'est aussi) ;
--   - le prof dépose ;
--   - le propriétaire du fichier (celui qui l'a déposé) le remplace et le retire.
-- En prod, chaque règle est retirée puis reposée à l'identique, dans la
-- transaction de la migration : aucun instant sans règle.
--
-- Le bucket lui-même n'est pas créé ici : il existe en prod, et `supabase/seed.sql`
-- le crée en local (une insertion ici ferait échouer le seed sur un doublon).
-- Une base recréée sans ce seed doit donc créer le bucket à part.
--
-- Prouvée par tests/integration/presques-evaluations-stockage.test.ts (rouge
-- sans elle).
--
-- Rollback (base recréée seulement ; en prod, ne rien retirer : ces règles y
-- étaient avant la migration) :
--   DROP POLICY IF EXISTS "parody_evaluations_storage_select_public" ON storage.objects;
--   DROP POLICY IF EXISTS "parody_evaluations_storage_insert_teachers" ON storage.objects;
--   DROP POLICY IF EXISTS "parody_evaluations_storage_update_owner" ON storage.objects;
--   DROP POLICY IF EXISTS "parody_evaluations_storage_delete_owner" ON storage.objects;
-- ============================================================================

DROP POLICY IF EXISTS "parody_evaluations_storage_select_public" ON storage.objects;
CREATE POLICY "parody_evaluations_storage_select_public" ON storage.objects
	FOR SELECT TO public
	USING (bucket_id = 'parody-evaluations');

DROP POLICY IF EXISTS "parody_evaluations_storage_insert_teachers" ON storage.objects;
CREATE POLICY "parody_evaluations_storage_insert_teachers" ON storage.objects
	FOR INSERT TO authenticated
	WITH CHECK (
		bucket_id = 'parody-evaluations'
		AND EXISTS (
			SELECT 1 FROM public.profiles
			WHERE profiles.id = auth.uid()
				AND profiles.role = 'teacher'
		)
	);

DROP POLICY IF EXISTS "parody_evaluations_storage_update_owner" ON storage.objects;
CREATE POLICY "parody_evaluations_storage_update_owner" ON storage.objects
	FOR UPDATE TO authenticated
	USING (bucket_id = 'parody-evaluations' AND owner = auth.uid());

DROP POLICY IF EXISTS "parody_evaluations_storage_delete_owner" ON storage.objects;
CREATE POLICY "parody_evaluations_storage_delete_owner" ON storage.objects
	FOR DELETE TO authenticated
	USING (bucket_id = 'parody-evaluations' AND owner = auth.uid());
