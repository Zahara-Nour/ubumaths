<!--
	ReportedWork
	============
	Ce que l'auteur d'un signalement avait sous les yeux (page de l'admin, chantier `un-souci`,
	partie 4) : modèle, tirage, et pour chaque case sa réponse, l'attendu et le verdict. Tout vient
	du navigateur de l'auteur : affiché en texte, jamais interprété.
-->

<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { WorkInProgress } from '#lib/types/bug-reports.ts';
	import { canReplay, WORK_VERDICT_LABELS, workCases } from '#lib/utils/bug-report-work.ts';
	import { RotateCcw } from '@lucide/svelte';

	// Types
	interface Props {
		work: WorkInProgress[];
		reportId: string;
		/** Sur la page qui rejoue la question : sans le bouton */
		replay?: boolean;
	}

	let { work, reportId, replay = true }: Props = $props();

	// Constantes
	const KIND_LABELS: Record<WorkInProgress['kind'], string> = {
		question: 'Question',
		exercise: 'Exercice',
		python: 'Exercice Python'
	};
	const SOURCE_LABELS = { assessment: 'contrôle', 'grand-prix': 'Grand Prix', czar: 'Czar' };

	// Functions
	function drawOf(item: WorkInProgress): string {
		return [
			item.seed !== undefined && `graine ${item.seed}`,
			item.variation !== undefined && `variation ${item.variation}`,
			item.asChoice && 'en QCM',
			item.source && `${SOURCE_LABELS[item.source.kind]}, question ${item.source.position + 1}`
		]
			.filter(Boolean)
			.join(' · ');
	}
</script>

<div class="space-y-2" data-testid="reported-work">
	<h3 class="font-medium">
		{work.length > 1 ? 'Questions à l’écran' : 'Question ou exercice à l’écran'}
	</h3>
	{#each work as item, index (index)}
		{@const cases = workCases(item)}
		<div class="space-y-2 rounded-lg bg-muted p-3 text-sm">
			<p class="font-medium break-words">
				{KIND_LABELS[item.kind]}{item.title ? ` : ${item.title}` : ''}
			</p>
			{#if drawOf(item)}
				<p class="text-xs text-muted-foreground">{drawOf(item)}</p>
			{/if}
			{#if item.source && item.seed === undefined}
				<p class="text-xs text-muted-foreground">
					{item.id ? 'Modèle non vérifié' : 'Modèle introuvable'} : la partie n’a pas été retrouvée ici.
				</p>
			{/if}
			{#if item.statement}
				<p class="text-xs break-words whitespace-pre-wrap">{item.statement}</p>
			{/if}

			{#if item.correction}
				<p>
					Correction affichée{item.correction.verdict
						? `, jugée : ${WORK_VERDICT_LABELS[item.correction.verdict]}`
						: ', sans réponse jugée'}
				</p>
			{:else if item.kind === 'question'}
				<p>{item.answer ? 'Réponse en cours, pas encore corrigée' : 'Aucune réponse commencée'}</p>
			{/if}

			{#if cases.length > 0}
				<p class="text-xs text-muted-foreground">Tel qu’envoyé par le navigateur de l’élève :</p>
				<ul class="space-y-1">
					{#each cases as line, i (i)}
						<li class="break-words">
							Case {i + 1} : <code class="whitespace-pre-wrap">{line.answer || 'vide'}</code>
							{#if line.expected !== undefined}
								· attendu <code class="whitespace-pre-wrap">{line.expected}</code>
							{/if}
							{#if line.verdict}· {line.verdict}{/if}
						</li>
					{/each}
				</ul>
			{/if}

			<div class="flex flex-wrap gap-2">
				{#if replay && canReplay(item)}
					<Button
						size="sm"
						variant="outline"
						href="/dashboard/admin/bug-reports/{reportId}/rejouer?question={index}"
					>
						<RotateCcw class="mr-2 h-4 w-4" aria-hidden="true" />
						Rejouer cette question
					</Button>
				{/if}
				{#if item.kind === 'question' && item.id}
					<Button size="sm" variant="ghost" href="/dashboard/admin/questions/{item.id}/preview">
						Voir le modèle
					</Button>
				{/if}
			</div>
		</div>
	{/each}
</div>
