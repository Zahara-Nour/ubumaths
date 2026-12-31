/**
 * Dashboard navigation configuration
 * ----------------------------------
 * Returns the list of navigation items for the dashboard rail sidebar,
 * filtered by role. Used by both desktop rail and the MobileNavDrawer.
 *
 * Decoupled from `+layout.svelte` so it can be unit-tested.
 */

import {
	LayoutDashboard,
	TrendingUp,
	Users,
	ShoppingBag,
	School,
	Settings,
	Gift,
	Clock,
	Sparkles,
	Bug,
	MessageCircle,
	Mail,
	BookOpen,
	FileText,
	Book,
	Layers,
	ListTodo,
	Gauge,
	Code,
	ShieldAlert,
	Package,
	GraduationCap,
	Kanban,
	ClipboardList,
	FileCheck,
	ListOrdered,
	ShieldCheck,
	Search,
	User as UserIcon,
	LogOut,
	LibraryBig,
	Shapes,
	DatabaseBackup,
	DatabaseCheck,
	Cat,
	NotebookText,
	UserPlus,
	Puzzle
} from '@lucide/svelte';
import type { LucideIcon } from '@lucide/svelte';
import { lore } from '#lib/config/lore.ts';

export type DashboardNavLink = {
	href: string;
	label: string;
	icon: LucideIcon;
	badge?: number;
	/** Ce que compte la pastille, lu par les lecteurs d'écran (« 3 messages non lus »). */
	badgeLabel?: string;
	/** Marks footer items (Mon profil, Déconnexion) rendered after a separator. */
	footer?: boolean;
	/** When true, the link triggers logout instead of navigation. */
	logout?: boolean;
};

export type DashboardRole = 'student' | 'teacher' | 'admin';

/**
 * Zone title displayed in the dashboard header, replacing the generic
 * "Dashboard" label. Drives the mental model "you are in Mon cabinet".
 */
export function getZoneTitle(role: DashboardRole | string): string {
	if (role === 'student') return 'Mon cabinet';
	if (role === 'teacher') return 'Espace enseignant';
	if (role === 'admin') return 'Administration';
	return 'Mon cabinet';
}

const footerLinks: DashboardNavLink[] = [
	{ href: '/dashboard/profile', label: `Mon ${lore.nav.profile}`, icon: UserIcon, footer: true },
	{ href: '/auth/logout', label: lore.nav.logout, icon: LogOut, footer: true, logout: true }
];

/** Lien « Messages » : la pastille compte les messages privés non lus (V104). */
function messagesLink(unreadMessagesCount: number): DashboardNavLink {
	const link: DashboardNavLink = { href: '/messages', label: 'Messages', icon: Mail };
	if (unreadMessagesCount > 0) {
		link.badge = unreadMessagesCount;
		link.badgeLabel =
			unreadMessagesCount === 1 ? '1 message non lu' : `${unreadMessagesCount} messages non lus`;
	}
	return link;
}

