<!--
  /blocs/exercices/[id]/resultats — tableau des élèves d'un exercice Blocs donné (journal
  `blockly-playground`, PR 3b). Un clic sur un élève ouvre ses essais.
-->
<script lang="ts">
	import { CircleCheck, CircleDashed, CircleX, Send } from '@lucide/svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { formatDeadlineFull } from '#lib/utils/dates.ts';

	let { data } = $props();

	const LIBELLES = {
		reussi: 'Réussi',
		pas_encore: 'Pas encore',
		pas_commence: 'Pas commencé'
	} as const;

	const compte = $derived({
		reussi: data.eleves.filter((e) => e.statut === 'reussi').length,
		pas_encore: data.eleves.filter((e) => e.statut === 'pas_encore').length,
		pas_commence: data.eleves.filter((e) => e.statut === 'pas_commence').length
	});

	function nom(eleve: { prenom: string; nom: string }): string {
		return `${eleve.prenom} ${eleve.nom}`.trim() || 'Élève sans nom';
	}
</script>

<svelte:head>
	<title>Résultats de « {data.exercice.title} » – Chiphre</title>
</svelte:head>

<div class="mx-auto flex w-full max-w-4xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices/{data.exercice.id}" label="Retour à l’exercice" />
		<div class="flex flex-wrap items-center justify-between gap-2">
			<h1 class="text-2xl font-bold">Résultats de « {data.exercice.title} »</h1>
			<Button variant="outline" size="sm" href="/blocs/exercices/{data.exercice.id}/donner">
				<Send class="size-4" aria-hidden="true" /> Donner
			</Button>
		</div>
	</div>

	{#if data.eleves.length === 0}
		<p class="rounded-lg border border-dashed border-border p-8 text-center text-muted-foreground">
			Cet exercice n’est encore donné à personne.
		</p>
	{:else}
		<p class="text-sm text-muted-foreground">
			{compte.reussi} réussi{compte.reussi > 1 ? 's' : ''} · {compte.pas_encore} pas encore ·
			{compte.pas_commence} pas commencé{compte.pas_commence > 1 ? 's' : ''}
		</p>
		<div class="overflow-x-auto rounded-md border border-border">
			<table class="w-full text-sm">
				<thead class="bg-muted text-left">
					<tr>
						<th scope="col" class="px-3 py-2 font-medium">Élève</th>
						<th scope="col" class="px-3 py-2 font-medium">Classe</th>
						<th scope="col" class="px-3 py-2 font-medium">Statut</th>
						<th scope="col" class="px-3 py-2 text-right font-medium">Essais</th>
						<th scope="col" class="px-3 py-2 font-medium">Dernier essai</th>
					</tr>
				</thead>
				<tbody>
					{#each data.eleves as eleve (eleve.eleveId)}
						<tr class="border-t border-border">
							<th scope="row" class="px-3 py-2 text-left font-medium">
								{#if eleve.essais > 0}
									<a
										class="hover:underline"
										href="/blocs/exercices/{data.exercice.id}/resultats/{eleve.eleveId}"
									>
										{nom(eleve)}
									</a>
								{:else}
									{nom(eleve)}
								{/if}
							</th>
							<td class="px-3 py-2 text-muted-foreground">
								{eleve.classes.length > 0 ? eleve.classes.join(', ') : 'À son nom'}
							</td>
							<td class="px-3 py-2">
								<span class="flex items-center gap-1.5">
									{#if eleve.statut === 'reussi'}
										<CircleCheck
											class="size-4 text-green-700 dark:text-green-400"
											aria-hidden="true"
										/>
									{:else if eleve.statut === 'pas_encore'}
										<CircleX class="size-4 text-destructive" aria-hidden="true" />
									{:else}
										<CircleDashed class="size-4 text-muted-foreground" aria-hidden="true" />
									{/if}
									{LIBELLES[eleve.statut]}
								</span>
							</td>
							<td class="px-3 py-2 text-right tabular-nums">{eleve.essais}</td>
							<td class="px-3 py-2 text-muted-foreground">
								{eleve.dernierEssai ? formatDeadlineFull(eleve.dernierEssai) : '—'}
							</td>
						</tr>
					{/each}
				</tbody>
			</table>
		</div>
	{/if}
</div>
