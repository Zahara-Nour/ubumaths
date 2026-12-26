/**
 * Lien du courriel : où arrive l'élève ?
 * ======================================
 *
 * Décision de David (2026-12-08, chantier `confirmation-arrivee`) : après la
 * confirmation de son adresse, l'élève reste connecté et arrive sur son tableau
 * de bord, avec un message de bienvenue (et non sur l'accueil du site, sans un
 * mot). Un lien déjà utilisé ou expiré renvoie à la connexion avec un message
 * qui le dit, au lieu de « La confirmation a échoué ».
 *
 * @module routes/auth/confirm/confirm.server.test
 */

import { describe, it, expect, vi } from 'vitest';
import { GET } from '../+server';

function call(query: string, verifyError: { code?: string; message: string } | null = null) {
	const verifyOtp = vi.fn().mockResolvedValue({ error: verifyError });
	const url = new URL(`https://www.chiph.re/auth/confirm${query}`);
	const run = () => GET({ url, locals: { supabase: { auth: { verifyOtp } } } } as never);
	return { run, verifyOtp };
}

async function redirectOf(run: () => unknown): Promise<{ status: number; location: string }> {
	try {
		await run();
	} catch (thrown) {
		return thrown as { status: number; location: string };
	}
	throw new Error('aucune redirection');
}

describe('/auth/confirm', () => {
	it.each(['signup', 'email'])(
		'adresse confirmée (type=%s) → tableau de bord avec la bienvenue',
		async (type) => {
			const { run, verifyOtp } = call(`?token_hash=abc&type=${type}`);

			expect(await redirectOf(run)).toMatchObject({
				status: 303,
				location: '/dashboard?bienvenue=1'
			});
			expect(verifyOtp).toHaveBeenCalledWith({ type, token_hash: 'abc' });
		}
	);

	it('une destination `next` donnée par le lien est respectée, sans bienvenue', async () => {
		const { run } = call('?token_hash=abc&type=signup&next=/dashboard/student/work');

		expect(await redirectOf(run)).toMatchObject({ location: '/dashboard/student/work' });
	});

	// Décision de David (2026-12-22, V350) : page refusée → tableau de bord, avec la
	// bienvenue après une inscription ; un caractère interdit donnait une erreur 500.
	const REFUSED = [
		['autre site', 'https://ailleurs.example/x'],
		['autre site sans protocole', '//ailleurs.example/x'],
		['tabulation', '/\t/x'],
		['saut de ligne', '/a\nb'],
		['caractère non encodé', '/€']
	];

	it.each(REFUSED)('inscription, `next` refusé (%s) → bienvenue', async (_label, next) => {
		const { run } = call(`?token_hash=abc&type=signup&next=${encodeURIComponent(next)}`);

		expect(await redirectOf(run)).toMatchObject({
			status: 303,
			location: '/dashboard?bienvenue=1'
		});
	});

	it.each(REFUSED)('autre lien, `next` refusé (%s) → tableau de bord', async (_label, next) => {
		const { run } = call(`?token_hash=abc&type=magiclink&next=${encodeURIComponent(next)}`);

		expect(await redirectOf(run)).toMatchObject({ status: 303, location: '/dashboard' });
	});

	it('autre lien sans `next` → accueil (inchangé)', async () => {
		const { run } = call('?token_hash=abc&type=magiclink');

		expect(await redirectOf(run)).toMatchObject({ status: 303, location: '/' });
	});

	it('mot de passe oublié → page du nouveau mot de passe (inchangé)', async () => {
		const { run } = call('?token_hash=abc&type=recovery');

		expect(await redirectOf(run)).toMatchObject({ location: '/auth/update-password' });
	});

	it('lien déjà utilisé ou expiré → connexion, avec un message qui le dit', async () => {
		const { run } = call('?token_hash=abc&type=signup', {
			code: 'otp_expired',
			message: 'Email link is invalid or has expired'
		});

		const { status, location } = await redirectOf(run);
		expect(status).toBe(303);
		const target = new URL(location, 'https://www.chiph.re');
		expect(target.pathname).toBe('/auth/login');
		expect(target.searchParams.get('error')).toBe(
			'Ce lien a déjà servi ou a expiré. Si tu as déjà confirmé ton adresse, connecte-toi.'
		);
	});

	it('lien de mot de passe oublié expiré → message propre à ce lien', async () => {
		const { run } = call('?token_hash=abc&type=recovery', {
			code: 'otp_expired',
			message: 'Email link is invalid or has expired'
		});

		const target = new URL((await redirectOf(run)).location, 'https://www.chiph.re');
		expect(target.searchParams.get('error')).toBe(
			'Ce lien a déjà servi ou a expiré. Redemande un lien par « Mot de passe oublié ».'
		);
	});

	it('autre échec → message générique (inchangé)', async () => {
		const { run } = call('?token_hash=abc&type=signup', { message: 'fetch failed' });

		const target = new URL((await redirectOf(run)).location, 'https://www.chiph.re');
		expect(target.searchParams.get('error')).toBe('La confirmation a échoué. Merci de réessayer.');
	});
});
