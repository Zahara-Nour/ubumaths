/**
 * Chantier « questions-tcomp », lot 0b : sept points de Tle complémentaire déplacés, quatre
 * modèles publiés retagués (Supabase local requis)
 * =====================================================================================================
 *
 * Migration `20261211102140_questions_tcomp_0b_points_et_retags` : TCOMP-221, 334-338 passent de
 * « opérations » à « limites usuelles », TCOMP-354 de « aire algébrique » à « positivité et
 * inégalités » ; 81ff485d passe de 208 à 213, 7a0b795c de 269 à 355, dd0ee69a reçoit 354, a9c71276
 * reçoit le niveau T_COMP et le point 302.
 *
 * Les modèles n'existent qu'en production. Le test fabrique donc l'état relevé le 2026-12-11 — des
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
	noeud: string;
	gradesAvant: string[];
	gradesApres: string[];
	tagsAvant: string[];
	tagsApres: string[];
}

interface Etat {
	noeuds: Map<string, string>;
	dates: Map<string, string>;
	grades: Map<string, string[]>;
	/** Tags par modèle, codes triés. */
	tags: Map<string, string[]>;
	/** Chemin du nœud de chaque point déplacé, dans l'ordre de POINTS. */
	points: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261211102140_questions_tcomp_0b_points_et_retags.sql';
const OPERATIONS = 'Fonctions > Limites de fonctions > opérations';
const USUELLES = 'Fonctions > Limites de fonctions > limites usuelles';
const AIRE = 'Intégration > Intégrale et aire > aire algébrique';
const POSITIVITE = "Intégration > Calcul d'intégrales > positivité et inégalités";
const POINTS = [
	'TCOMP-221',
	'TCOMP-334',
	'TCOMP-335',
	'TCOMP-336',
	'TCOMP-337',
	'TCOMP-338',
	'TCOMP-354'
];
const POINTS_AVANT = [...POINTS.slice(0, 6).map(() => OPERATIONS), AIRE];
const POINTS_APRES = [...POINTS.slice(0, 6).map(() => USUELLES), POSITIVITE];
const DEPISTAGE = 'a9c71276-30e3-406f-8082-248cce389824';
const LOT: Modele[] = [
	{
		id: '81ff485d-b40a-4778-bb95-43c3c17818f2',
		noeud: 'Suites > Suites arithmético-géométriques > solution constante',
		gradesAvant: ['T_SPE', 'T_COMP'],
		gradesApres: ['T_SPE', 'T_COMP'],
		tagsAvant: ['TCOMP-208'],
		tagsApres: ['TCOMP-213']
	},
	{
		id: '7a0b795c-b802-44c2-b06c-e3631610908c',
		noeud: 'Intégration > Valeur moyenne',
		gradesAvant: ['T_SPE', 'T_COMP'],
		gradesApres: ['T_SPE', 'T_COMP'],
		tagsAvant: ['TCOMP-269', 'TSPE-609'],
		tagsApres: ['TCOMP-355', 'TSPE-609']
	},
	{
		id: 'dd0ee69a-2203-47a3-b2b8-af70a77281d3',
		noeud: POSITIVITE,
		gradesAvant: ['T_SPE', 'T_COMP'],
		gradesApres: ['T_SPE', 'T_COMP'],
		tagsAvant: ['TSPE-489'],
		tagsApres: ['TCOMP-354', 'TSPE-489']
	},
	{
		id: DEPISTAGE,
		noeud: 'Probabilités > Probabilités conditionnelles > probabilités totales',
		gradesAvant: ['1_SPE', 'T_TECHNO'],
		gradesApres: ['1_SPE', 'T_TECHNO', 'T_COMP'],
		tagsAvant: ['1SPE-340', 'TTECHNO-056'],
		tagsApres: ['1SPE-340', 'TCOMP-302', 'TTECHNO-056']
	}
];
const ids = LOT.map((m) => m.id);
/** Date de modification fabriquée : elle ne doit pas bouger (taguer ne modifie pas le contenu). */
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

/**
 * La base locale a rejoué la migration à son `db:reset` : les sept points y sont déjà déplacés. On
 * les remet sur leur nœud d'origine (état de la prod au relevé), dans la transaction ouverte.
 */
async function remettreLesPoints(pg: Client): Promise<void> {
	const chemins = await cheminsActifs(pg);
	await pg.query(
		`update public.curriculum_points set node_id = $1
		  where grade = 'T_COMP' and code = any($2::text[]) and archived_at is null`,
		[chemins.get(OPERATIONS), POINTS.slice(0, 6)]
	);
	await pg.query(
		`update public.curriculum_points set node_id = $1
		  where grade = 'T_COMP' and code = 'TCOMP-354' and archived_at is null`,
		[chemins.get(AIRE)]
	);
}

