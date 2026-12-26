/**
 * automatismes-lycee-calcul : niveaux des brouillons et trois modèles changés de point (Supabase local requis)
 * ==========================================================================================================
 *
 * Migration `20261130180239_questions_automatismes_lycee_calcul_niveaux_et_retags` : neuf brouillons
 * passent du niveau 1 au premier niveau libre de leur nœud ; ca1a1201 (2-254 → 2-503), 9f01ca57
 * (2-254 → 2-502) et 23751c95 (6-106 → 2-501) changent de point.
 * Journal : docs/wip/automatismes-lycee-calcul-progress.md (§ 4, § 7).
 *
 * Les modèles n'existent qu'en production. Le test fabrique donc l'état de la prod — des copies
 * minimales portant les VRAIS identifiants, dans l'état relevé le 2026-11-30 — puis rejoue la
 * migration **depuis son fichier**, puis son rollback, dans une transaction annulée à la fin.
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
import { insertProdCopies } from '../helpers/database/prod-copies';

// ============================================================================
// TYPES
// ============================================================================

interface Modele {
	level: number;
	status: string;
	date: string;
	/** Codes portés par le modèle, triés */
	codes: string[];
}

type Etat = Record<string, Modele>;

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261130180239_questions_automatismes_lycee_calcul_niveaux_et_retags.sql';

/** Brouillons du lot : niveau relevé (1) → niveau posé */
const NIVEAUX: Record<string, number> = {
	'76fad8ba-c075-4dac-8c8c-4185a61af099': 14,
	'c1efaedb-a44e-48b7-b9a4-0705fa76adce': 15,
	'5d8d9436-ea94-4e63-9470-21015b6e385e': 14,
	'b3f6aaf8-12f5-4c10-a5ac-7d546963a073': 13,
	'1f44f932-d96c-41d9-aba8-079f41cd7040': 2,
	'62694d9b-38a2-459c-95df-a13027e241ad': 13,
	'911fab6d-e392-4789-a819-29666ed9c082': 8,
	'304f7238-a67b-43ba-b615-c8982f92a8f3': 3,
	'23751c95-61ce-4e06-b77d-141b91f38307': 13
};

const CA1A = 'ca1a1201-e819-4ad2-8237-dd61c3d1dbc2';
const N9F0 = '9f01ca57-6330-40b6-a423-997ff357a6f3';
const N2375 = '23751c95-61ce-4e06-b77d-141b91f38307';

/** Modèles changés de point : ancien → nouveau, statut relevé */
const POINTS: Record<string, { ancien: string; nouveau: string; statut: string }> = {
	[CA1A]: { ancien: '2-254', nouveau: '2-503', statut: 'published' },
	[N9F0]: { ancien: '2-254', nouveau: '2-502', statut: 'published' },
	[N2375]: { ancien: '6-106', nouveau: '2-501', statut: 'draft' }
};

const IDS = [...new Set([...Object.keys(NIVEAUX), ...Object.keys(POINTS)])];

/** Date de modification fabriquée : elle ne doit pas bouger (niveau et tag ne sont pas du contenu). */
const AVANT = '2026-01-02T03:04:05.000Z';

// ============================================================================
// FONCTIONS
// ============================================================================

async function sansTriggerDeDate(pg: Client, sql: string, params: unknown[]): Promise<void> {
	await pg.query(
		'alter table public.question_templates disable trigger update_question_templates_updated_at'
	);
	await pg.query(sql, params);
	await pg.query(
		'alter table public.question_templates enable trigger update_question_templates_updated_at'
	);
}

/** Pose l'état de la prod : brouillons au niveau 1 ; modèles à changer de point rangés sur le nœud
 *  de leur ancien point (celui de la prod), avec ce seul tag. */
