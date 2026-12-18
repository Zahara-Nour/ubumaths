/**
 * Jeux de classe lancés du dashboard prof : partie ouverte de la classe et séries
 * du prof (chantier grand-prix-dashboard, phase 0 du 2026-12-18).
 */
import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { ClassGameLaunchError, readClassGameLaunch } from '../launch-context';

const TEACHER = '22222222-2222-4222-8222-222222222222';
const CLASS_ID = '55555555-5555-4555-8555-555555555555';
const RACE_ID = '11111111-1111-4111-8111-111111111111';
const BATTLE_ID = '66666666-6666-4666-8666-666666666666';
const NOW = Date.parse('2026-12-18T10:00:00Z');

interface Appel {
	table: string;
	filtres: Array<[string, string, unknown]>;
	ordre: Array<[string, unknown]>;
}

type Reponse = { data: unknown; error: unknown };

/** Faux client utilisateur : une réponse par table, chaque appel est noté */
function fauxClient(reponses: Record<string, Reponse>) {
	const appels: Appel[] = [];
	const client = {
		from(table: string) {
			const appel: Appel = { table, filtres: [], ordre: [] };
			appels.push(appel);
			const resultat = () => Promise.resolve(reponses[table] ?? { data: null, error: null });
			const chaine: Record<string, unknown> = {
				select: () => chaine,
				eq: (col: string, val: unknown) => {
					appel.filtres.push(['eq', col, val]);
					return chaine;
				},
				neq: (col: string, val: unknown) => {
					appel.filtres.push(['neq', col, val]);
					return chaine;
				},
				order: (col: string, opts: unknown) => {
					appel.ordre.push([col, opts]);
					return chaine;
				},
				limit: () => chaine,
				maybeSingle: resultat
			};
			// Comme une requête Supabase : la chaîne s'attend directement
			chaine.then = (ok: (v: unknown) => unknown, ko: (e: unknown) => unknown) =>
				resultat().then(ok, ko);
			return chaine;
		}
	};
	return { client: client as unknown as SupabaseClient<Database>, appels };
}

const OK_CLASS = { data: { id: CLASS_ID }, error: null };
const SERIES = {
	data: [
		{ id: 'a', title: 'Relatifs : additions' },
		{ id: 'b', title: 'Fractions' }
	],
	error: null
};

describe('readClassGameLaunch', () => {
	it('aucune partie ouverte : séries du prof, les plus récentes en premier', async () => {
		const { client, appels } = fauxClient({
			classes: OK_CLASS,
			grand_prix_races: { data: [], error: null },
			czar_battles: { data: [], error: null },
			series: SERIES
		});
		const result = await readClassGameLaunch(client, TEACHER, CLASS_ID, 'grand_prix', NOW);
		expect(result).toEqual({
			openGame: null,
			series: [
				{ id: 'a', title: 'Relatifs : additions' },
				{ id: 'b', title: 'Fractions' }
			]
		});
		const series = appels.find((a) => a.table === 'series');
		expect(series?.filtres).toContainEqual(['eq', 'created_by', TEACHER]);
		expect(series?.ordre).toEqual([['updated_at', { ascending: false }]]);
	});

	it('course ouverte dans la classe : elle est rendue', async () => {
		const { client, appels } = fauxClient({
			classes: OK_CLASS,
			grand_prix_races: { data: [{ id: RACE_ID }], error: null },
			czar_battles: { data: [], error: null },
			series: SERIES
		});
		const result = await readClassGameLaunch(client, TEACHER, CLASS_ID, 'grand_prix', NOW);
		expect(result.openGame).toEqual({ kind: 'grand_prix', id: RACE_ID });
		const races = appels.find((a) => a.table === 'grand_prix_races');
		expect(races?.filtres).toContainEqual(['eq', 'class_id', CLASS_ID]);
		expect(races?.filtres).toContainEqual(['neq', 'status', 'finished']);
	});

	it('bataille ouverte : rendue pour le bouton Czar comme pour le Grand Prix', async () => {
		const ouverte = {
			data: [{ id: BATTLE_ID, status: 'running', ends_at: '2026-12-18T10:05:00Z' }],
			error: null
		};
		for (const game of ['czar', 'grand_prix'] as const) {
			const { client } = fauxClient({
				classes: OK_CLASS,
				grand_prix_races: { data: [], error: null },
				czar_battles: ouverte,
				series: SERIES
			});
			const result = await readClassGameLaunch(client, TEACHER, CLASS_ID, game, NOW);
			expect(result.openGame).toEqual({ kind: 'czar', id: BATTLE_ID });
		}
	});

	it('bataille au sablier vide : ne bloque pas le Grand Prix, mais le bouton Czar y mène', async () => {
		const videe = {
			data: [{ id: BATTLE_ID, status: 'running', ends_at: '2026-12-18T09:59:00Z' }],
			error: null
		};
		const reponses = {
			classes: OK_CLASS,
			grand_prix_races: { data: [], error: null },
			czar_battles: videe,
			series: SERIES
		};
		const gp = await readClassGameLaunch(
			fauxClient(reponses).client,
			TEACHER,
			CLASS_ID,
			'grand_prix',
			NOW
		);
		expect(gp.openGame).toBeNull();
		const czar = await readClassGameLaunch(
			fauxClient(reponses).client,
			TEACHER,
			CLASS_ID,
			'czar',
			NOW
		);
		expect(czar.openGame).toEqual({ kind: 'czar', id: BATTLE_ID });
	});

	it('bataille en salle d’attente (sans sablier) : elle bloque le Grand Prix', async () => {
		const { client } = fauxClient({
			classes: OK_CLASS,
			grand_prix_races: { data: [], error: null },
			czar_battles: { data: [{ id: BATTLE_ID, status: 'lobby', ends_at: null }], error: null },
			series: SERIES
		});
		const result = await readClassGameLaunch(client, TEACHER, CLASS_ID, 'grand_prix', NOW);
		expect(result.openGame).toEqual({ kind: 'czar', id: BATTLE_ID });
	});

	it('classe invisible pour ce prof (RLS) : 404, rien d’autre n’est lu', async () => {
		const { client, appels } = fauxClient({ classes: { data: null, error: null } });
		await expect(readClassGameLaunch(client, TEACHER, CLASS_ID, 'czar', NOW)).rejects.toMatchObject(
			{ status: 404 }
		);
		expect(appels.map((a) => a.table)).toEqual(['classes']);
	});

	it('lecture en échec : 500 en ClassGameLaunchError', async () => {
		const { client } = fauxClient({
			classes: OK_CLASS,
			grand_prix_races: { data: null, error: { message: 'panne' } },
			czar_battles: { data: [], error: null },
			series: SERIES
		});
		const echec = readClassGameLaunch(client, TEACHER, CLASS_ID, 'grand_prix', NOW);
		await expect(echec).rejects.toBeInstanceOf(ClassGameLaunchError);
		await expect(echec).rejects.toMatchObject({ status: 500 });
	});

	it('aucune série : liste vide', async () => {
		const { client } = fauxClient({
			classes: OK_CLASS,
			grand_prix_races: { data: [], error: null },
			czar_battles: { data: [], error: null },
			series: { data: [], error: null }
		});
		const result = await readClassGameLaunch(client, TEACHER, CLASS_ID, 'czar', NOW);
		expect(result.series).toEqual([]);
	});
});
