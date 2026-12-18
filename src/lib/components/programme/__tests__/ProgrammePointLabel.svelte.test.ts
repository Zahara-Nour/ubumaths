/**
 * Libellé d'un point du programme : ses formules sont rendues (V277)
 *
 * Le bilan « Programme travaillé » du cahier de texte montrait « Notations : , , , » pour le point
 * « Notations : $u(n)$, $u_n$, $(u(n))$, $(u_n)$. » : les formules disparaissaient.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ProgrammePointLabel from '../ProgrammePointLabel.svelte';

const NOTATIONS = 'Notations : $u(n)$, $u_n$, $(u(n))$, $(u_n)$.';

describe('ProgrammePointLabel — formules du point (V277)', () => {
	it('rend chaque formule de l’intitulé', async () => {
		const screen = await render(ProgrammePointLabel, {
			props: { point: { id: 'p', name: NOTATIONS, archived_at: null } as never }
		});
		const el = screen.container;
		await expect.poll(() => el.querySelectorAll('math-span').length).toBe(4);
		const latex = [...el.querySelectorAll('math-span')].map((m) => m.textContent ?? '');
		expect(latex.every((l) => l.trim().length > 0)).toBe(true);
	});
});
