<script lang="ts">
	import { page } from '$app/state';
	import { resolvePath } from '#lib/navigation/resolve-path.ts';
	import {
		PUBLIC_NAV_ITEMS,
		groupNavItems,
		isNavItemActive,
		navItemsForRole,
		type NavItem
	} from '#lib/navigation/public-nav-items.ts';
	import type { Tables } from '#lib/types/database.ts';

	// Props
	let {
		profile = null,
		items = PUBLIC_NAV_ITEMS
	}: {
		profile?: Tables<'profiles'> | null;
		items?: NavItem[];
	} = $props();

	// Liens réservés filtrés, adresse propre au rôle (Automaths : catalogue pour le prof),
	// puis rangés par groupe : un trait entre deux groupes (décision de David, 2026-12-09)
	let groups = $derived(groupNavItems(navItemsForRole(items, profile?.role ?? null)));
	// Adresses surlignables du menu : le lien le plus précis l'emporte (« Exercices Blocs »)
	let liensActifs = $derived(groups.flat().map((item) => item.activeHref ?? item.href));

	// Lien surligné : même règle que le tiroir (écart V75)
	function isActive(href: string): boolean {
		return isNavItemActive(href, page.url.pathname, liensActifs);
	}
</script>

{#snippet itemLink(item: NavItem)}
	<a
		href={resolvePath(item.href)}
		data-sveltekit-preload-data="tap"
		class="flex w-22 flex-col items-center gap-1 rounded-lg px-1 py-2 transition-colors {isActive(
			item.activeHref ?? item.href
		)
			? 'bg-primary/10 text-primary'
			: 'text-muted-foreground hover:bg-muted/60 hover:text-foreground'}"
		title={item.label}
	>
		<item.icon class="h-6 w-6" />
		<span class="text-center text-xs leading-tight font-medium">{item.label}</span>
	</a>
{/snippet}

<!-- RAIL SIDEBAR - Vertical icon navigation -->
<!-- Largeur : le plus long libellé (« Constructions », ~81 px en text-xs) tient dans son lien
     de 88 px, à distance du bord de la barre (96 px) ; libellés sur une ligne, jamais renommés -->
<!-- Fenêtre basse : la barre défile seule ; sinon elle déborde du cadre de la coquille,
     qui se décale tout seul et reste coincé (V228) -->
<aside
	class="hidden w-24 shrink-0 [scrollbar-width:thin] overflow-y-auto border-r border-border bg-card/50 shadow-sm md:block dark:bg-card"
>
	<nav class="flex flex-col items-center gap-1 py-3" aria-label="Navigation principale">
		{#each groups as group, index (group[0].href)}
			{#if index > 0}
				<hr class="my-1.5 w-10 border-t border-border" />
			{/if}
			{#each group as item (item.href)}
				{@render itemLink(item)}
			{/each}
		{/each}
	</nav>
</aside>
