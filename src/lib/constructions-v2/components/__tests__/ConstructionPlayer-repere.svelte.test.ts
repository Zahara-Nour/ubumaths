/**
 * Repère sur demande — chantier `constructions-bibliotheque` (décision de David, 2026-12-09).
 *
 * Une construction n'affiche ni grille, ni axes, ni les projections pointillées d'un point
 * libre qui apparaît, sauf si son script écrit `@repere`. L'éditeur (`showGrid`) garde
 * toujours son repère.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ConstructionPlayer from '../ConstructionPlayer.svelte';
import ConstructionCanvas from '../ConstructionCanvas.svelte';
import { ConstructionExecutor } from '../../core/executor';
import type { DrawAnimationState } from '../../types';

// =============================================================================
// Décor
// =============================================================================

const SCRIPT = ['A = point(1, 2)', 'B = point(4, 0)', 'segment(A, B)'].join('\n');

function hasGrid(container: HTMLElement): boolean {
	return container.querySelector('svg g.grid') !== null;
}

/** Point d'identifiant `id` en train d'apparaître, à mi-animation. */
function animationOf(id: string): DrawAnimationState {
	return {
		animatingIds: new Set([id]),
		animatingPointIds: new Set([id]),
		animatingLineIds: new Set(),
		drawProgress: 0.5,
		autoInstruments: new Set(),
		heldInstruments: new Set(),
		instrumentEndPoses: new Map(),
		constructionFinished: false,
		instrumentMoves: new Map(),
		movePhaseEnd: 0,
		drawPhaseStart: 0,
		drawPhaseEnd: 1,
		pausePhaseStart: 1,
		moveDurationMs: 0,
		compassPrevRadius: 0,
		compassCurRadius: 0
	};
}

/** Figure du script et identifiant de son premier élément, le point libre A(1 ; 2). */
function figureOf(script: string): { figure: ConstructionExecutor['figure']; idA: string } {
	const executor = new ConstructionExecutor();
	executor.load(script);
	executor.executeAll();
	const idA = executor.figure.getAllElements()[0]?.id;
	if (!idA) throw new Error('figure vide');
	return { figure: executor.figure, idA };
}

// =============================================================================
// Tests
// =============================================================================

describe('ConstructionPlayer — repère sur demande', () => {
	it('lecteur sans repère, script sans @repere : ni grille ni axes', async () => {
		const { container } = await render(ConstructionPlayer, {
			script: SCRIPT,
			showGrid: false,
			seekToEnd: true,
			width: 400,
			height: 300
		});
		await expect.poll(() => container.querySelector('svg')).not.toBeNull();
		expect(hasGrid(container)).toBe(false);
	});

	it('lecteur sans repère, script avec @repere : grille et axes', async () => {
		const { container } = await render(ConstructionPlayer, {
			script: '@repere\n' + SCRIPT,
			showGrid: false,
			seekToEnd: true,
			width: 400,
			height: 300
		});
		await expect.poll(() => hasGrid(container)).toBe(true);
	});

	it('éditeur (showGrid) : grille même sans @repere', async () => {
		const { container } = await render(ConstructionPlayer, {
			script: SCRIPT,
			showGrid: true,
			seekToEnd: true,
			width: 400,
			height: 300
		});
		await expect.poll(() => hasGrid(container)).toBe(true);
	});
});

describe('ConstructionCanvas — projections d’un point libre', () => {
	it('sans repère : aucune projection pointillée ni coordonnée', async () => {
		const { figure, idA } = figureOf(SCRIPT);
		const { container } = await render(ConstructionCanvas, {
			figure,
			instrumentStates: new Map(),
			animation: animationOf(idA),
			showGrid: false,
			width: 400,
			height: 300
		});
		await expect.poll(() => container.querySelector('svg.points-overlay')).not.toBeNull();
		expect(container.querySelectorAll('.projection-line')).toHaveLength(0);
		expect(container.querySelectorAll('.projection-label')).toHaveLength(0);
	});

	it('avec repère : projections sur les deux axes et coordonnées 1 et 2', async () => {
		const { figure, idA } = figureOf(SCRIPT);
		const { container } = await render(ConstructionCanvas, {
			figure,
			instrumentStates: new Map(),
			animation: animationOf(idA),
			showGrid: true,
			width: 400,
			height: 300
		});
		await expect.poll(() => container.querySelectorAll('.projection-line').length).toBe(2);
		const labels = [...container.querySelectorAll('.projection-label')].map((t) =>
			t.textContent?.trim()
		);
		expect(labels.sort()).toEqual(['1', '2']);
	});
});
