import { page } from 'vitest/browser';
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { Home } from '@lucide/svelte';
import Sidebar from '../Sidebar.svelte';
import type { Tables } from '#lib/types/database.ts';

// Test fixture — only `role` is read by Sidebar's filter logic.
// Other required columns of `profiles` are omitted intentionally.
function profile(role: 'student' | 'teacher' | 'admin'): Tables<'profiles'> {
	const partial: Partial<Tables<'profiles'>> = { id: 'test', role, email: 't@t.t' };
	return partial as Tables<'profiles'>;
}

describe('Sidebar (Outils libres)', () => {
	describe('items toujours visibles (sans profil ou tout rôle)', () => {
		it('affiche Accueil, Jeux, Upsilon, Zygomatics quand profile est null', async () => {
			await render(Sidebar, { profile: null });
			await expect.element(page.getByText('Accueil', { exact: true })).toBeInTheDocument();
			await expect.element(page.getByText('Jeux', { exact: true })).toBeInTheDocument();
			await expect.element(page.getByText('Upsilon', { exact: true })).toBeInTheDocument();
			await expect.element(page.getByText('Zygomatics', { exact: true })).toBeInTheDocument();
		});

		it('affiche La Tortue sans connexion (bac à sable public)', async () => {
			await render(Sidebar, { profile: null });
			await expect.element(page.getByText('La Tortue', { exact: true })).toBeInTheDocument();
		});
	});

	describe('outils ouverts sans connexion', () => {
		/**
		 * ⚠️ L'atelier est resté INATTEIGNABLE tant qu'aucun lien n'y menait :
		 * zéro lien entrant dans tout `src`, mesuré le 2026-09-16. Un outil que
		 * l'élève ne trouve pas n'existe pas.
		 */
		it('affiche Atelier pour un visiteur', async () => {
			await render(Sidebar, { profile: null });
			await expect.element(page.getByText('Atelier', { exact: true })).toBeInTheDocument();
		});

		it('affiche Calculatrice pour un visiteur', async () => {
			await render(Sidebar, { profile: null });
			await expect.element(page.getByText('Calculatrice', { exact: true })).toBeInTheDocument();
		});

		// G1 (décision de David, 2026-10-04) : l'atelier est l'entrée unique —
		// `/grapheur` reste une adresse valable, mais n'a plus d'entrée à lui
		it('n’a plus d’entrée Grapheur', async () => {
			const { container } = await render(Sidebar, { profile: null });

			expect(container.textContent).not.toContain('Grapheur');
		});

		// D13, D14 (décisions de David, 2026-10-12) : la démo de géométrie, page de mise
		// au point exclue par robots.txt, quitte le menu ; Automaths et le Shtam y entrent.
		it('affiche Automaths et le Shtam, plus Géométrie', async () => {
			const { container } = await render(Sidebar, { profile: null });

			await expect.element(page.getByText('Automaths', { exact: true })).toBeInTheDocument();
			await expect.element(page.getByText('Le Shtam', { exact: true })).toBeInTheDocument();
			expect(container.textContent).not.toContain('Géométrie');
		});

		it('pointe vers les bonnes routes', async () => {
			const { container } = await render(Sidebar, { profile: null });

			expect(container.querySelector('a[href="/atelier"]')).not.toBeNull();
			expect(container.querySelector('a[href="/grapheur"]')).toBeNull();
			expect(container.querySelector('a[href="/aide-ecriture/geometrie"]')).toBeNull();
			expect(container.querySelector('a[href="/automaths"]')).not.toBeNull();
			expect(container.querySelector('a[href="/shtam"]')).not.toBeNull();
		});

		// Le Cabinet Noir de Turingrad, à côté de l'atelier (décision de David, 2026-10-06)
		it('mène au chiffrement, juste après l’atelier', async () => {
			const { container } = await render(Sidebar, { profile: null });

			const hrefs = [...container.querySelectorAll('a')].map((a) => a.getAttribute('href'));
			expect(hrefs.indexOf('/chiffrement')).toBe(hrefs.indexOf('/atelier') + 1);
			await expect.element(page.getByText('Chiffrement', { exact: true })).toBeInTheDocument();
		});

		it('rend bien une icône pour chacun', async () => {
			const { container } = await render(Sidebar, { profile: null });

			// Une icône Lucide manquante ne casse pas le rendu : le lien s'afficherait
			// sans son SVG. On vérifie donc explicitement sa présence.
			for (const href of ['/atelier', '/chiffrement', '/automaths', '/shtam']) {
				const link = container.querySelector(`a[href="${href}"]`);
				expect(link?.querySelector('svg')).not.toBeNull();
			}
		});
	});

	describe('items role-restricted', () => {
		it('affiche Python pour un élève (role student+teacher)', async () => {
			await render(Sidebar, { profile: profile('student') });
			await expect.element(page.getByText('Python', { exact: true })).toBeInTheDocument();
		});

		it('affiche Python et Whiteboard pour un prof', async () => {
			await render(Sidebar, { profile: profile('teacher') });
			await expect.element(page.getByText('Python', { exact: true })).toBeInTheDocument();
			await expect.element(page.getByText('Whiteboard', { exact: true })).toBeInTheDocument();
		});

		it("n'affiche pas Whiteboard pour un élève", async () => {
			await render(Sidebar, { profile: profile('student') });
			expect(page.getByText('Whiteboard', { exact: true }).elements()).toHaveLength(0);
		});

		it("n'affiche pas Python sans profile (role-restricted)", async () => {
			await render(Sidebar, { profile: null });
			expect(page.getByText('Python', { exact: true }).elements()).toHaveLength(0);
		});
	});

	describe('séparation serious / fun', () => {
		it('rend Zygomatics après le séparateur <hr> (section fun)', async () => {
			const { container } = await render(Sidebar, { profile: null });
			const hr = container.querySelector('hr');
			expect(hr).not.toBeNull();
			const zygo = await page.getByText('Zygomatics', { exact: true }).element();
			// Le hr doit précéder Zygomatics dans le DOM
			expect(hr!.compareDocumentPosition(zygo)).toBe(Node.DOCUMENT_POSITION_FOLLOWING);
		});

		it("ne rend pas de <hr> si aucun item n'est en section fun", async () => {
			const { container } = await render(Sidebar, {
				profile: null,
				items: [{ label: 'Accueil', href: '/', icon: Home }]
			});
			expect(container.querySelector('hr')).toBeNull();
		});
	});

	describe('items retirés (doublons / mal placés)', () => {
		const cases = [
			{ role: null, label: 'sans profile' },
			{ role: 'student' as const, label: 'élève' },
			{ role: 'teacher' as const, label: 'prof' }
		];

		for (const { role, label } of cases) {
			it(`n'affiche pas Mon travail (${label})`, async () => {
				await render(Sidebar, { profile: role ? profile(role) : null });
				expect(page.getByText('Mon travail', { exact: true }).elements()).toHaveLength(0);
			});

			it(`n'affiche pas Cahier (${label})`, async () => {
				await render(Sidebar, { profile: role ? profile(role) : null });
				expect(page.getByText('Cahier', { exact: true }).elements()).toHaveLength(0);
			});

			it(`n'affiche pas Worksheets (${label})`, async () => {
				await render(Sidebar, { profile: role ? profile(role) : null });
				expect(page.getByText('Worksheets', { exact: true }).elements()).toHaveLength(0);
			});
		}
	});
});
