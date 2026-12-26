/**
 * Chantier « series-1spe-second-degre » : le vrai ou faux du second degré reçoit le point 1SPE-244
 * (Supabase local requis)
 * =====================================================================================================
 *
 * Migration `20261212225432_questions_1spe_tag_244_vrai_faux_second_degre` : le modèle publié
 * f8ccc8b6, rangé sous « Fonctions > Second degré » et sans point, reçoit 1SPE-244 (même nœud).
 *
 * Le modèle n'existe qu'en production. Le test fabrique l'état relevé le 2026-12-12 — une copie
 * minimale portant le VRAI identifiant, publiée, rangée, sans tag — puis rejoue la migration
 * **depuis son fichier**, dans une transaction annulée à la fin. Les triggers des tags restent actifs.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';
import { readNodePaths } from '../helpers/database/classification-paths';
import { insertProdCopies } from '../helpers/database/prod-copies';

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	present: boolean;
	noeud: string;
	date: string;
	statut: string;
	grades: string[];
	/** Codes triés */
	tags: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261212225432_questions_1spe_tag_244_vrai_faux_second_degre.sql';
const ID = 'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709';
const SECOND_DEGRE = 'Fonctions > Second degré';
const PARABOLE = 'Fonctions > Second degré > parabole';
/** Date de modification fabriquée : elle ne doit pas bouger (un tag ne modifie pas le contenu). */
const AVANT = '2026-01-02T03:04:05.000Z';

// ============================================================================
// FONCTIONS
// ============================================================================

async function cheminsActifs(pg: Client): Promise<Map<string, string>> {
	const parChemin = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) {
		if (!node.archived) parChemin.set(node.path, id);
	}
	return parChemin;
}

/** Pose l'état de la prod : le modèle publié, {1_SPE}, sous Second degré, sans tag. */
async function poserEtatProd(pg: Client, auteur: string): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: [ID],
		exerciseIds: [],
		authorId: auteur,
		timestamp: AVANT
	});
	const chemins = await cheminsActifs(pg);
	await pg.query(
		'alter table public.question_templates disable trigger update_question_templates_updated_at'
	);
	await pg.query(
		`update public.question_templates set grades = array['1_SPE'], classification_node_id = $2,
		        status = 'published'
		  where id = $1`,
		[ID, chemins.get(SECOND_DEGRE)]
	);
	await pg.query(
		'alter table public.question_templates enable trigger update_question_templates_updated_at'
	);
}

async function lireEtat(pg: Client): Promise<Etat> {
	const chemins = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) chemins.set(id, node.path);
	const q = await pg.query<{
		node: string | null;
		updated_at: Date;
		grades: string[];
		status: string;
	}>(
		`select classification_node_id as node, updated_at, grades::text[] as grades, status
		   from public.question_templates where id = $1`,
		[ID]
	);
	const t = await pg.query<{ code: string }>(
		`select p.code from public.question_template_points q
		   join public.curriculum_points p on p.id = q.point_id where q.template_id = $1 order by p.code`,
		[ID]
	);
	const r = q.rows[0];
	return {
		present: r !== undefined,
		noeud: r ? (chemins.get(r.node ?? '') ?? '∅') : '∅',
		date: r ? r.updated_at.toISOString() : '',
		statut: r?.status ?? '',
		grades: r?.grades ?? [],
		tags: t.rows.map((x) => x.code)
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('series-1spe-second-degre : 1SPE-244 sur le vrai ou faux (migration de données)', () => {
	let pg: Client;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		pg = await getPostgresClient();

		await pg.query('begin');
		await poserEtatProd(pg, prof.id);
		avant = await lireEtat(pg);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		apres = await lireEtat(pg);
		await pg.query(extractRollback(MIGRATION));
		annule = await lireEtat(pg);
	}, 60_000);

	afterAll(async () => {
		await pg.query('rollback');
		await cleanupAllTestData();
	});

	it('avant : le modèle sous Second degré, sans point', () => {
		expect(avant.noeud).toBe(SECOND_DEGRE);
		expect(avant.tags).toEqual([]);
	});

	it('après : il porte EXACTEMENT 1SPE-244, sur le même nœud', () => {
		expect(apres.tags).toEqual(['1SPE-244']);
		expect(apres.noeud).toBe(SECOND_DEGRE);
	});

	it('statut, niveaux et `updated_at` inchangés', () => {
		expect(apres.statut).toBe('published');
		expect(apres.grades).toEqual(['1_SPE']);
		expect(apres.date).toBe(AVANT);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule.tags).toEqual([]);
		expect(annule.noeud).toBe(SECOND_DEGRE);
		expect(annule.date).toBe(AVANT);
	});
});

describe('series-1spe-second-degre : les branches d’échec de la migration', () => {
	let pg: Client;
	let auteur: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		auteur = (await TestData.profile().withRole('teacher').create()).id;
		pg = await getPostgresClient();
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
		await cleanupAllTestData();
	});

	async function enTransaction(corps: () => Promise<void>): Promise<void> {
		await pg.query('begin');
		try {
			await corps();
		} finally {
			await pg.query('rollback');
		}
	}

	it('base sans le modèle (CI) : la migration passe et ne touche rien', async () => {
		await enTransaction(async () => {
			await pg.query('delete from public.question_templates where id = $1', [ID]);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const etat = await lireEtat(pg);
			expect(etat.present).toBe(false);
			expect(etat.tags).toEqual([]);
		});
	});

	it('un modèle déjà tagué depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`insert into public.question_template_points (template_id, point_id)
				 select $1, p.id from public.curriculum_points p
				  where p.code = '1SPE-244' and p.grade = '1_SPE' and p.archived_at is null`,
				[ID]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle f8ccc8b6 changé depuis le relevé/
			);
		});
	});

	it('un modèle déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			const chemins = await cheminsActifs(pg);
			await pg.query(
				`update public.question_templates set classification_node_id = $2 where id = $1`,
				[ID, chemins.get(PARABOLE)]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle f8ccc8b6 changé depuis le relevé/
			);
		});
	});

	it('un modèle repassé en brouillon fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(`update public.question_templates set status = 'draft' where id = $1`, [ID]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle f8ccc8b6 changé depuis le relevé/
			);
		});
	});

	it('rollback refusé si les tags ont changé depuis la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(`delete from public.question_template_points where template_id = $1`, [ID]);
			await pg.query(
				`insert into public.question_template_points (template_id, point_id)
				 select $1, p.id from public.curriculum_points p
				  where p.code = '1SPE-253' and p.grade = '1_SPE' and p.archived_at is null`,
				[ID]
			);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback : tags changés depuis la migration/
			);
		});
	});
});
