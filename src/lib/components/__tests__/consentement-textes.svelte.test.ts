/**
 * « de Chiphre », jamais « d'Chiphre » (V330) : le bandeau « Accès limité » de
 * l'élève et la page de remerciement du parent.
 */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ConsentBanner from '../ConsentBanner.svelte';
import ConsentSuccessPage from '../../../routes/(public)/consent/success/+page.svelte';

describe('les textes du consentement parental', () => {
	it('bandeau de l’élève sans accord', async () => {
		await render(ConsentBanner, {
			props: {
				consentStatus: {
					required: true,
					granted: false,
					inGracePeriod: false,
					gracePeriodEnds: null,
					hasFullAccess: false
				}
			}
		});
		await expect
			.element(page.getByText(/toutes les fonctionnalités de Chiphre\./))
			.toBeInTheDocument();
	});

	it('page de remerciement du parent', async () => {
		await render(ConsentSuccessPage);
		await expect
			.element(page.getByText(/toutes les fonctionnalités de Chiphre\./))
			.toBeInTheDocument();
	});
});
