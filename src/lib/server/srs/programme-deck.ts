/**
 * Helper d'auto-gestion du deck Programme.
 *
 * Le deck Programme (1 par élève, `is_auto_managed=true`) est créé automatiquement
 * à la première interaction Monde 1 (quiz interactif) ou Monde 2 (review SRS)
 * sur un template tagué sur un point du programme.
 *
 * Pattern lookup-then-insert avec gestion de la race condition, inspiré de
 * `resource-tags.ts` (`syncResourceTags`).
 *
 * Spec : `docs/archive/wip/srs-fsrs-spec-tdd.md` §4.
 * Architecture : `docs/systeme/srs.md` §3.4 + §4.1.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/srs/programme-deck');

type SB = SupabaseClient<Database>;

const PROGRAMME_DECK_NAME = 'Programme';
const PROGRAMME_DECK_DESCRIPTION =
	'Tes points du programme à retravailler — mises à jour automatiquement après chaque entraînement.';

/**
 * Retourne l'ID du deck Programme de l'élève. Crée le deck si nécessaire.
 *
 * ⚠️ `userId` doit venir de la SESSION authentifiée de l'appelant, jamais d'une
 * entrée client : la CRÉATION du paquet passe par le client service (décision
 * de David, 2026-10-04 : un paquet auto-géré ou assigné est toujours créé par
 * le serveur, jamais par l'élève). La LECTURE reste au client de l'élève.
 *
 * Idempotent grâce à l'index UNIQUE `uq_srs_decks_one_programme_per_owner`
 * (migration 20260610150000) + retry explicite sur code 23505.
 *
 * @returns UUID du deck Programme
 */
export async function ensureProgrammeDeck(supabase: SB, userId: string): Promise<string> {
	// 1. Lookup existant — un paquet « assigné » n'est jamais le Programme : sans ce filtre,
	// un paquet auto-managé créé à la main avec is_assigned = true serait rempli par le serveur.
	const { data: existing, error: lookupErr } = await supabase
		.from('srs_decks')
		.select('id')
		.eq('owner_id', userId)
		.eq('is_auto_managed', true)
		.eq('is_assigned', false)
		.limit(1)
		.maybeSingle();

	if (lookupErr) {
		logger.error('[programme-deck] Lookup failed:', lookupErr);
		throw lookupErr;
	}

	if (existing) {
		return existing.id as string;
	}

	// 2. INSERT par le client SERVICE (l'index UNIQUE garantit l'unicité).
	// La base refusera bientôt à un compte connecté de créer un paquet
	// `is_auto_managed` : seul le serveur le fait, pour l'utilisateur de la session.
	const service = createServiceRoleClient();
	const { data: created, error: insertErr } = await service
		.from('srs_decks')
		.insert({
			owner_id: userId,
			name: PROGRAMME_DECK_NAME,
			description: PROGRAMME_DECK_DESCRIPTION,
			deck_type: 'personal',
			is_assigned: false,
			is_auto_managed: true
		})
		.select('id')
		.single();

	if (insertErr) {
		// 23505 = unique violation : un autre thread a créé le deck entre notre
		// lookup et notre insert. Re-lookup et renvoie le deck créé par l'autre.
		if (insertErr.code === '23505') {
			const { data: refreshed, error: refreshErr } = await supabase
				.from('srs_decks')
				.select('id')
				.eq('owner_id', userId)
				.eq('is_auto_managed', true)
				.eq('is_assigned', false)
				.limit(1)
				.maybeSingle();
			if (refreshErr) {
				logger.error('Relecture du paquet Programme impossible après course', {
					userId,
					error: refreshErr
				});
				throw refreshErr;
			}
			if (refreshed) return refreshed.id as string;
			logger.error('23505 levée mais aucun paquet Programme relu — index incohérent ?', {
				userId
			});
		}
		logger.error('Création du paquet Programme impossible', { userId, error: insertErr });
		throw insertErr;
	}

	return created.id as string;
}

/**
 * Ajoute idempotemment une carte template-based au deck Programme de l'élève.
 *
 * Pré-condition : le caller doit avoir vérifié que `template_id` est tagué
 * sur au moins un point du programme (sinon la carte n'a pas vocation à être
 * dans le Programme).
 *
 * ⚠️ `userId` doit venir de la SESSION authentifiée de l'appelant, jamais d'une
 * entrée client : la carte est écrite avec les droits du serveur.
 *
 * Le paquet est lu (ou créé) avec le client de l'ÉLÈVE : la RLS de `srs_decks`
 * et le filtre `owner_id = userId` garantissent qu'il lui appartient. La carte,
 * elle, est écrite avec le client service : depuis la migration
 * 20261003100000, aucun compte connecté ne peut insérer dans un paquet
 * `is_auto_managed` (le paquet Programme est rempli par le serveur seul).
 *
 * Idempotence : la fonction en base `srs_ensure_programme_card` (réservée au
 * serveur) pose la carte seulement si elle manque (`on conflict do nothing` sur
 * l'index UNIQUE partiel `uq_srs_cards_deck_template`, que l'upsert de l'API ne
 * sait pas viser). Une carte déjà là ne coûte plus une insertion en échec.
 */
export async function ensureProgrammeDeckCard(
	supabase: SB,
	userId: string,
	templateId: string
): Promise<void> {
	const deckId = await ensureProgrammeDeck(supabase, userId);

	// La fonction pose la carte seulement si elle manque (vrai) et ne fait rien
	// sinon (faux) : plus d'insertion en échec à chaque réponse sur un modèle déjà vu.
	const service = createServiceRoleClient();
	const { data: inserted, error: insertErr } = await service.rpc('srs_ensure_programme_card', {
		p_deck_id: deckId,
		p_template_id: templateId
	});

	if (insertErr) {
		logger.error('[programme-deck] Card insert failed:', insertErr);
		throw insertErr;
	}

	// Ni vrai ni faux : la fonction n'a pas répondu, la carte n'est peut-être pas
	// écrite (cf. docs/pratiques/rls-echecs-silencieux.md) : on le rend visible.
	if (typeof inserted !== 'boolean') {
		const message = '[programme-deck] Carte non écrite : la fonction en base n’a rien rendu';
		logger.error(message, { deckId, templateId });
		throw new Error(message);
	}
}
