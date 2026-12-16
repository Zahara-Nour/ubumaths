<!--
	ReviewLaunchButtons
	===================

	Deux façons de lancer une séance de révision (chantier `revision-saisie`,
	phase 0 validée par David le 2026-12-16) : « Lancer en flash-cards » (l'élève
	retourne la carte et se note) et « Lancer en mode saisie » (il tape, « Valider »
	corrige). Posé partout où une révision se lance : Programme, page d'un
	paquet, chapitre. Aucun choix retenu d'une fois sur l'autre.

	Props:
	- flashHref, typingHref : adresses des deux séances
	- size : taille des boutons (`sm` dans les sections du Programme)
-->

<script lang="ts">
	import { Button, type ButtonSize } from '#lib/components/ui/button/index.ts';
	import { Keyboard, Layers } from '@lucide/svelte';

	interface Props {
		flashHref: string;
		typingHref: string;
		size?: ButtonSize;
	}

	let { flashHref, typingHref, size = 'default' }: Props = $props();
</script>

<div class="flex flex-wrap gap-2">
	<Button href={flashHref} {size} class="gap-1">
		<Layers class="h-4 w-4" aria-hidden="true" />
		Lancer en flash-cards
	</Button>
	<Button href={typingHref} {size} variant="outline" class="gap-1">
		<Keyboard class="h-4 w-4" aria-hidden="true" />
		Lancer en mode saisie
	</Button>
</div>
