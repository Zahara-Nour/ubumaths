/**
 * Question d'un signalement, jointe à la lecture par l'admin : le modèle d'un contrôle, d'un Grand
 * Prix ou d'un Czar n'est jamais écrit dans le signalement, que son auteur peut relire.
 */

import { describe, expect, it } from 'vitest';
import type { Json } from '#lib/types/database.ts';
import type { WorkInProgress } from '#lib/types/bug-reports.ts';
import { attachReportWork, replayReportWork } from '../bug-report-work';

const ELEVE = '550e8400-e29b-41d4-a716-446655440001';
const AUTRE = '550e8400-e29b-41d4-a716-446655440002';
const PARTIE = '550e8400-e29b-41d4-a716-446655440010';
const MODELE = '550e8400-e29b-41d4-a716-446655440020';

type Row = Record<string, unknown>;

/** Client qui filtre pour de vrai : un filtre oublié se voit. */
function fakeService(tables: Record<string, Row[]>, failing: string[] = []) {
	const asked: string[] = [];
	const from = (table: string) => {
		asked.push(table);
		let rows = tables[table] ?? [];
		const chain = {
			select: () => chain,
			eq: (column: string, value: unknown) => {
				rows = rows.filter((row) => row[column] === value);
				return chain;
			},
			maybeSingle: async () =>
				failing.includes(table)
					? { data: null, error: { message: 'panne' } }
					: { data: rows[0] ?? null, error: null }
		};
		return chain;
	};
	return { client: { from } as never, asked };
}

const TABLES = {
	test_sessions: [{ id: PARTIE, user_id: ELEVE }],
	grand_prix_riders: [{ race_id: PARTIE, student_id: ELEVE }],
	czar_fighters: [{ battle_id: PARTIE, student_id: ELEVE }],
	evaluation_attempt_questions: [
		{
			test_session_id: PARTIE,
			position: 3,
			template_id: MODELE,
			seed: 42,
			instance: { title: 'Doubles', selectedVariationIndex: 1 }
		}
	],
	grand_prix_questions: [
		{ race_id: PARTIE, position: 3, template_id: MODELE, seed: 43, instance: null }
	],
	czar_questions: [
		{ battle_id: PARTIE, position: 3, template_id: MODELE, seed: 44, instance: null }
	]
};

function report(work: unknown, userId = ELEVE) {
	return { user_id: userId, session_context: { appVersion: '1', work } as Json };
}

function hidden(kind: string, over: Row = {}) {
	return {
		kind: 'question',
		statement: 'Énoncé',
		source: { kind, id: PARTIE, position: 3 },
		...over
	};
}

function workOf(r: { session_context: Json | null }): WorkInProgress[] | undefined {
	return (r.session_context as { work?: WorkInProgress[] }).work;
}

