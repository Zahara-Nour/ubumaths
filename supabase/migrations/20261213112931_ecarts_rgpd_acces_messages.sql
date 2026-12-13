-- ============================================================================
-- Lot d'écarts `rgpd-acces`, seconde PR : T41, T42 (chat)
-- ============================================================================
-- Décisions de David (2026-12-13, docs/wip/ecarts-rgpd-acces-progress.md).
--
-- T41 — lecture directe d'une conversation à deux entre élèves.
--   Les policies SELECT de `messages` et de `conversations` ouvraient au prof et
--   à l'admin toute conversation à deux entre deux élèves membres d'une classe.
--   Décision : le prof n'y accède que par un signalement (T39,
--   `get_message_context_for_moderation`) ; il garde les chats de groupe.
--   Qui perd quoi : PERSONNE en pratique. La branche lisait
--   `conversation_participants` sous la RLS de l'appelant, qui ne montre que les
--   conversations où il participe : pour un prof non participant elle ne trouvait
--   jamais les deux élèves (mesuré : tests/integration/ecarts-rgpd-acces-messages
--   verts sans cette migration sur la lecture). On la retire pour que la règle ne
--   dépende plus de ce hasard (une policy de `conversation_participants` élargie
--   un jour l'aurait rouverte), et `last_message_preview` de `conversations` avec.
--   Aucun écran ne lisait ces conversations : la liste et le fil du chat passent
--   par `get_user_conversations` / `get_messages_paginated` (participant exigé).
--
-- T42 — suppression dans un chat de groupe.
--   La règle de T39 (le prof ne supprime qu'un message d'ÉLÈVE, l'admin tout)
--   ne valait que dans `review_report`. Elle s'étend :
--   - à la policy UPDATE « Teachers can delete messages in their class chats ».
--     Par un UPDATE direct, personne ne remplit `deleted_at` (la nouvelle ligne
--     ne passe plus la policy SELECT) : cette policy ne servait qu'aux colonnes
--     de la liste blanche (`guard_message_reecriture`), la marque. Le prof ne
--     marque plus le message de l'admin ;
--   - à `soft_delete_message`. En plus, sa garde `v_sender_id != auth.uid()`
--     valait NULL pour un message sans auteur (compte supprimé) ou inexistant :
--     la garde était sautée, n'importe quel compte connecté supprimait un
--     message sans auteur. Elle devient `IS DISTINCT FROM`, et un message
--     inexistant est refusé comme un message interdit (même message).
--   Un message sans auteur : supprimable par l'admin seul, comme dans
--   `review_report` (le prof exige un auteur élève).
--
-- Rien de supprimé, aucune donnée modifiée. Prouvée par
-- tests/integration/ecarts-rgpd-acces-messages.test.ts.
--
-- Message sans accent : PostgREST rend un 500 sans code sur un message accentué.
--
-- Rollback :
--   1. drop policy "Users can view messages in their conversations" on public.messages;
--      rejouer sa définition de 20260620090000 (ligne « DROP POLICY IF EXISTS
--      "Users can view messages in their conversations" » et suivante), puis
--      alter policy … to authenticated (20261001130000).
--   2. idem pour "Users can view their conversations" on public.conversations
--      (définition de 20260620090000, rôle de 20261001130000).
--   3. drop policy "Teachers can delete messages in their class chats" on public.messages;
--      create policy "Teachers can delete messages in their class chats" on public.messages
--        for update using (is_teacher_or_admin() and exists (select 1 from conversations c
--          where c.id = messages.conversation_id and c.is_group = true and c.created_by = auth.uid()));
--   4. rejouer `soft_delete_message` du schéma de base (20260616220000), puis
--      alter function public.soft_delete_message(uuid) set search_path = public, pg_temp;
-- ============================================================================

-- ----------------------------------------------------------------------------
-- T41 — messages : participant, ou prof / admin sur un chat de groupe
-- ----------------------------------------------------------------------------
DROP POLICY IF EXISTS "Users can view messages in their conversations" ON public.messages;
CREATE POLICY "Users can view messages in their conversations" ON public.messages
	FOR SELECT TO authenticated
	USING (
		deleted_at IS NULL
		AND (
			EXISTS (
				SELECT 1
				FROM public.conversation_participants cp
				WHERE cp.conversation_id = messages.conversation_id
					AND cp.user_id = auth.uid()
			)
			OR (
				public.is_teacher_or_admin()
				AND EXISTS (
					SELECT 1
					FROM public.conversations c
					WHERE c.id = messages.conversation_id
						AND c.is_group = true
				)
			)
		)
	);

-- ----------------------------------------------------------------------------
-- T41 — conversations : la même règle
-- ----------------------------------------------------------------------------
DROP POLICY IF EXISTS "Users can view their conversations" ON public.conversations;
CREATE POLICY "Users can view their conversations" ON public.conversations
	FOR SELECT TO authenticated
	USING (
		EXISTS (
			SELECT 1
			FROM public.conversation_participants cp
			WHERE cp.conversation_id = conversations.id
				AND cp.user_id = auth.uid()
		)
		OR (public.is_teacher_or_admin() AND is_group = true)
	);

-- ----------------------------------------------------------------------------
-- T42 — policy UPDATE du chat de groupe : message d'élève, ou admin
-- ----------------------------------------------------------------------------
DROP POLICY IF EXISTS "Teachers can delete messages in their class chats" ON public.messages;
CREATE POLICY "Teachers can delete messages in their class chats" ON public.messages
	FOR UPDATE
	USING (
		public.is_teacher_or_admin()
		AND EXISTS (
			SELECT 1
			FROM public.conversations c
			WHERE c.id = messages.conversation_id
				AND c.is_group = true
				AND c.created_by = auth.uid()
		)
		AND (
			public.is_admin()
			OR EXISTS (
				SELECT 1
				FROM public.profiles p
				WHERE p.id = messages.sender_id
					AND p.role = 'student'
			)
		)
	);

-- ----------------------------------------------------------------------------
-- T42 — soft_delete_message
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.soft_delete_message(p_message_id uuid)
	RETURNS void
	LANGUAGE plpgsql
	SECURITY DEFINER
	SET search_path TO 'public', 'pg_temp'
AS $$
DECLARE
	v_sender_id uuid;
	v_conversation_id uuid;
	v_found boolean;
BEGIN
	SELECT true, m.sender_id, m.conversation_id
	INTO v_found, v_sender_id, v_conversation_id
	FROM messages m
	WHERE m.id = p_message_id;

	-- Message inexistant : même refus qu'un message interdit (rien n'est révélé).
	IF v_found IS NOT TRUE THEN
		RAISE EXCEPTION 'Permission denied: cannot delete this message'
			USING ERRCODE = '42501';
	END IF;

	-- Son propre message : toujours. Sinon (auteur NULL compris) : le créateur du
	-- chat de groupe, prof ou admin ; le prof seulement pour un message d'élève (T42).
	IF v_sender_id IS DISTINCT FROM auth.uid() THEN
		IF NOT EXISTS (
			SELECT 1
			FROM conversations c
			WHERE c.id = v_conversation_id
				AND c.is_group = true
				AND c.created_by = auth.uid()
				AND is_teacher_or_admin()
		) OR NOT (
			is_admin()
			OR EXISTS (
				SELECT 1 FROM profiles p WHERE p.id = v_sender_id AND p.role = 'student'
			)
		) THEN
			RAISE EXCEPTION 'Permission denied: cannot delete this message'
				USING ERRCODE = '42501';
		END IF;
	END IF;

	UPDATE messages
	SET deleted_at = now()
	WHERE id = p_message_id;
END;
$$;
