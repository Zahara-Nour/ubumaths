-- ============================================================================
-- Suppression d'un élève : plus de copie de son nom chez les autres (PR 2)
-- ============================================================================
--
-- Phase 0 validée par David le 2026-12-26 (docs/wip/admin-suppression-eleve-progress.md) :
--   A — le nom du partenaire d'un échange n'est plus recopié dans gidouilles_activity.reason,
--       vip_cards_activity.metadata, reward_events.description et .metadata. Le texte dit
--       « un élève », counterpart_id désigne le partenaire, le serveur lit son nom au moment
--       de l'affichage (src/lib/server/trade-partner-names.ts). Compte supprimé : la clé
--       étrangère se vide, l'écran affiche « Élève supprimé » ;
--   C — notifications.about_user_id désigne l'élève cité par une notification : elle part avec
--       son compte (cascade). Celles adressées à un compte seul partent aussi (déclencheur).
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : PERSONNE ne gagne d'accès. Les
--   nouvelles colonnes suivent la RLS de leur ligne ; elles portent l'identifiant d'un élève
--   que la ligne nommait déjà.
-- Qui ne pourra plus lire ce qu'il lisait : après une suppression de compte, les destinataires
--   des notifications qui citaient l'élève.
--
-- Additive : aucune ligne existante n'est modifiée ni effacée par cette migration. Les noms
-- déjà recopiés sont traités par une migration à part (accord de David demandé à part).
--
-- Définitions reprises de la dernière version de chacune :
--   execute_trade : 20261004190000 ; log_gidouilles_activity_to_events,
--   log_vip_cards_to_events et create_error_report_notification : baseline 20260616220000,
--   search_path de 20261003210000.
--   CREATE OR REPLACE garde leurs droits.
--
-- Tests : tests/integration/suppression-traces-echanges.test.ts
--
-- ROLLBACK :
--   1. rejouer execute_trade de 20261004190000 et, du baseline, les deux fonctions log_*
--      et create_error_report_notification, puis ALTER FUNCTION … SET search_path =
--      public, pg_temp sur ces trois-là ;
--   2. DROP TRIGGER trg_delete_own_notifications ON public.profiles;
--      DROP FUNCTION public.delete_notifications_of_deleted_profile();
--   3. ALTER TABLE … DROP COLUMN counterpart_id (gidouilles_activity, reward_events) et
--      about_user_id (notifications).
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. Colonnes
-- ----------------------------------------------------------------------------

ALTER TABLE public.gidouilles_activity
	ADD COLUMN counterpart_id uuid REFERENCES public.profiles (id) ON DELETE SET NULL;
ALTER TABLE public.reward_events
	ADD COLUMN counterpart_id uuid REFERENCES public.profiles (id) ON DELETE SET NULL;
ALTER TABLE public.notifications
	ADD COLUMN about_user_id uuid REFERENCES public.profiles (id) ON DELETE CASCADE;

COMMENT ON COLUMN public.gidouilles_activity.counterpart_id IS
	'Partenaire d''un échange. NULL sur une ligne d''échange = compte supprimé.';
COMMENT ON COLUMN public.reward_events.counterpart_id IS
	'Partenaire d''un échange. NULL sur une ligne d''échange = compte supprimé.';
COMMENT ON COLUMN public.notifications.about_user_id IS
	'Compte cité par la notification (son nom est dans le message) : elle part avec lui.';

-- Sans index, chaque suppression de compte relirait ces tables en entier.
CREATE INDEX idx_gidouilles_activity_counterpart
	ON public.gidouilles_activity (counterpart_id) WHERE counterpart_id IS NOT NULL;
CREATE INDEX idx_reward_events_counterpart
	ON public.reward_events (counterpart_id) WHERE counterpart_id IS NOT NULL;
CREATE INDEX idx_notifications_about_user
	ON public.notifications (about_user_id) WHERE about_user_id IS NOT NULL;

