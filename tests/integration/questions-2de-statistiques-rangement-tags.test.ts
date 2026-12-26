/**
 * Chantier « questions-2de », lot 8 : nœud et tag de 22 modèles neufs (Supabase local requis)
 * =======================================================================================
 *
 * Migration `20261102055259_questions_2de_statistiques_rangement_tags` : les 22 brouillons
 * « statistiques, information chiffrée » (lots 8 A, 8 B et 8 C) créés le 2026-11-02 par scripts/create-questions.ts
 * (sans nœud ni tag) vont sur le nœud de leur point et reçoivent ce point, un seul (ADR 0020).
 * Phase 0 : journal docs/archive/wip/questions-2de-progress.md § 51.
 *
 * Les modèles n'existent qu'en production. Le test fabrique donc l'état de la prod — des copies
 * minimales portant les VRAIS identifiants, en seconde, sans nœud ni tag — puis rejoue la
 * migration **depuis son fichier**, dans une transaction annulée à la fin. Les triggers de garde
 * des tags restent actifs : chaque tag posé a passé la règle du nœud.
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
	noeuds: Map<string, string>;
	dates: Map<string, string>;
	tags: string[];
	/** État du trigger `updated_at` : `O` = actif */
	trigger: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261102055259_questions_2de_statistiques_rangement_tags.sql';
const LONGUEURS = 'Grandeurs et mesures > Longueurs';
/** Le lot : identifiant créé en prod le 2026-11-02, nœud et points attendus. */
const LOT: { id: string; noeud: string; code: string }[] = [
	{
		id: '03d8f171-09b1-43e3-987d-1c19f963372b',
		noeud: 'Statistiques > Indicateurs > moyenne',
		code: '2-380'
	},
	{
		id: '11f91d46-82c7-4dca-8812-e85b7bd93ae2',
		noeud: 'Proportionnalité > Pourcentages > calculs de pourcentages',
		code: '2-364'
	},
	{
		id: '2dec310f-86f4-4fc3-9c74-656ed4ac1299',
		noeud: 'Proportionnalité > Évolutions > évolutions successives et réciproque',
		code: '2-368'
	},
	{
		id: '39b4823d-0241-408b-b04e-1fb6620b1951',
		noeud: 'Proportionnalité > Pourcentages > calculs de pourcentages',
		code: '2-490'
	},
	{
		id: '3c411c3b-354b-4e66-91ce-64c6308860e0',
		noeud: 'Statistiques > Indicateurs > médiane',
		code: '2-479'
	},
	{
		id: '5b3bef9f-f2b0-49e0-8b15-9ef7d19c9c4b',
		noeud: 'Statistiques > Représenter des données > effectifs et fréquences',
		code: '2-375'
	},
	{
		id: '6b2b7055-f935-4481-98b2-f0704be3a0f3',
		noeud: 'Statistiques > Indicateurs',
		code: '2-483'
	},
	{
		id: '7a56029d-3c3b-4dcd-a7fc-c94912d9d80f',
		noeud: 'Statistiques > Représenter des données',
		code: '2-480'
	},
	{
		id: '7a763528-d666-4d02-95ed-7fff218b9b7b',
		noeud: 'Proportionnalité > Évolutions > évolutions successives et réciproque',
		code: '2-478'
	},
	{
		id: '7ca1d2da-5519-4968-b903-5003ed4b1502',
		noeud: 'Statistiques > Représenter des données',
		code: '2-372'
	},
	{
		id: '82ba1365-0c8f-4d04-bce2-4c314748e291',
		noeud: 'Statistiques > Indicateurs > quartiles',
		code: '2-402'
	},
	{
		id: '893eb3cd-4c8e-4957-b739-844bcb4caaa7',
		noeud: 'Statistiques > Indicateurs',
		code: '2-382'
	},
	{
		id: '8d94fd69-4375-4773-8eef-63f59f05a0ce',
		noeud: 'Statistiques > Indicateurs > médiane',
		code: '2-482'
	},
	{
		id: '90e2e7d8-4c6a-4ce9-b870-79e300381d14',
		noeud: 'Statistiques > Indicateurs > moyenne',
		code: '2-481'
	},
	{
		id: 'a4de4154-a681-48b9-802a-f5f1b9df6fb9',
		noeud: 'Statistiques > Indicateurs > moyenne',
		code: '2-371'
	},
	{
		id: 'afbfa8c6-ad87-40ed-83e9-2e29cec24480',
		noeud: 'Proportionnalité > Pourcentages > calculs de pourcentages',
		code: '2-376'
	},
	{
		id: 'b73677c8-0bb9-4e8d-af79-3a45d30a6a11',
		noeud: 'Statistiques > Indicateurs',
		code: '2-484'
	},
	{
		id: 'b7c71958-5d88-4828-87d7-5a4964fcb1d1',
		noeud: 'Statistiques > Indicateurs > médiane',
		code: '2-381'
	},
	{
		id: 'ba0925ce-e338-4a87-91f5-270c55329e0b',
		noeud: 'Statistiques > Indicateurs > moyenne',
		code: '2-369'
	},
	{
		id: 'cc88ebd3-411a-4a86-80f9-084b9840f863',
		noeud: 'Fonctions > Généralités sur les fonctions > images et antécédents',
		code: '2-491'
	},
	{
		id: 'de146ac1-f0fb-413c-996e-3132a1f02f7e',
		noeud: 'Proportionnalité > Évolutions > variations en pourcentage',
		code: '2-365'
	},
	{
		id: 'ef92701a-a752-42b5-9873-7aa9f2035166',
		noeud: 'Statistiques > Indicateurs > écart-type',
		code: '2-370'
	}
];
const ids = LOT.map((m) => m.id);
/** Date de modification fabriquée : elle ne doit pas bouger (ranger et taguer ne modifient pas le contenu). */
const AVANT = '2026-01-02T03:04:05.000Z';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Pose l'état de la prod : les copies des modèles, en seconde, sans nœud ni tag. */
async function poserEtatProd(pg: Client, auteur: string): Promise<void> {
	await insertProdCopies(pg, {
		templateIds: ids,
		exerciseIds: [],
		authorId: auteur,
		timestamp: AVANT
	});
}

