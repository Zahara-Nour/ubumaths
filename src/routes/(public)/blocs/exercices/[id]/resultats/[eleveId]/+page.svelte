<!--
  /blocs/exercices/[id]/resultats/[eleveId] — les essais d'un élève (journal `blockly-playground`,
  PR 3b) : choisir un essai montre son programme en lecture seule (« Lancer » reste permis, avec
  les valeurs du premier cas visible) et le verdict que l'élève a reçu. Programme et verdict
  viennent de la base : rendus en texte, verdict vérifié avant l'affichage.
-->
<script lang="ts">
	import { CircleCheck, CircleX } from '@lucide/svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import BlocsBacASable from '#lib/components/blockly/BlocsBacASable.svelte';
	import VerdictBlocs from '#lib/components/blockly/VerdictBlocs.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { estVerdict, resumeVerdict } from '#lib/shared/blockly/exercices/verdict-lu.ts';
	import { formatDeadlineFull } from '#lib/utils/dates.ts';

	let { data } = $props();

	let choisi = $state<string | null>(null);

	const essai = $derived(data.essais.find((e) => e.id === choisi) ?? data.essais[0] ?? null);

	const programme = $derived(
		essai && typeof essai.programme === 'object' && essai.programme !== null
			? (essai.programme as Record<string, unknown>)
			: null
	);

	/** L'exercice a changé depuis cet essai : son verdict est celui d'alors. */
	const essaiAncien = $derived(
		essai !== null && Date.parse(essai.exerciceModifieLe) < Date.parse(data.exercice.updated_at)
	);
</script>

<svelte:head>
	<title>{data.eleve.nom} – « {data.exercice.title} » – Chiphre</title>
</svelte:head>

<div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices/{data.exercice.id}/resultats" label="Retour aux résultats" />
		<h1 class="text-2xl font-bold">{data.eleve.nom}</h1>
		<p class="text-sm text-muted-foreground">
			« {data.exercice.title} » · {data.eleve.essais} essai{data.eleve.essais > 1 ? 's' : ''}
			{#if data.eleve.essais > data.essais.length}
				({data.essais.length} derniers montrés)
			{/if}
		</p>
	</div>

	{#if data.essais.length === 0}
		<p class="rounded-lg border border-dashed border-border p-8 text-center text-muted-foreground">
			Pas encore d’essai.
		</p>
	{:else}
		<div class="flex flex-col gap-4 lg:flex-row">
			<nav aria-label="Essais de l’élève" class="lg:w-64 lg:shrink-0">
				<ol class="flex max-h-[70vh] flex-col gap-1 overflow-y-auto">
					{#each data.essais as e (e.id)}
						<li>
							<button
								type="button"
								class="flex w-full flex-col items-start gap-0.5 rounded-md border px-3 py-2 text-left text-sm {e.id ===
								essai?.id
									? 'border-primary bg-muted'
									: 'border-border hover:bg-muted'}"
								aria-current={e.id === essai?.id ? 'true' : undefined}
								onclick={() => (choisi = e.id)}
							>
								<span class="flex items-center gap-1.5 font-medium">
									{#if e.reussi}
										<CircleCheck
											class="size-4 text-green-700 dark:text-green-400"
											aria-hidden="true"
										/>
									{:else}
										<CircleX class="size-4 text-destructive" aria-hidden="true" />
									{/if}
									Essai {e.numero}
									{#if e.enRetard}
										<Badge variant="secondary">En retard</Badge>
									{/if}
								</span>
								<span class="text-xs text-muted-foreground">{resumeVerdict(e.verdict)}</span>
								<span class="text-xs text-muted-foreground">{formatDeadlineFull(e.le)}</span>
							</button>
						</li>
					{/each}
				</ol>
			</nav>

			{#if essai}
				<section aria-label={`Essai ${essai.numero}`} class="flex min-w-0 flex-1 flex-col gap-3">
					{#if essaiAncien}
						<p class="text-sm text-muted-foreground">
							Exercice modifié depuis cet essai : le verdict est celui d’alors.
						</p>
					{/if}
					{#if programme}
						{#key essai.id}
							<BlocsBacASable
								depart={programme}
								cleSauvegarde={null}
								lectureSeule
								nom="essai"
								valeursDeDepart={data.valeursDeDepart}
							>
								{#snippet apres()}
									<div class="flex flex-col gap-2">
										<p class="text-sm font-medium">Verdict reçu par l’élève</p>
										{#if estVerdict(essai.verdict)}
											<VerdictBlocs verdict={essai.verdict} libelleObtenu="Son programme" />
										{:else}
											<p class="text-sm text-muted-foreground">Verdict illisible.</p>
										{/if}
									</div>
								{/snippet}
							</BlocsBacASable>
						{/key}
					{:else}
						<p class="text-sm text-muted-foreground">Programme illisible.</p>
					{/if}
				</section>
			{/if}
		</div>
	{/if}
</div>
