<!-- Fenêtre d'essai : trois boutons, celui du milieu ouvre une fenêtre empilée (écart V140). -->
<script lang="ts">
	import { modalStack } from '#lib/stores/modalStack.svelte.ts';
	import TwoButtonsModal from './TwoButtonsModal.svelte';

	function openDetail(): void {
		modalStack.push({ component: TwoButtonsModal, props: {}, canDismiss: true });
	}
</script>

<div class="rounded bg-white p-4">
	<h2>Fenêtre du dessous</h2>
	<button type="button">Carte 1</button>
	<button type="button" onclick={openDetail}>Carte 2</button>
	<button type="button">Carte 3</button>
</div>
