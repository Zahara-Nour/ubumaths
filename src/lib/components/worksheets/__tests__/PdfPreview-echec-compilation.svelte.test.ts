/**
 * PdfPreview — compilation du PDF en échec (V273)
 * ===============================================
 *
 * Typst chargé, la compilation de la fiche échoue : le prof voit, dans
 * l'onglet Aperçu, un encadré avec le message de l'erreur et « Réessayer ».
 * Avant, l'erreur était rangée sans être affichée : seul un toast passait.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { WorksheetWithRelations } from '#lib/types/worksheets.ts';
import PdfPreview from '../PdfPreview.svelte';

// ============================================================================
// MOCKS
// ============================================================================

const compilation = vi.hoisted(() => ({ fails: true }));

vi.mock('#lib/typst/generators/index.ts', () => ({
	generateWorksheetTypst: () => 'DOC-fiche'
}));

vi.mock('#lib/typst/compiler/index.ts', () => ({
	getTypstCompiler: async () => ({
		svg: async () => '<svg xmlns="http://www.w3.org/2000/svg"></svg>',
		pdf: async () => new Uint8Array([37, 80, 68, 70]),
		mapShadow: () => {},
		resetShadow: () => {}
	}),
	getCompilerError: () => null,
	resetCompilerState: () => {}
}));

vi.mock('#lib/typst/compiler/correction-fonts-compiler.ts', () => ({
	compileTypstDocument: async (typst: string) => {
		if (compilation.fails) throw new Error('unclosed delimiter');
		return {
			data: {
				pdf: new Uint8Array([37, 80, 68, 70]),
				svg: `<svg xmlns="http://www.w3.org/2000/svg"><text>${typst}</text></svg>`
			},
			typst,
			fallbackError: null
		};
	},
	fallbackWarning: (message: string) => message
}));

vi.mock('#lib/stores/toaster.svelte.ts', () => ({
	toaster: { success: () => {}, error: () => {}, info: () => {}, warning: () => {} }
}));

// ============================================================================
// FIXTURES
// ============================================================================

const worksheet = {
	id: '808e2eee-162a-4493-81f6-8a945c81db3c',
	title: 'Variables aléatoires',
	description: null,
	config: {},
	template: null,
	sections: [],
	exercises: []
} as unknown as WorksheetWithRelations;

// ============================================================================
// TESTS
// ============================================================================

describe('PdfPreview — compilation en échec (V273)', () => {
	beforeEach(() => {
		compilation.fails = true;
	});

	it('l’erreur est affichée dans l’aperçu, « Réessayer » relance la génération', async () => {
		const screen = await render(PdfPreview, { props: { worksheet } });
		const alert = page.getByRole('alert');
		await expect.element(alert).toBeVisible();
		await expect.element(alert).toHaveTextContent('Le PDF n’a pas pu être généré');
		await expect.element(alert).toHaveTextContent('unclosed delimiter');

		compilation.fails = false;
		await alert.getByRole('button', { name: 'Réessayer' }).click();
		const preview = () => screen.container.querySelector('#pdf-svg-preview')?.textContent ?? '';
		await expect.poll(preview).toBe('DOC-fiche');
		await expect.element(page.getByRole('alert')).not.toBeInTheDocument();
	});
});
