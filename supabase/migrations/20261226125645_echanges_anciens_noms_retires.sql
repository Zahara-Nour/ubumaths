-- ============================================================================
-- Échanges d'avant le 2026-12-26 : le nom recopié du partenaire est retiré
-- ============================================================================
--
-- Suite de 20261226115638 (docs/wip/admin-suppression-eleve-progress.md, réponse A de David) :
-- les échanges neufs ne recopient plus de nom ; celle-ci réécrit les anciennes lignes à la même
-- forme : texte neutre, counterpart_id = le partenaire si son compte existe encore.
--
-- ⛔ DESTRUCTIVE : les noms recopiés sont perdus. Perte voulue : le nom d'un compte vivant se
-- relit dans son profil ; celui d'un compte supprimé n'a pas à rester.
-- À appliquer APRÈS le deploy:prod qui livre 20261226115638 (#4676) : l'ancien code afficherait
-- « un élève » partout.
--
-- Aucune ligne n'est effacée ; montants, dates et cartes ne changent pas. Relevé en prod le
-- 2026-12-26 : 64 gidouilles_activity (dont 6 « Échange avec … » de janvier 2026, forme
-- d'avant le baseline), 142 vip_cards_activity, 206 reward_events. Une dernière étape annule
-- tout s'il reste un nom sous une forme connue.
--
-- Qui pourra lire quoi, qu'il ne pouvait pas lire avant : personne ne gagne d'accès.
-- Qui ne pourra plus lire ce qu'il lisait : les partenaires d'un compte supprimé (son nom).
--
-- Rejouable : une ligne déjà réécrite ne correspond plus aux motifs.
-- Tests : tests/integration/echanges-anciens-noms.test.ts
-- ROLLBACK : impossible (noms perdus).
-- ============================================================================

-- 1. Gidouilles : le partenaire se retrouve par l'échange (8 premiers caractères de son id).
--    Échange disparu avec un compte : counterpart_id reste NULL, « Élève supprimé ».
UPDATE public.gidouilles_activity a
SET counterpart_id = (
		SELECT p.id
		FROM public.marketplace_trades t
		JOIN public.profiles p
			ON p.id = CASE WHEN t.initiator_id = a.student_id THEN t.partner_id ELSE t.initiator_id END
		WHERE left(t.id::text, 8) = substring(a.reason FROM '\(échange #([0-9a-f]{8})\)$')
		  AND a.student_id IN (t.initiator_id, t.partner_id)
		LIMIT 1
	),
	reason = regexp_replace(
		regexp_replace(a.reason, '^Donné à .* (?=\(échange #[0-9a-f]{8}\)$)', 'Donné à un élève '),
		'^Reçu de .* (?=\(échange #[0-9a-f]{8}\)$)', 'Reçu d’un élève ')
WHERE a.reason ~ '^(Donné à|Reçu de) .* \(échange #[0-9a-f]{8}\)$'
  AND a.counterpart_id IS NULL
  AND a.reason !~ '^Donné à un élève \(';

-- 1 bis. Forme de janvier 2026, « Échange avec <nom> », sans numéro : l'échange se retrouve par
--    l'heure (écrit dans la même transaction). Sans échange (compte disparu) : « #ancien ».
WITH anciennes AS (
	SELECT a.id, a.delta, e.trade_id, e.partenaire
	FROM public.gidouilles_activity a
	LEFT JOIN LATERAL (
		SELECT t.id AS trade_id,
			CASE WHEN t.initiator_id = a.student_id THEN t.partner_id ELSE t.initiator_id END AS partenaire
		FROM public.marketplace_trades t
		WHERE a.student_id IN (t.initiator_id, t.partner_id)
		  AND t.status = 'completed'
		  AND abs(extract(epoch FROM t.completed_at - a.created_at)) < 5
		ORDER BY abs(extract(epoch FROM t.completed_at - a.created_at))
		LIMIT 1
	) e ON true
	WHERE a.reason ~ '^Échange avec '
)
UPDATE public.gidouilles_activity a
SET counterpart_id = (SELECT p.id FROM public.profiles p WHERE p.id = o.partenaire),
	reason = format(
		CASE WHEN o.delta < 0 THEN 'Donné à un élève (échange #%s)' ELSE 'Reçu d’un élève (échange #%s)' END,
		coalesce(left(o.trade_id::text, 8), 'ancien'))
FROM anciennes o
WHERE a.id = o.id;

-- 2. Journal, lignes de gidouilles : recopiées de leur source.
UPDATE public.reward_events r
SET description = a.reason, counterpart_id = a.counterpart_id
FROM public.gidouilles_activity a
WHERE r.source_table = 'gidouilles_activity'
  AND r.source_id = a.id
  AND a.reason ~ '^(Donné à |Reçu d’)un élève \(échange #'
  AND r.description IS DISTINCT FROM a.reason;

-- 3. Journal, lignes de cartes : le partenaire est dans metadata.
UPDATE public.reward_events r
SET counterpart_id = (
		SELECT p.id FROM public.profiles p
		WHERE p.id = coalesce(r.metadata ->> 'traded_to', r.metadata ->> 'received_from')::uuid
	),
	description = regexp_replace(
		regexp_replace(r.description, '^Carte donnée à .* (?=\(échange #)', 'Carte donnée à un élève '),
		'^Carte reçue de .* (?=\(échange #)', 'Carte reçue d’un élève '),
	metadata = r.metadata - 'traded_to_name' - 'received_from_name'
WHERE r.metadata ?| ARRAY['traded_to_name', 'received_from_name'];

-- 4. Historique des cartes.
UPDATE public.vip_cards_activity
SET metadata = metadata - 'traded_to_name' - 'received_from_name'
WHERE metadata ?| ARRAY['traded_to_name', 'received_from_name'];

-- 5. Identifiant d'un partenaire déjà supprimé : ne désigne plus personne, retiré aussi.
UPDATE public.vip_cards_activity v
SET metadata = v.metadata - 'traded_to' - 'received_from'
WHERE v.metadata ?| ARRAY['traded_to', 'received_from']
  AND NOT EXISTS (
	SELECT 1 FROM public.profiles p
	WHERE p.id = coalesce(v.metadata ->> 'traded_to', v.metadata ->> 'received_from')::uuid);
UPDATE public.reward_events r
SET metadata = r.metadata - 'traded_to' - 'received_from'
WHERE r.metadata ?| ARRAY['traded_to', 'received_from']
  AND NOT EXISTS (
	SELECT 1 FROM public.profiles p
	WHERE p.id = coalesce(r.metadata ->> 'traded_to', r.metadata ->> 'received_from')::uuid);

-- 6. Garde : s'il reste un nom sous une forme connue, tout est annulé.
DO $$
DECLARE
	v_restes integer;
BEGIN
	SELECT
		(SELECT count(*) FROM public.gidouilles_activity
		 WHERE reason ~ '^(Échange avec |Reçu de .*\(échange #|Donné à .*\(échange #)'
		   AND reason !~ '^Donné à un élève \(échange #')
		+ (SELECT count(*) FROM public.reward_events
		 WHERE (description ~ '^(Échange avec |Reçu de .*\(échange #|Donné à .*\(échange #|Carte reçue de .*\(échange #|Carte donnée à .*\(échange #)'
		   AND description !~ '^(Donné à|Carte donnée à) un élève \(échange #')
		   OR metadata ?| ARRAY['traded_to_name', 'received_from_name'])
		+ (SELECT count(*) FROM public.vip_cards_activity
		 WHERE metadata ?| ARRAY['traded_to_name', 'received_from_name'])
	INTO v_restes;
	IF v_restes > 0 THEN
		RAISE EXCEPTION 'Anciens noms : % ligne(s) portent encore un nom', v_restes;
	END IF;
END;
$$;