export function getNavLinks(
	role: DashboardRole | string,
	pendingVipRequestsCount: number = 0,
	marketplaceEnabled: boolean = false,
	unreadMessagesCount: number = 0
): DashboardNavLink[] {
	// « Mon Cabinet » est le nom de l'élève (lore) ; prof et admin ont un « Accueil » (V303).
	const homeLabel = role === 'teacher' || role === 'admin' ? 'Accueil' : lore.nav.dashboard;
	const common: DashboardNavLink[] = [
		{ href: '/dashboard', label: homeLabel, icon: LayoutDashboard }
	];

	if (role === 'student') {
		const links: DashboardNavLink[] = [
			...common,
			{ href: '/dashboard/student/cours', label: 'Mes cours', icon: Book },
			// Une seule entrée : « Mes objectifs » et « Mes compétences math » étaient
			// adjacentes et indistinguables. Les deux axes sont désormais deux onglets.
			{ href: '/dashboard/student/progression', label: 'Ma progression', icon: TrendingUp },
			{ href: '/dashboard/student/work', label: 'Mon travail', icon: ListTodo },
			{
				href: '/dashboard/student/cahier-texte',
				label: 'Cahier de texte',
				icon: BookOpen
			},
			// Ce que voient ses parents (ADR 0040, Q3) : toujours visible, même carnet fermé
			{ href: '/dashboard/student/carnet', label: 'Carnet de liaison', icon: NotebookText },
			// Messagerie privée élève ↔ prof (V104) : avant les amis et le chat
			messagesLink(unreadMessagesCount),
			{ href: '/dashboard/friends', label: lore.entities.friends, icon: Users },
			{ href: '/dashboard/chat', label: 'Chat', icon: MessageCircle }
		];

		if (marketplaceEnabled) {
			links.push({
				href: '/dashboard/student/marketplace',
				label: lore.nav.shop,
				icon: ShoppingBag
			});
		}

		links.push(
			// Les Mathoux : la collection née du travail de l'élève (Mathoux v1)
			{ href: '/dashboard/student/chatterie', label: 'La Chatterie', icon: Cat },
			{ href: '/dashboard/student/inventory', label: lore.nav.inventory, icon: Package },
			{ href: '/dashboard/bug-reports', label: 'Mes Signalements', icon: Bug },
			...footerLinks
		);
		return links;
	}

	if (role === 'teacher') {
		return [
			...common,
			{ href: '/dashboard/teacher/classes', label: 'Classes', icon: GraduationCap },
			{ href: '/dashboard/teacher/cours', label: 'Mes cours', icon: Book },
			{
				href: '/dashboard/teacher/cahier-texte',
				label: 'Cahier de texte',
				icon: BookOpen
			},
			{ href: '/dashboard/teacher/programme', label: 'Programme', icon: ListTodo },
			{ href: '/dashboard/teacher/avancement', label: 'Avancement', icon: Gauge },
			{ href: '/dashboard/teacher/contenu', label: 'Mes contenus', icon: Layers },
			// Aide pour écrire les modèles (blocs, outils de la figure à compléter) : prof seul,
			// comme la garde de l'espace (`reservedAreasHandle`) ; demandé par David le 2026-11-30
			{ href: '/aide-ecriture', label: 'Aide à l’écriture', icon: LibraryBig },
			{ href: '/dashboard/teacher/recherche', label: 'Recherche', icon: Search },
			{
				href: '/dashboard/teacher/evaluation-tasks',
				label: 'Observations',
				icon: ClipboardList
			},
			{
				href: '/dashboard/teacher/competences/export',
				label: 'Export des compétences',
				icon: FileText
			},
			{ href: '/dashboard/teacher/series', label: 'Séries', icon: ListOrdered },
			{ href: '/dashboard/teacher/assessments', label: 'Contrôles en ligne', icon: FileCheck },
			{ href: '/python-exercises/mine', label: 'Mes exercices Python', icon: Code },
			{ href: '/blocs/exercices/mes-exercices', label: 'Mes exercices Blocs', icon: Puzzle },
			{ href: '/dashboard/teacher/figures', label: 'Figures', icon: Shapes },
			{
				href: '/dashboard/teacher/gamification',
				label: 'Récompenses',
				icon: Gift,
				badge: pendingVipRequestsCount > 0 ? pendingVipRequestsCount : undefined,
				badgeLabel:
					pendingVipRequestsCount > 0
						? `${pendingVipRequestsCount} ${pendingVipRequestsCount === 1 ? 'demande' : 'demandes'} en attente`
						: undefined
			},
			{ href: '/dashboard/teacher/moderation', label: 'Modération', icon: ShieldAlert },
			messagesLink(unreadMessagesCount),
			{ href: '/dashboard/friends', label: lore.entities.friends, icon: Users },
			{ href: '/dashboard/chat', label: 'Chat', icon: MessageCircle },
			// Entry point to the admin section. Visible to teachers (who step up via
			// the elevation screen) and admins; never to students. The route itself
			// is guarded by /dashboard/admin/+layout.server.ts.
			{ href: '/dashboard/admin', label: 'Administration', icon: ShieldCheck },
			...footerLinks
		];
	}

	if (role === 'admin') {
		return [
			...common,
			{ href: '/dashboard/admin', label: 'Administration', icon: ShieldCheck },
			{ href: '/dashboard/admin/schools', label: 'Écoles', icon: School },
			{ href: '/dashboard/admin/cours-particuliers', label: 'Cours particuliers', icon: UserPlus },
			{ href: '/dashboard/admin/users', label: 'Utilisateurs', icon: Users },
			{ href: '/dashboard/admin/classes', label: 'Classes', icon: GraduationCap },
			{ href: '/dashboard/admin/questions', label: 'Questions', icon: BookOpen },
			{ href: '/dashboard/admin/vip-cards', label: 'Cartes VIP', icon: Sparkles },
			{ href: '/dashboard/admin/bug-reports', label: 'Signalements de bugs', icon: Bug },
			// Personal kanban board(s) for tracking site-wide work (features,
			// bugs, roadmap). RLS already lets admins own + manage their own
			// boards out of the box; this link is the only thing they were
			// missing to reach it without typing the URL.
			{ href: '/organisation/kanban', label: 'Suivi du site', icon: Kanban },
			{ href: '/dashboard/admin/cron', label: 'Tâches planifiées', icon: Clock },
			{ href: '/dashboard/admin/docs', label: 'Documentation', icon: FileText },
			{
				href: '/dashboard/admin/integrite-donnees',
				label: 'Intégrité des données',
				icon: DatabaseCheck
			},
			// Sauvegarde et restauration des banques d'exercices et de modèles de questions :
			// la page existait sans entrée au menu, on n'y arrivait qu'en tapant l'adresse.
			{ href: '/dashboard/admin/backup', label: 'Sauvegarde', icon: DatabaseBackup },
			// Espace des pages de dev, hors du tableau de bord (chantier demo-debug).
			{ href: '/dev', label: 'Débogage', icon: Settings },
			{ href: '/dashboard/admin/settings', label: 'Réglages', icon: Settings },
			...footerLinks
		];
	}

	return [...common, ...footerLinks];
}

