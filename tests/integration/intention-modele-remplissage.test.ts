/**
 * Chantier « intention-modele » : remplissage de `options.intent` (Supabase local requis)
 * ======================================================================================
 *
 * Migration `20261216182641_intention_modele_remplissage` (ADR 0057, décision 5). Le test pose un
 * modèle fictif par étape de la règle, plus des copies des modèles arbitrés par David (vrais
 * identifiants de la prod), rejoue la migration **depuis son fichier** dans une transaction annulée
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
	title: string;
	type?: string;
	options?: Record<string, unknown>;
	/** Bloc de programme dans la variation */
	programme?: boolean;
	point?: 'demonstration' | 'algorithme';
	/** Intention attendue après la migration (null = application, aucune clé) */
	attendu: string | null;
	/** Créé après la PR 1 : le rollback ne touche pas son intention */
	recent?: boolean;
}

interface Ligne {
	options: Record<string, unknown> | null;
	updated_at: Date;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261216182641_intention_modele_remplissage.sql';
/** Date de création et de modification fabriquée, avant la PR 1 : elle ne doit pas bouger. */
const AVANT = '2026-01-02T03:04:05.000Z';
const APRES_PR1 = '2026-12-16T15:00:00.000Z';
const COURS = { courseQuestion: true };

const CAS: Cas[] = [
	// Modèles arbitrés par David (vrais identifiants de la prod)
	{
		nom: 'Balayage (arbitré) : cours + point algorithme sans programme → algorithme',
		id: 'ee0bb30c-5d44-4edb-9c64-6244751b0976',
		title: "Balayage : la condition d'arrêt de la boucle",
		options: COURS,
		point: 'algorithme',
		attendu: 'algorithm'
	},
	{
		nom: 'Scratch, deux dés (arbitré) → algorithme',
		id: '2e131398-4d34-41a0-862c-b189b94c6e1d',
		title: 'Scratch : compléter une simulation de deux dés',
		options: COURS,
		point: 'algorithme',
		attendu: 'algorithm'
	},
	{
		nom: 'Scratch, que simule (arbitré) → algorithme',
		id: '9f4ddef8-eac7-4aba-8789-0365acb0c435',
		title: 'Scratch : que simule ce programme ?',
		options: COURS,
		point: 'algorithme',
		attendu: 'algorithm'
	},
	{
		nom: 'carte de cours + point démonstration (croissances comparées) → cours',
		id: '6c0ffedf-ff8f-4d13-8027-a17f60373ddf',
		title: "Cours : croissances comparées de l'exponentielle et des puissances",
		type: 'course_card',
		options: COURS,
		point: 'demonstration',
		attendu: 'course'
	},
	// Une étape de la règle chacun (identifiants fictifs)
	{
		nom: 'titre « Méthode : » marqué cours → méthode',
		id: '00000000-0057-4000-8000-000000000001',
		title: 'Méthode : résoudre une équation fictive',
		options: COURS,
		attendu: 'method'
	},
	{
		nom: 'titre « Méthode : » + point algorithme → méthode',
		id: '00000000-0057-4000-8000-000000000002',
		title: 'Méthode : trouver un seuil fictif',
		point: 'algorithme',
		attendu: 'method'
	},
	{
		nom: 'carte de cours sans marqueur → cours',
		id: '00000000-0057-4000-8000-000000000003',
		title: 'Cours : une définition fictive',
		type: 'course_card',
		attendu: 'course'
	},
	{
		nom: 'carte de cours titrée « Méthode : » → méthode',
		id: '00000000-0057-4000-8000-000000000004',
		title: 'Méthode : une carte fictive',
		type: 'course_card',
		attendu: 'method'
	},
	{
		nom: 'point démonstration, marqué cours → démonstration',
		id: '00000000-0057-4000-8000-000000000005',
		title: 'Démontrer une somme fictive',
		options: COURS,
		point: 'demonstration',
		attendu: 'proof'
	},
	{
		nom: 'cours + point algorithme AVEC programme → algorithme',
		id: '00000000-0057-4000-8000-000000000006',
		title: 'Compléter un programme fictif',
		options: COURS,
		programme: true,
		point: 'algorithme',
		attendu: 'algorithm'
	},
	{
		nom: 'point algorithme sans marqueur ni programme → algorithme',
		id: '00000000-0057-4000-8000-000000000007',
		title: "Un exemple d'algorithme fictif",
		point: 'algorithme',
		attendu: 'algorithm'
	},
	{
		nom: 'marqueur de cours seul → cours',
		id: '00000000-0057-4000-8000-000000000008',
		title: 'Une propriété fictive',
		options: COURS,
		attendu: 'course'
	},
	{
		nom: 'titre « Cours : » sans marqueur → cours',
		id: '00000000-0057-4000-8000-000000000009',
		title: 'Cours : une formule fictive',
		attendu: 'course'
	},
	{
		nom: 'aucun signe → application, aucune clé',
		id: '00000000-0057-4000-8000-00000000000a',
		title: 'Calculer une somme fictive',
		options: { orderIndependent: true },
		attendu: null
	},
	{
		nom: 'intention déjà posée : jamais écrasée',
		id: '00000000-0057-4000-8000-00000000000b',
		title: 'Méthode : déjà rangée',
		options: { intent: 'algorithm' },
		attendu: 'algorithm',
		recent: true
	}
];

const ids = CAS.map((c) => c.id);

// ============================================================================
// FONCTIONS
// ============================================================================

async function pointDeType(pg: Client, kind: string): Promise<string> {
	const r = await pg.query<{ id: string }>(
		'select id from public.curriculum_points where kind = $1 order by id limit 1',
		[kind]
	);
	if (!r.rows[0]) throw new Error(`aucun point de type ${kind} en base de test`);
	return r.rows[0].id;
}

async function poserModeles(pg: Client): Promise<void> {
	const points = {
		demonstration: await pointDeType(pg, 'demonstration'),
		algorithme: await pointDeType(pg, 'algorithme')
	};
	await pg.query('delete from public.question_templates where id = any($1::uuid[])', [ids]);
	for (const c of CAS) {
		const variation = c.programme
			? { statement: 'Compléter :\n```python\nfor i in range(3):\n    pass\n```' }
			: { statement: 'Énoncé fictif' };
		const date = c.recent ? APRES_PR1 : AVANT;
		await pg.query(
			`insert into public.question_templates (id, type, grades, level, variations, status, title, options, created_at, updated_at)
			 values ($1, $2, array['2'], 1, $3::jsonb, 'published', $4, $5::jsonb, $6, $6)`,
			[
				c.id,
				c.type ?? 'numerical_exact',
				JSON.stringify([variation]),
				c.title,
				c.options ? JSON.stringify(c.options) : null,
				date
			]
		);
	}
	// Les gardes des tags (point sur le nœud du modèle) ne concernent pas ce test
	await pg.query('alter table public.question_template_points disable trigger user');
	for (const c of CAS) {
		if (!c.point) continue;
		await pg.query(
			'insert into public.question_template_points (template_id, point_id) values ($1, $2)',
			[c.id, points[c.point]]
		);
	}
	await pg.query('alter table public.question_template_points enable trigger user');
}

async function lire(pg: Client): Promise<Map<string, Ligne>> {
	const r = await pg.query<Ligne & { id: string }>(
		'select id, options, updated_at from public.question_templates where id = any($1::uuid[])',
		[ids]
	);
	return new Map(r.rows.map((l) => [l.id, l]));
}

function intention(ligne: Ligne | undefined): unknown {
	return ligne?.options && 'intent' in ligne.options ? ligne.options.intent : null;
}

// ============================================================================
// TESTS
// ============================================================================

describe('remplissage de options.intent (migration de données)', () => {
	let pg: Client;
	let avant: Map<string, Ligne>;
	let apres: Map<string, Ligne>;
	let rejoue: Map<string, Ligne>;
	let annule: Map<string, Ligne>;

	beforeAll(async () => {
		await cleanupAllTestData();
		pg = await getPostgresClient();
		await pg.query('begin');
		await poserModeles(pg);
		avant = await lire(pg);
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
		expect(intention(apres.get(c.id))).toBe(c.attendu);
	});

	it('garde courseQuestion et les autres options', () => {
		for (const c of CAS) {
			const { intent: _intent, ...reste } = apres.get(c.id)?.options ?? {};
			const { intent: _avant, ...resteAvant } = avant.get(c.id)?.options ?? {};
			expect(reste).toEqual(resteAvant);
		}
	});

	it('ne touche pas la date de modification', () => {
		for (const id of ids) {
			expect(apres.get(id)?.updated_at.toISOString()).toBe(avant.get(id)?.updated_at.toISOString());
		}
	});

	it('rejouée, ne change rien', () => {
		expect([...rejoue.entries()].map(([id, l]) => [id, l.options])).toEqual(
			[...apres.entries()].map(([id, l]) => [id, l.options])
		);
	});

	it('le rollback rend les options d’avant, sans toucher un modèle créé depuis la PR 1', () => {
		for (const id of ids) {
			// `options` nul avant redevient `{}` : les lecteurs les confondent
			expect(annule.get(id)?.options ?? {}).toEqual(avant.get(id)?.options ?? {});
			expect(annule.get(id)?.updated_at.toISOString()).toBe(
				avant.get(id)?.updated_at.toISOString()
			);
		}
	});
});
