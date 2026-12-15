import { expect, test, type Page } from '@playwright/test';

/**
 * Mise en page de la calculatrice sur une fenêtre d'ordinateur basse (V228, V229)
 * ===============================================================================
 *
 * Fenêtre de 1190 × 700 : la barre de gauche (11 entrées) y est plus haute que
 * l'écran, et la liste des Outils du lycée aussi.
 *
 * - V228 : la barre de gauche défile seule ; le cadre de la coquille qui la
 *   porte ne défile jamais (sinon la page se décale toute seule et reste
 *   coincée, et les dernières entrées de la barre sont inaccessibles).
 * - V229 : la liste des Outils tient sous la saisie et défile à l'intérieur ;
 *   la première rangée (factoriser…) reçoit le clic, pas le champ de saisie.
 */

test.use({ viewport: { width: 1190, height: 700 } });

/** Le cadre de la coquille qui porte la barre de gauche et la page */
const SHELL = 'div.flex.flex-1.overflow-hidden';

/** Calculs au lycée ; `names` : la barre « Mémoire » au-dessus de la saisie */
async function openLyceeCalculs(page: Page, names: readonly string[]): Promise<void> {
	await page.goto('/calculatrice');
	await page.evaluate((lyceeNames) => {
		const empty = { app: 'calculs', lines: [], ans: null };
		const state = {
			version: 1,
			preset: 'lycee',
			calculators: { college: empty, lycee: { ...empty, names: lyceeNames } }
		};
		localStorage.setItem('chiphre-calculatrice', JSON.stringify(state));
	}, names);
	await page.reload();
	await expect(page.locator('.calculatrice-saisie math-field')).toBeVisible();
	if (names.length > 0) await expect(page.getByRole('group', { name: 'Mémoire' })).toBeVisible();
}

test(
	'V228 · barre de gauche plus haute que la fenêtre : elle défile seule, la page ne se décale pas',
	{ tag: '@bureau' },
	async ({ page }) => {
		await page.goto('/calculatrice');
		const shell = page.locator(SHELL);
		const sizes = await shell.evaluate((el) => [el.scrollHeight, el.clientHeight]);
		expect(sizes[0]).toBeLessThanOrEqual(sizes[1]);

		const last = page.locator('aside').getByRole('link', { name: 'Zygomatics' });
		await last.scrollIntoViewIfNeeded();
		await expect(last).toBeInViewport();
		expect(await shell.evaluate((el) => el.scrollTop)).toBe(0);
	}
);

for (const [label, names] of [
	['sans mémoire', []],
	['avec la barre de mémoire', ['f(x) = x^2-3']]
] as const) {
	test(
		`V229 · Outils du lycée sur ordinateur, ${label} : la première rangée reçoit le clic`,
		{ tag: '@bureau' },
		async ({ page }) => {
			await openLyceeCalculs(page, names);
			await page.getByRole('button', { name: /^Outils/ }).click();
			const factor = page
				.getByRole('group', { name: 'Liste des outils' })
				.getByRole('button', { name: 'factoriser', exact: true });
			await expect(factor).toBeVisible();

			// Le centre du bouton est bien le bouton, pas le champ de saisie passé dessous
			const hit = await factor.evaluate((button) => {
				const box = button.getBoundingClientRect();
				const top = document.elementFromPoint(box.x + box.width / 2, box.y + box.height / 2);
				return top === button || button.contains(top);
			});
			expect(hit).toBe(true);

			// La saisie reste visible au-dessus du panneau
			const field = page.locator('.calculatrice-saisie math-field');
			const fieldBox = await field.boundingBox();
			const panelBox = await page.getByRole('group', { name: 'Liste des outils' }).boundingBox();
			if (fieldBox === null || panelBox === null) throw new Error('saisie ou outils non dessinés');
			expect(fieldBox.height).toBeGreaterThan(20);
			expect(fieldBox.y + fieldBox.height).toBeLessThanOrEqual(panelBox.y);

			await factor.click();
			await expect
				.poll(() => field.evaluate((el) => (el as HTMLInputElement).value))
				.toContain('factoriser');
			expect(await page.locator(SHELL).evaluate((el) => el.scrollTop)).toBe(0);
		}
	);
}
