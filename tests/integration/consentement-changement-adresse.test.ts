/**
 * Consentement parental : changer l'adresse invalide l'ancien lien
 * ================================================================
 *
 * Contre-revue de la PR 3 (2026-10-21) : l'adresse du parent d'une demande `granted` est celle
 * où part le lien « Mot de passe oublié » de l'enfant (R1). Si le prof corrige l'adresse A en B
 * sans changer de jeton, le lien déjà reçu par A accorde la demande… à l'adresse B, que
 * personne n'a confirmée. Correctif : l'ancienne demande est fermée (`closePendingConsentRequest`)
 * et une nouvelle, à jeton neuf, part à B.
 *
 * Ce que le fichier prouve, avec le client SERVICE, comme le serveur (T53, T54) :
 *   1. la demande fermée ne s'accorde plus avec son jeton (statut ou échéance :
 *      `grant_parental_consent` refuse l'un ou l'autre depuis la migration 20261222151115) ;
 *   2. la nouvelle demande est créée, et le jeton s'accorde.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import {
	closePendingConsentRequest,
	newConsentLink
} from '#lib/server/parental-consent-requests.ts';

const service = createServiceRoleClient();

// ============================================================================
// HELPERS
// ============================================================================

/** Ce que fait la page /consent/[token] (client service). */
async function accorder(token: string) {
	const { data, error } = await service.rpc('grant_parental_consent', {
		p_token: token,
		p_ip: '198.51.100.7',
		p_user_agent: 'Firefox'
	});
	if (error) throw new Error(error.message);
	return data as { success: boolean; error?: string };
}

// ============================================================================
// TESTS
// ============================================================================

describe('changer l’adresse du parent invalide l’ancien lien', () => {
	let studentId: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const eleve = await TestData.profile().withRole('student').create();
		studentId = eleve.id;
	});

	afterAll(async () => {
		await service.from('parental_consents').delete().eq('student_id', studentId);
		await cleanupAllTestData();
	});

	it('demande fermée → son jeton est refusé, rien n’est accordé', async () => {
		const lien = newConsentLink();
		// Demande créée par le serveur (client service, T53), qui la ferme aussi (T54).
		const { data: ancienne, error } = await service
			.from('parental_consents')
			.insert({
				student_id: studentId,
				parent_email: 'a.zz-adresse@example.com',
				consent_token_hash: lien.hash
			})
			.select('id')
			.single();
		expect(error).toBeNull();

		expect(await closePendingConsentRequest(service, ancienne!.id)).toBe(true);

		expect(await accorder(lien.token)).toMatchObject({
			success: false,
			error: 'TOKEN_EXPIRED'
		});
		const { data: etat } = await service
			.from('parental_consents')
			.select('status')
			.eq('id', ancienne!.id)
			.single();
		expect(etat?.status).toBe('expired');
	});

	it('la nouvelle demande, à jeton neuf, s’accorde à la nouvelle adresse', async () => {
		const lien = newConsentLink();
		// Ce que fait le serveur après la fermeture : création par le client service (T53).
		const { error } = await service.from('parental_consents').insert({
			student_id: studentId,
			parent_email: 'b.zz-adresse@example.com',
			consent_token_hash: lien.hash
		});
		expect(error).toBeNull();
		expect(await accorder(lien.token)).toMatchObject({ success: true });
	});

	it('une demande déjà accordée ne se ferme pas', async () => {
		const { data: accordee } = await service
			.from('parental_consents')
			.select('id')
			.eq('student_id', studentId)
			.eq('status', 'granted')
			.single();
		expect(await closePendingConsentRequest(service, accordee!.id)).toBe(false);
	});
});
