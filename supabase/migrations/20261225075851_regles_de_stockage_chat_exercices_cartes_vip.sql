-- ============================================================================
-- Règles du stockage : chat, images d'exercices, cartes VIP (écarts L258 à L261)
-- ============================================================================
-- Les douze règles d'accès des buckets `chat-attachments`, `exercise-images` et
-- `vip-card-images` existent en prod, mais côté dépôt seulement dans
-- `supabase/migrations_archive/` (jamais rejouée). Une base recréée depuis le dépôt
-- refusait donc tout dépôt et tout retrait. Même démarche que `20261224181132`.
--
-- Accès : onze règles sont celles de la prod, relues le 2026-12-25 dans
-- `pg_policies` (lecture seule) : AUCUN changement.
--
-- UNE règle change (L258), « Teachers can delete attachments in their
-- conversations » : elle lisait le dossier dans `c.name` (le nom du groupe) au lieu
-- de `objects.name` (le chemin du fichier). Corrigée, elle fait ce qu'elle annonce :
-- le créateur d'un groupe, prof ou admin, en retire aussi les fichiers déposés par
-- l'autre (décision de David, 2026-12-25). Aucun accès de plus en lecture, rien pour
-- les élèves. Accès retiré, à raison : un prof qui nommait son groupe
-- `<identifiant du groupe>/x` pouvait retirer tout fichier du chat qu'il lisait. Cette
-- règle compare l'identifiant en texte ; celle de lecture garde la conversion `::uuid`
-- de la prod.
--
-- Chaque règle est retirée puis reposée dans la transaction de la migration : aucun
-- instant sans règle. Les buckets ne sont pas créés ici : ils existent en prod, et
-- `supabase/seed.sql` les crée en local (une insertion ici ferait un doublon).
--
-- Prouvée par tests/integration/regles-de-stockage.test.ts (rouge sans elle).
--
-- Rollback (en prod, ne pas retirer les règles : elles y étaient avant la migration ;
-- seule L258 se défait, en remettant `c.name` à la place de `objects.name`). Sur une
-- base recréée : DROP POLICY IF EXISTS "<nom>" ON storage.objects; pour les douze.
-- ============================================================================

-- ---------------------------------------------------------------------------
-- chat-attachments (privé) — chemin : <conversation>/<message>/<fichier>
-- ---------------------------------------------------------------------------

DROP POLICY IF EXISTS "Teachers can upload chat attachments" ON storage.objects;
CREATE POLICY "Teachers can upload chat attachments" ON storage.objects
	FOR INSERT TO authenticated
	WITH CHECK (bucket_id = 'chat-attachments' AND public.is_teacher_or_admin());

DROP POLICY IF EXISTS "Users can view chat attachments in their conversations" ON storage.objects;
CREATE POLICY "Users can view chat attachments in their conversations" ON storage.objects
	FOR SELECT TO authenticated
	USING (
		bucket_id = 'chat-attachments'
		AND EXISTS (
			SELECT 1 FROM public.conversation_participants cp
			WHERE cp.user_id = auth.uid()
				AND cp.conversation_id = ((string_to_array(objects.name, '/'))[1])::uuid
		)
	);

DROP POLICY IF EXISTS "Teachers can delete their own chat attachments" ON storage.objects;
CREATE POLICY "Teachers can delete their own chat attachments" ON storage.objects
	FOR DELETE TO authenticated
	USING (
		bucket_id = 'chat-attachments'
		AND public.is_teacher_or_admin()
		AND owner = auth.uid()
	);

DROP POLICY IF EXISTS "Teachers can delete attachments in their conversations" ON storage.objects;
CREATE POLICY "Teachers can delete attachments in their conversations" ON storage.objects
	FOR DELETE TO authenticated
	USING (
		bucket_id = 'chat-attachments'
		AND public.is_teacher_or_admin()
		AND EXISTS (
			SELECT 1 FROM public.conversations c
			WHERE c.id::text = (string_to_array(objects.name, '/'))[1]
				AND c.created_by = auth.uid()
		)
	);

-- ---------------------------------------------------------------------------
-- exercise-images (public)
-- ---------------------------------------------------------------------------

DROP POLICY IF EXISTS "Anyone can view exercise images" ON storage.objects;
CREATE POLICY "Anyone can view exercise images" ON storage.objects
	FOR SELECT TO public
	USING (bucket_id = 'exercise-images');

DROP POLICY IF EXISTS "Teachers can upload exercise images" ON storage.objects;
CREATE POLICY "Teachers can upload exercise images" ON storage.objects
	FOR INSERT TO authenticated
	WITH CHECK (
		bucket_id = 'exercise-images'
		AND EXISTS (
			SELECT 1 FROM public.profiles
			WHERE profiles.id = auth.uid()
				AND profiles.role = 'teacher'
		)
	);

DROP POLICY IF EXISTS "Teachers can update own exercise images" ON storage.objects;
CREATE POLICY "Teachers can update own exercise images" ON storage.objects
	FOR UPDATE TO authenticated
	USING (
		bucket_id = 'exercise-images'
		AND EXISTS (
			SELECT 1 FROM public.profiles
			WHERE profiles.id = auth.uid()
				AND profiles.role = 'teacher'
		)
		AND owner = auth.uid()
	);

DROP POLICY IF EXISTS "Teachers can delete own exercise images" ON storage.objects;
CREATE POLICY "Teachers can delete own exercise images" ON storage.objects
	FOR DELETE TO authenticated
	USING (
		bucket_id = 'exercise-images'
		AND EXISTS (
			SELECT 1 FROM public.profiles
			WHERE profiles.id = auth.uid()
				AND profiles.role = 'teacher'
		)
		AND owner = auth.uid()
	);

-- ---------------------------------------------------------------------------
-- vip-card-images (public)
-- ---------------------------------------------------------------------------

DROP POLICY IF EXISTS "Public can view VIP card images" ON storage.objects;
CREATE POLICY "Public can view VIP card images" ON storage.objects
	FOR SELECT TO public
	USING (bucket_id = 'vip-card-images');

DROP POLICY IF EXISTS "Admins can upload VIP card images" ON storage.objects;
CREATE POLICY "Admins can upload VIP card images" ON storage.objects
	FOR INSERT TO authenticated
	WITH CHECK (bucket_id = 'vip-card-images' AND public.is_admin());

DROP POLICY IF EXISTS "Admins can update VIP card images" ON storage.objects;
CREATE POLICY "Admins can update VIP card images" ON storage.objects
	FOR UPDATE TO authenticated
	USING (bucket_id = 'vip-card-images' AND public.is_admin())
	WITH CHECK (bucket_id = 'vip-card-images' AND public.is_admin());

DROP POLICY IF EXISTS "Admins can delete VIP card images" ON storage.objects;
CREATE POLICY "Admins can delete VIP card images" ON storage.objects
	FOR DELETE TO authenticated
	USING (bucket_id = 'vip-card-images' AND public.is_admin());
