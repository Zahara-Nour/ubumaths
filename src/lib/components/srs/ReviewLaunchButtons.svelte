<!--
	ReviewLaunchButtons
	===================

	Trois façons de lancer une séance de révision (chantier `revision-saisie`,
	phase 0 validée par David le 2026-12-16) : « Lancer en flash-cards » (l'élève
	retourne la carte et se note), « Lancer en mode saisie » (il tape, « Valider »
	corrige) et « Lancer en QCM » (chantier `revision-qcm`, 2026-12-17 : la
	question en QCM quand elle le peut, sinon en saisie). Posé partout où une
	révision se lance : Programme, page d'un paquet, chapitre. Aucun choix retenu
	d'une fois sur l'autre.

	Props:
	- flashHref, typingHref, choiceHref : adresses des trois séances
	- size : taille des boutons (`sm` dans les sections du Programme)
-->

<script lang="ts">
	import { Button, type ButtonSize } from '#lib/components/ui/button/index.ts';
	import { Keyboard, Layers, ListChecks } from '@lucide/svelte';

	interface Props {
		flashHref: string;
		typingHref: string;
		choiceHref: string;
		size?: ButtonSize;
	}

	let { flashHref, typingHref, choiceHref, size = 'default' }: Props = $props();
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
	<Button href={choiceHref} {size} variant="outline" class="gap-1">
		<ListChecks class="h-4 w-4" aria-hidden="true" />
		Lancer en QCM
	</Button>
</div>
