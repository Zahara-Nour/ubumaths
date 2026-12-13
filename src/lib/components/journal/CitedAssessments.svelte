<!--
	CitedAssessments
	================
	Sous un travail à faire de l'éditeur du cahier : l'état de chaque contrôle que la ligne cite
	(mon-travail PR 6, Q31).

	- donné à la classe : rien à faire ;
	- publié et pas encore donné : le bouton « Le donner à la classe » (assignation à la classe,
	  comme sur la page d'assignation) — tant que le contrôle n'est pas donné, l'élève voit la
	  référence sans lien ;
	- brouillon : « Publie le contrôle d'abord » ;
	- archivé et pas donné : il ne se donne plus ;
	- illisible (supprimé, ou d'un autre professeur) : rien à proposer.
-->

<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { ClipboardCheck } from '@lucide/svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { extractResourceReferences } from '#lib/resources/references.ts';
	import type { ClassAssessmentState } from '#lib/types/journal.ts';

	interface Props {
		/** Texte courant de la ligne (ubumark). */
		content: string;
		classId: string;
		/** État de chaque contrôle pour la classe (id en minuscules) ; absent : pas encore lu. */
		states: Record<string, ClassAssessmentState>;
		/** Un contrôle vient d'être donné à la classe. */
		ongiven: (assessmentId: string) => void;
	}

	let { content, classId, states, ongiven }: Props = $props();

	const GIVE_ERROR = 'Le contrôle n’a pas pu être donné à la classe';

	let giving = $state<string | null>(null);

	/** Les contrôles cités, une fois chacun, avec le libellé de leur première citation. */
	const cited = $derived.by(() => {
		const seen = new Map<string, string>();
		for (const reference of extractResourceReferences(content)) {
			const id = reference.id.toLowerCase();
			if (reference.kind === 'assessment' && !seen.has(id)) seen.set(id, reference.label);
		}
		return [...seen].map(([id, label]) => ({ id, label }));
	});

	async function giveToClass(assessmentId: string) {
		giving = assessmentId;
		try {
			const response = await fetch('/api/teacher/journal/give-assessment', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ classId, assessmentId })
			});
			if (!response.ok) {
				const body = (await response.json().catch(() => null)) as { error?: string } | null;
				toaster.error(body?.error ?? GIVE_ERROR);
				return;
			}
			ongiven(assessmentId);
			toaster.success('Contrôle donné à la classe');
		} catch {
			toaster.error(GIVE_ERROR);
		} finally {
			giving = null;
		}
	}
</script>

{#if cited.length > 0}
	<ul class="space-y-2" data-testid="cited-assessments">
		{#each cited as controle (controle.id)}
			{@const state = states[controle.id]}
			<li class="flex flex-wrap items-center gap-2 text-sm">
				<ClipboardCheck class="h-4 w-4 flex-shrink-0 text-muted-foreground" />
				<span class="font-medium">{controle.label}</span>
				{#if state === 'given'}
					<span class="text-muted-foreground">Donné à la classe</span>
				{:else if state === 'not_given'}
					<span class="text-muted-foreground" data-testid="cited-assessments-not-given">
						Pas encore donné à la classe
					</span>
					<Button
						type="button"
						variant="outline"
						size="sm"
						disabled={giving !== null}
						onclick={() => giveToClass(controle.id)}
					>
						{giving === controle.id ? 'Envoi…' : 'Le donner à la classe'}
					</Button>
				{:else if state === 'draft'}
					<span class="text-muted-foreground" data-testid="cited-assessments-draft">
						Brouillon : publie le contrôle d’abord
					</span>
				{:else if state === 'archived'}
					<span class="text-muted-foreground">
						Contrôle archivé : il ne se donne plus à la classe
					</span>
				{/if}
			</li>
		{/each}
	</ul>
{/if}
