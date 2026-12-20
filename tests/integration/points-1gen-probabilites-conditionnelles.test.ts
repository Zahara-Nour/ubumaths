/**
 * 1re générale : trois points pour la probabilité conditionnelle (écart D56, Supabase local requis)
 * ==============================================================================================
 *
 * Migration `20261220085603_points_1gen_probabilites_conditionnelles` : 1GEN-065 (probabilité
 * conditionnelle), 1GEN-066 (tableau croisé), 1GEN-067 (arbre pondéré), décidés par David le
 * 2026-12-20 (journal docs/wip/ecarts-programmes-1gen-progress.md), reliés au modèle de chapitre
 * « Répéter une expérience : l'indépendance » (2410d7cc).
 *
 * Les points eux-mêmes sont prouvés par seed-curriculum-points-1gen.test.ts (fixture à 67 points).
 * Ici : le modèle de chapitre n'existe qu'en production. Le test revient à l'état d'avant par le
 * rollback écrit dans la migration, fabrique une copie du modèle portant le VRAI identifiant, rejoue
 * la migration **depuis son fichier**, puis son rollback, dans une transaction annulée à la fin.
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

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	/** « code§ordre§chemin du nœud », points 1_GEN actifs, dans l'ordre d'affichage. */
	points: string[];
	/** Codes reliés au modèle de chapitre. */
	liens: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261220085603_points_1gen_probabilites_conditionnelles.sql';
const MODELE = '2410d7cc-4c64-4937-b38f-fce28f6cb667';
const NEUFS = ['1GEN-065', '1GEN-066', '1GEN-067'];
/** Liens du modèle en prod au relevé (20261215113912, rubrique « Phénomènes aléatoires »). */
const LIENS_PROD = ['1GEN-009', '1GEN-010', '1GEN-011', '1GEN-012', '1GEN-046', '1GEN-047'];

// ============================================================================
// FONCTIONS
// ============================================================================

async function lireEtat(pg: Client): Promise<Etat> {
	const chemins = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) chemins.set(id, node.path);
	const p = await pg.query<{ code: string; display_order: number; node_id: string }>(
		`select code, display_order, node_id from public.curriculum_points
		  where grade = '1_GEN' and archived_at is null order by display_order, code`
	);
	const l = await pg.query<{ code: string }>(
		`select p.code from public.chapter_template_points t
		   join public.curriculum_points p on p.id = t.point_id
		  where t.template_id = $1 order by p.code`,
		[MODELE]
	);
	return {
		points: p.rows.map((r) => `${r.code}§${r.display_order}§${chemins.get(r.node_id) ?? '∅'}`),
		liens: l.rows.map((r) => r.code)
	};
}

function codes(etat: Etat): string[] {
	return etat.points.map((s) => s.split('§')[0]);
}

// ============================================================================
// SUITE
// ============================================================================

describe('1re générale, probabilité conditionnelle : trois points (écart D56)', () => {
	let pg: Client;
	let migre: Etat;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		pg = await getPostgresClient();

		await pg.query('begin');
		migre = await lireEtat(pg);
		// État de la prod au relevé : sans les trois points, le modèle relié à sa rubrique.
		await pg.query(extractRollback(MIGRATION));
		await pg.query(
			`insert into public.chapter_templates (id, title, created_by, grades)
			 values ($1, 'Répéter une expérience : l''indépendance', $2, array['1_GEN'])`,
			[MODELE, prof.id]
		);
		await pg.query(
			`insert into public.chapter_template_points (template_id, point_id)
			 select $1, id from public.curriculum_points where code = any($2::text[])`,
			[MODELE, LIENS_PROD]
		);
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

	it('la base de test a les trois points (migration jouée au reset)', () => {
		expect(codes(migre).filter((c) => NEUFS.includes(c))).toEqual(NEUFS);
		expect(migre.points).toHaveLength(67);
	});

	it('avant : 64 points aux places 1 à 64, aucun des trois', () => {
		expect(avant.points).toHaveLength(64);
		expect(avant.points.map((s) => Number(s.split('§')[1]))).toEqual(
			Array.from({ length: 64 }, (_, i) => i + 1)
		);
		expect(codes(avant).filter((c) => NEUFS.includes(c))).toEqual([]);
	});

	it('après : les trois points à leur place et sur leur nœud, ordre 1 à 67 sans trou', () => {
		expect(apres.points).toHaveLength(67);
		expect(apres.points.map((s) => Number(s.split('§')[1]))).toEqual(
			Array.from({ length: 67 }, (_, i) => i + 1)
		);
		expect(apres.points.slice(12, 21)).toEqual([
			'1GEN-065§13§Probabilités > Probabilités conditionnelles',
			'1GEN-009§14§Probabilités > Probabilités conditionnelles > indépendance',
			'1GEN-010§15§Probabilités > Probabilités conditionnelles > épreuves indépendantes successives',
			'1GEN-066§16§Probabilités > Probabilités conditionnelles > tableaux croisés',
			'1GEN-067§17§Probabilités > Probabilités conditionnelles > arbres pondérés',
			'1GEN-011§18§Probabilités > Probabilités conditionnelles > épreuves indépendantes successives',
			'1GEN-046§19§Probabilités > Probabilités conditionnelles > épreuves indépendantes successives',
			'1GEN-012§20§Probabilités > Probabilités conditionnelles > indépendance',
			'1GEN-047§21§Probabilités > Probabilités conditionnelles > indépendance'
		]);
		// Les autres points gardent leur ordre relatif.
		expect(codes(apres).filter((c) => !NEUFS.includes(c))).toEqual(codes(avant));
	});

	it('après : le modèle de chapitre reçoit les trois points, ses liens gardés', () => {
		expect(apres.liens).toEqual([...LIENS_PROD, ...NEUFS].sort());
	});

	it('la base de test (sans modèle) et la prod (avec) finissent dans le même ordre', () => {
		expect(apres.points).toEqual(migre.points);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});

	it('rejouée sur l’état d’après, la migration refuse', async () => {
		await pg.query('savepoint rejeu');
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		await pg.query('savepoint refus');
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
			'points 1GEN-065 à 067 déjà présents'
		);
		await pg.query('rollback to savepoint rejeu');
	});

	it('ordre inattendu (1GEN-010 et 1GEN-011 permutés) : la migration refuse, rien n’est écrit', async () => {
		await pg.query('savepoint ordre');
		await pg.query(
			`update public.curriculum_points set display_order = case code when '1GEN-010' then 15 else 14 end
			  where code in ('1GEN-010', '1GEN-011')`
		);
		const permute = await lireEtat(pg);
		await pg.query('savepoint refus');
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
			'ordre des points 1_GEN inattendu'
		);
		await pg.query('rollback to savepoint refus');
		expect(await lireEtat(pg)).toEqual(permute);
		await pg.query('rollback to savepoint ordre');
	});

	it('un point neuf relié à un autre modèle de chapitre : le rollback refuse', async () => {
		await pg.query('savepoint autre');
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		const auteur = await pg.query<{ created_by: string }>(
			'select created_by from public.chapter_templates where id = $1',
			[MODELE]
		);
		await pg.query(
			`with m as (insert into public.chapter_templates (title, created_by, grades)
			            values ('Autre modèle', $1, array['1_GEN']) returning id)
			 insert into public.chapter_template_points (template_id, point_id)
			 select m.id, p.id from m, public.curriculum_points p where p.code = '1GEN-066'`,
			[auteur.rows[0].created_by]
		);
		await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
			'rollback : un point neuf est déjà utilisé'
		);
		await pg.query('rollback to savepoint autre');
	});
});
