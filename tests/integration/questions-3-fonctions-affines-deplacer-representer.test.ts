/**
 * Chantier « series-3e-fonctions-affines » : « Représenter graphiquement une fonction affine » rangé
 * dans « Fonctions affines > expression et droite », point 3-044 (Supabase local requis)
 * =====================================================================================================
 *
 * Migration `20261215101133_questions_3_fonctions_affines_deplacer_representer` : le modèle passe de la
 * notion « Fonctions > Généralités sur les fonctions » à la sous-notion « Fonctions > Fonctions
 * affines > expression et droite » ; son tag 3-039 est remplacé par 3-044.
 *
 * Le modèle n'existe qu'en production. Le test fabrique donc l'état relevé le 2026-12-15 — une
 * copie minimale portant le VRAI identifiant, publiée, rangée et taguée 3-039 comme en prod — puis
 * rejoue la migration **depuis son fichier**, dans une transaction annulée à la fin. Les triggers
 * de garde des tags restent actifs.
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
	noeud: string | undefined;
	date: string | undefined;
	grades: string[] | undefined;
	statut: string | undefined;
	/** Codes des tags, triés. */
	tags: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261215101133_questions_3_fonctions_affines_deplacer_representer.sql';
const ID = 'b213f446-242b-4177-851a-2c50978a9f5f';
const NOTION = 'Fonctions > Généralités sur les fonctions';
const CIBLE = 'Fonctions > Fonctions affines > expression et droite';
const AUTRE = 'Fonctions > Fonctions affines';
/** Date de modification fabriquée : elle ne doit pas bouger (ranger ne modifie pas le contenu). */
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

/** Pose l'état de la prod : le modèle publié, {3}, sur la notion, tagué 3-039. */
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
		`update public.question_templates set grades = array['3'], classification_node_id = $2,
		        status = 'published'
		  where id = $1`,
		[ID, chemins.get(NOTION)]
	);
	await pg.query('delete from public.question_template_points where template_id = $1', [ID]);
	await pg.query(
		`insert into public.question_template_points (template_id, point_id)
		 select $1, p.id from public.curriculum_points p
		  where p.code = '3-039' and p.grade = '3' and p.archived_at is null`,
		[ID]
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
		   join public.curriculum_points p on p.id = q.point_id where q.template_id = $1`,
		[ID]
	);
	const ligne = q.rows[0];
	return {
		noeud: ligne ? (chemins.get(ligne.node ?? '') ?? '∅') : undefined,
		date: ligne?.updated_at.toISOString(),
		grades: ligne?.grades,
		statut: ligne?.status,
		tags: t.rows.map((r) => r.code).sort()
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('series-3e-fonctions-affines : « Représenter graphiquement une fonction affine » rangé (migration de données)', () => {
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

	it('avant : le modèle sur la notion, tagué 3-039', () => {
		expect(avant.noeud).toBe(NOTION);
		expect(avant.tags).toEqual(['3-039']);
	});

	it('le modèle passe sur la sous-notion « expression et droite »', () => {
		expect(apres.noeud).toBe(CIBLE);
	});

	it('le modèle porte EXACTEMENT le point 3-044', () => {
		expect(apres.tags).toEqual(['3-044']);
	});

	it('statut, niveaux et `updated_at` inchangés', () => {
		expect(apres.statut).toBe('published');
		expect(apres.grades).toEqual(['3']);
		expect(apres.date).toBe(AVANT);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule.noeud).toBe(NOTION);
		expect(annule.tags).toEqual(['3-039']);
		expect(annule.date).toBe(AVANT);
		expect(annule.statut).toBe('published');
		expect(annule.grades).toEqual(['3']);
	});
});

describe('series-3e-fonctions-affines : les branches d’échec de la migration', () => {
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
			expect((await lireEtat(pg)).noeud).toBeUndefined();
		});
	});

	it('un modèle déjà rangé ailleurs depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			const chemins = await cheminsActifs(pg);
			// Le trigger refuse 3-039 sur « Fonctions affines » : la garde de la migration doit voir un
			// nœud inattendu, quel qu'il soit. On déplace sans les triggers.
			await pg.query(`set local session_replication_role = replica`);
			await pg.query(
				`update public.question_templates set classification_node_id = $2 where id = $1`,
				[ID, chemins.get(AUTRE)]
			);
			await pg.query(`set local session_replication_role = origin`);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé \(statut, niveaux, nœud ou tags\) : 0 sur 1/
			);
		});
	});

	it('un tag posé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			// Le trigger des tags refuse 3-044 sur cette notion (point d'une autre notion) : la garde de
			// la migration doit voir un tag inattendu, quel qu'il soit. On pose la ligne sans les triggers.
			await pg.query(`set local session_replication_role = replica`);
			await pg.query(
				`insert into public.question_template_points (template_id, point_id)
				 select $1, p.id from public.curriculum_points p
				  where p.code = '3-044' and p.grade = '3' and p.archived_at is null`,
				[ID]
			);
			await pg.query(`set local session_replication_role = origin`);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé/
			);
		});
	});

	it('un modèle repassé en brouillon fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(`update public.question_templates set status = 'draft' where id = $1`, [ID]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/: 0 sur 1 conformes/
			);
		});
	});

	it('rollback refusé si le tag a été retiré depuis la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(`delete from public.question_template_points where template_id = $1`, [ID]);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback : nœud ou tags changés depuis la migration \(0 sur 1\)/
			);
		});
	});
});
