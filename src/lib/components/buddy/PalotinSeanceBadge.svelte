<!--
	PalotinSeanceBadge
	==================
	L'écusson du Palotin dans la ligne « Quitter » d'une séance, au téléphone (E122) :
	dans le fil de la page, il ne couvre aucun bouton. Rien sur ordinateur, où
	`PalotinPresence` garde l'écusson en bas à droite. Marge négative : la cible fait
	44 px sans agrandir la ligne. Masqué avec la fiche pendant que la calculatrice d'une
	question est ouverte (`data-sous-calculatrice`) : le toucher n'ouvrirait rien de visible.
-->

<script lang="ts">
	import PalotinBadge from './PalotinBadge.svelte';
	import { seanceBadge } from './seance-badge.svelte.ts';

	const badge = $derived(seanceBadge.current);
</script>

{#if badge}
	<button
		type="button"
		onclick={badge.toggle}
		class="-my-2 flex h-11 w-11 shrink-0 cursor-pointer items-center justify-center rounded-full transition-transform active:scale-95"
		aria-label="Appeler {badge.name}"
		aria-expanded={badge.open}
		data-hors-capture
		data-sous-calculatrice
	>
		<PalotinBadge palotin={badge.palotin} />
	</button>
{/if}
