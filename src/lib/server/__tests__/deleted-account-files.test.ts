/**
 * Fichiers des comptes supprimés : retrait du storage, et reprise hebdomadaire
 * =============================================================================
 *
 * Le SQL ne peut pas retirer un fichier du storage. La purge de conservation (C11) ne
 * fait que consigner les chemins, et la route de suppression les retire « au mieux ».
 * La tâche hebdomadaire reprend chaque suppression TERMINÉE dont `storage_removed_at`
 * est nul, retire ses fichiers, et ne date la ligne que si tout a été retiré. Elle reprend
 * aussi une suppression EN ÉCHEC, seulement quand le compte n'existe plus (écart L217,
 * David, 2026-12-21) : tant qu'il existe, les fichiers sont encore les siens.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	removeAccountFiles,
	sweepDeletedAccountFiles,
	withoutFileNames
} from '../deleted-account-files';

vi.mock('#lib/utils/logger.ts', () => ({
	createServerLogger: () => ({ info: vi.fn(), warn: vi.fn(), error: vi.fn() })
}));

// ============================================================================
// TYPES
// ============================================================================

type Result = { data: unknown; error: unknown };

interface Call {
	op: string;
	args: unknown[];
}

// ============================================================================
// VARIABLES
// ============================================================================

let calls: Call[] = [];
let pending: Result = { data: [], error: null };
/** Suppressions en échec lues (deuxième lecture du balayage). */
let pendingFailed: Result = { data: [], error: null };
/** Suppressions coupées en plein vol, restées « requested » (première lecture). */
let pendingRequested: Result = { data: [], error: null };
let updateResult: Result = { data: [{ id: 'a1' }], error: null };
/** Profil lu pour savoir si le compte d'une suppression en échec existe encore. */
let profileResult: Result = { data: [], error: null };
let removeResults: Record<string, Result> = {};
/** Numéro (à partir de 1) de l'appel à `remove` qui échoue, ou `null`. */
let failingRemoveCall: number | null = null;

// ============================================================================
// HELPERS
// ============================================================================

/** Faux client service : notes chaque appel, rend les résultats configurés. */
function serviceClient() {
	return {
		from: vi.fn((table: string) => {
			let isUpdate = false;
			let status: unknown = null;
			const chain: Record<string, unknown> = {};
			for (const op of ['select', 'eq', 'in', 'is', 'not', 'lt', 'order', 'limit']) {
				chain[op] = vi.fn((...args: unknown[]) => {
					calls.push({ op, args: table === 'profiles' ? ['profiles', ...args] : args });
					if (op === 'eq' && args[0] === 'status') status = args[1];
					return chain;
				});
			}
			chain.update = vi.fn((...args: unknown[]) => {
				calls.push({ op: 'update', args });
				isUpdate = true;
				return chain;
			});
			chain.then = (onFulfilled: (v: Result) => unknown) =>
				Promise.resolve(
					table === 'profiles'
						? profileResult
						: isUpdate
							? updateResult
							: status === 'failed'
								? pendingFailed
								: status === 'requested'
									? pendingRequested
									: pending
				).then(onFulfilled);
			return chain;
		}),
		storage: {
			from: vi.fn((bucket: string) => ({
				remove: vi.fn(async (paths: string[]) => {
					calls.push({ op: 'remove', args: [bucket, paths] });
					if (opsNamed('remove').length === failingRemoveCall) {
						return { data: null, error: { message: 'panne' } };
					}
					return removeResults[bucket] ?? { data: paths, error: null };
				})
			}))
		}
	} as never;
}

function opsNamed(op: string) {
	return calls.filter((c) => c.op === op);
}

const FILES = {
	storage_paths: {
		'chat-attachments': ['c1/a.png', 'c1/b.png'],
		'message-attachments': [],
		'bug-report-screenshots': ['u/s.png']
	}
};

// ============================================================================
// TESTS
// ============================================================================

beforeEach(() => {
	calls = [];
	pending = { data: [], error: null };
	pendingFailed = { data: [], error: null };
	pendingRequested = { data: [], error: null };
	updateResult = { data: [{ id: 'a1' }], error: null };
	profileResult = { data: [], error: null };
	removeResults = {};
	failingRemoveCall = null;
});

