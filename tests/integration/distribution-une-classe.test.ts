/**
 * Une distribution de fiche vise UNE classe, ou des élèves choisis, jamais les deux
 * (ADR 0054, points 4 et 5 ; nécessite une base locale)
 * ================================================================================
 *
 * Le formulaire crée une distribution par classe cochée ; la base refuse le reste, pour qu'aucun
 * chemin (API, publication de chapitre, script) ne recrée une distribution à deux classes ou à une
 * classe plus des élèves.
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient } from '@supabase/supabase-js';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';

const service = createServiceRoleClient();

/** Erreur levée par la base quand une distribution mêle une classe et des élèves choisis */
const CODE_CLASSE_OU_ELEVES = 'DG001';
/** Doublon de la clé unique (une classe par distribution) */
const CODE_UNIQUE = '23505';

async function nouvelleDistribution(worksheetId: string, profId: string): Promise<string> {
	const { data, error } = await service
		.from('worksheet_assignments')
		// Version et déclinaison : posées par la base (fiche à une version, déclinaison principale)
		.insert({ worksheet_id: worksheetId, status: 'active', created_by: profId } as never)
		.select('id')
		.single();
	if (error || !data) throw new Error(`distribution : ${error?.message}`);
	return data.id;
}

describe('une distribution de fiche : une classe ou des élèves choisis', () => {
	let profId: string;
	let worksheetId: string;
	let classeA: string;
	let classeB: string;
	let eleve: string;
	let eleveEmail: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		profId = prof.id;
		classeA = (await TestData.class().withName('4e A une classe ZZ').create()).id;
		classeB = (await TestData.class().withName('4e B une classe ZZ').create()).id;
		const profilEleve = await TestData.profile().withRole('student').create();
		eleve = profilEleve.id;
		eleveEmail = profilEleve.email;

		const { data, error } = await service
			.from('worksheets')
			.insert({
				title: 'Fiche une classe',
				type: 'worksheet',
				status: 'published',
				created_by: profId
			})
			.select('id')
			.single();
		if (error || !data) throw new Error(`fiche : ${error?.message}`);
		worksheetId = data.id;
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('une classe : acceptée', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		const { error } = await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		expect(error).toBeNull();
	});

	it('des élèves choisis seuls : acceptés', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		const { error } = await service
			.from('worksheet_assignment_students')
			.insert({ assignment_id: id, student_id: eleve });
		expect(error).toBeNull();
	});

	it('deux classes sur une distribution : refusé', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		const { error } = await service.from('worksheet_assignment_classes').insert([
			{ assignment_id: id, class_id: classeA },
			{ assignment_id: id, class_id: classeB }
		]);
		expect(error?.code).toBe(CODE_UNIQUE);
	});

	it('une seconde classe ajoutée après coup : refusé', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		const { error } = await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeB });
		expect(error?.code).toBe(CODE_UNIQUE);
	});

	it('une classe, puis un élève choisi : refusé', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		const { error } = await service
			.from('worksheet_assignment_students')
			.insert({ assignment_id: id, student_id: eleve });
		expect(error?.code).toBe(CODE_CLASSE_OU_ELEVES);
	});

	it('un élève choisi, puis une classe : refusé', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		await service
			.from('worksheet_assignment_students')
			.insert({ assignment_id: id, student_id: eleve });
		const { error } = await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		expect(error?.code).toBe(CODE_CLASSE_OU_ELEVES);
	});

	it('changer de classe (retirer puis ajouter) : accepté', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		const { data: retirees, error: retraitError } = await service
			.from('worksheet_assignment_classes')
			.delete()
			.eq('assignment_id', id)
			.select('id');
		expect(retraitError).toBeNull();
		expect(retirees).toHaveLength(1);
		const { error } = await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeB });
		expect(error).toBeNull();
	});

	it('passer des élèves choisis à une classe (retirer puis ajouter) : accepté', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		await service
			.from('worksheet_assignment_students')
			.insert({ assignment_id: id, student_id: eleve });
		const { data: retires } = await service
			.from('worksheet_assignment_students')
			.delete()
			.eq('assignment_id', id)
			.select('id');
		expect(retires).toHaveLength(1);
		const { error } = await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		expect(error).toBeNull();
	});

	it('un élève qui s’inscrit lui-même : refusé par la RLS, sans rien apprendre (pas DG001)', async () => {
		const id = await nouvelleDistribution(worksheetId, profId);
		await service
			.from('worksheet_assignment_classes')
			.insert({ assignment_id: id, class_id: classeA });
		const client = createClient(
			process.env.SUPABASE_TEST_URL || 'http://localhost:54321',
			process.env.SUPABASE_TEST_ANON_KEY ||
				'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0',
			{ auth: { persistSession: false, autoRefreshToken: false } }
		);
		const { error: connexion } = await client.auth.signInWithPassword({
			email: eleveEmail,
			password: DEFAULT_TEST_PASSWORD
		});
		expect(connexion).toBeNull();
		const { error } = await client
			.from('worksheet_assignment_students')
			.insert({ assignment_id: id, student_id: eleve });
		expect(error).not.toBeNull();
		expect(error?.code).not.toBe(CODE_CLASSE_OU_ELEVES);
	});
});
