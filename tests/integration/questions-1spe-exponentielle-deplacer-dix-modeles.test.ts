/**
 * Chantier « series-1spe-exponentielle » : dix modèles publiés passent de la Dérivation à la
 * Fonction exponentielle (Supabase local requis)
 * =====================================================================================================
 *
 * Migration `20261212144314_questions_1spe_exponentielle_deplacer_dix_modeles` : 8 modèles passent
 * sous « Fonction exponentielle > dérivée » (point 1SPE-295), 2 sous « Fonction exponentielle >
 * courbe » (point 1SPE-406) ; leur ancien point de la Dérivation est retiré.
 *
 * Les modèles n'existent qu'en production. Le test fabrique donc l'état relevé le 2026-12-12 — des
 * copies minimales portant les VRAIS identifiants, publiées, rangées et taguées comme en prod —
 * puis rejoue la migration **depuis son fichier**, dans une transaction annulée à la fin. Les
 * triggers de garde des tags restent actifs.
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

interface Modele {
	id: string;
	noeudAvant: string;
	noeudApres: string;
	tagAvant: string;
	tagApres: string;
}

interface Etat {
	noeuds: Map<string, string>;
	dates: Map<string, string>;
	grades: Map<string, string[]>;
	statuts: Map<string, string>;
	/** Tags par modèle, codes triés. */
	tags: Map<string, string[]>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261212144314_questions_1spe_exponentielle_deplacer_dix_modeles.sql';
const OPERATIONS = 'Fonctions > Dérivation > opérations sur les dérivées';
const VARIATIONS = 'Fonctions > Dérivation > variations et extremums';
const TANGENTE = 'Fonctions > Dérivation > tangente';
const DERIVEE = 'Fonctions > Fonction exponentielle > dérivée';
const COURBE = 'Fonctions > Fonction exponentielle > courbe';

function modele(id: string, noeudAvant: string, tagAvant: string, versCourbe = false): Modele {
	return {
		id,
		noeudAvant,
		noeudApres: versCourbe ? COURBE : DERIVEE,
		tagAvant,
		tagApres: versCourbe ? '1SPE-406' : '1SPE-295'
	};
}

const LOT: Modele[] = [
	modele('2f0add65-4ac6-4f63-87a6-fc8ba0e6bce6', OPERATIONS, '1SPE-394'),
	modele('496f958d-4733-45a2-be3c-243dc9f7dd66', OPERATIONS, '1SPE-274'),
	modele('4c5c5839-73e4-4966-b40d-9ff2f77be5ce', OPERATIONS, '1SPE-396'),
	modele('cffdd283-49ee-4292-b8ca-b6096b8b1ae2', OPERATIONS, '1SPE-274'),
	modele('9a04eb9f-18f7-413e-97b7-7ce41a899747', VARIATIONS, '1SPE-281'),
	modele('a86fc757-1639-4b22-84bd-af5abcf2b9e0', VARIATIONS, '1SPE-401'),
	modele('c7b5130d-15f7-4b80-b678-34c3c13dff40', VARIATIONS, '1SPE-283'),
	modele('f61ddbbb-d952-4b9b-9f1e-28335a508b32', VARIATIONS, '1SPE-283'),
	modele('15d3aaa0-5eef-4c08-a38c-5b5c8d5ed6e1', TANGENTE, '1SPE-272', true),
	modele('9765d776-cc70-4472-95e9-1c0d05396584', TANGENTE, '1SPE-272', true)
];
const ids = LOT.map((m) => m.id);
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

/** Pose l'état de la prod : les modèles publiés, {1_SPE}, rangés et tagués comme au relevé. */
async function poserEtatProd(pg: Client, auteur: string, lot: Modele[] = LOT): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: lot.map((m) => m.id),
		exerciseIds: [],
		authorId: auteur,
		timestamp: AVANT
	});
	const chemins = await cheminsActifs(pg);
	await pg.query(
		'alter table public.question_templates disable trigger update_question_templates_updated_at'
	);
	for (const m of lot) {
		await pg.query(
			`update public.question_templates set grades = array['1_SPE'], classification_node_id = $2,
			        status = 'published'
			  where id = $1`,
			[m.id, chemins.get(m.noeudAvant)]
		);
		await pg.query(
			`insert into public.question_template_points (template_id, point_id)
			 select $1, p.id from public.curriculum_points p
			  where p.code = $2 and p.grade = '1_SPE' and p.archived_at is null`,
			[m.id, m.tagAvant]
		);
	}
	await pg.query(
		'alter table public.question_templates enable trigger update_question_templates_updated_at'
	);
}

