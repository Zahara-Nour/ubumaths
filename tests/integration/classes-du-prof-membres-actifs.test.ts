/**
 * Classes du prof : seulement les élèves encore dans la classe (écart L147)
 * ============================================================================
 *
 * `get_teacher_classes_with_students` joignait `class_members` sans filtre de
 * statut : un élève qui avait quitté la classe (`status = 'archived'`) restait
 * dans les listes d'affectation des paquets de cartes et des exercices, et dans
 * le dialogue de restriction de la modération.
 *
 * Décision de David (2026-12-05) : seuls les membres actifs, y compris pour la
 * modération (un ancien élève qui n'est plus dans aucune classe n'y apparaît
 * plus).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type Client = SupabaseClient<Database>;

const service = createServiceRoleClient();

describe('get_teacher_classes_with_students — membres actifs seulement (L147)', () => {
	let classId: string;
	let videId: string;
	let actifId: string;
	let archiveId: string;
	let teacher: Client;

	beforeAll(async () => {
		await cleanupAllTestData();

		const prof = await TestData.profile().withRole('teacher').create();
		teacher = await createAuthenticatedClient(prof.email);

		classId = (await TestData.class().withName('Classe L147 avec élèves').create()).id;
		videId = (await TestData.class().withName('Classe L147 sans actif').create()).id;

		const membre = async (classe: string, statut: 'active' | 'archived') => {
			const profil = await TestData.profile().withRole('student').create();
			const { error } = await service.from('class_members').insert({
				class_id: classe,
				student_id: profil.id,
				status: statut
			});
			if (error) throw new Error(`class_members: ${error.message}`);
			return profil.id;
		};

		actifId = await membre(classId, 'active');
		archiveId = await membre(classId, 'archived');
		// Une classe dont le seul membre est parti : elle reste listée, vide.
		await membre(videId, 'archived');
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	async function eleves(classe: string): Promise<string[]> {
		const { data, error } = await teacher.rpc('get_teacher_classes_with_students', {
			p_is_test_mode: false
		});
		expect(error).toBeNull();
		const ligne = (data ?? []).find((c) => c.id === classe);
		expect(ligne, 'classe absente du résultat').toBeDefined();
		return ((ligne?.students ?? []) as { id: string }[]).map((s) => s.id);
	}

	it("l'élève qui a quitté la classe n'est plus listé", async () => {
		expect(await eleves(classId)).not.toContain(archiveId);
	});

	it('témoin : l’élève encore dans la classe est listé', async () => {
		expect(await eleves(classId)).toContain(actifId);
	});

	it('une classe sans membre actif reste listée, sans élève', async () => {
		expect(await eleves(videId)).toEqual([]);
	});
});
