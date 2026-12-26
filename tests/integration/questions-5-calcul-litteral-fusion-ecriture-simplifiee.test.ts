/**
 * Chantier « series-5e-calcul-litteral » : « écriture simplifiée » fusionnée dans « réduction »
 * (Supabase local requis)
 * =====================================================================================================
 *
 * Migration `20261221081901_questions_5_calcul_litteral_rangement_fusion_ecriture_simplifiee` : sous
 * « Algèbre > Calcul littéral », les 8 modèles, les 2 rangements d'exercices et le point 3-012 de
 * « écriture simplifiée » passent sur « réduction » ; les 4 modèles de 5e reçoivent le point 5-039 ;
 * « écriture simplifiée », vide, est archivée.
 *
 * Les modèles et les exercices n'existent qu'en production (et dans une base locale remplie). Le
 * test fabrique donc l'état relevé le 2026-12-21 — des copies minimales portant les VRAIS
 * identifiants, publiées, rangées et taguées comme en prod — puis rejoue la migration **depuis son
 * fichier**, dans une transaction annulée à la fin. Les triggers de garde des tags restent actifs.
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
import { RETRAIT_ANCIENS_CHAMPS } from '../helpers/database/later-migrations';
import { readNodePaths } from '../helpers/database/classification-paths';
import { insertProdCopies } from '../helpers/database/prod-copies';

// ============================================================================
// TYPES
// ============================================================================

interface Modele {
	id: string;
	grade: string;
	tagsAvant: string[];
	tagsApres: string[];
}

interface Etat {
	noeuds: Map<string, string>;
	dates: Map<string, string>;
	grades: Map<string, string[]>;
	statuts: Map<string, string>;
	/** Tags par modèle, codes triés ; un modèle sans tag est absent. */
	tags: Map<string, string[]>;
	/** Rangements par exercice : « chemin (principal|secondaire, position) », triés. */
	rangements: Map<string, string[]>;
	/** Chemin du nœud de chaque point (3-012, 5-039). */
	points: Map<string, string>;
	/** La sous-notion « écriture simplifiée » est-elle archivée ? */
	sourceArchivee: boolean;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261221081901_questions_5_calcul_litteral_rangement_fusion_ecriture_simplifiee.sql';
const SOURCE = 'Algèbre > Calcul littéral > écriture simplifiée';
const CIBLE = 'Algèbre > Calcul littéral > réduction';
/** Rangement principal des deux exercices en prod (relevé). */
const PRINCIPAL = 'Fonctions > Dérivation > opérations sur les dérivées';

const LOT: Modele[] = [
	{ id: '077c01e0-0c8a-4ff9-a57e-279ec35659ec', grade: '5', tagsAvant: [], tagsApres: ['5-039'] },
	{ id: '33b1b496-0de3-47bb-b19a-ff016fd08ef5', grade: '5', tagsAvant: [], tagsApres: ['5-039'] },
	{ id: '6fbf1ab2-c476-4a6c-bd98-ce2c58d8c459', grade: '5', tagsAvant: [], tagsApres: ['5-039'] },
	{ id: '7410800b-83d3-40a3-8a2d-dc4b16a4679d', grade: '5', tagsAvant: [], tagsApres: ['5-039'] },
	{
		id: '9282919f-5f38-4978-b3a5-cd60025fbf50',
		grade: '3',
		tagsAvant: ['3-012'],
		tagsApres: ['3-012']
	},
	{
		id: '93a5f7a9-61f2-4553-a529-6f89c37b569c',
		grade: '3',
		tagsAvant: ['3-012'],
		tagsApres: ['3-012']
	},
	{
		id: 'df63e462-502a-4d91-b9a1-2a39e9579e55',
		grade: '3',
		tagsAvant: ['3-012'],
		tagsApres: ['3-012']
	},
	{
		id: '36a37542-6efd-473d-9d2b-37227e1bcc2f',
		grade: '2',
		tagsAvant: ['2-489'],
		tagsApres: ['2-489']
	}
];
const ids = LOT.map((m) => m.id);
const EXOS = ['06c55f48-9517-4fde-8748-11f33dae2a6b', 'a9703028-2db8-498e-a123-8268d4f16774'];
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

/**
 * La pile de test porte les migrations de la branche, CELLE-CI comprise : « écriture simplifiée » y
 * est déjà archivée et 3-012 déjà sur « réduction ». On joue d'abord le rollback documenté (dans la
 * transaction ouverte) pour retrouver l'état d'avant ; sur une base qui ne l'a pas jouée, rien.
 */
