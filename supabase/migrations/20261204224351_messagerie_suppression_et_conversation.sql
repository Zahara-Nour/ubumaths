-- Messagerie privée : suppression par l'expéditeur (L128) et mention
-- « Conversation » (L130).
--
-- L128 — un expéditeur qui supprimait un message envoyé (`deleted_by_sender`)
-- le retirait aussi de la boîte de son destinataire et du fil, alors que le
-- compteur de non-lus du destinataire le comptait encore. Décision de David
-- (2026-12-04) : supprimer un message ne le retire que chez celui qui supprime.
-- `get_user_inbox` ne filtre plus le drapeau ; `get_message_thread` ne le
-- filtre plus que pour l'expéditeur lui-même. `get_user_sent_messages` le
-- filtre toujours (c'est la boîte de l'expéditeur). Le compteur de non-lus est
-- juste sans changement : il ne comptait que la boîte du destinataire.
--
-- L130 — `send_private_message` donne à un message racine son propre
-- `thread_root_id` : la page d'un message proposait « Voir la conversation »
-- partout, et la boîte ne recevait ni `thread_root_id` ni `parent_message_id`
-- (mention « Conversation » jamais affichée). Les fonctions de lecture rendent
-- désormais `in_conversation` : vrai quand le fil du message compte au moins
-- deux messages que l'appelant voit (envoyés et non supprimés par lui, ou reçus
-- et non supprimés par lui), comme dans `get_message_thread`.
--
-- Accès (tranché par David le 2026-12-04) :
--   * le destinataire relit un message que son expéditeur a supprimé de ses
--     envoyés : c'est un AJOUT, sur un message qu'il avait déjà reçu. En prod,
--     aucun message n'avait `deleted_by_sender` vrai au 2026-12-04 (compté en
--     lecture seule) : aucun message ancien ne réapparaît.
--   * `in_conversation` ne dit rien de plus que ce que l'appelant lit déjà
--     dans le fil (même règle de visibilité) : personne ne lit rien de neuf.
--
-- Additive : aucune donnée modifiée. `get_user_inbox`, `get_user_sent_messages`
-- et `get_message_details` changent de colonnes rendues : DROP puis CREATE dans
-- la même transaction (Postgres refuse `CREATE OR REPLACE` sur un autre type de
-- retour), droits et commentaires redonnés tels que posés par 20260902091000.
-- Corps repris des dernières versions : 20261126132310 (boîte, envoyés),
-- 20261128161241 (détail, fil ; garde L133 comprise).
-- Usages vérifiés : appelées par `src/routes/api/messages/{inbox,sent,[id],thread}`
-- seulement, par leur nom (signatures d'arguments inchangées).
--
-- Rollback :
--   1. DROP FUNCTION public.get_user_inbox(uuid, text, uuid, integer, integer),
--      public.get_user_sent_messages(uuid, integer, integer),
--      public.get_message_details(uuid, uuid) ; les recréer avec les corps de
--      20261126132310 (boîte, envoyés) et 20261128161241 (détail), puis REVOKE EXECUTE … FROM PUBLIC, anon et GRANT
--      EXECUTE … TO authenticated, service_role, et leurs COMMENT de
--      20260902091000 ;
--   2. rejouer `get_message_thread` de 20261128161241 ;
--   3. DROP FUNCTION public.messagerie_dans_une_conversation(uuid, uuid).

-- -----------------------------------------------------------------------------
-- 0. Fonction d'aide : le message fait-il partie d'une conversation, pour cet
--    utilisateur ?
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.messagerie_dans_une_conversation(
  p_message_id uuid,
  p_user_id uuid
)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path = public, pg_temp
AS $function$
  WITH racine AS (
    SELECT COALESCE(thread_root_id, id) AS id
    FROM private_messages
    WHERE id = p_message_id
  )
  SELECT COUNT(*) >= 2
  FROM private_messages m, racine r
  WHERE (m.id = r.id OR m.thread_root_id = r.id)
    AND (
      (m.sender_id = p_user_id AND m.deleted_by_sender = FALSE)
      OR EXISTS (
        SELECT 1 FROM message_inbox mi
        WHERE mi.message_id = m.id AND mi.recipient_id = p_user_id AND mi.deleted = FALSE
      )
    );
$function$;

COMMENT ON FUNCTION public.messagerie_dans_une_conversation(uuid, uuid) IS
  'Vrai quand le fil du message compte au moins deux messages que l''utilisateur voit. Appelée par les fonctions SECURITY DEFINER de la messagerie seulement.';

-- Fonction d'aide interne : aucun rôle client ne l'appelle
REVOKE EXECUTE ON FUNCTION public.messagerie_dans_une_conversation(uuid, uuid)
  FROM PUBLIC, anon, authenticated;

-- -----------------------------------------------------------------------------
-- 1. get_user_inbox — le message supprimé par son expéditeur reste reçu (L128),
--    `in_conversation` (L130)
-- -----------------------------------------------------------------------------
DROP FUNCTION public.get_user_inbox(uuid, text, uuid, integer, integer);

CREATE FUNCTION public.get_user_inbox(
  p_user_id uuid,
  p_status text DEFAULT 'inbox'::text,
  p_folder_id uuid DEFAULT NULL::uuid,
  p_limit integer DEFAULT 50,
  p_offset integer DEFAULT 0
)
 RETURNS TABLE(message_id uuid, sender_id uuid, sender_name text, sender_avatar_url text, subject text, content jsonb, plain_text text, sent_at timestamp with time zone, read_at timestamp with time zone, is_starred boolean, status text, is_group_message boolean, recipient_count integer, has_attachments boolean, attachment_count integer, in_conversation boolean)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path = public, pg_temp
AS $function$
BEGIN
  -- SECURITY: a caller may only read their own inbox (admins exempt).
  IF auth.uid() IS NOT NULL AND p_user_id IS DISTINCT FROM auth.uid() AND NOT public.is_admin() THEN
    RAISE EXCEPTION 'unauthorized' USING ERRCODE = '42501';
  END IF;

  RETURN QUERY
  SELECT
    pm.id AS message_id,
    pm.sender_id,
    public.messagerie_nom_affiche(p.full_name, p.firstname, p.lastname) AS sender_name,
    p.avatar_url AS sender_avatar_url,
    pm.subject,
    pm.content,
    substring(pm.plain_text, 1, 200) AS plain_text,
    pm.sent_at,
    mi.read_at,
    mi.is_starred,
    mi.status,
    pm.is_group_message,
    pm.recipient_count,
    (EXISTS (SELECT 1 FROM message_attachments_v2 ma WHERE ma.message_id = pm.id)) AS has_attachments,
    (SELECT COUNT(*)::INT FROM message_attachments_v2 ma WHERE ma.message_id = pm.id) AS attachment_count,
    public.messagerie_dans_une_conversation(pm.id, p_user_id) AS in_conversation
  FROM message_inbox mi
  JOIN private_messages pm ON pm.id = mi.message_id
  JOIN profiles p ON p.id = pm.sender_id
  WHERE mi.recipient_id = p_user_id
    AND mi.deleted = FALSE
    AND mi.status = p_status
    AND (p_folder_id IS NULL OR mi.folder_id = p_folder_id)
  ORDER BY pm.sent_at DESC
  LIMIT p_limit
  OFFSET p_offset;
END;
$function$;

REVOKE EXECUTE ON FUNCTION public.get_user_inbox(uuid, text, uuid, integer, integer) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.get_user_inbox(uuid, text, uuid, integer, integer) TO authenticated, service_role;
COMMENT ON FUNCTION public.get_user_inbox(uuid, text, uuid, integer, integer) IS
  'Vague-0 (C3/C6): guarded — p_user_id must match auth.uid() unless admin. anon EXECUTE revoked.';

-- -----------------------------------------------------------------------------
-- 2. get_user_sent_messages — `in_conversation` (L130)
-- -----------------------------------------------------------------------------
DROP FUNCTION public.get_user_sent_messages(uuid, integer, integer);

CREATE FUNCTION public.get_user_sent_messages(
  p_user_id uuid,
  p_limit integer DEFAULT 50,
  p_offset integer DEFAULT 0
)
 RETURNS TABLE(message_id uuid, subject text, content jsonb, plain_text text, sent_at timestamp with time zone, is_group_message boolean, recipient_count integer, has_attachments boolean, recipients jsonb, in_conversation boolean)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path = public, pg_temp
AS $function$
BEGIN
  -- SECURITY: a caller may only read their own sent messages (admins exempt).
  IF auth.uid() IS NOT NULL AND p_user_id IS DISTINCT FROM auth.uid() AND NOT public.is_admin() THEN
    RAISE EXCEPTION 'unauthorized' USING ERRCODE = '42501';
  END IF;

  RETURN QUERY
  SELECT
    pm.id AS message_id,
    pm.subject,
    pm.content,
    substring(pm.plain_text, 1, 200) AS plain_text,
    pm.sent_at,
    pm.is_group_message,
    pm.recipient_count,
    (EXISTS (SELECT 1 FROM message_attachments_v2 ma WHERE ma.message_id = pm.id)) AS has_attachments,
    (
      SELECT jsonb_agg(jsonb_build_object(
        'id', p.id,
        'name', public.messagerie_nom_affiche(p.full_name, p.firstname, p.lastname),
        'avatar_url', p.avatar_url
      ))
      FROM message_inbox mi
      JOIN profiles p ON p.id = mi.recipient_id
      WHERE mi.message_id = pm.id
    ) AS recipients,
    public.messagerie_dans_une_conversation(pm.id, p_user_id) AS in_conversation
  FROM private_messages pm
  WHERE pm.sender_id = p_user_id
    AND pm.deleted_by_sender = FALSE
  ORDER BY pm.sent_at DESC
  LIMIT p_limit
  OFFSET p_offset;
END;
$function$;

REVOKE EXECUTE ON FUNCTION public.get_user_sent_messages(uuid, integer, integer) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.get_user_sent_messages(uuid, integer, integer) TO authenticated, service_role;
COMMENT ON FUNCTION public.get_user_sent_messages(uuid, integer, integer) IS
  'Vague-0 (C3/C6): guarded — p_user_id must match auth.uid() unless admin. anon EXECUTE revoked.';

-- -----------------------------------------------------------------------------
-- 3. get_message_details — `in_conversation` (L130)
-- -----------------------------------------------------------------------------
DROP FUNCTION public.get_message_details(uuid, uuid);

CREATE FUNCTION public.get_message_details(
  p_message_id uuid,
  p_user_id uuid
)
 RETURNS TABLE(message_id uuid, sender_id uuid, sender_name text, sender_avatar_url text, sender_role text, subject text, content jsonb, plain_text text, sent_at timestamp with time zone, edited_at timestamp with time zone, is_group_message boolean, recipient_count integer, parent_message_id uuid, thread_root_id uuid, read_at timestamp with time zone, is_starred boolean, status text, attachments jsonb, recipients jsonb, in_conversation boolean)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path = public, pg_temp
AS $function$
DECLARE
  v_reads_all_recipients BOOLEAN;
BEGIN
  -- SECURITY: a caller may only fetch details as themselves (admins exempt).
  IF auth.uid() IS NOT NULL AND p_user_id IS DISTINCT FROM auth.uid() AND NOT public.is_admin() THEN
    RAISE EXCEPTION 'unauthorized' USING ERRCODE = '42501';
  END IF;

  -- Verify user has access (L133 : un message que son destinataire a supprimé
  -- ne lui est plus ouvert ; l'expéditeur garde son exemplaire)
  IF NOT EXISTS (
    SELECT 1 FROM private_messages pm
    LEFT JOIN message_inbox mi ON mi.message_id = pm.id
    WHERE pm.id = p_message_id
      AND (
        pm.sender_id = p_user_id
        OR (mi.recipient_id = p_user_id AND mi.deleted = FALSE)
      )
  ) THEN
    RAISE EXCEPTION 'You do not have access to this message';
  END IF;

  -- La liste complète des destinataires : pour l'expéditeur du message et pour
  -- un compte prof ou admin. Un élève destinataire ne lit que sa propre ligne
  -- (pas l'identité de ses camarades).
  SELECT
    EXISTS (
      SELECT 1 FROM private_messages pm0
      WHERE pm0.id = p_message_id AND pm0.sender_id = p_user_id
    )
    OR EXISTS (
      SELECT 1 FROM profiles pr0
      WHERE pr0.id = p_user_id AND pr0.role IN ('teacher', 'admin')
    )
  INTO v_reads_all_recipients;

  RETURN QUERY
  SELECT
    pm.id AS message_id,
    pm.sender_id,
    public.messagerie_nom_affiche(p.full_name, p.firstname, p.lastname) AS sender_name,
    p.avatar_url AS sender_avatar_url,
    p.role::TEXT AS sender_role,  -- Cast to TEXT
    pm.subject,
    pm.content,
    pm.plain_text,
    pm.sent_at,
    pm.edited_at,
    pm.is_group_message,
    pm.recipient_count,
    pm.parent_message_id,
    pm.thread_root_id,
    mi.read_at,
    COALESCE(mi.is_starred, FALSE) AS is_starred,
    COALESCE(mi.status, 'sent') AS status,
    (
      SELECT jsonb_agg(jsonb_build_object(
        'id', ma.id,
        'file_name', ma.file_name,
        'file_type', ma.file_type,
        'file_size', ma.file_size,
        'public_url', ma.public_url,
        'uploaded_at', ma.uploaded_at
      ))
      FROM message_attachments_v2 ma
      WHERE ma.message_id = pm.id
    ) AS attachments,
    (
      SELECT jsonb_agg(jsonb_build_object(
        'id', pr.id,
        'name', public.messagerie_nom_affiche(pr.full_name, pr.firstname, pr.lastname),
        'avatar_url', pr.avatar_url,
        'role', pr.role::TEXT  -- Cast to TEXT
      ))
      FROM message_inbox mi2
      JOIN profiles pr ON pr.id = mi2.recipient_id
      WHERE mi2.message_id = pm.id
        AND (v_reads_all_recipients OR mi2.recipient_id = p_user_id)
    ) AS recipients,
    public.messagerie_dans_une_conversation(pm.id, p_user_id) AS in_conversation
  FROM private_messages pm
  JOIN profiles p ON p.id = pm.sender_id
  LEFT JOIN message_inbox mi ON mi.message_id = pm.id AND mi.recipient_id = p_user_id
  WHERE pm.id = p_message_id;
END;
$function$;

REVOKE EXECUTE ON FUNCTION public.get_message_details(uuid, uuid) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.get_message_details(uuid, uuid) TO authenticated, service_role;
COMMENT ON FUNCTION public.get_message_details(uuid, uuid) IS
  'Vague-0 (C3/C6): guarded — p_user_id must match auth.uid() unless admin. anon EXECUTE revoked.';

-- -----------------------------------------------------------------------------
-- 4. get_message_thread — le message supprimé par son expéditeur ne disparaît
--    que pour lui (L128) ; ses réponses restent dans le fil de chacun
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.get_message_thread(
  p_thread_root_id uuid,
  p_user_id uuid
)
 RETURNS TABLE(message_id uuid, sender_id uuid, sender_name text, sender_avatar_url text, subject text, content jsonb, sent_at timestamp with time zone, edited_at timestamp with time zone, parent_message_id uuid, level integer)
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path = public, pg_temp
AS $function$
BEGIN
  -- SECURITY: a caller may only fetch a thread as themselves (admins exempt).
  IF auth.uid() IS NOT NULL AND p_user_id IS DISTINCT FROM auth.uid() AND NOT public.is_admin() THEN
    RAISE EXCEPTION 'unauthorized' USING ERRCODE = '42501';
  END IF;

  -- Verify user has access to this thread
  IF NOT EXISTS (
    SELECT 1 FROM private_messages pm
    LEFT JOIN message_inbox mi ON mi.message_id = pm.id
    WHERE (pm.id = p_thread_root_id OR pm.thread_root_id = p_thread_root_id)
      AND (
        pm.sender_id = p_user_id
        OR (mi.recipient_id = p_user_id AND mi.deleted = FALSE)
      )
  ) THEN
    RAISE EXCEPTION 'You do not have access to this message thread';
  END IF;

  RETURN QUERY
  WITH RECURSIVE thread_messages AS (
    -- Root message
    SELECT
      pm.id,
      pm.sender_id,
      public.messagerie_nom_affiche(p.full_name, p.firstname, p.lastname) AS sender_name,
      p.avatar_url AS sender_avatar_url,
      pm.subject,
      pm.content,
      pm.sent_at,
      pm.edited_at,
      pm.parent_message_id,
      0 AS level
    FROM private_messages pm
    JOIN profiles p ON p.id = pm.sender_id
    WHERE pm.id = p_thread_root_id

    UNION ALL

    -- Recursive: get replies
    SELECT
      pm.id,
      pm.sender_id,
      public.messagerie_nom_affiche(p.full_name, p.firstname, p.lastname),
      p.avatar_url,
      pm.subject,
      pm.content,
      pm.sent_at,
      pm.edited_at,
      pm.parent_message_id,
      tm.level + 1
    FROM private_messages pm
    JOIN profiles p ON p.id = pm.sender_id
    JOIN thread_messages tm ON pm.parent_message_id = tm.id
  )
  -- SECURITY (H12): only return messages the caller actually sent or received
  -- (L133 : et que son destinataire n'a pas supprimés ; L128 : et que leur
  -- expéditeur n'a pas supprimés, pour l'expéditeur seulement).
  SELECT tm.* FROM thread_messages tm
  WHERE public.is_admin()
     OR (
       tm.sender_id = p_user_id
       AND EXISTS (
         SELECT 1 FROM private_messages own
         WHERE own.id = tm.id AND own.deleted_by_sender = FALSE
       )
     )
     OR EXISTS (
       SELECT 1 FROM message_inbox mi
       WHERE mi.message_id = tm.id AND mi.recipient_id = p_user_id AND mi.deleted = FALSE
     )
  ORDER BY tm.sent_at ASC;
END;
$function$;