/**
 * Liens de la barre latérale qui restent surlignés au-delà de leur propre adresse,
 * avec les débuts d'adresse qui les allument. Une rubrique l'est sur ses sous-pages ;
 * « Mon travail » l'est aussi sur les listes complètes de fiches et de contrôles,
 * qui s'ouvrent depuis lui et y reviennent (#1121), et sur « Mes révisions », qui
 * n'a pas d'entrée au menu (D54).
 */
const ACTIVE_PREFIXES: Record<string, string[]> = {
	'/dashboard/admin/docs': ['/dashboard/admin/docs'],
	'/dashboard/admin/bug-reports': ['/dashboard/admin/bug-reports'],
	'/dashboard/teacher/contenu': ['/dashboard/teacher/contenu'],
	'/dashboard/teacher/figures': ['/dashboard/teacher/figures'],
	'/dashboard/teacher/gamification': ['/dashboard/teacher/gamification'],
	'/dashboard/teacher/moderation': ['/dashboard/teacher/moderation'],
	'/dashboard/student/work': [
		'/dashboard/student/work',
		'/dashboard/student/worksheets',
		'/dashboard/student/assessments',
		'/dashboard/revisions'
	],
	'/dashboard/bug-reports': ['/dashboard/bug-reports'],
	// `/messages` renvoie à `/messages/inbox` : toute la messagerie surligne le lien
	'/messages': ['/messages']
};

/** Le lien `href` de la barre latérale est-il celui de la page `pathname` ? */
export function isNavLinkActive(href: string, pathname: string): boolean {
	const prefixes = ACTIVE_PREFIXES[href];
	if (prefixes) return prefixes.some((prefix) => pathname.startsWith(prefix));
	return pathname === href;
}