describe('attachReportWork', () => {
	it.each([
		['assessment', 42],
		['grand-prix', 43],
		['czar', 44]
	])('%s : modèle et graine retrouvés', async (kind, seed) => {
		const r = report([hidden(kind)]);
		await attachReportWork([r], fakeService(TABLES).client);
		expect(workOf(r)?.[0]).toMatchObject({ id: MODELE, seed, statement: 'Énoncé' });
	});

	it('variation et titre lus dans la question gardée', async () => {
		const r = report([hidden('assessment')]);
		await attachReportWork([r], fakeService(TABLES).client);
		expect(workOf(r)?.[0]).toMatchObject({ title: 'Doubles', variation: 1 });
	});

	it.each(['assessment', 'grand-prix', 'czar'])(
		'%s où l’auteur n’était pas : rien n’est retrouvé',
		async (kind) => {
			const r = report([hidden(kind)], AUTRE);
			await attachReportWork([r], fakeService(TABLES).client);
			expect(workOf(r)?.[0]).toEqual(hidden(kind));
		}
	);

	it('partie purgée ou base en panne : le signalement reste lisible', async () => {
		for (const service of [
			fakeService({}),
			fakeService(TABLES, ['czar_questions']),
			fakeService(TABLES, ['czar_fighters'])
		]) {
			const r = report([hidden('czar')]);
			await attachReportWork([r], service.client);
			expect(workOf(r)?.[0]).toEqual(hidden('czar'));
		}
	});

	it('travail mal formé : retiré, sans toucher au reste du contexte', async () => {
		const r = report({ length: 1 });
		await attachReportWork([r], fakeService(TABLES).client);
		expect(r.session_context).toEqual({ appVersion: '1' });
	});

	it('même partie dans plusieurs signalements : lue une fois', async () => {
		const service = fakeService(TABLES);
		await attachReportWork([report([hidden('czar')]), report([hidden('czar')])], service.client);
		expect(service.asked.filter((table) => table === 'czar_questions')).toHaveLength(1);
	});

	it('repère sans suite : la graine envoyée avec lui est écartée', async () => {
		const r = report([hidden('czar', { id: MODELE, seed: 7 })], AUTRE);
		await attachReportWork([r], fakeService(TABLES).client);
		expect(workOf(r)?.[0]).toMatchObject({ id: MODELE });
		expect(workOf(r)?.[0]).not.toHaveProperty('seed');
	});

	it('liste démesurée : lectures bornées', async () => {
		const service = fakeService(TABLES);
		const reports = Array.from({ length: 300 }, (_, position) =>
			report([hidden('czar', { source: { kind: 'czar', id: PARTIE, position } })])
		);
		await attachReportWork(reports, service.client);
		expect(service.asked.length).toBeLessThanOrEqual(100);
	});

	it('signalement sans contexte : inchangé', async () => {
		const r = { user_id: ELEVE, session_context: null };
		await attachReportWork([r], fakeService(TABLES).client);
		expect(r.session_context).toBeNull();
	});

	it('question ordinaire : aucune lecture', async () => {
		const service = fakeService(TABLES);
		const r = report([{ kind: 'question', id: MODELE, seed: 5 }]);
		await attachReportWork([r], service.client);
		expect(service.asked).toEqual([]);
		expect(workOf(r)).toEqual([{ kind: 'question', id: MODELE, seed: 5 }]);
	});
});

describe('replayReportWork', () => {
	const REPORT = { user_id: ELEVE, created_at: '2026-12-23T08:00:00.000Z' };
	const qcm = {
		templateId: MODELE,
		statement: '2 + 2 ?',
		blanks: [
			{
				expectedAnswer: '1',
				type: 'choice',
				choice: { choices: ['3', '4'], order: [1, 0], multiple: false }
			}
		]
	};
	const service = () =>
		fakeService({
			...TABLES,
			czar_questions: [
				{ battle_id: PARTIE, position: 3, template_id: MODELE, seed: 44, instance: qcm }
			]
		}).client;
	const work = hidden('czar', { answer: ['4'], values: ['0'] }) as unknown as WorkInProgress;

	it('jeu en cours : la question posée, et le choix coché ramené à son vrai rang', async () => {
		const replay = await replayReportWork(service(), REPORT, work, service());
		expect(replay).toMatchObject({ ok: true, values: ['1'], warning: null });
	});

	it('jeu corrigé : le serveur a déjà remis les choix dans l’ordre', async () => {
		const corrected: WorkInProgress = { ...work, correction: { verdict: 'incorrect' as const } };
		const replay = await replayReportWork(service(), REPORT, corrected, service());
		expect(replay).toMatchObject({ ok: true, values: ['0'] });
	});

	it('réponse sans sa forme brute : annoncée, jamais rejouée de travers', async () => {
		const { values: _values, ...readable } = work;
		const replay = await replayReportWork(service(), REPORT, readable, service());
		expect(replay).toMatchObject({ ok: true, values: null, unreplayable: true });
	});

	it('auteur absent de la partie : refus', async () => {
		const replay = await replayReportWork(
			service(),
			{ ...REPORT, user_id: AUTRE },
			work,
			service()
		);
		expect(replay.ok).toBe(false);
	});

	it.each([
		['modèle supprimé', { kind: 'question', id: MODELE, seed: 5 }],
		['tirage inconnu', { kind: 'question', id: MODELE }]
	])('%s : un message, pas une panne', async (_cas, item) => {
		const none = fakeService({}).client;
		const replay = await replayReportWork(none, REPORT, item as WorkInProgress, none);
		expect(replay).toMatchObject({ ok: false, message: expect.any(String) });
	});
});
