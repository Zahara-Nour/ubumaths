/**
 * Carnet et relance de Python (V262) : quand une cellule boucle sans fin,
 * l'exécuteur arrête le worker et en relance un neuf. Les cellules en file
 * (« Tout exécuter ») ne doivent pas hériter de l'erreur de la première, ni
 * être marquées exécutées : la file est vidée.
 */
import { describe, expect, it, vi } from 'vitest';
import type { PythonNotebook } from '#lib/types/notebook.ts';

const ARRET = 'Ton programme tourne depuis plus de 30 secondes : il a été arrêté';

const created: Array<{
	execute: ReturnType<typeof vi.fn>;
	isReady: boolean;
	isExecuting: boolean;
	stderr: string;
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
		execute = vi.fn(() => {
			if (!this.isReady) return;
			this.isExecuting = true;
		});
		initPyodide = vi.fn();
		validateExercise = vi.fn(async () => ({ success: true }));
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

function codeCell(id: string, source: string) {
	return { id, type: 'code', source, execution_count: null, outputs: [], state: 'idle' };
}

function makeNotebook(): PythonNotebook {
	return {
		id: '00000000-0000-4000-8000-000000000002',
		title: 'Carnet',
		content: {
			cells: [
				codeCell('c1', 'while True:\n    pass'),
				codeCell('c2', 'print(2)'),
				codeCell('c3', 'print(3)')
			]
		}
	} as unknown as PythonNotebook;
}

describe('NotebookStore — relance de Python (V262)', () => {
	it('Tout exécuter : après l’arrêt de la 1re cellule, les suivantes ne sont ni lancées ni marquées en erreur', async () => {
		vi.useFakeTimers();
		const store = new NotebookStore();
		store.notebook = makeNotebook();
		store.initPyodide();
		const executor = created[0];

		const run = store.executeAllCells();
		expect(executor.execute).toHaveBeenCalledTimes(1);

		// Délai atteint : l'exécuteur arrête le worker et relance Python
		executor.stderr = ARRET;
		executor.isExecuting = false;
		executor.isReady = false;
		await vi.advanceTimersByTimeAsync(1_000);
		await run;

		expect(store.cells[0].state).toBe('error');
		expect(store.cells[1].state).toBe('idle');
		expect(store.cells[2].state).toBe('idle');
		expect(store.cells[1].outputs).toEqual([]);
		expect(store.executionQueue).toEqual([]);
		vi.useRealTimers();
	});
});