async function lireEtat(pg: Client): Promise<Etat> {
	const chemins = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) chemins.set(id, node.path);
	const q = await pg.query<{
		id: string;
		node: string | null;
		updated_at: Date;
		grades: string[];
		status: string;
	}>(
		`select id, classification_node_id as node, updated_at, grades::text[] as grades, status
		   from public.question_templates where id = any($1::uuid[])`,
		[ids]
	);
	const t = await pg.query<{ template_id: string; code: string }>(
		`select q.template_id, p.code from public.question_template_points q
		   join public.curriculum_points p on p.id = q.point_id where q.template_id = any($1::uuid[])`,
		[ids]
	);
	const tags = new Map<string, string[]>();
	for (const r of t.rows) tags.set(r.template_id, [...(tags.get(r.template_id) ?? []), r.code]);
	for (const codes of tags.values()) codes.sort();
	return {
		noeuds: new Map(q.rows.map((r) => [r.id, chemins.get(r.node ?? '') ?? '∅'])),
		dates: new Map(q.rows.map((r) => [r.id, r.updated_at.toISOString()])),
		grades: new Map(q.rows.map((r) => [r.id, r.grades])),
		statuts: new Map(q.rows.map((r) => [r.id, r.status])),
		tags
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('series-1spe-exponentielle : dix modèles déplacés (migration de données)', () => {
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

	it('avant : les dix modèles dans la Dérivation, avec leur ancien point', () => {
		expect(LOT.map((m) => avant.noeuds.get(m.id))).toEqual(LOT.map((m) => m.noeudAvant));
		expect(LOT.map((m) => avant.tags.get(m.id))).toEqual(LOT.map((m) => [m.tagAvant]));
	});

	it('chaque modèle passe sur son nœud de la Fonction exponentielle', () => {
		expect(LOT.map((m) => apres.noeuds.get(m.id))).toEqual(LOT.map((m) => m.noeudApres));
	});

	it('chaque modèle porte EXACTEMENT son nouveau point, l’ancien est retiré', () => {
		expect(LOT.map((m) => apres.tags.get(m.id))).toEqual(LOT.map((m) => [m.tagApres]));
	});

	it('statut, niveaux et `updated_at` inchangés', () => {
		expect(LOT.map((m) => apres.statuts.get(m.id))).toEqual(LOT.map(() => 'published'));
		expect(LOT.map((m) => apres.grades.get(m.id))).toEqual(LOT.map(() => ['1_SPE']));
		expect(LOT.map((m) => apres.dates.get(m.id))).toEqual(LOT.map(() => AVANT));
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(LOT.map((m) => annule.noeuds.get(m.id))).toEqual(LOT.map((m) => m.noeudAvant));
		expect(LOT.map((m) => annule.tags.get(m.id))).toEqual(LOT.map((m) => [m.tagAvant]));
		expect(LOT.map((m) => annule.dates.get(m.id))).toEqual(LOT.map(() => AVANT));
	});
});

describe('series-1spe-exponentielle : les branches d’échec de la migration', () => {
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

	it('base sans les modèles (CI) : la migration passe et ne touche rien', async () => {
		await enTransaction(async () => {
			await pg.query('delete from public.question_templates where id = any($1::uuid[])', [ids]);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			expect((await lireEtat(pg)).noeuds.size).toBe(0);
		});
	});

	it('base locale avec une partie des modèles : seuls les présents sont déplacés', async () => {
		await enTransaction(async () => {
			await pg.query('delete from public.question_templates where id = any($1::uuid[])', [ids]);
			const presents = LOT.slice(4);
			await poserEtatProd(pg, auteur, presents);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const etat = await lireEtat(pg);
			expect(presents.map((m) => etat.noeuds.get(m.id))).toEqual(presents.map((m) => m.noeudApres));
			expect(etat.noeuds.size).toBe(presents.length);
		});
	});

	it('un modèle déjà déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			const chemins = await cheminsActifs(pg);
			await pg.query(`delete from public.question_template_points where template_id = $1`, [
				ids[0]
			]);
			await pg.query(
				`update public.question_templates set classification_node_id = $2 where id = $1`,
				[ids[0], chemins.get(VARIATIONS)]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé \(statut, niveaux, nœud ou tags\) : 9 sur 10/
			);
		});
	});

	it('un tag retiré depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(`delete from public.question_template_points where template_id = $1`, [
				ids[8]
			]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé/
			);
		});
	});

	it('un modèle repassé en brouillon fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(`update public.question_templates set status = 'draft' where id = $1`, [
				ids[3]
			]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/: 9 sur 10 conformes/
			);
		});
	});

	it('rollback refusé si un tag du lot a été retiré depuis la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(`delete from public.question_template_points where template_id = $1`, [
				ids[9]
			]);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback : nœud ou tags changés depuis la migration \(9 sur 10\)/
			);
		});
	});
});
