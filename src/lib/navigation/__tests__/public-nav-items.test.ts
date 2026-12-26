import { describe, expect, it } from 'vitest';
import {
	groupNavItems,
	isNavItemActive,
	navItemsForRole,
	PUBLIC_NAV_ITEMS
} from '../public-nav-items.ts';

describe('isNavItemActive', () => {
	it('surligne le lien de la page même', () => {
		expect(isNavItemActive('/shtam', '/shtam')).toBe(true);
	});

	it("surligne le lien parent d'une sous-page (article du Shtam)", () => {
		expect(isNavItemActive('/shtam', '/shtam/un-article')).toBe(true);
	});

	it("ne surligne pas un lien qui n'est qu'un début de mot", () => {
		expect(isNavItemActive('/shtam', '/shtamboul')).toBe(false);
	});

	it("« Accueil » n'est surligné que sur la page d'accueil", () => {
		expect(isNavItemActive('/', '/')).toBe(true);
		expect(isNavItemActive('/', '/shtam')).toBe(false);
	});

	it('un lien plus précis de la liste l’emporte : « Exercices Blocs » seul sous /blocs/exercices', () => {
		const liens = ['/blocs', '/blocs/exercices'];
		expect(isNavItemActive('/blocs', '/blocs/exercices/un-id', liens)).toBe(false);
		expect(isNavItemActive('/blocs/exercices', '/blocs/exercices/un-id', liens)).toBe(true);
		expect(isNavItemActive('/blocs', '/blocs', liens)).toBe(true);
	});
});

describe('navItemsForRole', () => {
	it('Automaths : le prof (et l’admin) va au catalogue, l’élève et le visiteur au travail libre', () => {
		const automaths = (role: string | null) =>
			navItemsForRole(PUBLIC_NAV_ITEMS, role).find((item) => item.label === 'Automaths')?.href;
		expect(automaths(null)).toBe('/automaths');
		expect(automaths('student')).toBe('/automaths');
		expect(automaths('teacher')).toBe('/automaths/catalogue');
		expect(automaths('admin')).toBe('/automaths/catalogue');
	});

	it('le prof reste surligné dans Automaths sur le panier et la série', () => {
		const item = navItemsForRole(PUBLIC_NAV_ITEMS, 'teacher').find((i) => i.label === 'Automaths')!;
		const active = item.activeHref ?? item.href;
		expect(isNavItemActive(active, '/automaths/panier')).toBe(true);
		expect(isNavItemActive(active, '/automaths/test')).toBe(true);
	});

	it('un lien réservé n’apparaît qu’aux rôles qu’il nomme', () => {
		const labels = (role: string | null) =>
			navItemsForRole(PUBLIC_NAV_ITEMS, role).map((i) => i.label);
		expect(labels(null)).not.toContain('Python');
		expect(labels('student')).toContain('Python');
		expect(labels('student')).not.toContain('Tableau blanc');
		expect(labels('teacher')).toContain('Tableau blanc');
	});
});

describe('groupNavItems', () => {
	const labels = (role: string | null) =>
		groupNavItems(navItemsForRole(PUBLIC_NAV_ITEMS, role)).map((g) => g.map((i) => i.label));

	it('range le menu du visiteur en cinq groupes', () => {
		expect(labels(null)).toEqual([
			['Accueil'],
			['Automaths', 'Jeux'],
			['Blocs', 'Exercices Blocs'],
			['Calculatrice', 'Atelier', 'Chiffrement', 'Constructions', 'Glossaire'],
			['Shtam', 'Zygomatics']
		]);
	});

	it('un groupe dont tous les liens sont réservés disparaît, sans groupe vide', () => {
		const items = PUBLIC_NAV_ITEMS.filter((i) => i.section !== 'programmation' || i.roles);
		const groups = groupNavItems(navItemsForRole(items, null));
		expect(groups.every((g) => g.length > 0)).toBe(true);
		expect(groups.map((g) => g[0].section)).toEqual([
			'accueil',
			'entrainement',
			'outils',
			'lecture'
		]);
	});
});