async function revenirAvantLaMigration(pg: Client): Promise<void> {
	// La migration écrit `is_primary`, retirée depuis
	await pg.query(extractRollback(RETRAIT_ANCIENS_CHAMPS));
	const { rows } = await pg.query<{ archived: boolean }>(
		`select n.archived_at is not null as archived
		   from public.classification_nodes n
		   join public.classification_nodes parent on parent.id = n.parent_id
		  where n.name = 'écriture simplifiée' and parent.name = 'Calcul littéral'`
	);
	if (rows.length !== 1) throw new Error('sous-notion « écriture simplifiée » introuvable');
	if (rows[0].archived) await pg.query(extractRollback(MIGRATION));
}

function tagsAttendus(m: Modele, apres: boolean): string[] | undefined {
	const tags = apres ? m.tagsApres : m.tagsAvant;
	return tags.length > 0 ? tags : undefined;
}

/** Pose l'état de la prod : modèles et exercices présents, rangés et tagués comme au relevé. */
async function poserEtatProd(
	pg: Client,
	auteur: string,
	lot: Modele[] = LOT,
	exos: string[] = EXOS
): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: lot.map((m) => m.id),
		exerciseIds: exos,
		authorId: auteur,
		timestamp: AVANT
	});
	const chemins = await cheminsActifs(pg);
	const source = chemins.get(SOURCE);
	if (!source || !chemins.get(CIBLE) || !chemins.get(PRINCIPAL)) {
		throw new Error('nœuds du décor introuvables dans la pile de test');
	}
	await pg.query(
		'alter table public.question_templates disable trigger update_question_templates_updated_at'
	);
	for (const m of lot) {
		await pg.query(
			`update public.question_templates set grades = array[$2]::text[],
			        classification_node_id = $3, status = 'published'
			  where id = $1`,
			[m.id, m.grade, source]
		);
		for (const code of m.tagsAvant) {
			const { rowCount } = await pg.query(
				`insert into public.question_template_points (template_id, point_id)
				 select $1, p.id from public.curriculum_points p
				  where p.code = $2 and p.archived_at is null`,
				[m.id, code]
			);
			if (rowCount !== 1) throw new Error(`point ${code} introuvable dans la pile de test`);
		}
	}
	await pg.query(
		'alter table public.question_templates enable trigger update_question_templates_updated_at'
	);
	for (const id of exos) {
		await pg.query(
			`insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
			 values ($1, $2, true, 0), ($1, $3, false, 1)`,
			[id, chemins.get(PRINCIPAL), source]
		);
	}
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

	const c = await pg.query<{
		exercise_id: string;
		node_id: string;
		is_primary: boolean;
		position: number;
	}>(
		`select exercise_id, node_id, is_primary, position from public.exercise_classifications
		  where exercise_id = any($1::uuid[])`,
		[EXOS]
	);
	const rangements = new Map<string, string[]>();
	for (const r of c.rows) {
		const texte = `${chemins.get(r.node_id)} (${r.is_primary ? 'principal' : 'secondaire'}, ${r.position})`;
		rangements.set(r.exercise_id, [...(rangements.get(r.exercise_id) ?? []), texte]);
	}
	for (const liste of rangements.values()) liste.sort();

	const p = await pg.query<{ code: string; node_id: string }>(
		`select code, node_id from public.curriculum_points
		  where (code = '3-012' and grade = '3') or (code = '5-039' and grade = '5')`
	);
	const s = await pg.query<{ archived: boolean }>(
		`select n.archived_at is not null as archived
		   from public.classification_nodes n
		   join public.classification_nodes parent on parent.id = n.parent_id
		  where n.name = 'écriture simplifiée' and parent.name = 'Calcul littéral'`
	);
	if (s.rows.length !== 1) throw new Error('sous-notion « écriture simplifiée » introuvable');
	return {
		noeuds: new Map(q.rows.map((r) => [r.id, chemins.get(r.node ?? '') ?? '∅'])),
		dates: new Map(q.rows.map((r) => [r.id, r.updated_at.toISOString()])),
		grades: new Map(q.rows.map((r) => [r.id, r.grades])),
		statuts: new Map(q.rows.map((r) => [r.id, r.status])),
		tags,
		rangements,
		points: new Map(p.rows.map((r) => [r.code, chemins.get(r.node_id) ?? '∅'])),
		sourceArchivee: s.rows[0].archived
	};
}

function rangementsSur(noeud: string): string[] {
	return [`${noeud} (secondaire, 1)`, `${PRINCIPAL} (principal, 0)`].sort();
}

// ============================================================================
// SUITE
// ============================================================================