describe('removeAccountFiles', () => {
	it('retire chaque bucket non vide par ses chemins exacts', async () => {
		const result = await removeAccountFiles(serviceClient(), FILES);

		expect(result).toEqual({ ok: true, removed: 3 });
		expect(opsNamed('remove').map((c) => c.args)).toEqual([
			['chat-attachments', ['c1/a.png', 'c1/b.png']],
			['bug-report-screenshots', ['u/s.png']]
		]);
	});

	it('un bucket en erreur rend ok: false, les autres sont quand même retirés', async () => {
		removeResults['chat-attachments'] = { data: null, error: { message: 'panne' } };

		const result = await removeAccountFiles(serviceClient(), FILES);

		expect(result).toEqual({ ok: false, removed: 1 });
		expect(opsNamed('remove')).toHaveLength(2);
	});

	// Audit de la PR de T34 : le dossier des captures d'un élève peut compter des milliers
	// de fichiers, et l'API du stockage plafonne le nombre de noms par appel. En un seul
	// appel, tout échouait, et le cron réessayait sans fin.
	it('retire un gros dossier par tranches de 1000 noms au plus', async () => {
		const chemins = Array.from({ length: 2500 }, (_, i) => `zz-eleve/${i}.png`);
		const result = await removeAccountFiles(serviceClient(), {
			storage_paths: { 'bug-report-screenshots': chemins }
		});

		expect(result).toEqual({ ok: true, removed: 2500 });
		const tranches = opsNamed('remove').map((c) => c.args[1] as string[]);
		expect(tranches.map((t) => t.length)).toEqual([1000, 1000, 500]);
		expect(tranches.flat()).toEqual(chemins);
	});

	it('une tranche en erreur rend ok: false, les autres sont quand même retirées', async () => {
		failingRemoveCall = 1;
		const chemins = Array.from({ length: 1500 }, (_, i) => `zz-eleve/${i}.png`);
		const result = await removeAccountFiles(serviceClient(), {
			storage_paths: { 'bug-report-screenshots': chemins }
		});

		expect(result).toEqual({ ok: false, removed: 500 });
		expect(opsNamed('remove')).toHaveLength(2);
	});

	it('chemins illisibles : ok: false, rien n’est retiré', async () => {
		const result = await removeAccountFiles(serviceClient(), { autre: 1 });

		expect(result).toEqual({ ok: false, removed: 0 });
		expect(opsNamed('remove')).toEqual([]);
	});

	it('aucun fichier : ok, rien à retirer', async () => {
		const result = await removeAccountFiles(serviceClient(), {
			storage_paths: { 'chat-attachments': [] }
		});

		expect(result).toEqual({ ok: true, removed: 0 });
	});
});

describe('withoutFileNames', () => {
	it('vide les noms, garde les compteurs', () => {
		expect(withoutFileNames({ messages_deleted: 3, ...FILES })).toEqual({
			messages_deleted: 3,
			storage_paths: {}
		});
		expect(withoutFileNames(null)).toBeNull();
	});
});

