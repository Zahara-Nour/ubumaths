/**
 * Carnet de liaison — rejets signalés par Brevo (écart L78, base locale)
 * ======================================================================
 *
 * `applyBrevoEvents` contre la base locale, avec le client service du TEST passé
 * explicitement (jamais celui de l'environnement, qui pourrait viser la prod) :
 *
 *  - rejet définitif → l'adresse du parent, confirmée ou en attente, passe
 *    `invalid` chez ses deux enfants ; son lien actif reste valable ; la place
 *    se libère (une autre adresse s'ajoute) ;
 *  - une adresse retirée ne bouge pas ; un autre parent non plus ;
 *  - spam → courriels arrêtés, adresse toujours confirmée ;
 *  - même événement deux fois → même résultat.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';

// Le client de l'environnement ne doit jamais servir ici.
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => {
		throw new Error('client service de l’environnement appelé pendant le test');
	}
}));

const { applyBrevoEvents } = await import('#lib/server/carnet/rejets.ts');

// Constantes
const service = createServiceRoleClient() as unknown as SupabaseClient<Database>;
const brut = service as unknown as SupabaseClient;
const PARENT = 'parent-rejete@example.test';
const AUTRE = 'autre-parent@example.test';

// Variables
let aine: string;
let cadet: string;

// Functions
async function insertId(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await brut.from(table).insert(row).select('id').single();
	if (error) throw new Error(`${table} : ${error.message}`);
	return (data as { id: string }).id;
}

async function eleve(): Promise<string> {
	return (await TestData.profile().withRole('student').create()).id;
}

async function adresse(id: string) {
	const { data, error } = await brut
		.from('parent_contacts')
		.select('status, emails_stopped_at')
		.eq('id', id)
		.single();
	if (error) throw new Error(error.message);
	return data as { status: string; emails_stopped_at: string | null };
}

// Tests
describe('carnet de liaison — rejets de Brevo (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		aine = await eleve();
		cadet = await eleve();
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('rejet définitif : « invalid » chez les deux enfants, lien gardé, place libérée', async () => {
		const confirmee = await insertId('parent_contacts', {
			student_id: aine,
			email: PARENT,
			status: 'confirmed',
			confirmed_at: new Date().toISOString(),
			source: 'teacher'
		});
		const enAttente = await insertId('parent_contacts', {
			student_id: cadet,
			email: PARENT,
			status: 'pending',
			source: 'teacher'
		});
		const autre = await insertId('parent_contacts', {
			student_id: aine,
			email: AUTRE,
			status: 'confirmed',
			confirmed_at: new Date().toISOString(),
			source: 'teacher'
		});
		const lien = await insertId('parent_carnet_links', {
			contact_id: confirmee,
			token_hash: 'a'.repeat(64),
			expires_at: new Date(Date.now() + 30 * 86_400_000).toISOString()
		});

		// Brevo écrit l'adresse comme il l'a reçue : majuscules comprises.
		const report = await applyBrevoEvents(
			{ event: 'hard_bounce', email: 'Parent-Rejete@Example.test' },
			service
		);

		expect(report).toEqual({ invalid: 2, stopped: 0 });
		expect((await adresse(confirmee)).status).toBe('invalid');
		expect((await adresse(enAttente)).status).toBe('invalid');
		expect((await adresse(autre)).status).toBe('confirmed');
		const { data: lienApres } = await brut
			.from('parent_carnet_links')
			.select('revoked_at')
			.eq('id', lien)
			.single();
		expect((lienApres as { revoked_at: string | null }).revoked_at).toBeNull();

		// Deux adresses actives au plus (A3) : la place rejetée est libre.
		await insertId('parent_contacts', {
			student_id: aine,
			email: 'nouvelle-adresse@example.test',
			status: 'pending',
			source: 'teacher'
		});

		// Même événement une seconde fois : rien de plus.
		const encore = await applyBrevoEvents({ event: 'hard_bounce', email: PARENT }, service);
		expect(encore).toEqual({ invalid: 0, stopped: 0 });
	});

	it('une adresse retirée par le professeur ne bouge pas', async () => {
		const eleveSeul = await eleve();
		const retiree = await insertId('parent_contacts', {
			student_id: eleveSeul,
			email: 'retiree@example.test',
			status: 'pending',
			source: 'teacher'
		});
		// Retirée : adresse effacée, empreinte gardée (elle reste cherchable).
		const { error } = await brut
			.from('parent_contacts')
			.update({ status: 'removed', email: null })
			.eq('id', retiree);
		if (error) throw new Error(error.message);
		await applyBrevoEvents({ event: 'hard_bounce', email: 'retiree@example.test' }, service);
		expect((await adresse(retiree)).status).toBe('removed');
	});

	it('spam : courriels arrêtés, adresse toujours confirmée', async () => {
		const eleveSeul = await eleve();
		const id = await insertId('parent_contacts', {
			student_id: eleveSeul,
			email: 'spam@example.test',
			status: 'confirmed',
			confirmed_at: new Date().toISOString(),
			source: 'teacher'
		});
		const report = await applyBrevoEvents({ event: 'spam', email: 'spam@example.test' }, service);
		expect(report).toEqual({ invalid: 0, stopped: 1 });
		const apres = await adresse(id);
		expect(apres.status).toBe('confirmed');
		expect(apres.emails_stopped_at).not.toBeNull();
	});
});