async function poserEtatProd(pg: Client, auteur: string): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: IDS,
		exerciseIds: [],
		authorId: auteur,
		timestamp: AVANT
	});
	await pg.query(
		'delete from public.question_template_points where template_id = any($1::uuid[])',
		[IDS]
	);
	for (const [id, { ancien, statut }] of Object.entries(POINTS)) {
		// ca1a1201, 9f01ca57 : sur le nœud de 2-254 ; 23751c95 : sur la sous-notion « forme
		// fractionnaire » de la notion de 6-106 (relevé de la prod du 2026-11-30)
		await sansTriggerDeDate(
			pg,
			`update public.question_templates
			    set status = $2, level = $4,
			        classification_node_id = case when $5
			          then (select n.id from public.classification_nodes n
			                 where n.name = 'forme fractionnaire' and n.archived_at is null
			                   and n.parent_id = (select node_id from public.curriculum_points
			                                       where code = $3 and archived_at is null))
			          else (select node_id from public.curriculum_points
			                 where code = $3 and archived_at is null) end
			  where id = $1`,
			[id, statut, ancien, id === N2375 ? 1 : 12, id === N2375]
		);
		await pg.query(
			`insert into public.question_template_points (template_id, point_id)
			 select $1, id from public.curriculum_points where code = $2 and archived_at is null`,
			[id, ancien]
		);
	}
	// Garde du décor : en prod, 2-502 et 2-503 sont sur le nœud de 2-254, 2-501 sur la notion de
	// 6-106, parent de la sous-notion de 23751c95 (le trigger des tags l'exige).
	const r = await pg.query<{ ok: boolean }>(
		`select
		   (select node_id from public.curriculum_points where code = '2-254')
		     = all (select node_id from public.curriculum_points where code in ('2-502', '2-503'))
		   and (select node_id from public.curriculum_points where code = '6-106')
		     = (select node_id from public.curriculum_points where code = '2-501')
		   and (select n.parent_id from public.classification_nodes n
		          join public.question_templates q on q.classification_node_id = n.id
		         where q.id = $1)
		     = (select node_id from public.curriculum_points where code = '2-501') as ok`,
		[N2375]
	);
	if (!r.rows[0].ok) throw new Error('décor faux : nœuds des points différents de la prod');
}

async function lireEtat(pg: Client): Promise<Etat> {
	const q = await pg.query<{ id: string; level: number; status: string; updated_at: Date }>(
		'select id, level, status, updated_at from public.question_templates where id = any($1::uuid[])',
		[IDS]
	);
	const t = await pg.query<{ template_id: string; code: string }>(
		`select t.template_id, p.code
		   from public.question_template_points t join public.curriculum_points p on p.id = t.point_id
		  where t.template_id = any($1::uuid[])
		  order by p.code`,
		[IDS]
	);
	const etat: Etat = {};
	for (const r of q.rows) {
		etat[r.id] = {
			level: r.level,
			status: r.status,
			date: r.updated_at.toISOString(),
			codes: t.rows.filter((x) => x.template_id === r.id).map((x) => x.code)
		};
	}
	return etat;
}

// ============================================================================
// SUITE
// ============================================================================

describe('automatismes-lycee-calcul : niveaux et changements de point (migration de données)', () => {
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

	it('au départ : brouillons au niveau 1, anciens points seuls', () => {
		for (const id of Object.keys(NIVEAUX)) expect(avant[id].level, id).toBe(1);
		for (const [id, { ancien }] of Object.entries(POINTS))
			expect(avant[id].codes, id).toEqual([ancien]);
	});

	it('pose le niveau de chaque brouillon', () => {
		for (const [id, niveau] of Object.entries(NIVEAUX)) {
			expect(apres[id].level, id).toBe(niveau);
			expect(apres[id].status, id).toBe('draft');
		}
	});

	it('remplace l’ancien point par le nouveau, sans en laisser deux', () => {
		for (const [id, { nouveau, statut }] of Object.entries(POINTS)) {
			expect(apres[id].codes, id).toEqual([nouveau]);
			expect(apres[id].status, id).toBe(statut);
		}
	});

	it('ne touche ni au niveau des publiés ni à la date de modification', () => {
		expect(apres[CA1A].level).toBe(avant[CA1A].level);
		expect(apres[N9F0].level).toBe(avant[N9F0].level);
		for (const id of IDS) expect(apres[id].date, id).toBe(AVANT);
	});

	it('le rollback rend l’état de départ', () => {
		expect(annule).toEqual(avant);
	});

	it('refuse un modèle qui a changé depuis le relevé (niveau ou tag), sans rien écrire', async () => {
		// Le décor est revenu à l'état de départ par le rollback : on dérange un brouillon
		await pg.query('savepoint derange');
		await sansTriggerDeDate(pg, 'update public.question_templates set level = 5 where id = $1', [
			'76fad8ba-c075-4dac-8c8c-4185a61af099'
		]);
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/niveaux différents/);
		await pg.query('rollback to savepoint derange');

		await pg.query('savepoint derange2');
		await pg.query('delete from public.question_template_points where template_id = $1', [CA1A]);
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/tags différents/);
		await pg.query('rollback to savepoint derange2');
		expect(await lireEtat(pg)).toEqual(avant);
	});

	it('refuse un lot présent en partie (ni tous, ni aucun), sans rien écrire', async () => {
		await pg.query('savepoint partiel');
		await pg.query('delete from public.question_templates where id = $1', [
			'76fad8ba-c075-4dac-8c8c-4185a61af099'
		]);
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
			/partiellement présents \(niveaux\)/
		);
		await pg.query('rollback to savepoint partiel');

		await pg.query('savepoint partiel2');
		await pg.query('delete from public.question_templates where id = $1', [CA1A]);
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
			/partiellement présents \(points\)/
		);
		await pg.query('rollback to savepoint partiel2');
		expect(await lireEtat(pg)).toEqual(avant);
	});
});
