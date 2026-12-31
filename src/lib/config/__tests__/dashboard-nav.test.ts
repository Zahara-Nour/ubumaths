import { describe, expect, it } from 'vitest';
import { getNavLinks, getZoneTitle, isNavLinkActive } from '../dashboard-nav';
import { lore } from '#lib/config/lore.ts';

describe('getZoneTitle', () => {
	it('retourne "Mon cabinet" pour student', () => {
		expect(getZoneTitle('student')).toBe('Mon cabinet');
	});

	it('retourne "Espace enseignant" pour teacher', () => {
		expect(getZoneTitle('teacher')).toBe('Espace enseignant');
	});

	it('retourne "Administration" pour admin', () => {
		expect(getZoneTitle('admin')).toBe('Administration');
	});

	it('fallback "Mon cabinet" pour rôle inconnu', () => {
		expect(getZoneTitle('unknown')).toBe('Mon cabinet');
	});
});

describe('getNavLinks', () => {
	function labels(links: ReturnType<typeof getNavLinks>): string[] {
		return links.map((l) => l.label);
	}

	describe('student', () => {
		it('inclut "Tableau de bord" en premier (jamais "Dashboard")', () => {
			const links = getNavLinks('student');
			expect(links[0].label).toBe(lore.nav.dashboard);
			expect(labels(links)).not.toContain('Dashboard');
		});

		it('renomme Cours en "Mes cours"', () => {
			const links = getNavLinks('student');
			expect(labels(links)).toContain('Mes cours');
			expect(labels(links)).not.toContain('Cours');
		});

		it('ajoute "Cahier de texte" pointant vers /dashboard/student/cahier-texte', () => {
			const links = getNavLinks('student');
			const cahier = links.find((l) => l.label === 'Cahier de texte');
			expect(cahier).toBeDefined();
			expect(cahier?.href).toBe('/dashboard/student/cahier-texte');
		});

		it('mène à la Chatterie de Faustroll (Mathoux)', () => {
			const chatterie = getNavLinks('student').find((l) => l.label === 'La Chatterie');
			expect(chatterie?.href).toBe('/dashboard/student/chatterie');
			expect(labels(getNavLinks('teacher'))).not.toContain('La Chatterie');
		});

		it('mène à la messagerie privée, juste avant les amis et le chat (V104)', () => {
			for (const role of ['student', 'teacher'] as const) {
				const links = getNavLinks(role);
				const index = links.findIndex((l) => l.label === 'Messages');
				expect(links[index]?.href).toBe('/messages');
				expect(links[index + 1]?.href).toBe('/dashboard/friends');
				expect(links[index + 2]?.href).toBe('/dashboard/chat');
			}
			expect(labels(getNavLinks('admin'))).not.toContain('Messages');
		});

		it('expose Boutique uniquement quand marketplaceEnabled=true', () => {
			expect(labels(getNavLinks('student', 0, false))).not.toContain(lore.nav.shop);
			expect(labels(getNavLinks('student', 0, true))).toContain(lore.nav.shop);
		});

		it('inclut Mon profil et Déconnexion en footer', () => {
			const links = getNavLinks('student');
			const profil = links.find((l) => l.label === `Mon ${lore.nav.profile}`);
			const logout = links.find((l) => l.label === lore.nav.logout);
			expect(profil?.footer).toBe(true);
			expect(logout?.footer).toBe(true);
			expect(logout?.logout).toBe(true);
		});

		it('footer items sont les deux derniers de la liste', () => {
			const links = getNavLinks('student');
			expect(links[links.length - 2].label).toBe(`Mon ${lore.nav.profile}`);
			expect(links[links.length - 1].label).toBe(lore.nav.logout);
		});
	});

	describe('teacher', () => {
		it("inclut « Accueil » en premier, pas le « Cabinet » de l'élève (V303)", () => {
			const links = getNavLinks('teacher');
			expect(links[0].label).toBe('Accueil');
			expect(labels(links)).not.toContain(lore.nav.dashboard);
		});

		it('renomme Contenu → "Mes contenus", Python → "Mes exercices Python", Gamification → "Récompenses"', () => {
			const lbls = labels(getNavLinks('teacher'));
			expect(lbls).toContain('Mes contenus');
			expect(lbls).not.toContain('Contenu');
			expect(lbls).toContain('Mes exercices Python');
			expect(lbls).toContain('Récompenses');
			expect(lbls).not.toContain('Gamification');
		});

		it('mène à l’aide à l’écriture, juste après « Mes contenus »', () => {
			const links = getNavLinks('teacher');
			const i = links.findIndex((l) => l.href === '/aide-ecriture');
			expect(links[i]?.label).toBe('Aide à l’écriture');
			expect(links[i - 1]?.label).toBe('Mes contenus');
		});

		// L'espace est refusé à l'élève et au vrai compte admin (`reservedAreasHandle`)
		it('ne mène pas l’élève ni l’admin à l’aide à l’écriture', () => {
			for (const role of ['student', 'admin']) {
				expect(getNavLinks(role).some((l) => l.href === '/aide-ecriture')).toBe(false);
			}
		});

		it('ajoute "Cahier de texte" pointant vers /dashboard/teacher/cahier-texte', () => {
			const links = getNavLinks('teacher');
			const cahier = links.find((l) => l.label === 'Cahier de texte');
			expect(cahier).toBeDefined();
			expect(cahier?.href).toBe('/dashboard/teacher/cahier-texte');
		});

		it('ajoute "Export des compétences" pointant vers /dashboard/teacher/competences/export', () => {
			const exportLink = getNavLinks('teacher').find((l) => l.label === 'Export des compétences');
			expect(exportLink?.href).toBe('/dashboard/teacher/competences/export');
		});

		it('affiche le nombre de messages non lus sur « Messages » (V104)', () => {
			for (const role of ['student', 'teacher'] as const) {
				const messages = getNavLinks(role, 0, false, 4).find((l) => l.label === 'Messages');
				expect(messages?.badge).toBe(4);
				expect(messages?.badgeLabel).toBe('4 messages non lus');
			}
			const un = getNavLinks('student', 0, false, 1).find((l) => l.label === 'Messages');
			expect(un?.badgeLabel).toBe('1 message non lu');
		});

		it("n'affiche pas de pastille sur « Messages » quand tout est lu", () => {
			for (const role of ['student', 'teacher'] as const) {
				const messages = getNavLinks(role, 0, false, 0).find((l) => l.label === 'Messages');
				expect(messages?.badge).toBeUndefined();
				expect(messages?.badgeLabel).toBeUndefined();
			}
		});

		it('expose le badge "Récompenses" quand pendingVipRequestsCount > 0', () => {
			const recompenses = getNavLinks('teacher', 3).find((l) => l.label === 'Récompenses');
			expect(recompenses?.badge).toBe(3);
			expect(recompenses?.badgeLabel).toBe('3 demandes en attente');
		});

		it("n'expose pas de badge quand pendingVipRequestsCount = 0", () => {
			const recompenses = getNavLinks('teacher', 0).find((l) => l.label === 'Récompenses');
			expect(recompenses?.badge).toBeUndefined();
		});

		it('footer items présents en fin de liste', () => {
			const links = getNavLinks('teacher');
			expect(links[links.length - 2].label).toBe(`Mon ${lore.nav.profile}`);
			expect(links[links.length - 1].label).toBe(lore.nav.logout);
		});
	});

	describe('admin', () => {
		it('nomme ses pages en français (V303)', () => {
			const lbls = labels(getNavLinks('admin'));
			[
				'Écoles',
				'Utilisateurs',
				'Classes',
				'Cartes VIP',
				'Signalements de bugs',
				'Tâches planifiées',
				'Débogage',
				'Réglages'
			].forEach((label) => {
				expect(lbls).toContain(label);
			});
		});

		it('mène à la sauvegarde des banques', () => {
			const link = getNavLinks('admin').find((l) => l.label === 'Sauvegarde');
			expect(link?.href).toBe('/dashboard/admin/backup');
		});

		// Écart D43 : le dictionnaire est au prof (onglet de « Mes contenus »)
		it('ne mène plus au dictionnaire', () => {
			const hrefs = getNavLinks('admin').map((link) => link.href);
			expect(hrefs.some((href) => href.includes('dictionnaire'))).toBe(false);
		});

		it("inclut « Accueil » en premier (pas le « Cabinet » de l'élève) et footer en dernier", () => {
			const links = getNavLinks('admin');
			expect(links[0].label).toBe('Accueil');
			expect(links[links.length - 1].label).toBe(lore.nav.logout);
		});
	});

	describe('rôle inconnu', () => {
		it('retourne seulement Tableau de bord + footer', () => {
			const links = getNavLinks('unknown');
			expect(labels(links)).toEqual([
				lore.nav.dashboard,
				`Mon ${lore.nav.profile}`,
				lore.nav.logout
			]);
		});
	});
});