describe('sweepDeletedAccountFiles', () => {
	it('lit à part, chacune sa limite, les suppressions coupées, terminées, en échec', async () => {
		await sweepDeletedAccountFiles(serviceClient());

		expect(opsNamed('eq').map((c) => c.args)).toEqual([
			['status', 'requested'],
			['status', 'completed'],
			['status', 'failed']
		]);
		expect(opsNamed('limit')).toHaveLength(3);
		expect(calls).toContainEqual({ op: 'is', args: ['storage_removed_at', null] });
	});

	// Revue de la PR : des échecs en attente ne doivent pas empêcher de reprendre une
	// suppression terminée.
	it('cent suppressions en échec en attente n’empêchent pas une terminée d’être reprise', async () => {
		pendingFailed = {
			data: Array.from({ length: 100 }, (_, i) => ({
				id: `f${i}`,
				status: 'failed',
				user_id: `zz-eleve-${i}`,
				cleanup_result: FILES
			})),
			error: null
		};
		profileResult = { data: [{ id: 'vivant' }], error: null };
		pending = { data: [{ id: 'a1', status: 'completed', cleanup_result: FILES }], error: null };

		const result = await sweepDeletedAccountFiles(serviceClient());

		expect(result).toMatchObject({ cleared: 1, kept: 100 });
	});

	describe('suppression en échec (écart L217)', () => {
		const ECHEC = { id: 'a1', status: 'failed', user_id: 'zz-eleve', cleanup_result: FILES };
		// Les suppressions en échec viennent de la deuxième lecture.

		it('compte disparu (l’élève a recommencé et réussi) : fichiers retirés, ligne datée', async () => {
			pendingFailed = { data: [ECHEC], error: null };

			const result = await sweepDeletedAccountFiles(serviceClient());

			expect(calls).toContainEqual({ op: 'eq', args: ['profiles', 'id', 'zz-eleve'] });
			expect(result).toEqual({
				checked: 1,
				cleared: 1,
				failed: 0,
				files: 3,
				kept: 0,
				interrupted: 0
			});
			const [update] = opsNamed('update');
			// Le compte n'existe plus : la trace perd son identifiant.
			expect(update.args[0]).toEqual({
				storage_removed_at: expect.any(String),
				cleanup_result: { storage_paths: {} },
				user_id: null
			});
		});

		it('compte encore là : rien n’est retiré, la ligne attend', async () => {
			pendingFailed = { data: [ECHEC], error: null };
			profileResult = { data: [{ id: 'zz-eleve' }], error: null };

			const result = await sweepDeletedAccountFiles(serviceClient());

			expect(result).toEqual({
				checked: 1,
				cleared: 0,
				failed: 0,
				files: 0,
				kept: 1,
				interrupted: 0
			});
			expect(opsNamed('remove')).toEqual([]);
			expect(opsNamed('update')).toEqual([]);
		});

		it('lecture du profil en erreur : rien n’est retiré, compté en échec', async () => {
			pendingFailed = { data: [ECHEC], error: null };
			profileResult = { data: null, error: { message: 'panne' } };

			const result = await sweepDeletedAccountFiles(serviceClient());

			expect(result).toMatchObject({ cleared: 0, failed: 1, kept: 0 });
			expect(opsNamed('remove')).toEqual([]);
		});

		it('compte inconnu (aucun identifiant) : rien n’est retiré, la ligne attend', async () => {
			pendingFailed = { data: [{ ...ECHEC, user_id: null }], error: null };

			const result = await sweepDeletedAccountFiles(serviceClient());

			expect(result).toMatchObject({ cleared: 0, failed: 0, kept: 1 });
			expect(opsNamed('remove')).toEqual([]);
		});
	});

	describe('suppression coupée en plein vol (restée « requested »)', () => {
		const COUPEE = { id: 'r1', status: 'requested', user_id: 'zz-eleve', cleanup_result: FILES };

		it('compte disparu : terminée et anonymisée', async () => {
			pendingRequested = { data: [COUPEE], error: null };
			const result = await sweepDeletedAccountFiles(serviceClient());
			expect(result).toMatchObject({ interrupted: 1, failed: 0 });
			expect(opsNamed('update')[0].args[0]).toEqual({
				status: 'completed',
				completed_at: expect.any(String),
				user_id: null,
				ip_address: null,
				user_agent: null
			});
		});

		it.each([
			['compte présent', 'zz-eleve', [{ id: 'zz-eleve' }]],
			['compte inconnu', null, []]
		])('%s : en échec, aucun fichier retiré', async (_cas, userId, profils) => {
			pendingRequested = { data: [{ ...COUPEE, user_id: userId }], error: null };
			profileResult = { data: profils, error: null };
			await sweepDeletedAccountFiles(serviceClient());
			expect(opsNamed('update').map((c) => c.args[0])).toEqual([
				{
					status: 'failed',
					completed_at: expect.any(String),
					error_message: 'Suppression interrompue'
				}
			]);
			expect(opsNamed('remove')).toEqual([]);
		});

		it('profil illisible : rien n’est écrit, compté en échec', async () => {
			pendingRequested = { data: [COUPEE], error: null };
			profileResult = { data: null, error: { message: 'panne' } };
			const result = await sweepDeletedAccountFiles(serviceClient());
			expect(result).toMatchObject({ checked: 1, failed: 1 });
			expect(opsNamed('update')).toEqual([]);
		});

		it('lecture en erreur : l’erreur remonte', async () => {
			pendingRequested = { data: null, error: { message: 'panne' } };
			await expect(sweepDeletedAccountFiles(serviceClient())).rejects.toThrow();
		});
	});

	it('date la ligne quand tous ses fichiers sont retirés', async () => {
		pending = { data: [{ id: 'a1', cleanup_result: FILES }], error: null };

		const result = await sweepDeletedAccountFiles(serviceClient());

		expect(result).toEqual({
			checked: 1,
			cleared: 1,
			failed: 0,
			files: 3,
			kept: 0,
			interrupted: 0
		});
		const [update] = opsNamed('update');
		expect(update.args[0]).toEqual({
			storage_removed_at: expect.any(String),
			cleanup_result: { storage_paths: {} }
		});
	});

	it('ne date pas la ligne si un retrait échoue : elle sera reprise la semaine suivante', async () => {
		pending = { data: [{ id: 'a1', cleanup_result: FILES }], error: null };
		removeResults['bug-report-screenshots'] = { data: null, error: { message: 'panne' } };

		const result = await sweepDeletedAccountFiles(serviceClient());

		expect(result).toMatchObject({ checked: 1, cleared: 0, failed: 1 });
		expect(opsNamed('update')).toEqual([]);
	});

	it('une date non écrite (zéro ligne rendue) compte comme un échec', async () => {
		pending = { data: [{ id: 'a1', cleanup_result: FILES }], error: null };
		updateResult = { data: [], error: null };

		const result = await sweepDeletedAccountFiles(serviceClient());

		expect(result).toMatchObject({ cleared: 0, failed: 1 });
	});

	it('lecture des suppressions en erreur : l’erreur remonte (pas de faux « rien à faire »)', async () => {
		pending = { data: null, error: { message: 'panne' } };

		await expect(sweepDeletedAccountFiles(serviceClient())).rejects.toThrow();
	});
});
