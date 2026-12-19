/**
 * Notifications : le VRAI gestionnaire temps réel client (base locale requise)
 * ============================================================================
 *
 * Écart L187. `notificationsRealtimeManager` s'abonnait en postgres_changes à
 * `notifications` avec `filter: user_id=eq.<moi>`, colonne qui n'existe pas
 * (le ciblage passe par `target_type`, `target_user_ids`, …) : l'abonnement
 * n'aboutissait pas, la cloche ne se rafraîchissait jamais. Sans filtre, la RLS
 * de la table décide qui reçoit l'événement.
 *
 *   1. A (visé par `target_user_ids`) : l'INSERT déclenche `fetchUnread` chez A.
 *   2. B (connecté, abonné, non visé) : `fetchUnread` jamais appelé.
 *
 * Le store de notifications est moqué (un `fetchUnread` espion par session) ;
 * le gestionnaire Realtime, lui, est le vrai. On écrit APRÈS l'annonce
 * « Subscribed to PostgreSQL » du serveur (cf. realtime-chat-client-prive).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type ModuleNotifs = typeof import('#lib/stores/notificationsRealtime.svelte.ts');
type ModuleRealtime = typeof import('#lib/stores/supabaseRealtime.svelte.ts');

interface Session {
	client: Client;
	manager: ModuleNotifs['notificationsRealtimeManager'];
	realtime: ModuleRealtime['supabaseRealtimeManager'];
	fetchUnread: { mock: { calls: unknown[][] } };
	/** Vrai quand le serveur a annoncé `Subscribed to PostgreSQL`. */
	postgresPret: { value: boolean };
}

// ============================================================================
// CONSTANTS
// ============================================================================

vi.mock('$app/env', () => ({ browser: true, building: false, dev: true, version: '1' }));

const service = createServiceRoleClient();

const ATTENTE_MS = 4_000;
const ARMEMENT_POSTGRES_MS = 20_000;

// ============================================================================
// HELPERS
// ============================================================================

async function attendre(ms: number): Promise<void> {
	await new Promise((r) => setTimeout(r, ms));
}

async function ouvrirSession(email: string, userId: string): Promise<Session> {
	const client = await createAuthenticatedClient(email);
	vi.resetModules();
	const { notificationsRealtimeManager } =
		await import('#lib/stores/notificationsRealtime.svelte.ts');
	const { supabaseRealtimeManager } = await import('#lib/stores/supabaseRealtime.svelte.ts');
	const { notificationStore } = await import('#lib/stores/notifications.svelte.ts');

	notificationsRealtimeManager.init(client, userId);

	const postgresPret = { value: false };
	const createChannel = supabaseRealtimeManager.createChannel.bind(supabaseRealtimeManager);
	vi.spyOn(supabaseRealtimeManager, 'createChannel').mockImplementation((name, options) => {
		const channel = createChannel(name, options);
		channel.on('system', {} as never, (payload: { status?: string; message?: string }) => {
			if (payload?.status === 'ok' && payload.message?.includes('PostgreSQL')) {
				postgresPret.value = true;
			}
		});
		return channel;
	});

	// Un espion par session, posé sur le store rechargé de CETTE session : un
	// `vi.mock` à factory rendait le même espion aux deux sessions.
	const fetchUnread = vi.spyOn(notificationStore, 'fetchUnread').mockResolvedValue(undefined);

	return {
		client,
		manager: notificationsRealtimeManager,
		realtime: supabaseRealtimeManager,
		fetchUnread,
		postgresPret
	};
}

async function attendrePostgresPret(session: Session): Promise<boolean> {
	const fin = Date.now() + ARMEMENT_POSTGRES_MS;
	while (Date.now() < fin) {
		if (session.postgresPret.value) return true;
		await attendre(50);
	}
	return false;
}

async function attendreAppel(session: Session): Promise<boolean> {
	const fin = Date.now() + ATTENTE_MS;
	while (Date.now() < fin) {
		if (session.fetchUnread.mock.calls.length > 0) return true;
		await attendre(50);
	}
	return false;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Notifications : le gestionnaire temps réel client', { timeout: 120_000 }, () => {
	let a: { id: string; email: string };
	let b: { id: string; email: string };
	let sessionA: Session;
	let sessionB: Session;
	let notificationId: string | undefined;

	beforeAll(async () => {
		await cleanupAllTestData();
		a = (await TestData.profile().withRole('student').create()) as typeof a;
		b = (await TestData.profile().withRole('student').create()) as typeof b;

		sessionA = await ouvrirSession(a.email, a.id);
		sessionB = await ouvrirSession(b.email, b.id);
		await sessionA.manager.startListening();
		await sessionB.manager.startListening();
	}, 120_000);

	afterAll(async () => {
		for (const s of [sessionA, sessionB]) {
			await s?.manager.stopListening();
			await s?.realtime.disconnect();
			s?.client.realtime.disconnect();
		}
		if (notificationId) await service.from('notifications').delete().eq('id', notificationId);
		await cleanupAllTestData();
	});

	it('A, visé par la notification, déclenche fetchUnread ; B, non visé, ne reçoit rien', async () => {
		expect(
			await attendrePostgresPret(sessionA),
			'postgres_changes jamais armé pour A (abonnement refusé ?)'
		).toBe(true);
		expect(await attendrePostgresPret(sessionB), 'postgres_changes jamais armé pour B').toBe(true);
		expect(sessionA.manager.listening, 'A n’écoute pas').toBe(true);

		const { data, error } = await service
			.from('notifications')
			.insert({
				title: 'Annonce temps réel ZZ',
				message: '<p>Contenu</p>',
				type: 'info',
				target_type: 'users',
				target_user_ids: [a.id],
				is_system: true,
				system_event_type: 'test_zz',
				expires_at: new Date(Date.now() + 86_400_000).toISOString()
			} as never)
			.select('id')
			.single();
		expect(error).toBeNull();
		notificationId = (data as { id: string }).id;

		// Cas 1 : A reçoit l'événement.
		expect(await attendreAppel(sessionA), 'A n’a rien reçu : fetchUnread jamais appelé').toBe(true);

		// Cas 2 : B n'a rien reçu (A l'a eu : le délai d'attente de B est donc suffisant).
		await attendre(ATTENTE_MS);
		expect(sessionB.fetchUnread.mock.calls).toHaveLength(0);
	});
});
