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
		// Menu trié par David le 2026-12-09
		it('donne au visiteur la liste triée, dans l’ordre', async () => {
			const { container } = await render(Sidebar, { profile: null });
			const labels = [...container.querySelectorAll('a')].map((a) => a.textContent?.trim());
			expect(labels).toEqual([
				'Accueil',
				'Automaths',
				'Jeux',
				'Blocs',
				'Exercices Blocs',
				'Calculatrice',
				'Atelier',
				'Chiffrement',
				'Constructions',
				'Glossaire',
				'Shtam',
				'Zygomatics'
			]);
		});

		// Pages gardées, hors du menu : La Tortue et Programmes de calcul sont liées depuis Blocs
		it('n’a plus d’entrée Upsilon, La Tortue ni Programmes de calcul', async () => {
			const { container } = await render(Sidebar, { profile: null });
			for (const href of ['/upsilon', '/tortue', '/programmes-de-calcul']) {
				expect(container.querySelector(`a[href="${href}"]`)).toBeNull();
			}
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
			await expect.element(page.getByText('Shtam', { exact: true })).toBeInTheDocument();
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
			for (const href of ['/atelier', '/chiffrement', '/automaths', '/shtam', '/glossaire']) {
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

		it('affiche Python et Tableau blanc pour un prof', async () => {
			await render(Sidebar, { profile: profile('teacher') });
			await expect.element(page.getByText('Python', { exact: true })).toBeInTheDocument();
			await expect.element(page.getByText('Tableau blanc', { exact: true })).toBeInTheDocument();
		});

		it("n'affiche pas Tableau blanc pour un élève", async () => {
			await render(Sidebar, { profile: profile('student') });
			expect(page.getByText('Tableau blanc', { exact: true }).elements()).toHaveLength(0);
		});

		it("n'affiche pas Python sans profile (role-restricted)", async () => {
			await render(Sidebar, { profile: null });
			expect(page.getByText('Python', { exact: true }).elements()).toHaveLength(0);
		});
	});

	describe('groupes séparés par un trait', () => {
		// Accueil | Automaths, Jeux | Blocs, Exercices Blocs | outils | Shtam, Zygomatics : 4 traits pour le visiteur
		it('met un trait entre deux groupes, jamais en tête ni en double', async () => {
			const { container } = await render(Sidebar, { profile: null });
			const nav = container.querySelector('nav')!;
			const kinds = [...nav.children].map((el) => (el.tagName === 'HR' ? '|' : 'a'));
			expect(kinds.join('')).toBe('a|aa|aa|aaaaa|aa');
		});

		it('pour le prof, Python rejoint Blocs et Tableau blanc ferme les outils', async () => {
			const { container } = await render(Sidebar, { profile: profile('teacher') });
			const nav = container.querySelector('nav')!;
			const suite = [...nav.children].map((el) =>
				el.tagName === 'HR' ? '|' : (el.textContent?.trim() ?? '')
			);
			expect(suite).toEqual([
				'Accueil',
				'|',
				'Automaths',
				'Jeux',
				'|',
				'Python',
				'Blocs',
				'Exercices Blocs',
				'|',
				'Calculatrice',
				'Atelier',
				'Chiffrement',
				'Constructions',
				'Glossaire',
				'Tableau blanc',
				'|',
				'Shtam',
				'Zygomatics'
			]);
		});

		it('pas de trait avec un seul groupe', async () => {
			const { container } = await render(Sidebar, {
				profile: null,
				items: [{ label: 'Accueil', href: '/', icon: Home, section: 'accueil' }]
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
