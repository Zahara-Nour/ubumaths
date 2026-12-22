<!--
	BugReportSeanceButton
	=====================
	« Signaler un problème » dans la ligne « Quitter » d'une révision, au téléphone et sur
	écran tactile (E123) : dans le fil de la page, il ne couvre aucun bouton. Rien sur
	ordinateur, où `BugReportFAB` reste en bas à droite. Marge négative : la cible fait
	44 px sans agrandir la ligne.
-->

<script lang="ts">
	import { untrack } from 'svelte';
	import { MediaQuery } from 'svelte/reactivity';
	import { Bug } from '@lucide/svelte';
	import { SEANCE_BADGE_QUERY } from '#lib/components/buddy/seance-badge.svelte.ts';
	import { seanceReport } from './seance-report.svelte.ts';

	// Variables
	const touchScreen = new MediaQuery(SEANCE_BADGE_QUERY, false);

	// Tant que ce bouton est là, le bouton fixe s'efface
	$effect(() => {
		if (!touchScreen.current) return;
		untrack(() => (seanceReport.headers += 1));
		return () => {
			seanceReport.headers -= 1;
		};
	});
</script>

{#if touchScreen.current && seanceReport.open}
	<button
		type="button"
		onclick={seanceReport.open}
		class="-my-2 flex h-11 w-11 shrink-0 cursor-pointer items-center justify-center rounded-full text-muted-foreground transition-transform hover:text-foreground active:scale-95"
		aria-label="Signaler un problème"
		title="Signaler un problème"
		data-hors-capture
		data-sous-calculatrice
	>
		<Bug class="h-5 w-5" aria-hidden="true" />
	</button>
{/if}
