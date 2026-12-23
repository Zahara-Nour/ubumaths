<!--
	ReportProblemButton
	===================
	« Un souci ? » : ouvre le panneau de signalement (`ReportProblemPanel`). Pour tout compte
	connecté, si l'admin ne l'a pas désactivé.

	- `place="header"` : dans une barre du haut ; s'efface tant qu'un bouton est dans la page ;
	- `place="page"` : dans la ligne « Quitter » d'une séance, ou sur la page d'erreur ;
	- `place="correction"` : sous une carte de correction, pour viser celle-ci (`work`).

	Jamais en position fixe : il ne couvre aucun bouton (E123).
-->

<script lang="ts">
	import { untrack } from 'svelte';
	import { LifeBuoy } from '@lucide/svelte';
	import { page } from '$app/state';
	import { bugReportsConfigStore } from '#lib/stores/bugReportsConfig.svelte.ts';
	import type { WorkInProgress } from '#lib/types/bug-reports.ts';
	import { openProblemReport, problemReport } from './problem-report.svelte.ts';

	interface Props {
		place: 'header' | 'page' | 'correction';
		/** Question visée, au lieu de ce qui est à l'écran */
		work?: () => WorkInProgress | null;
	}

	let { place, work }: Props = $props();

	const available = $derived(Boolean(page.data?.user) && bugReportsConfigStore.fabEnabled);
	const shown = $derived(available && (place !== 'header' || problemReport.inPage === 0));

	// Tant que ce bouton est dans la page, celui de la barre du haut s'efface
	$effect(() => {
		if (place !== 'page') return;
		untrack(() => (problemReport.inPage += 1));
		return () => {
			problemReport.inPage -= 1;
		};
	});
</script>

{#if shown}
	<button
		type="button"
		onclick={() => openProblemReport(page.route?.id, work)}
		class="inline-flex h-11 shrink-0 cursor-pointer items-center gap-1.5 rounded-md px-2 text-sm font-medium whitespace-nowrap text-muted-foreground transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none {place ===
		'page'
			? '-my-2'
			: ''}"
		title={place === 'correction' ? undefined : 'Signaler un problème sur cette page'}
		data-hors-capture
	>
		<LifeBuoy class="h-5 w-5" aria-hidden="true" />
		{place === 'correction' ? 'Un souci avec cette correction ?' : 'Un souci ?'}
	</button>
{/if}
