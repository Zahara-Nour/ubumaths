<!--
	ClassNotesSection
	=================

	Rubrique « Notes de cours » de l'élève, au-dessus des chapitres de sa classe.
	Une panne de Google s'affiche ici et ne casse pas la page.

	@module components/cours/ClassNotesSection
-->
<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import type { ClassNotesResult } from '#lib/types/class-notes.ts';
	import { NotebookPen } from '@lucide/svelte';
	import ClassNotesList from './ClassNotesList.svelte';

	interface Props {
		classId: string;
		notes: Promise<ClassNotesResult>;
	}

	let { classId, notes }: Props = $props();
</script>

{#snippet unavailable()}
	<p class="text-sm text-muted-foreground">Notes indisponibles pour l’instant</p>
{/snippet}

<Card.Root class="mb-6">
	<Card.Content class="space-y-3 p-4">
		<h3 class="flex items-center gap-2 font-semibold">
			<NotebookPen class="h-5 w-5 text-primary" />
			Notes de cours
		</h3>
		{#await notes}
			<p class="text-sm text-muted-foreground" role="status">Chargement des notes…</p>
		{:then result}
			{#if result.status === 'ok'}
				<ClassNotesList notes={result.notes} {classId} />
			{:else}
				{@render unavailable()}
			{/if}
		{:catch}
			{@render unavailable()}
		{/await}
	</Card.Content>
</Card.Root>
