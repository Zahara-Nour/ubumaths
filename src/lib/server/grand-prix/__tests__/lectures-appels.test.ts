/**
 * Grand Prix : nombre d'appels à la base des deux relectures toutes les 12 s
 * (état du cavalier, tableau du prof). Chantier grand-prix-requetes : moins
 * d'allers-retours, mêmes réponses, mêmes refus.
 */
import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { GrandPrixError, readRaceBoard, readRiderState } from '../race';
import type { RaceActors } from '../race';

const RACE_ID = '11111111-1111-4111-8111-111111111111';
const TEACHER = '22222222-2222-4222-8222-222222222222';
const STUDENT = '33333333-3333-4333-8333-333333333333';
const OTHER_TEACHER = '44444444-4444-4444-8444-444444444444';

interface Appel {
	table: string;
	select: string;
	filtres: Array<[string, unknown]>;
}

/** Faux client de service : une réponse par table, chaque `from` est compté */
function fauxService(reponses: Record<string, unknown>) {
	const appels: Appel[] = [];
	const client = {
		from(table: string) {
			const appel: Appel = { table, select: '', filtres: [] };
			appels.push(appel);
			const chaine: Record<string, unknown> = {};
			const resultat = () => {
				const r = reponses[table];
				return Promise.resolve(
					r && typeof r === 'object' && 'count' in (r as object)
						? { data: null, error: null, count: (r as { count: number }).count }
						: { data: r ?? null, error: null }
				);
			};
			chaine.select = (colonnes: string) => {
				appel.select = colonnes;
				return chaine;
			};
			chaine.eq = (col: string, val: unknown) => {
				appel.filtres.push([col, val]);
				return chaine;
			};
			chaine.order = () => chaine;
			chaine.maybeSingle = resultat;
			chaine.single = resultat;
			chaine.then = (ok: (v: unknown) => unknown, ko: (e: unknown) => unknown) =>
				resultat().then(ok, ko);
			return chaine;
		}
	};
	return { client: client as unknown as SupabaseClient<Database>, appels };
}

function acteurs(service: SupabaseClient<Database>, userId: string): RaceActors {
	return {
		userClient: service,
		service,
		userId,
		role: 'student',
		announce: async () => {}
	};
}

const cavalier = {
	team_index: 1,
	race_name: 'Étoile',
	next_position: 0,
	correct_count: 0,
	wrong_count: 0,
	stumbled_until: null
};
const course = {
	id: RACE_ID,
	teacher_id: TEACHER,
	status: 'running',
	format: 'teams',
	question_count: 5,
	winner_team: null
};
const question = {
	template_id: 't1',
	instance: { seed: 's', statement: 'Calcule', answer: '2' }
};

describe('readRiderState : appels à la base', () => {
	it("course en cours : l'état tient en 2 appels (cavalier + course, puis question)", async () => {
		const { client, appels } = fauxService({
			grand_prix_races: { ...course, grand_prix_riders: [cavalier] },
			grand_prix_questions: question
		});
		const etat = await readRiderState(acteurs(client, STUDENT), RACE_ID);
		expect(etat.raceName).toBe('Étoile');
		expect(appels.map((a) => a.table)).toEqual(['grand_prix_races', 'grand_prix_questions']);
		// L'appartenance reste filtrée par l'élève de la session
		expect(appels[0].filtres).toContainEqual(['grand_prix_riders.student_id', STUDENT]);
		expect(appels[0].filtres).toContainEqual(['id', RACE_ID]);
	});

	it('course finie : cavalier + course, puis écuries (2 appels)', async () => {
		const { client, appels } = fauxService({
			grand_prix_races: { ...course, status: 'finished', grand_prix_riders: [cavalier] },
			grand_prix_teams: [{ team_index: 1, strides: 3, finish_line: 3 }]
		});
		const etat = await readRiderState(acteurs(client, STUDENT), RACE_ID);
		expect(etat.summary?.place).toBe(1);
		expect(appels.map((a) => a.table)).toEqual(['grand_prix_races', 'grand_prix_teams']);
	});

	it('pas cavalier (ou course inconnue) : 404 après un seul appel', async () => {
		const { client, appels } = fauxService({});
		const erreur = await readRiderState(acteurs(client, STUDENT), RACE_ID).catch((e) => e);
		expect(erreur).toBeInstanceOf(GrandPrixError);
		expect((erreur as GrandPrixError).status).toBe(404);
		expect(appels).toHaveLength(1);
	});
});

describe('readRaceBoard : appels à la base', () => {
	const tableau = {
		id: RACE_ID,
		teacher_id: TEACHER,
		status: 'lobby',
		format: 'teams',
		join_code: 'ABCD',
		title: 'Ma série',
		strides_per_rider: 3,
		winner_team: null,
		started_at: null,
		class_id: 'c1',
		classes: { name: '5e A' },
		grand_prix_riders: [{ team_index: 2, race_name: 'Orage', joined_at: 'x' }],
		grand_prix_teams: [
			{ team_index: 2, strides: 0, finish_line: 9 },
			{ team_index: 1, strides: 0, finish_line: 9 }
		]
	};

	it('le tableau tient en 2 appels (course et ses liens, puis signalements)', async () => {
		const { client, appels } = fauxService({
			grand_prix_races: tableau,
			grand_prix_flags: { count: 4 }
		});
		const t = await readRaceBoard(acteurs(client, TEACHER), RACE_ID);
		expect(appels.map((a) => a.table)).toEqual(['grand_prix_races', 'grand_prix_flags']);
		expect(t.className).toBe('5e A');
		expect(t.riders).toEqual([{ teamIndex: 2, raceName: 'Orage' }]);
		expect(t.teams.map((x) => x.teamIndex)).toEqual([1, 2]);
		expect(t.flagCount).toBe(4);
		// Jamais l'identifiant d'un élève dans ce qui est demandé
		expect(appels[0].select).not.toContain('student_id');
	});

	it("une course d'un autre prof : 404 sans autre lecture", async () => {
		const { client, appels } = fauxService({ grand_prix_races: tableau });
		const erreur = await readRaceBoard(acteurs(client, OTHER_TEACHER), RACE_ID).catch((e) => e);
		expect((erreur as GrandPrixError).status).toBe(404);
		expect(appels).toHaveLength(1);
	});

	it('course introuvable : 404', async () => {
		const { client } = fauxService({});
		const erreur = await readRaceBoard(acteurs(client, TEACHER), RACE_ID).catch((e) => e);
		expect((erreur as GrandPrixError).status).toBe(404);
	});
});