describe('series-5e-calcul-litteral : « écriture simplifiée » fusionnée dans « réduction »', () => {
	let pg: Client;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		pg = await getPostgresClient();

		await pg.query('begin');
		await revenirAvantLaMigration(pg);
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

	it('avant : tout est sous « écriture simplifiée », active', () => {
		expect(LOT.map((m) => avant.noeuds.get(m.id))).toEqual(LOT.map(() => SOURCE));
		expect(LOT.map((m) => avant.tags.get(m.id))).toEqual(LOT.map((m) => tagsAttendus(m, false)));
		expect(EXOS.map((e) => avant.rangements.get(e))).toEqual(EXOS.map(() => rangementsSur(SOURCE)));
		expect(avant.points.get('3-012')).toBe(SOURCE);
		expect(avant.points.get('5-039')).toBe(CIBLE);
		expect(avant.sourceArchivee).toBe(false);
	});

	it('les huit modèles passent sur « réduction »', () => {
		expect(LOT.map((m) => apres.noeuds.get(m.id))).toEqual(LOT.map(() => CIBLE));
	});

	it('tags : 5-039 sur les 4 de 5e, 3-012 gardé sur les 3 de 3e, 2-489 gardé', () => {
		expect(LOT.map((m) => apres.tags.get(m.id))).toEqual(LOT.map((m) => tagsAttendus(m, true)));
	});

	it('les deux rangements secondaires d’exercices passent sur « réduction », le principal reste', () => {
		expect(EXOS.map((e) => apres.rangements.get(e))).toEqual(EXOS.map(() => rangementsSur(CIBLE)));
	});

	it('le point 3-012 passe sur « réduction » ; « écriture simplifiée » est archivée', () => {
		expect(apres.points.get('3-012')).toBe(CIBLE);
		expect(apres.points.get('5-039')).toBe(CIBLE);
		expect(apres.sourceArchivee).toBe(true);
	});

	it('statut, niveaux et `updated_at` des modèles inchangés', () => {
		expect(LOT.map((m) => apres.statuts.get(m.id))).toEqual(LOT.map(() => 'published'));
		expect(LOT.map((m) => apres.grades.get(m.id))).toEqual(LOT.map((m) => [m.grade]));
		expect(LOT.map((m) => apres.dates.get(m.id))).toEqual(LOT.map(() => AVANT));
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(LOT.map((m) => annule.noeuds.get(m.id))).toEqual(LOT.map(() => SOURCE));
		expect(LOT.map((m) => annule.tags.get(m.id))).toEqual(LOT.map((m) => tagsAttendus(m, false)));
		expect(LOT.map((m) => annule.dates.get(m.id))).toEqual(LOT.map(() => AVANT));
		expect(EXOS.map((e) => annule.rangements.get(e))).toEqual(
			EXOS.map(() => rangementsSur(SOURCE))
		);
		expect(annule.points.get('3-012')).toBe(SOURCE);
		expect(annule.sourceArchivee).toBe(false);
	});
});

