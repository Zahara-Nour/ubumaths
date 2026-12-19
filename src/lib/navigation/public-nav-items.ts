/**
 * Liens de la navigation publique : la barre latérale (`Sidebar.svelte`, grand écran) et le
 * tiroir mobile (`Header.svelte`) lisent cette seule liste, pour qu'un lien ajouté à l'une
 * ne manque pas à l'autre (écart L46).
 */
import {
	Home,
	Gamepad2,
	PenTool,
	Terminal,
	Puzzle,
	ListChecks,
	Laugh,
	FlaskConical,
	Zap,
	Newspaper,
	KeyRound,
	SquareFunction,
	BookA,
	Compass
} from '@lucide/svelte';
import type { LucideIcon } from '@lucide/svelte';

// Types
/**
 * Groupe du menu (décision de David, 2026-12-09) : un trait sépare deux groupes, dans la barre
 * latérale comme dans le tiroir. Les groupes suivent l'ordre de la liste.
 */
export type NavSection = 'accueil' | 'entrainement' | 'programmation' | 'outils' | 'lecture';

export type NavItem = {
	label: string;
	href: string;
	icon: LucideIcon;
	roles?: string[];
	/** Adresse propre à un rôle (le prof va au catalogue d'Automaths) */
	hrefByRole?: Record<string, string>;
	/** Adresse qui décide du surlignage, quand le lien mène ailleurs pour ce rôle */
	activeHref?: string;
	section: NavSection;
};

/** Catalogue d'Automaths : l'adresse du prof et de l'admin dans le menu */
const CATALOGUE = '/automaths/catalogue';

// Constantes
/**
 * Menu trié par David le 2026-12-09. Sortis du menu, pages gardées : La Tortue et Programmes de
 * calcul (liées depuis Blocs), Upsilon (plan du site). Libellés sur une ligne dans la barre.
 */
export const PUBLIC_NAV_ITEMS: NavItem[] = [
	{ label: 'Accueil', href: '/', icon: Home, section: 'accueil' },
	// S'entraîner. Chantier `travail-libre` : l'élève et le visiteur s'entraînent, le prof compose
	// ses séries (catalogue)
	{
		label: 'Automaths',
		href: '/automaths',
		icon: Zap,
		hrefByRole: { teacher: CATALOGUE, admin: CATALOGUE },
		section: 'entrainement'
	},
	{ label: 'Jeux', href: '/games', icon: Gamepad2, section: 'entrainement' },
	// Programmer
	{
		label: 'Python',
		href: '/python',
		icon: Terminal,
		roles: ['student', 'teacher'],
		section: 'programmation'
	},
	// Blocs (chantier blockly-playground) : publique, programme gardé dans le navigateur seulement
	{ label: 'Blocs', href: '/blocs', icon: Puzzle, section: 'programmation' },
	// Exercices Blocs (PR 2c) : publics, lisibles et vérifiables sans compte
	{
		label: 'Exercices Blocs',
		href: '/blocs/exercices',
		icon: ListChecks,
		section: 'programmation'
	},
	// Outils. Sans `roles` : ils ne lisent aucune donnée serveur réservée, ils sont donc ouverts,
	// y compris hors connexion. L'atelier est l'entrée unique du grapheur (`/grapheur` y mène
	// encore, ouvert sur le Graphe) : décision G1 de David, 2026-10-04.
	{ label: 'Calculatrice', href: '/calculatrice', icon: SquareFunction, section: 'outils' },
	{ label: 'Atelier', href: '/atelier', icon: FlaskConical, section: 'outils' },
	// Le Cabinet Noir de Turingrad : public, aucune donnée serveur
	{ label: 'Chiffrement', href: '/chiffrement', icon: KeyRound, section: 'outils' },
	// Constructions publiées, lisibles sans compte (chantier constructions-publiques, 2026-12-09) ;
	// après Chiffrement, qui suit l'atelier (décision de David du 2026-10-06)
	{ label: 'Constructions', href: '/constructions', icon: Compass, section: 'outils' },
	{ label: 'Glossaire', href: '/glossaire', icon: BookA, section: 'outils' },
	{
		label: 'Tableau blanc',
		href: '/whiteboard',
		icon: PenTool,
		roles: ['teacher'],
		section: 'outils'
	},
	// Lire, rire
	{ label: 'Shtam', href: '/shtam', icon: Newspaper, section: 'lecture' },
	{ label: 'Zygomatics', href: '/presques-evaluations', icon: Laugh, section: 'lecture' }
];

// Functions
/**
 * Liens visibles pour un rôle (`null` : visiteur), à leur adresse pour ce rôle :
 * un lien réservé (`roles`) n'apparaît qu'aux rôles qu'il nomme.
 */
export function navItemsForRole(items: readonly NavItem[], role: string | null): NavItem[] {
	return items
		.filter((item) => !item.roles || (role !== null && item.roles.includes(role)))
		.map((item) => {
			const href = role ? item.hrefByRole?.[role] : undefined;
			// Le surlignage suit l'adresse d'origine : le prof reste « dans Automaths » sur le panier
			return href ? { ...item, href, activeHref: item.href } : item;
		});
}

/**
 * Un lien est surligné si l'adresse est la sienne ou commence par elle + `/` : un article
 * du Shtam surligne « Shtam ». « Accueil » (`/`) ne l'est que sur `/`. Même règle pour
 * la barre latérale et le tiroir (écart V75). `autres` : les liens de la même liste.
 */
export function isNavItemActive(
	href: string,
	pathname: string,
	autres: readonly string[] = []
): boolean {
	const correspond = (lien: string) =>
		pathname === lien || (lien !== '/' && pathname.startsWith(lien + '/'));
	if (!correspond(href)) return false;
	// Un lien plus précis de la liste l'emporte : sous `/blocs/exercices`, « Exercices Blocs »
	// seul, pas aussi « Blocs »
	return !autres.some((lien) => lien.length > href.length && correspond(lien));
}

/**
 * Liens rangés par groupe, dans l'ordre de la liste : un groupe change dès que `section` change.
 * Un groupe vide (lien réservé à un autre rôle) n'apparaît pas, donc pas de trait en double.
 */
export function groupNavItems(items: readonly NavItem[]): NavItem[][] {
	const groups: NavItem[][] = [];
	for (const item of items) {
		const last = groups.at(-1);
		if (last && last[0].section === item.section) last.push(item);
		else groups.push([item]);
	}
	return groups;
}
