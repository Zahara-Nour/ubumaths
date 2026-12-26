/**
 * V265 — copie d'un élève d'un carnet assigné (décisions de David, 2026-12-18) :
 * les vérifications faites dans la copie (lecture, enregistrement, indice
 * révélé) vont au carnet d'origine, pour le suivi du prof. Sans
 * `checkpointNotebookId`, elles restent sur le carnet ouvert.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import type { PythonNotebook } from '#lib/types/notebook.ts';

const created: Array<{
	execute: ReturnType<typeof vi.fn>;
	initPyodide: ReturnType<typeof vi.fn>;
	validateExercise: ReturnType<typeof vi.fn>;
}> = [];

vi.mock('#lib/shared/python/index.ts', () => {
	class FakeNotebookExecutor {
		isReady = true;
		isExecuting = false;
		isLoading = false;
		hasError = false;
		loadingProgress = 100;
		loadingStage = '';
		stdout = '';
		stderr = '';
		errorLine = null;
		plotData = null;
		latexOutput = null;
		plotlyData = null;
		execute = vi.fn();
		initPyodide = vi.fn();
		validateExercise = vi.fn(async () => ({ valid: true, testResults: [] }));
		requestCompletion = vi.fn(async () => []);
		getContextId = () => 'ctx';
		destroy = vi.fn();
		constructor() {
			created.push(this);
		}
	}
	return { NotebookExecutor: FakeNotebookExecutor };
});

const { NotebookStore } = await import('#lib/stores/notebookStore.svelte.ts');

function makeNotebook(): PythonNotebook {
	return {
		id: '00000000-0000-4000-8000-000000000001',
		title: 'Carnet',
		content: {
			cells: [
				{
					id: 'c1',
					type: 'code',
					source: 'print(1)',
					execution_count: null,
					outputs: [],
					state: 'idle'
				},
				{
					id: 'k1',
					type: 'checkpoint',
					source: '',
					execution_count: null,
					outputs: [],
					state: 'idle',
					checkpoint: { mode: 'assert', code: 'assert True' }
				}
			]
		}
	} as unknown as PythonNotebook;
}

beforeEach(() => {
	created.length = 0;
});
afterEach(() => {
	vi.unstubAllGlobals();
});

const ORIGIN = '00000000-0000-4000-8000-00000000000a';

function stubFetch() {
	const calls: string[] = [];
	vi.stubGlobal(
		'fetch',
		vi.fn(async (url: string) => {
			calls.push(url);
			return new Response(JSON.stringify({ runs: [] }), { status: 200 });
		})
	);
	return calls;
}

describe('NotebookStore — carnet des vérifications', () => {
	it('copie d’élève : vérifications lues et enregistrées sous le carnet d’origine', async () => {
		const calls = stubFetch();
		const store = new NotebookStore();
		store.notebook = makeNotebook();
		store.checkpointNotebookId = ORIGIN;
		store.initPyodide();

		await store.loadCheckpointRuns();
		await store.runCheckpoint('k1');

		expect(calls).toEqual([
			`/api/python-notebooks/${ORIGIN}/checkpoint-runs`,
			`/api/python-notebooks/${ORIGIN}/checkpoint-runs`
		]);
	});

	it('carnet ordinaire : vérifications sous le carnet ouvert', async () => {
		const calls = stubFetch();
		const store = new NotebookStore();
		store.notebook = makeNotebook();
		store.initPyodide();

		await store.loadCheckpointRuns();
		await store.runCheckpoint('k1');

		const own = makeNotebook().id;
		expect(calls).toEqual([
			`/api/python-notebooks/${own}/checkpoint-runs`,
			`/api/python-notebooks/${own}/checkpoint-runs`
		]);
	});
});
