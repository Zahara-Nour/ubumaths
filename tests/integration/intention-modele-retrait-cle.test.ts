/**
 * Chantier « intention-modele » : retrait de la clé `courseQuestion` (Supabase local requis)
 * =======================================================================================
 *
 * Migration `20261217094931_intention_modele_retrait_course_question` (ADR 0057, Q1 a). Le test
 * pose des modèles fictifs, rejoue la migration **depuis son fichier** dans une transaction annulée
 * à la fin, puis son rollback extrait de l'en-tête.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// TYPES
// ============================================================================

interface Cas {
	nom: string;
	id: string;
	type?: string;
	options: Record<string, unknown> | null;
	/** Options attendues après la migration */
	apres: Record<string, unknown> | null;
	/** Options attendues après le rollback */
	annule: Record<string, unknown> | null;
}

interface Ligne {
	options: Record<string, unknown> | null;
	updated_at: Date;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261217094931_intention_modele_retrait_course_question.sql';
/** Date de modification fabriquée : elle ne doit pas bouger. */
const AVANT = '2026-01-02T03:04:05.000Z';
const CALCULATRICE = { preset: 'college' };

const CAS: Cas[] = [
	{
		nom: 'cours marqué : la clé part, intention et autres options restent',
		id: '00000000-0057-4000-8000-000000000101',
		options: { courseQuestion: true, intent: 'course', calculator: CALCULATRICE },
		apres: { intent: 'course', calculator: CALCULATRICE },
		annule: { courseQuestion: true, intent: 'course', calculator: CALCULATRICE }
	},
	{
		nom: 'carte de cours marquée : la clé part, courseCard reste',
		id: '00000000-0057-4000-8000-000000000102',
		type: 'course_card',
		options: { courseCard: true, courseQuestion: true, intent: 'course' },
		apres: { courseCard: true, intent: 'course' },
		annule: { courseCard: true, courseQuestion: true, intent: 'course' }
	},
	{
		nom: 'méthode marquée : la clé part (le rollback ne la remet pas)',
		id: '00000000-0057-4000-8000-000000000103',
		options: { courseQuestion: true, intent: 'method' },
		apres: { intent: 'method' },
		annule: { intent: 'method' }
	},
	{
		nom: 'algorithme marqué (arbitré par David) : la clé part',
		id: '00000000-0057-4000-8000-000000000104',
		options: { courseQuestion: true, intent: 'algorithm' },
		apres: { intent: 'algorithm' },
		annule: { intent: 'algorithm' }
	},
	{
		nom: 'cours non marqué (créé depuis la PR 1) : inchangé, le rollback le marque',
		id: '00000000-0057-4000-8000-000000000105',
		options: { intent: 'course' },
		apres: { intent: 'course' },
		annule: { intent: 'course', courseQuestion: true }
	},
	{
		nom: 'application sans options : inchangée',
		id: '00000000-0057-4000-8000-000000000106',
		options: null,
		apres: null,
		annule: null
	},
	{
		nom: 'application avec options sans la clé : inchangée',
		id: '00000000-0057-4000-8000-000000000107',
		options: { orderIndependent: true },
		apres: { orderIndependent: true },
		annule: { orderIndependent: true }
	}
];

const ids = CAS.map((c) => c.id);

// ============================================================================
// FONCTIONS
// ============================================================================

async function poserModeles(pg: Client): Promise<void> {
	await pg.query('delete from public.question_templates where id = any($1::uuid[])', [ids]);
	for (const c of CAS) {
		await pg.query(
			`insert into public.question_templates (id, type, grades, level, variations, status, title, options, created_at, updated_at)
			 values ($1, $2, array['2'], 1, $3::jsonb, 'published', 'Modèle fictif', $4::jsonb, $5, $5)`,
			[
				c.id,
				c.type ?? 'numerical_exact',
				JSON.stringify([{ statement: 'Énoncé fictif' }]),
				c.options ? JSON.stringify(c.options) : null,
				AVANT
			]
		);
	}
}

async function lire(pg: Client): Promise<Map<string, Ligne>> {
	const r = await pg.query<Ligne & { id: string }>(
		'select id, options, updated_at from public.question_templates where id = any($1::uuid[])',
		[ids]
	);
	return new Map(r.rows.map((l) => [l.id, l]));
}

// ============================================================================
// TESTS
// ============================================================================

describe('retrait de options.courseQuestion (migration de données)', () => {
	let pg: Client;
	let apres: Map<string, Ligne>;
	let rejoue: Map<string, Ligne>;
	let annule: Map<string, Ligne>;

	beforeAll(async () => {
		await cleanupAllTestData();
		pg = await getPostgresClient();
		await pg.query('begin');
		await poserModeles(pg);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		apres = await lire(pg);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		rejoue = await lire(pg);
		await pg.query(extractRollback(MIGRATION));
		annule = await lire(pg);
	}, 60_000);

	afterAll(async () => {
		await pg.query('rollback');
		await cleanupAllTestData();
	});

	it.each(CAS)('$nom', (c) => {
		expect(apres.get(c.id)?.options).toEqual(c.apres);
	});

	it('ne touche pas la date de modification', () => {
		for (const id of ids) {
			expect(apres.get(id)?.updated_at.toISOString()).toBe(AVANT);
		}
	});

	it('rejouée, ne change rien', () => {
		expect([...rejoue.entries()].map(([id, l]) => [id, l.options])).toEqual(
			[...apres.entries()].map(([id, l]) => [id, l.options])
		);
	});

	it.each(CAS)('rollback — $nom', (c) => {
		expect(annule.get(c.id)?.options).toEqual(c.annule);
		expect(annule.get(c.id)?.updated_at.toISOString()).toBe(AVANT);
	});
});
