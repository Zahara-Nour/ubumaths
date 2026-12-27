/**
 * Mon profil — « Changer mon mot de passe » (revue de la PR 3, n° 2)
 *
 * Un compte ouvert par Google n'a pas de mot de passe : la page de changement exigerait
 * l'ancien, sans issue. Le bouton n'est montré qu'aux comptes du fournisseur `email`.
 */
import { describe, expect, it, vi } from 'vitest';

const { load } = await import('../+page.server');

function charger(providers: unknown, email: string | null = null) {
	const eq = vi.fn(() => ({
		maybeSingle: async () => ({ data: email ? { email } : null, error: null })
	}));
	const supabase = { from: () => ({ select: () => ({ eq }) }) };
	return load({ locals: { user: { id: 'moi', app_metadata: { providers } }, supabase } } as never);
}

describe('/dashboard/profile — load', () => {
	it('compte à mot de passe → bouton montré', async () => {
		expect(await charger(['email'])).toEqual({ canChangePassword: true, personalEmail: null });
	});

	it('compte Google seul → bouton masqué', async () => {
		expect(await charger(['google'])).toEqual({ canChangePassword: false, personalEmail: null });
	});

	it('adresse personnelle confirmée → l’élève voit la sienne (S4)', async () => {
		expect(await charger(['email'], 'noelie@exemple.fr')).toEqual({
			canChangePassword: true,
			personalEmail: 'noelie@exemple.fr'
		});
	});

	it('sans utilisateur → bouton masqué', async () => {
		expect(await load({ locals: { user: null } } as never)).toEqual({
			canChangePassword: false,
			personalEmail: null
		});
	});
});