async function lireEtat(pg: Client): Promise<Etat> {
	const chemins = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) chemins.set(id, node.path);
	const q = await pg.query<{ id: string; node: string | null; updated_at: Date }>(
		'select id, classification_node_id as node, updated_at from public.question_templates where id = any($1::uuid[])',
		[ids]
	);
	const t = await pg.query<{ template_id: string; grade: string; code: string }>(
		`select q.template_id, p.grade, p.code from public.question_template_points q
		   join public.curriculum_points p on p.id = q.point_id where q.template_id = any($1::uuid[])`,
		[ids]
	);
	const g = await pg.query<{ tgenabled: string }>(
		`select tgenabled from pg_trigger where tgname = 'update_question_templates_updated_at'`
	);
	return {
		trigger: g.rows[0]?.tgenabled ?? '∅',
		noeuds: new Map(q.rows.map((r) => [r.id, chemins.get(r.node ?? '') ?? '∅'])),
		dates: new Map(q.rows.map((r) => [r.id, r.updated_at.toISOString()])),
		tags: t.rows.map((r) => `${r.template_id}§${r.grade}§${r.code}`).sort()
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('Questions 2de, lot 8 : nœud et tag des modèles neufs (migration de données)', () => {
	let pg: Client;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		pg = await getPostgresClient();

		await pg.query('begin');
		await poserEtatProd(pg, prof.id);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		apres = await lireEtat(pg);
		await pg.query(extractRollback(MIGRATION));
		annule = await lireEtat(pg);
	}, 60_000);

	afterAll(async () => {
		await pg.query('rollback');
		await cleanupAllTestData();
	});

	it('chaque modèle est EXACTEMENT sur le nœud de son point', () => {
		expect(LOT.map((m) => apres.noeuds.get(m.id))).toEqual(LOT.map((m) => m.noeud));
	});

	it('chaque modèle porte EXACTEMENT son point, rien de plus', () => {
		expect(apres.tags).toEqual(LOT.map((m) => `${m.id}§2§${m.code}`).sort());
	});

	it('le trigger `updated_at` est de nouveau actif après la migration et après le rollback', () => {
		expect([apres.trigger, annule.trigger]).toEqual(['O', 'O']);
	});

	it('`updated_at` des modèles est préservé', () => {
		expect([...apres.dates.values()]).toEqual(ids.map(() => AVANT));
	});

	it('le rollback écrit dans la migration rend l’état d’avant (sans nœud ni tag)', () => {
		expect(annule.tags).toEqual([]);
		expect(LOT.map((m) => annule.noeuds.get(m.id))).toEqual(LOT.map(() => '∅'));
		expect([...annule.dates.values()]).toEqual(ids.map(() => AVANT));
	});
});

describe('Questions 2de, lot 8 : les branches d’échec de la migration', () => {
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

	it('base sans les modèles (locale) : la migration ne touche rien et passe', async () => {
		await enTransaction(async () => {
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).resolves.toBeDefined();
		});
	});

	it('TOUT ou RIEN : un modèle manquant fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query('delete from public.question_templates where id = $1', [ids[0]]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/identifiants partiellement présents : 21 modèle\(s\) sur 22/
			);
		});
	});

	it('un modèle rangé à la main depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			const parChemin = new Map<string, string>();
			for (const [id, node] of await readNodePaths(pg)) parChemin.set(node.path, id);
			await pg.query(
				'update public.question_templates set classification_node_id = $2 where id = $1',
				[ids[0], parChemin.get(LONGUEURS)]
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/modèles déjà rangés depuis le relevé : 1/
			);
		});
	});

	// La garde « déjà tagué » ne peut pas être atteinte seule : la base refuse un tag sur un modèle
	// sans nœud, et un modèle rangé entre-temps est arrêté par la garde « déjà rangé » (test ci-dessus).
	it('un tag posé à la main suppose un rangement : la base refuse un tag sans nœud', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await expect(
				pg.query(
					`insert into public.question_template_points (template_id, point_id)
					 select $1, id from public.curriculum_points where grade = '2' and code = '2-365' and archived_at is null`,
					[LOT[0].id]
				)
			).rejects.toThrow(/n'est rangé dans aucun nœud de l'arbre/);
		});
	});

	it('un point du lot archivé fait échouer la migration (résolution stricte)', async () => {
		await enTransaction(async () => {
			await poserEtatProd(pg, auteur);
			await pg.query(
				`update public.curriculum_points set archived_at = now() where grade = '2' and code = '2-480' and archived_at is null`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/chemins ou points introuvables : 0 nœud\(s\), 1 point\(s\)/
			);
		});
	});
});