-- ----------------------------------------------------------------------------
-- 2. Notifications adressées au seul compte supprimé
-- ----------------------------------------------------------------------------
-- target_user_ids est un tableau : aucune clé étrangère possible. Un déclencheur couvre toutes
-- les portes (page Profil, page Users, purge de conservation), sans fenêtre entre
-- delete_user_account et auth.admin.deleteUser. Une notification à plusieurs destinataires reste.

CREATE FUNCTION public.delete_notifications_of_deleted_profile()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
BEGIN
	DELETE FROM notifications
	WHERE target_type = 'users' AND target_user_ids = ARRAY[OLD.id];
	RETURN NULL;
END;
$$;

REVOKE EXECUTE ON FUNCTION public.delete_notifications_of_deleted_profile()
	FROM PUBLIC, anon, authenticated;

COMMENT ON FUNCTION public.delete_notifications_of_deleted_profile() IS
	'Efface les notifications adressées au seul compte supprimé (RGPD art. 17).';

CREATE TRIGGER trg_delete_own_notifications
	AFTER DELETE ON public.profiles
	FOR EACH ROW EXECUTE FUNCTION public.delete_notifications_of_deleted_profile();

-- ----------------------------------------------------------------------------
-- 3. Échange : plus de nom recopié
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION "public"."execute_trade"("p_trade_id" "uuid") RETURNS "jsonb"
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
    v_trade RECORD;
    v_final_trade JSONB;
    v_initiator_cards TEXT[];
    v_initiator_gidouilles INTEGER;
    v_partner_cards TEXT[];
    v_partner_gidouilles INTEGER;
    v_initiator_vip_cards JSONB;
    v_partner_vip_cards JSONB;
    v_card_id TEXT;
    v_card_data JSONB;
    v_card_template_id TEXT;
    v_daily_trade_count INTEGER;
    v_max_trades_per_day INTEGER;
    v_initiator_balance INTEGER;
    v_partner_balance INTEGER;
    v_initiator_class_id UUID;
    v_partner_class_id UUID;
    v_trade_id_short TEXT;
