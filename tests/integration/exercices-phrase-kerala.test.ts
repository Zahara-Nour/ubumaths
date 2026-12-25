/**
 * Phrase sur l'école du Kerala dans « Approcher le sinus par un polynôme » — base locale requise
 * =============================================================================================
 *
 * Pose une copie au vrai `slug`, avec les deux phrases relevées en production dans un texte fictif,
 * puis rejoue la migration dans une transaction annulée. L'exercice n'existe qu'en production.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach, afterEach } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';

const MIGRATION = 'supabase/migrations/20261225102441_exercices_phrase_kerala.sql';
const SLUG = 'approcher-le-sinus-par-un-polynome-smyfvwy4';
const TEMOIN = 'exercice-fictif-temoin-kerala';
/** Phrases relevées en production le 2026-12-25, et celles qui les remplacent */
const PHRASES = {
	avant: {
		fr: "En Inde, l'école du Kerala connaissait déjà ces sommes avant les mathématiciens européens.",
		en: 'In India, the Kerala school already knew these sums before European mathematicians.'
	},
	apres: {
		fr: "En Inde, l'école du Kerala connaissait déjà ces sommes, attribuées à Madhava (vers 1400), plus de deux siècles avant Newton.",
		en: 'In India, the Kerala school already knew these sums, attributed to Madhava (around 1400), more than two centuries before Newton.'
	}
};
type Etat = keyof typeof PHRASES;

const variations = (etat: Etat) => [
	{
		label: 'guided',
		hints: [],
		statement_md: `Début fictif $\\sin x$. ${PHRASES[etat].fr} Suite fictive.`,
		solution_md: 'Corrigé fictif.',
		translations: {
			en: {
				statement_md: `Fictional start $\\sin x$. ${PHRASES[etat].en} Fictional end.`,
				solution_md: 'Fictional solution.'
			}
		}
	}
];

describe("phrase sur l'école du Kerala (migration de données)", () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function lireEtat(): Promise<Record<string, unknown>> {
		const { rows } = await pg.query<{ slug: string; variations: unknown }>(
			`select e.slug, v.variations from public.exercises e
			 join public.exercise_versions v on v.exercise_id = e.id where e.slug = any($1)`,
			[[SLUG, TEMOIN]]
		);
		return Object.fromEntries(rows.map((r) => [r.slug, r.variations]));
	}

	/** Le témoin porte la même phrase : il ne doit jamais bouger. */
	const attendu = (etat: Etat) => ({ [SLUG]: variations(etat), [TEMOIN]: variations('avant') });

	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	beforeEach(async () => {
		await pg.query('begin');
		// Auteur fictif, sans compte de connexion : clés étrangères et triggers coupés le temps du décor.
		await pg.query(`set local session_replication_role = replica`);
		const authorId = crypto.randomUUID();
		await pg.query(`insert into public.profiles (id, email, role) values ($1, $2, 'teacher')`, [
			authorId,
			`${authorId}@example.test`
		]);
		for (const slug of [SLUG, TEMOIN]) {
			await pg.query(
				`with e as (
					insert into public.exercises (slug, title, category, format, created_by)
					values ($1, 'Titre fictif', 'technique', 'classic', $2) returning id
				)
				insert into public.exercise_versions (exercise_id, number, variations, created_by)
				select id, 1, $3::jsonb, $2 from e`,
				[slug, authorId, JSON.stringify(variations('avant'))]
			);
		}
		await pg.query(`set local session_replication_role = origin`);
	});

	afterEach(async () => {
		await pg.query('rollback');
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
	});

	it('remplace la phrase dans les deux langues, et rien d’autre', async () => {
		expect(await lireEtat()).toEqual(attendu('avant'));
		await pg.query(sql);
		expect(await lireEtat()).toEqual(attendu('apres'));
	});

	it('le rollback écrit dans la migration rend l’état d’avant', async () => {
		await pg.query(sql);
		expect(await lireEtat()).toEqual(attendu('apres'));
		await pg.query(extractRollback(MIGRATION));
		expect(await lireEtat()).toEqual(attendu('avant'));
	});

	it.each([
		['retouché', '{0,statement_md}', `'"Énoncé réécrit"'::jsonb`],
		[
			'en double',
			'{0,translations,en,statement_md}',
			`to_jsonb(repeat(variations #>> '{0,translations,en,statement_md}', 2))`
		]
	])('refuse un texte %s depuis le relevé', async (_cas, champ, valeur) => {
		await pg.query(
			`update public.exercise_versions v set variations = jsonb_set(variations, '${champ}', ${valeur})
			 from public.exercises e where e.id = v.exercise_id and e.slug = $1`,
			[SLUG]
		);
		await expect(pg.query(sql)).rejects.toThrow(/textes changes/);
	});

	it('ignore un exercice absent', async () => {
		await pg.query(`delete from public.exercises where slug = $1`, [SLUG]);
		await pg.query(sql);
		expect(await lireEtat()).toEqual({ [TEMOIN]: variations('avant') });
	});
});