describe('series-5e-calcul-litteral : les branches d’échec de la fusion', () => {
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
			await revenirAvantLaMigration(pg);
			await corps();
		} finally {
			await pg.query('rollback');
		}
	}

	async function viderLaSource(): Promise<void> {
		await pg.query('delete from public.question_templates where id = any($1::uuid[])', [ids]);
		await pg.query('delete from public.exercises where id = any($1::uuid[])', [EXOS]);
	}

	it('base sans les contenus (CI) : le point passe, la source est archivée', async () => {
		await enTransaction(async () => {
			await viderLaSource();
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const etat = await lireEtat(pg);
			expect(etat.noeuds.size).toBe(0);
			expect(etat.points.get('3-012')).toBe(CIBLE);
			expect(etat.sourceArchivee).toBe(true);
		});
	});

	it('base avec une partie des contenus : seuls les présents sont déplacés', async () => {
		await enTransaction(async () => {
			await viderLaSource();
			const presents = LOT.slice(2, 6);
			await poserEtatProd(pg, auteur, presents, EXOS.slice(1));
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const etat = await lireEtat(pg);
			expect(presents.map((m) => etat.noeuds.get(m.id))).toEqual(presents.map(() => CIBLE));
			expect(presents.map((m) => etat.tags.get(m.id))).toEqual(
				presents.map((m) => tagsAttendus(m, true))
			);
			expect(etat.noeuds.size).toBe(presents.length);
			expect(etat.rangements.get(EXOS[1])).toEqual(rangementsSur(CIBLE));
			expect(etat.sourceArchivee).toBe(true);
		});
	});

	it('un modèle déjà déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			const chemins = await cheminsActifs(pg);
			await pg.query(
				`update public.question_templates set classification_node_id = $2 where id = $1`,
				[ids[0], chemins.get(CIBLE)]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) changé\(s\) depuis le relevé \(statut, niveaux, nœud ou tags\) : 7 sur 8 conformes/
			);
		});
	});

	/** La migration échoue sur sa garde, et rien n'est écrit : tout reste sous la source. */
	async function echoueSansRienEcrire(motif: RegExp): Promise<void> {
		await pg.query('savepoint s');
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(motif);
		await pg.query('rollback to savepoint s');
		const etat = await lireEtat(pg);
		expect(LOT.map((m) => etat.noeuds.get(m.id))).toEqual(LOT.map(() => SOURCE));
		expect(LOT.map((m) => etat.tags.get(m.id))).toEqual(LOT.map((m) => tagsAttendus(m, false)));
		expect(EXOS.map((e) => etat.rangements.get(e))).toEqual(EXOS.map(() => rangementsSur(SOURCE)));
		expect(etat.points.get('3-012')).toBe(SOURCE);
		expect(etat.sourceArchivee).toBe(false);
	}

	it('un modèle repassé en brouillon fait échouer la migration, sans rien écrire', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(`update public.question_templates set status = 'draft' where id = $1`, [
				ids[2]
			]);
			await echoueSansRienEcrire(
				/modèle\(s\) changé\(s\) depuis le relevé \(statut, niveaux, nœud ou tags\) : 7 sur 8 conformes/
			);
		});
	});

	it('un modèle aux niveaux changés fait échouer la migration, sans rien écrire', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`update public.question_templates set grades = array['5', '4']::text[] where id = $1`,
				[ids[0]]
			);
			await echoueSansRienEcrire(
				/modèle\(s\) changé\(s\) depuis le relevé \(statut, niveaux, nœud ou tags\) : 7 sur 8 conformes/
			);
		});
	});

	it('un tag posé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			// le point 5-039 est sur « réduction » : le décor contourne la règle des tags
			await pg.query('set local session_replication_role = replica');
			await pg.query(
				`insert into public.question_template_points (template_id, point_id)
				 select $1, id from public.curriculum_points where code = '5-039' and grade = '5'`,
				[ids[3]]
			);
			await pg.query('set local session_replication_role = origin');
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/: 7 sur 8 conformes/
			);
		});
	});

	it('un autre modèle rangé sur la source fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			const intrus = (
				await pg.query<{ id: string }>(
					`insert into public.question_templates (type, grades, level, variations, status, title, classification_node_id)
					 values ('numerical_exact', array['5'], 1, '[{}]'::jsonb, 'draft', 'intrus', $1)
					 returning id`,
					[(await cheminsActifs(pg)).get(SOURCE)]
				)
			).rows[0].id;
			expect(intrus).toBeTruthy();
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèle\(s\) hors du relevé sur « écriture simplifiée » : 1/
			);
		});
	});

	it('un exercice déjà rangé sur « réduction » fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
				 values ($1, $2, false, 2)`,
				[EXOS[0], (await cheminsActifs(pg)).get(CIBLE)]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/exercice\(s\) changé\(s\) depuis le relevé \(rangement\) : 1 sur 2 conformes/
			);
		});
	});

	it('le point 3-012 porté par un exercice fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`insert into public.exercise_curriculum_points (exercise_id, point_id)
				 select $1, id from public.curriculum_points where code = '3-012' and grade = '3'`,
				[EXOS[0]]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/le point 3-012 est porté par un contenu hors du relevé/
			);
		});
	});

	it('rollback refusé si un tag du lot a été retiré depuis la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(`delete from public.question_template_points where template_id = $1`, [
				ids[0]
			]);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback : nœud ou tags changés depuis la migration \(7 sur 8\)/
			);
		});
	});

	it('rollback refusé si 3-012 a été posé sur un autre modèle depuis la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const autre = (
				await pg.query<{ id: string }>(
					`insert into public.question_templates (type, grades, level, variations, status, title, classification_node_id)
					 values ('numerical_exact', array['3'], 1, '[{}]'::jsonb, 'draft', 'autre', $1)
					 returning id`,
					[(await cheminsActifs(pg)).get(CIBLE)]
				)
			).rows[0].id;
			await pg.query(
				`insert into public.question_template_points (template_id, point_id)
				 select $1, id from public.curriculum_points where code = '3-012' and grade = '3'`,
				[autre]
			);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback : le point 3-012 est porté par un autre contenu depuis la migration/
			);
		});
	});
});
