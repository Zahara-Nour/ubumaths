<!--
	CitedExercises
	==============
	Sous un travail à faire de l'éditeur du cahier : l'état de chaque exercice
	que la ligne cite (mon-travail PR 8).

	- son exercice, ouvert à la classe (donné à la classe) : rien à faire ;
	- son exercice, pas encore ouvert : le bouton « L'ouvrir à la classe »
	  (affectation à la classe, sans date), même s'il est public (Q35) ;
	- exercice public d'un autre : ouvert à tous, rien à faire ;
	- illisible (supprimé, ou privé d'un autre) : rien à proposer.
-->

<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { PencilRuler } from '@lucide/svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { extractResourceReferences } from '#lib/resources/references.ts';
	import type { ClassExerciseState } from '#lib/types/journal.ts';

	interface Props {
		/** Texte courant de la ligne (ubumark). */
		content: string;
		classId: string;
		/** État de chaque exercice pour la classe (id en minuscules) ; absent : pas encore lu. */
		states: Record<string, ClassExerciseState>;
		/** Un exercice vient d'être ouvert à la classe. */
		onopened: (exerciseId: string) => void;
	}

	let { content, classId, states, onopened }: Props = $props();

	const OPEN_ERROR = 'L’exercice n’a pas pu être ouvert à la classe';

	let opening = $state<string | null>(null);

	/** Les exercices cités, une fois chacun, avec le libellé de leur première citation. */
	const cited = $derived.by(() => {
		const seen = new Map<string, string>();
		for (const reference of extractResourceReferences(content)) {
			const id = reference.id.toLowerCase();
			if (reference.kind === 'exercise' && !seen.has(id)) seen.set(id, reference.label);
		}
		return [...seen].map(([id, label]) => ({ id, label }));
	});

	async function openToClass(exerciseId: string) {
		opening = exerciseId;
		try {
			const response = await fetch('/api/teacher/journal/open-exercise', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ classId, exerciseId })
			});
			if (!response.ok) {
				const body = (await response.json().catch(() => null)) as { error?: string } | null;
				toaster.error(body?.error ?? OPEN_ERROR);
				return;
			}
			onopened(exerciseId);
			toaster.success('Exercice ouvert à la classe');
		} catch {
			toaster.error(OPEN_ERROR);
		} finally {
			opening = null;
		}
	}
</script>

{#if cited.length > 0}
	<ul class="space-y-2" data-testid="cited-exercises">
		{#each cited as exercice (exercice.id)}
			{@const state = states[exercice.id]}
			<li class="flex flex-wrap items-center gap-2 text-sm">
				<PencilRuler class="h-4 w-4 flex-shrink-0 text-muted-foreground" />
				<span class="font-medium">{exercice.label}</span>
				{#if state === 'open'}
					<span class="text-muted-foreground">Ouvert à la classe</span>
				{:else if state === 'closed'}
					<span class="text-muted-foreground" data-testid="cited-exercises-not-open">
						Pas encore ouvert à la classe
					</span>
					<Button
						type="button"
						variant="outline"
						size="sm"
						disabled={opening !== null}
						onclick={() => openToClass(exercice.id)}
					>
						{opening === exercice.id ? 'Ouverture…' : 'L’ouvrir à la classe'}
					</Button>
				{:else if state === 'public'}
					<span class="text-muted-foreground">Exercice public : ouvert à tous</span>
				{/if}
			</li>
		{/each}
	</ul>
{/if}