describe('isNavLinkActive', () => {
	it('surligne « Mon travail » sur les listes complètes qui s’ouvrent depuis lui (#1121)', () => {
		for (const pathname of [
			'/dashboard/student/work',
			'/dashboard/student/worksheets',
			'/dashboard/student/worksheets/00000000-0000-4000-8000-0000000000a1',
			'/dashboard/student/assessments',
			'/dashboard/student/assessments/00000000-0000-4000-8000-0000000000a1/results'
		]) {
			expect(isNavLinkActive('/dashboard/student/work', pathname), pathname).toBe(true);
		}
	});

	it('surligne « Mon travail » sur Mes révisions, qui s’ouvre depuis lui (D54)', () => {
		for (const pathname of [
			'/dashboard/revisions',
			'/dashboard/revisions/decks/programme',
			'/dashboard/revisions/decks/00000000-0000-4000-8000-0000000000a1/study'
		]) {
			expect(isNavLinkActive('/dashboard/student/work', pathname), pathname).toBe(true);
		}
	});

	it('surligne « Messages » sur toute la messagerie (V104)', () => {
		for (const pathname of ['/messages', '/messages/inbox', '/messages/compose']) {
			expect(isNavLinkActive('/messages', pathname), pathname).toBe(true);
		}
		expect(isNavLinkActive('/messages', '/dashboard/chat')).toBe(false);
	});

	it('ne surligne pas « Mon travail » ailleurs dans l’espace élève', () => {
		expect(isNavLinkActive('/dashboard/student/work', '/dashboard/student/riddles')).toBe(false);
		expect(isNavLinkActive('/dashboard/student/work', '/dashboard/student/progression')).toBe(
			false
		);
	});

	it('le prof atteint ses figures géométriques, surlignées sur leurs sous-pages', () => {
		const figures = getNavLinks('teacher').find((l) => l.label === 'Figures');
		expect(figures?.href).toBe('/dashboard/teacher/figures');
		expect(isNavLinkActive('/dashboard/teacher/figures', '/dashboard/teacher/figures/new')).toBe(
			true
		);
	});

	it('surligne une rubrique sur ses sous-pages', () => {
		expect(
			isNavLinkActive('/dashboard/teacher/contenu', '/dashboard/teacher/contenu/enigmes/new')
		).toBe(true);
		expect(isNavLinkActive('/dashboard/admin/docs', '/dashboard/admin/docs/adr')).toBe(true);
	});

	it('demande une adresse exacte pour les autres liens', () => {
		expect(isNavLinkActive('/dashboard', '/dashboard')).toBe(true);
		expect(isNavLinkActive('/dashboard', '/dashboard/student/work')).toBe(false);
		expect(isNavLinkActive('/dashboard/teacher/series', '/dashboard/teacher/series/new')).toBe(
			false
		);
	});
});