/** Pose l'état de la prod : les 4 modèles publiés, rangés, aux niveaux et aux tags relevés. */
async function poserEtatProd(pg: Client, auteur: string): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: ids,
		exerciseIds: [],
		authorId: auteur,
		timestamp: AVANT
	});
	const chemins = await cheminsActifs(pg);
	await pg.query(
		'alter table public.question_templates disable trigger update_question_templates_updated_at'
	);
	for (const m of LOT) {
		await pg.query(
			`update public.question_templates set grades = $2::text[], classification_node_id = $3,
			        status = 'published'
			  where id = $1`,
			[m.id, m.gradesAvant, chemins.get(m.noeud)]
		);
		await pg.query(
			`insert into public.question_template_points (template_id, point_id)
			 select $1, p.id from public.curriculum_points p
			  where p.code = any($2::text[]) and p.archived_at is null`,
			[m.id, m.tagsAvant]
		);
	}
	await pg.query(
		'alter table public.question_templates enable trigger update_question_templates_updated_at'
	);
}

async function lireEtat(pg: Client): Promise<Etat> {
	const chemins = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) chemins.set(id, node.path);
	const q = await pg.query<{ id: string; node: string | null; updated_at: Date; grades: string[] }>(
		`select id, classification_node_id as node, updated_at, grades::text[] as grades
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
	const p = await pg.query<{ code: string; node_id: string | null }>(
		`select code, node_id from public.curriculum_points
		  where grade = 'T_COMP' and code = any($1::text[]) and archived_at is null`,
		[POINTS]
	);
	const parCode = new Map(p.rows.map((r) => [r.code, chemins.get(r.node_id ?? '') ?? '∅']));
	return {
		noeuds: new Map(q.rows.map((r) => [r.id, chemins.get(r.node ?? '') ?? '∅'])),
		dates: new Map(q.rows.map((r) => [r.id, r.updated_at.toISOString()])),
		grades: new Map(q.rows.map((r) => [r.id, r.grades])),
		tags,
		points: POINTS.map((c) => parCode.get(c) ?? '∅')
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('questions-tcomp, lot 0b : points déplacés et retags (migration de données)', () => {
	let pg: Client;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		pg = await getPostgresClient();

		await pg.query('begin');
		await remettreLesPoints(pg);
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

	it('avant : les sept points sur leur nœud d’origine, les modèles dans l’état relevé', () => {
		expect(avant.points).toEqual(POINTS_AVANT);
		expect(LOT.map((m) => avant.tags.get(m.id))).toEqual(LOT.map((m) => m.tagsAvant));
	});

	it('les sept points passent sur leur nœud d’arrivée', () => {
		expect(apres.points).toEqual(POINTS_APRES);
	});

	it('chaque modèle porte EXACTEMENT ses nouveaux tags', () => {
		expect(LOT.map((m) => apres.tags.get(m.id))).toEqual(LOT.map((m) => m.tagsApres));
	});

	it('a9c71276 gagne T_COMP, les autres gardent leurs niveaux', () => {
		expect(LOT.map((m) => apres.grades.get(m.id))).toEqual(LOT.map((m) => m.gradesApres));
	});

	it('aucun modèle ne change de nœud, `updated_at` est préservé', () => {
		expect(LOT.map((m) => apres.noeuds.get(m.id))).toEqual(LOT.map((m) => m.noeud));
		expect([...apres.dates.values()]).toEqual(ids.map(() => AVANT));
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule.points).toEqual(POINTS_AVANT);
		expect(LOT.map((m) => annule.tags.get(m.id))).toEqual(LOT.map((m) => m.tagsAvant));
		expect(LOT.map((m) => annule.grades.get(m.id))).toEqual(LOT.map((m) => m.gradesAvant));
		expect([...annule.dates.values()]).toEqual(ids.map(() => AVANT));
	});
});

describe('questions-tcomp, lot 0b : les branches d’échec de la migration', () => {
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
			await remettreLesPoints(pg);
			await corps();
		} finally {
			await pg.query('rollback');
		}
	}

	it('base sans les modèles (locale) : la migration déplace les points et ne touche rien d’autre', async () => {
		await enTransaction(async () => {
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			expect((await lireEtat(pg)).points).toEqual(POINTS_APRES);
		});
	});

	it('un modèle supprimé depuis le relevé fait échouer la migration (tout ou rien)', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query('delete from public.question_templates where id = $1', [ids[1]]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/lot partiel : 3 modèle\(s\) présent\(s\) sur 4/
			);
		});
	});

	it('un tag changé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`delete from public.question_template_points q using public.curriculum_points p
				  where q.template_id = $1 and p.id = q.point_id and p.code = 'TCOMP-208'`,
				[ids[0]]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé \(statut, niveaux ou tags\) : 3 sur 4/
			);
		});
	});

	it('a9c71276 déjà au niveau T_COMP fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`update public.question_templates set grades = array_append(grades, 'T_COMP') where id = $1`,
				[DEPISTAGE]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé/
			);
		});
	});

	it('un point déjà déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			const chemins = await cheminsActifs(pg);
			await pg.query(
				`update public.curriculum_points set node_id = $1
				  where grade = 'T_COMP' and code = 'TCOMP-338' and archived_at is null`,
				[chemins.get(USUELLES)]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/point\(s\) déplacé\(s\) ou archivé\(s\) depuis le relevé : 6 sur 7/
			);
		});
	});

	it('rollback refusé si un tag du lot a été retiré depuis la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(
				`delete from public.question_template_points q using public.curriculum_points p
				  where q.template_id = $1 and p.id = q.point_id and p.code = 'TCOMP-302'`,
				[DEPISTAGE]
			);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback : tags ou niveaux changés depuis la migration \(3 sur 4\)/
			);
		});
	});
});
