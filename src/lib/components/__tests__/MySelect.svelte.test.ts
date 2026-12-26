/**
 * MySelect — textes affichés en français (écart V270)
 *
 * Sans `placeholder`, le déclencheur disait « Select... » ; avec plusieurs choix
 * cochés, « 3 selected ». L'interface est en français : « Choisir… », « 3 choisis ».
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import MySelect from '../MySelect.svelte';

const ITEMS = [
	{ value: 'a', label: 'Alpha' },
	{ value: 'b', label: 'Bêta' },
	{ value: 'c', label: 'Gamma' }
];

describe('MySelect — textes en français', () => {
	it('sans placeholder ni valeur : « Choisir… »', async () => {
		await render(MySelect, { items: ITEMS });

		await expect.element(page.getByRole('combobox')).toHaveTextContent('Choisir…');
	});

	it('plusieurs choix cochés : « 3 choisis »', async () => {
		await render(MySelect, { type: 'multiple', items: ITEMS, value: ['a', 'b', 'c'] });

		await expect.element(page.getByRole('combobox')).toHaveTextContent('3 choisis');
	});
});
