/**
 * Rubrique « Nombres entiers et décimaux » de 6e : nouveau titre du modèle c178356b (Supabase local requis)
 * ============================================================================================
 *
 * Migration `20261212232023_questions_titre_modele_ecritures_6e` : « Compléter un tableau
 * d'écritures : décimal, fraction, pourcentage » devient « Écrire un nombre en décimal, en
 * fraction et en pourcentage ». Seul le titre change.
 *
 * Le modèle n'existe qu'en production. Le test fabrique une copie portant le VRAI identifiant et
 * le titre relevé en prod, puis rejoue la migration **depuis son fichier**, dans une transaction
 * annulée à la fin.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';
import { insertProdCopies } from '../helpers/database/prod-copies';

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	title: string;
	variations: unknown;
	status: string;
	node: string | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261212232023_questions_titre_modele_ecritures_6e.sql';
const ID = 'c178356b-4366-4d0e-ad9b-c286269f1ab4';
const AVANT = "Compléter un tableau d'écritures : décimal, fraction, pourcentage";
const APRES = 'Écrire un nombre en décimal, en fraction et en pourcentage';
/** Auteur fictif : la copie ne crée aucun exercice, il n'est jamais inséré. */
const AUTEUR = '00000000-0000-4000-8000-000000000000';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Pose la copie de la prod, publiée, avec le titre donné. */
async function poserCopie(pg: Client, titre: string): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: [ID],
		exerciseIds: [],
		authorId: AUTEUR,
		timestamp: '2026-01-02T03:04:05.000Z'
	});
	await pg.query(
		`update public.question_templates set title = $2, status = 'published' where id = $1`,
		[ID, titre]
	);
}

async function lireEtat(pg: Client): Promise<Etat> {
	const r = await pg.query<{
		title: string;
		variations: unknown;
		status: string;
		classification_node_id: string | null;
	}>(
		'select title, variations, status, classification_node_id from public.question_templates where id = $1',
		[ID]
	);
	const ligne = r.rows[0];
	if (!ligne) throw new Error('copie du modèle introuvable');
	return {
		title: ligne.title,
		variations: ligne.variations,
		status: ligne.status,
		node: ligne.classification_node_id
	};
}

// ============================================================================
// TESTS
// ============================================================================

describe('Modèle c178356b : nouveau titre', () => {
	let pg: Client;

	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
	});

	async function enTransaction(corps: () => Promise<void>): Promise<void> {
		await pg.query('begin');
		try {
			await corps();
		} finally {
			await pg.query('rollback');
		}
	}

	it('renomme le modèle, sans toucher à rien d’autre ; le rollback rend le titre d’avant', async () => {
		await enTransaction(async () => {
			await poserCopie(pg, AVANT);
			const avant = await lireEtat(pg);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const apres = await lireEtat(pg);
			expect(apres).toEqual({ ...avant, title: APRES });
			await pg.query(extractRollback(MIGRATION));
			expect(await lireEtat(pg)).toEqual(avant);
		});
	});

	it('déjà renommé dans l’éditeur : ne fait rien', async () => {
		await enTransaction(async () => {
			await poserCopie(pg, APRES);
			const avant = await lireEtat(pg);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			expect(await lireEtat(pg)).toEqual(avant);
		});
	});

	it('titre changé depuis le relevé : refuse, pour ne pas écraser une saisie', async () => {
		await enTransaction(async () => {
			await poserCopie(pg, 'Un autre titre saisi depuis');
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/titre inattendu/);
		});
	});

	it('le rollback refuse si le titre a changé depuis la migration', async () => {
		await enTransaction(async () => {
			await poserCopie(pg, 'Un autre titre saisi depuis');
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(/rollback refuse/);
		});
	});

	it('modèle absent (base locale, CI) : la migration passe sans rien faire', async () => {
		await enTransaction(async () => {
			await pg.query('delete from public.question_templates where id = $1', [ID]);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const r = await pg.query('select 1 from public.question_templates where id = $1', [ID]);
			expect(r.rowCount).toBe(0);
		});
	});
});