BEGIN
    -- Lock the trade row for update
    SELECT * INTO v_trade
    FROM public.marketplace_trades
    WHERE id = p_trade_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RETURN jsonb_build_object('success', false, 'error', 'Trade not found');
    END IF;

    -- CRITICAL SECURITY FIX: Verify caller is a participant in the trade
    IF auth.uid() != v_trade.initiator_id AND auth.uid() != v_trade.partner_id THEN
        RETURN jsonb_build_object(
            'success', false,
            'error', 'Non autorisé: vous devez être participant de cet échange'
        );
    END IF;

    IF v_trade.status != 'negotiating' THEN
        RETURN jsonb_build_object('success', false, 'error', 'Trade is not in negotiating status');
    END IF;

    IF v_trade.current_offer IS NULL THEN
        RETURN jsonb_build_object('success', false, 'error', 'No offer to execute');
    END IF;

    -- Garde 2026-10-04 : un échange ne s'exécute que si les DEUX élèves ont
    -- validé PUIS confirmé l'offre en cours. Le trigger
    -- guard_marketplace_trade_update remet ces drapeaux à false dès qu'une
    -- moitié de l'offre change : quatre drapeaux vrais = offre actuelle
    -- validée et confirmée par chacun. Aucune exception (les échanges
    -- 'marketplace' les reçoivent d'accept_proposal_atomic).
    IF NOT (COALESCE(v_trade.validated_by_initiator, false)
            AND COALESCE(v_trade.validated_by_partner, false)
            AND COALESCE(v_trade.confirmed_by_initiator, false)
            AND COALESCE(v_trade.confirmed_by_partner, false)) THEN
        RETURN jsonb_build_object(
            'success', false,
            'error', 'Les deux participants doivent valider puis confirmer l''échange'
        );
    END IF;

    -- Check daily trade limit for both participants
    SELECT COUNT(*) INTO v_daily_trade_count
    FROM public.marketplace_trades
    WHERE (initiator_id = v_trade.initiator_id OR partner_id = v_trade.initiator_id)
    AND status = 'completed'
    AND completed_at >= CURRENT_DATE;

    -- Get max trades per day from config (default 10)
    SELECT COALESCE(MAX(max_trades_per_day), 10) INTO v_max_trades_per_day
    FROM public.marketplace_config mc
    JOIN public.classes c ON c.school_id = mc.school_id
    JOIN public.class_members cm ON cm.class_id = c.id
    WHERE cm.student_id = v_trade.initiator_id;

    IF v_daily_trade_count >= v_max_trades_per_day THEN
        RETURN jsonb_build_object('success', false, 'error', 'Daily trade limit reached for initiator');
    END IF;

    -- Check partner's daily limit
    SELECT COUNT(*) INTO v_daily_trade_count
    FROM public.marketplace_trades
    WHERE (initiator_id = v_trade.partner_id OR partner_id = v_trade.partner_id)
    AND status = 'completed'
    AND completed_at >= CURRENT_DATE;

    IF v_daily_trade_count >= v_max_trades_per_day THEN
        RETURN jsonb_build_object('success', false, 'error', 'Daily trade limit reached for partner');
    END IF;

    -- Extract trade details
    v_final_trade := v_trade.current_offer;
    v_initiator_cards := ARRAY(SELECT jsonb_array_elements_text(v_final_trade->'from_initiator'->'cards'));
    v_initiator_gidouilles := COALESCE((v_final_trade->'from_initiator'->>'gidouilles')::INTEGER, 0);
    v_partner_cards := ARRAY(SELECT jsonb_array_elements_text(v_final_trade->'from_partner'->'cards'));
    v_partner_gidouilles := COALESCE((v_final_trade->'from_partner'->>'gidouilles')::INTEGER, 0);

    -- Get and lock both profiles for gidouilles verification and update
    SELECT gidouilles, vip_cards INTO v_initiator_balance, v_initiator_vip_cards
    FROM public.profiles
    WHERE id = v_trade.initiator_id
    FOR UPDATE;

    SELECT gidouilles, vip_cards INTO v_partner_balance, v_partner_vip_cards
    FROM public.profiles
    WHERE id = v_trade.partner_id
    FOR UPDATE;

    -- Get class_id for both participants
    SELECT cm.class_id INTO v_initiator_class_id
    FROM public.class_members cm
    WHERE cm.student_id = v_trade.initiator_id
    AND cm.status = 'active'
    LIMIT 1;

    SELECT cm.class_id INTO v_partner_class_id
    FROM public.class_members cm
    WHERE cm.student_id = v_trade.partner_id
    AND cm.status = 'active'
    LIMIT 1;

    -- Short trade ID for display
    v_trade_id_short := LEFT(p_trade_id::TEXT, 8);

    -- Verify gidouilles balance for initiator
    IF v_initiator_gidouilles > 0 THEN
        IF v_initiator_balance IS NULL OR v_initiator_balance < v_initiator_gidouilles THEN
            RETURN jsonb_build_object(
                'success', false,
                'error', format('Solde insuffisant: initiateur a %s mais a besoin de %s',
                               COALESCE(v_initiator_balance, 0), v_initiator_gidouilles)
            );
        END IF;
    END IF;

    -- Verify gidouilles balance for partner
    IF v_partner_gidouilles > 0 THEN
        IF v_partner_balance IS NULL OR v_partner_balance < v_partner_gidouilles THEN
            RETURN jsonb_build_object(
                'success', false,
                'error', format('Solde insuffisant: partenaire a %s mais a besoin de %s',
                               COALESCE(v_partner_balance, 0), v_partner_gidouilles)
            );
        END IF;
    END IF;

    -- ========================================================================
    -- Transfer cards from initiator to partner
    -- ========================================================================
    FOREACH v_card_id IN ARRAY v_initiator_cards
    LOOP
        v_card_data := v_initiator_vip_cards->v_card_id;
        IF v_card_data IS NULL THEN
            RAISE EXCEPTION 'Card % not found for initiator', v_card_id;
        END IF;

        v_card_template_id := v_card_data->>'cardId';
        v_initiator_vip_cards := v_initiator_vip_cards - v_card_id;
        v_partner_vip_cards := jsonb_set(
            COALESCE(v_partner_vip_cards, '{}'::jsonb),
            ARRAY[v_card_id],
            v_card_data || jsonb_build_object('traded_at', NOW(), 'acquiredFrom', 'trade')
        );

        -- Log sender activity
        INSERT INTO public.vip_cards_activity (card_instance_id, student_id, card_template_id, action, metadata)
        VALUES (v_card_id, v_trade.initiator_id, v_card_template_id, 'traded',
            jsonb_build_object(
                'trade_id', p_trade_id,
                'traded_to', v_trade.partner_id,
                'direction', 'sent'
            ));

        -- Log receiver activity
        INSERT INTO public.vip_cards_activity (card_instance_id, student_id, card_template_id, action, metadata)
        VALUES (v_card_id, v_trade.partner_id, v_card_template_id, 'gained',
            jsonb_build_object(
                'acquired_from', 'trade',
                'trade_id', p_trade_id,
                'received_from', v_trade.initiator_id
            ));
    END LOOP;

    -- ========================================================================
    -- Transfer cards from partner to initiator
    -- ========================================================================
    FOREACH v_card_id IN ARRAY v_partner_cards
    LOOP
        v_card_data := v_partner_vip_cards->v_card_id;
        IF v_card_data IS NULL THEN
            RAISE EXCEPTION 'Card % not found for partner', v_card_id;
        END IF;

        v_card_template_id := v_card_data->>'cardId';
        v_partner_vip_cards := v_partner_vip_cards - v_card_id;
        v_initiator_vip_cards := jsonb_set(
            COALESCE(v_initiator_vip_cards, '{}'::jsonb),
            ARRAY[v_card_id],
            v_card_data || jsonb_build_object('traded_at', NOW(), 'acquiredFrom', 'trade')
        );

        -- Log sender activity
        INSERT INTO public.vip_cards_activity (card_instance_id, student_id, card_template_id, action, metadata)
        VALUES (v_card_id, v_trade.partner_id, v_card_template_id, 'traded',
            jsonb_build_object(
                'trade_id', p_trade_id,
                'traded_to', v_trade.initiator_id,
                'direction', 'sent'
            ));

        -- Log receiver activity
        INSERT INTO public.vip_cards_activity (card_instance_id, student_id, card_template_id, action, metadata)
        VALUES (v_card_id, v_trade.initiator_id, v_card_template_id, 'gained',
            jsonb_build_object(
                'acquired_from', 'trade',
                'trade_id', p_trade_id,
                'received_from', v_trade.partner_id
            ));
    END LOOP;

    -- ========================================================================
    -- Update profiles and log gidouilles activity
    -- ========================================================================

    -- Update initiator profile
    UPDATE public.profiles
    SET
        vip_cards = v_initiator_vip_cards,
        gidouilles = GREATEST(0, COALESCE(gidouilles, 0) - v_initiator_gidouilles + v_partner_gidouilles),
        updated_at = NOW()
    WHERE id = v_trade.initiator_id;

    -- Update partner profile
    UPDATE public.profiles
    SET
        vip_cards = v_partner_vip_cards,
        gidouilles = GREATEST(0, COALESCE(gidouilles, 0) - v_partner_gidouilles + v_initiator_gidouilles),
        updated_at = NOW()
    WHERE id = v_trade.partner_id;

    -- FIX B: Log gidouilles activity with descriptive reasons
    IF v_initiator_gidouilles > 0 THEN
        -- Initiator sent gidouilles
        INSERT INTO public.gidouilles_activity (student_id, class_id, delta, reason, counterpart_id, created_by)
        VALUES (v_trade.initiator_id, v_initiator_class_id, -v_initiator_gidouilles,
                format('Donné à un élève (échange #%s)', v_trade_id_short), v_trade.partner_id, NULL);
        -- Partner received gidouilles
        INSERT INTO public.gidouilles_activity (student_id, class_id, delta, reason, counterpart_id, created_by)
        VALUES (v_trade.partner_id, v_partner_class_id, v_initiator_gidouilles,
                format('Reçu d’un élève (échange #%s)', v_trade_id_short), v_trade.initiator_id, NULL);
    END IF;

    IF v_partner_gidouilles > 0 THEN
        -- Partner sent gidouilles
        INSERT INTO public.gidouilles_activity (student_id, class_id, delta, reason, counterpart_id, created_by)
        VALUES (v_trade.partner_id, v_partner_class_id, -v_partner_gidouilles,
                format('Donné à un élève (échange #%s)', v_trade_id_short), v_trade.initiator_id, NULL);
        -- Initiator received gidouilles
        INSERT INTO public.gidouilles_activity (student_id, class_id, delta, reason, counterpart_id, created_by)
        VALUES (v_trade.initiator_id, v_initiator_class_id, v_partner_gidouilles,
                format('Reçu d’un élève (échange #%s)', v_trade_id_short), v_trade.partner_id, NULL);
    END IF;

    -- ========================================================================
    -- Update trade status
    -- ========================================================================
    UPDATE public.marketplace_trades
    SET
        status = 'completed',
        completed_at = NOW(),
        final_trade = v_final_trade,
        updated_at = NOW()
    WHERE id = p_trade_id;

    -- Unlock all cards for this trade
    DELETE FROM public.marketplace_locked_cards
    WHERE locked_entity_id = p_trade_id;

    -- If this was a marketplace listing trade, update listing and proposals
    IF v_trade.listing_id IS NOT NULL THEN
        UPDATE public.marketplace_listings
        SET status = 'completed', completed_at = NOW()
        WHERE id = v_trade.listing_id;

        UPDATE public.marketplace_proposals
        SET status = 'accepted', responded_at = NOW()
        WHERE id = v_trade.proposal_id;

        UPDATE public.marketplace_proposals
        SET status = 'rejected', responded_at = NOW(), response_message = 'Another proposal was accepted'
        WHERE listing_id = v_trade.listing_id AND id != v_trade.proposal_id AND status = 'pending';
    END IF;

    RETURN jsonb_build_object(
        'success', true,
        'trade_id', p_trade_id,
        'completed_at', NOW()
    );

EXCEPTION
    WHEN OTHERS THEN
        RAISE WARNING 'Trade execution failed: %', SQLERRM;
        RETURN jsonb_build_object('success', false, 'error', SQLERRM);
END;
$$;

-- ----------------------------------------------------------------------------
-- 4. Journal des récompenses : le partenaire suit, sans son nom
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION "public"."log_gidouilles_activity_to_events"() RETURNS "trigger"
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
    v_event_type public.reward_event_type;
    v_description TEXT;
BEGIN
    -- Skip if already logged
    IF EXISTS (
        SELECT 1 FROM public.reward_events
        WHERE source_table = 'gidouilles_activity'
        AND source_id = NEW.id
    ) THEN
        RETURN NEW;
    END IF;

    -- Determine event type
    IF NEW.delta > 0 THEN
        v_event_type := 'earned';
    ELSE
        v_event_type := 'spent';
    END IF;

    -- Generate description
    v_description := public.generate_reward_event_description(
        'gidouilles_activity',
        NEW.reason,
        NEW.delta
    );

    -- Insert into reward_events (now includes class_id and created_by)
    INSERT INTO public.reward_events (
        student_id,
        event_type,
        reward_type,
        amount,
        description,
        source_table,
        source_id,
        class_id,
        counterpart_id,
        created_by,
        created_at
    ) VALUES (
        NEW.student_id,
        v_event_type,
        'gidouilles',
        ABS(NEW.delta),
        v_description,
        'gidouilles_activity',
        NEW.id,
        NEW.class_id,
        NEW.counterpart_id,
        NEW.created_by,
        NEW.created_at
    );

    RETURN NEW;
END;
$$;

CREATE OR REPLACE FUNCTION "public"."log_vip_cards_to_events"() RETURNS "trigger"
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
    v_event_type public.reward_event_type;
    v_card_name TEXT;
    v_description TEXT;
    v_class_id UUID;
    v_acquired_from TEXT;
    v_action_type TEXT;
    v_used_by TEXT;
    v_trade_id TEXT;
    v_counterpart_id UUID;
    v_amount INT;
    v_payment_card_name TEXT;
    v_action_card_name TEXT;
BEGIN
    -- Skip if already logged
    IF EXISTS (
        SELECT 1 FROM public.reward_events
        WHERE source_table = 'vip_cards_activity'
        AND source_id = NEW.id
    ) THEN
        RETURN NEW;
    END IF;

    -- Map action to event type
    CASE NEW.action
        WHEN 'gained' THEN v_event_type := 'earned';
        WHEN 'used' THEN v_event_type := 'used';
        WHEN 'removed' THEN v_event_type := 'removed';
        WHEN 'traded' THEN v_event_type := 'traded';
        WHEN 'sold' THEN v_event_type := 'used';
        WHEN 'approved' THEN RETURN NEW;
        WHEN 'rejected' THEN RETURN NEW;
        WHEN 'requested' THEN RETURN NEW;
        ELSE v_event_type := 'earned';
    END CASE;

    -- Get card name from template
    SELECT name INTO v_card_name
    FROM public.vip_card_templates
    WHERE id = NEW.card_template_id;

    v_card_name := COALESCE(v_card_name, NEW.card_template_id);

    -- Extract metadata fields for contextual descriptions
    v_acquired_from := NEW.metadata->>'acquired_from';
    v_action_type := NEW.metadata->>'action_type';
    v_used_by := NEW.metadata->>'used_by';
    v_trade_id := LEFT(COALESCE(NEW.metadata->>'trade_id', ''), 8);
    v_payment_card_name := NEW.metadata->>'payment_card_name';
    v_action_card_name := NEW.metadata->>'action_card_name';

    -- Build contextual description based on action + metadata
    v_description := CASE
        -- GAINED descriptions
        WHEN NEW.action = 'gained' AND v_acquired_from = 'purchase' THEN
            'Carte VIP achetée'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'draw_gidouilles' THEN
            'Carte VIP obtenue par tirage'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'draw_vip_card' THEN
            'Carte VIP obtenue par tirage (carte ' || COALESCE(v_payment_card_name, 'VIP') || ')'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'exchange' THEN
            'Carte VIP obtenue par échange (carte ' || COALESCE(v_action_card_name, 'VIP') || ')'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'choose' THEN
            'Carte VIP choisie (utilisation de la carte ' || COALESCE(v_action_card_name, 'VIP') || ')'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'teacher_award' THEN
            'Carte VIP offerte par le prof'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'teacher_draw' THEN
            'Carte VIP tirée par le prof'
        WHEN NEW.action = 'gained' AND v_acquired_from = 'trade' THEN
            format('Carte reçue d’un élève (échange #%s)', v_trade_id)
        WHEN NEW.action = 'gained' THEN
            'Carte VIP obtenue'

        -- USED descriptions
        WHEN NEW.action = 'used' AND v_action_type = 'draw_cards' THEN
            'Carte VIP utilisée pour tirer '
            || COALESCE((NEW.metadata->>'cards_drawn')::TEXT, '')
            || ' cartes'
        WHEN NEW.action = 'used' AND v_action_type = 'exchange_cards' THEN
            'Carte VIP utilisée pour échanger des cartes'
        WHEN NEW.action = 'used' AND v_action_type = 'remove_warnings' THEN
            'Carte VIP utilisée pour retirer '
            || COALESCE((NEW.metadata->>'warnings_removed')::TEXT, '')
            || ' avertissements'
        WHEN NEW.action = 'used' AND v_action_type = 'add_gidouilles' THEN
            'Carte VIP utilisée pour gagner '
            || COALESCE((NEW.metadata->>'gidouilles_amount')::TEXT, '')
            || ' gidouilles'
        WHEN NEW.action = 'used' AND v_action_type = 'choose_card' THEN
            'Carte VIP utilisée pour choisir des cartes'
        WHEN NEW.action = 'used' AND v_used_by = 'exchange' THEN
            'Carte VIP défaussée pour échange (carte ' || COALESCE(v_action_card_name, 'VIP') || ')'
        WHEN NEW.action = 'used' THEN
            'Carte VIP utilisée'

        -- SOLD description
        WHEN NEW.action = 'sold' THEN
            'Carte vendue'

        -- REMOVED description
        WHEN NEW.action = 'removed' THEN
            'Carte VIP retirée par le prof'

        -- TRADED
        WHEN NEW.action = 'traded' THEN
            format('Carte donnée à un élève (échange #%s)', v_trade_id)

        -- Fallback
        ELSE 'Carte VIP'
    END;

    -- Partenaire d'un échange : son identifiant seul, le nom se lit à l'affichage
    IF v_trade_id <> '' THEN
        SELECT p.id INTO v_counterpart_id
        FROM public.profiles p
        WHERE p.id = COALESCE(NEW.metadata->>'traded_to', NEW.metadata->>'received_from')::uuid;
    END IF;

    -- Get class_id from student's active membership
    SELECT cm.class_id INTO v_class_id
    FROM public.class_members cm
    WHERE cm.student_id = NEW.student_id
    AND cm.status = 'active'
    LIMIT 1;

    INSERT INTO public.reward_events (
        student_id,
        reward_type,
        event_type,
        item_name,
        description,
        metadata,
        source_table,
        source_id,
        class_id,
        counterpart_id,
        created_by,
        created_at
    ) VALUES (
        NEW.student_id,
        'vip_card',
        v_event_type,
        v_card_name,
        v_description,
        NEW.metadata,
        'vip_cards_activity',
        NEW.id,
        v_class_id,
        v_counterpart_id,
        NEW.student_id,
        NEW.created_at
    );

    RETURN NEW;
END;
$$;

-- ----------------------------------------------------------------------------
-- 5. Signalement d'erreur au prof : le message nomme l'élève, la ligne le désigne
-- ----------------------------------------------------------------------------

CREATE OR REPLACE FUNCTION "public"."create_error_report_notification"() RETURNS "trigger"
    LANGUAGE "plpgsql" SECURITY DEFINER
    SET "search_path" TO 'public', 'pg_temp'
    AS $$
DECLARE
    v_worksheet_id UUID;
    v_worksheet_title TEXT;
    v_teacher_id UUID;
    v_student_firstname TEXT;
    v_student_lastname TEXT;
    v_exercise_position INT;
    v_student_display_name TEXT;
BEGIN
    -- Get worksheet info via assignment
    SELECT w.id, w.title, w.created_by
    INTO v_worksheet_id, v_worksheet_title, v_teacher_id
    FROM worksheet_assignments wa
    JOIN worksheets w ON w.id = wa.worksheet_id
    WHERE wa.id = NEW.assignment_id;

    -- Get exercise position
    SELECT position INTO v_exercise_position
    FROM worksheet_exercises
    WHERE id = NEW.worksheet_exercise_id;

    -- Get student name
    SELECT firstname, lastname
    INTO v_student_firstname, v_student_lastname
    FROM profiles
    WHERE id = NEW.student_id;

    -- Build display name
    IF v_student_firstname IS NOT NULL AND v_student_lastname IS NOT NULL THEN
        v_student_display_name := v_student_firstname || ' ' || v_student_lastname;
    ELSE
        v_student_display_name := 'Un élève';
    END IF;

    -- Create the notification (bypasses RLS due to SECURITY DEFINER)
    INSERT INTO notifications (
        created_by,
        title,
        message,
        type,
        priority,
        action_label,
        action_url,
        target_type,
        target_user_ids,
        about_user_id,
        expires_at,
        is_system,
        system_event_type
    ) VALUES (
        NULL, -- System notification has no creator
        'Signalement d''erreur',
        format(
            '<strong>%s</strong> a signalé une erreur dans l''exercice %s du devoir "%s".',
            v_student_display_name,
            v_exercise_position + 1,
            v_worksheet_title
        ),
        'alert',
        'normal',
        'Voir les signalements',
        format('/dashboard/teacher/worksheets/%s/assignments/%s/reports',
               v_worksheet_id, NEW.assignment_id),
        'users',
        ARRAY[v_teacher_id],
        NEW.student_id,
        now() + interval '30 days',
        true,
        'error_reported'
    );

    RETURN NEW;
END;
$$;
