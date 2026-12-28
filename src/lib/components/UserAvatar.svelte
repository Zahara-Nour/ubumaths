<!--
	UserAvatar
	==========

	Affiche l'avatar d'un utilisateur, avec trois niveaux de repli :
	1. l'avatar porté, pris dans la boutique (`avatar_url`) ; une photo Google n'est JAMAIS
	   chargée (`displayedAvatarUrl`, décision de David du 2026-12-28) ;
	2. l'image du rôle, `getAvatarFallback(role)`, servie par Chiphre ;
	3. les initiales, derrière l'image : visibles pendant le chargement et en dernier recours.
-->
<script lang="ts" module>
	import { SvelteSet } from 'svelte/reactivity';

	/**
	 * Adresses déjà en échec, communes à toutes les instances : l'image du rôle est montrée
	 * aussitôt ailleurs. `SvelteSet` pour que `$derived` suive ; vidé au rechargement de la page.
	 */
	const failedUrls = new SvelteSet<string>();
</script>

<script lang="ts">
	import { cn } from '#lib/utils.ts';
	import {
		displayedAvatarUrl,
		getAvatarFallback,
		getAvatarInitials,
		type UserRole
	} from '#lib/utils/avatar.ts';

	interface Props {
		avatar_url?: string | null;
		role?: string | null;
		firstname?: string | null;
		lastname?: string | null;
		class?: string;
		/**
		 * Mark the avatar as purely decorative. Set to true when the surrounding
		 * element (e.g. a link or button) already provides an accessible name —
		 * this hides the image from screen readers to avoid double-announcement.
		 */
		decorative?: boolean;
		/**
		 * `<img loading>` : `'lazy'` par défaut (listes d'élèves) ; `'eager'` pour un avatar
		 * visible d'emblée (en-tête).
		 */
		loading?: 'lazy' | 'eager';
	}

	let {
		avatar_url = null,
		role = 'student',
		firstname = null,
		lastname = null,
		class: className = 'h-10 w-10',
		decorative = false,
		loading = 'lazy'
	}: Props = $props();

	const fallbackSrc = $derived(getAvatarFallback((role as UserRole) || 'student'));
	const initials = $derived(getAvatarInitials(firstname, lastname));

	const wornSrc = $derived(displayedAvatarUrl(avatar_url));
	const src = $derived(wornSrc && !failedUrls.has(wornSrc) ? wornSrc : fallbackSrc);

	function handleImgError() {
		if (wornSrc) failedUrls.add(wornSrc);
	}
</script>

<!-- Initials sit behind the image as ultimate fallback (z-0 < z-10) -->
<div
	class={cn('relative flex size-8 shrink-0 overflow-hidden rounded-full', className)}
	aria-hidden={decorative ? 'true' : undefined}
>
	<span class="absolute inset-0 flex items-center justify-center bg-muted text-xs">
		{initials}
	</span>
	<img
		{src}
		{loading}
		referrerpolicy="no-referrer"
		alt={decorative ? '' : firstname ? `${firstname} ${lastname ?? ''}`.trim() : 'User'}
		class="relative z-10 aspect-square size-full object-cover"
		onerror={handleImgError}
	/>
</div>
