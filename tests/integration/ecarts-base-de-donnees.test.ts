/**
 * Preuves du registre des écarts — suppressions en cascade (base locale)
 * =====================================================================
 *
 * Écart L112 de `docs/ecarts/registre.md`, corrigé le 2026-11-28 par la
 * migration `suppressions_refusees_points_exercices` : une suppression qui
 * effaçait en silence du travail d'élève est désormais REFUSÉE. (L113, l'exercice
 * cité par une ancienne activité de séance, est parti avec la table
 * `journal_entry_activities` le 2026-12-09.) Il a ici :
 *
 *  - un **témoin** : le même geste, sur un cas permis, marche ;
 *  - ses **preuves** : la suppression refusée, les données toujours là.
 *
 * Chaque sonde tourne dans un `beforeAll` et le corps d'un test ne contient
 * qu'UNE affirmation, sur un résultat déjà lu.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';

// Constantes
// Client non typé : les lectures de contrôle portent sur des tables variées.
const service = createServiceRoleClient() as unknown as SupabaseClient;

// Variables
const nodeIds: string[] = [];
const pointIds: string[] = [];

// Functions
async function insertId(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service.from(table).insert(row).select('id').single();
	if (error) throw new Error(`${table} : ${error.message}`);
	return (data as { id: string }).id;
}

/** Nombre de lignes de `table` où `colonne` vaut `valeur` ; une lecture en échec lève. */
async function compter(table: string, colonne: string, valeur: string): Promise<number> {
	const { count, error } = await service
		.from(table)
		.select('*', { count: 'exact', head: true })
		.eq(colonne, valeur);
	if (error || count === null)
		throw new Error(`${table} : ${error?.message ?? 'compte illisible'}`);
	return count;
}

/** Un point du programme neuf, sous sa propre branche et sa propre notion. */
async function nouveauPoint(): Promise<string> {
	const tag = crypto.randomUUID().slice(0, 8);
	const branche = await insertId('classification_nodes', {
		kind: 'branch',
		name: `TEST branche ${tag}`,
		parent_id: null,
		position: 900
	});
	nodeIds.push(branche);
	const notion = await insertId('classification_nodes', {
		kind: 'notion',
		name: `TEST notion ${tag}`,
		parent_id: branche,
		position: 0
	});
	nodeIds.push(notion);
	const point = await insertId('curriculum_points', {
		code: `TST-${tag}`,
		name: `Point ${tag}`,
		kind: 'savoir_faire',
		grade: '5',
		display_order: 0,
		node_id: notion
	});
	pointIds.push(point);
	return point;
}

describe('preuves des écarts — suppressions en cascade (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
	}, 120_000);

	afterAll(async () => {
		// Enfants d'abord : ce que la preuve n'a pas pu supprimer est encore là.
		await service.from('student_point_state').delete().in('point_id', pointIds);
		await service.from('curriculum_points').delete().in('id', pointIds);
		for (const kind of ['notion', 'branch']) {
			await service.from('classification_nodes').delete().in('id', nodeIds).eq('kind', kind);
		}
		await cleanupAllTestData();
	});

	describe('suppression d’un point du programme qu’un élève a travaillé', () => {
		let pointsLibresRestants: number;
		let etatsRestants: number;

		beforeAll(async () => {
			// La suppression peut être refusée par une erreur : seules les lignes
			// relues ensuite disent ce qui s'est passé.
			const libre = await nouveauPoint();
			await service.from('curriculum_points').delete().eq('id', libre);
			pointsLibresRestants = await compter('curriculum_points', 'id', libre);

			const travaille = await nouveauPoint();
			const eleve = await TestData.profile().withRole('student').create();
			const { error } = await service
				.from('student_point_state')
				.insert({ point_id: travaille, student_id: eleve.id, total_successes: 3 });
			if (error) throw new Error(`état de l'élève : ${error.message}`);
			if ((await compter('student_point_state', 'point_id', travaille)) !== 1) {
				throw new Error('état de l’élève non écrit');
			}
			await service.from('curriculum_points').delete().eq('id', travaille);
			etatsRestants = await compter('student_point_state', 'point_id', travaille);
		});

		it('témoin : un point que personne n’a travaillé se supprime', () => {
			expect(pointsLibresRestants).toBe(0);
		});

		it('L112 : la suppression est refusée, l’acquisition de l’élève est toujours là', () => {
			expect(etatsRestants).toBe(1);
		});
	});
});
