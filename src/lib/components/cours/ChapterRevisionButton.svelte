<!--
	ChapterRevisionButton
	=====================

	Entrée vers la séance du paquet CALCULÉ d'un chapitre (questions de cours,
	étape 3). Paquet vide ou illisible → rien (L4) ; rien de dû ni de nouveau
	→ « Rien à revoir aujourd'hui » (L3), jamais une séance vide. Deux façons
	de lancer : flash-cards ou saisie (chantier `revision-saisie`).
-->

<script lang="ts">
	import ReviewLaunchButtons from '#lib/components/srs/ReviewLaunchButtons.svelte';
	import { chapterRevisionHref } from '#lib/navigation/return-links.ts';
	import { Brain } from '@lucide/svelte';

	interface Props {
		chapterId: string;
		/** `null` : paquet illisible (panne tracée côté serveur) */
		deck: { deckSize: number; toReview: number } | null;
	}

	let { chapterId, deck }: Props = $props();
</script>

{#if deck && deck.deckSize > 0}
	{#if deck.toReview > 0}
		<div class="space-y-2">
			<p class="flex items-center gap-2 text-sm font-medium">
				<Brain class="h-4 w-4" aria-hidden="true" />
				Réviser ce chapitre : {deck.toReview} à revoir
			</p>
			<ReviewLaunchButtons
				flashHref={chapterRevisionHref(chapterId, 'flash')}
				typingHref={chapterRevisionHref(chapterId, 'typing')}
				choiceHref={chapterRevisionHref(chapterId, 'choice')}
			/>
		</div>
	{:else}
		<p class="text-sm text-muted-foreground">Rien à revoir aujourd'hui</p>
	{/if}
{/if}
