<!--
  VerdictBlocs.svelte

  Verdict d'un exercice Blocs (journal `blockly-playground`) : celui de « Vérifier » (page de
  l'élève, « Essayer » du prof) ou celui d'un essai relu (résultats du prof, PR 3b). Tout est
  rendu en texte : un verdict relu vient de la base.
-->
<script lang="ts">
	import { CircleCheck, CircleX } from '@lucide/svelte';
	import type { VerdictCas, VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';
	import { resumeDesValeurs } from '#lib/shared/blockly/exercices/saisie.ts';

	// =============================================================================
	// Types
	// =============================================================================

	interface Props {
		verdict: VerdictExercice;
		/** Le programme vérifié, nommé pour la personne qui lit (« Ton programme », « Son programme »). */
		libelleObtenu?: string;
	}

	let { verdict, libelleObtenu = 'Ton programme' }: Props = $props();

	// =============================================================================
	// Fonctions
	// =============================================================================

	function titreDuCas(cas: VerdictCas, rang: number): string {
		if (cas.cache) return `Cas ${rang} (caché)`;
		return cas.valeurs ? `Cas ${rang} : ${resumeDesValeurs(cas.valeurs)}` : `Cas ${rang}`;
	}
</script>

{#if verdict.etape === 'programme' || verdict.etape === 'figes'}
	<p class="blocs-verdict text-sm text-destructive">{verdict.message}</p>
{:else if verdict.etape === 'exigences'}
	<div class="blocs-verdict text-sm">
		<p class="font-medium text-destructive">
			Pas encore : {libelleObtenu.toLowerCase()} ne respecte pas tout.
		</p>
		<ul class="list-disc pl-5">
			{#each verdict.messages as message (message)}
				<li>{message}</li>
			{/each}
		</ul>
	</div>
{:else}
	{@const reussis = verdict.cas.filter((c) => c.reussi).length}
	<p
		class="blocs-verdict text-sm font-medium {verdict.reussi
			? 'text-green-700 dark:text-green-400'
			: 'text-destructive'}"
	>
		{verdict.reussi
			? `Bravo : ${reussis === 1 ? 'le cas est réussi' : `les ${reussis} cas sont réussis`} !`
			: `Pas encore : ${reussis} cas réussi${reussis > 1 ? 's' : ''} sur ${verdict.cas.length}.`}
	</p>
	<ol class="flex flex-col gap-2">
		{#each verdict.cas as cas, i (i)}
			<li class="rounded-md border border-border px-3 py-2 text-sm">
				<p class="flex items-center gap-2 font-medium">
					{#if cas.reussi}
						<CircleCheck
							class="size-4 shrink-0 text-green-700 dark:text-green-400"
							aria-hidden="true"
						/>
					{:else}
						<CircleX class="size-4 shrink-0 text-destructive" aria-hidden="true" />
					{/if}
					<span>{titreDuCas(cas, i + 1)} — {cas.reussi ? 'Réussi' : 'Pas encore'}</span>
				</p>
				{#if cas.message}
					<p class="mt-1 text-destructive">{cas.message}</p>
				{/if}
				{#if !cas.reussi && cas.dessinDifferent}
					<p class="mt-1">Ton dessin n’est pas celui attendu.</p>
				{/if}
				{#if !cas.reussi && !cas.cache && cas.attendu && cas.obtenu}
					<div class="mt-2 grid grid-cols-2 gap-2 font-mono text-xs">
						<div>
							<p class="mb-1 font-sans font-medium">Attendu</p>
							<ol class="rounded bg-muted px-2 py-1">
								{#each cas.attendu as ligne, k (k)}
									<li class="break-words whitespace-pre-wrap">{ligne}</li>
								{:else}
									<li class="font-sans text-muted-foreground">(rien)</li>
								{/each}
							</ol>
						</div>
						<div>
							<p class="mb-1 font-sans font-medium">{libelleObtenu}</p>
							<ol class="rounded bg-muted px-2 py-1">
								{#each cas.obtenu as ligne, k (k)}
									<li class="break-words whitespace-pre-wrap">{ligne}</li>
								{:else}
									<li class="font-sans text-muted-foreground">(rien)</li>
								{/each}
							</ol>
						</div>
					</div>
					{#if cas.affichagesCoupes}
						<p class="mt-1 text-xs text-muted-foreground">
							Affichages coupés : seul le début est montré.
						</p>
					{/if}
				{/if}
			</li>
		{/each}
	</ol>
{/if}
