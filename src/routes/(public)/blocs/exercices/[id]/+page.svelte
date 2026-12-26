<!--
  /blocs/exercices/[id] — un exercice Blocs, côté élève (journal `blockly-playground`, PR 2c) :
  « Lancer » dans le navigateur, « Vérifier » sur le serveur (la solution et les cas cachés n'en
  sortent pas). Le programme en cours reste dans le navigateur, par exercice.

  Exercice donné à l'élève connecté (PR 3b) : chaque « Vérifier » est un essai enregistré ;
  essais faits, badge « Réussi », « Vérifier » grisé au dernier essai, historique et
  « Reprendre ce programme ». Programme et verdict relus de la base : en texte seulement.
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import { page } from '$app/state';
	import { CalendarClock, ChartColumn, CircleCheck, CircleX, Pencil, Send } from '@lucide/svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import ExerciceBlocsEleve from '#lib/components/blockly/ExerciceBlocsEleve.svelte';
	import AddBlocklyToJournalDialog from '#lib/components/journal/AddBlocklyToJournalDialog.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { LIBELLES_NIVEAUX } from '#lib/shared/blockly/exercices/formulaire.ts';
	import { estVerdict, resumeVerdict } from '#lib/shared/blockly/exercices/verdict-lu.ts';
	import type { VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatDeadlineFull } from '#lib/utils/dates.ts';
	import { templatePreviewReturn } from '#lib/navigation/return-links.ts';

	let { data } = $props();

	let editeur = $state<ReturnType<typeof ExerciceBlocsEleve> | null>(null);

	const exercice = $derived(data.exercice);
	const travail = $derived(data.travail);
	/** Ouvert depuis l'aperçu d'un modèle de chapitre : le retour y mène. */
	const previewReturn = $derived(templatePreviewReturn(page.url.searchParams));

	const essaisFaits = $derived(travail?.affectation.essaisFaits ?? 0);

	/** Plus d'essai : « Vérifier » grisé, le message dit pourquoi. */
	const bloque = $derived(
		travail && essaisFaits >= travail.plafond
			? `Tu as utilisé tes ${travail.plafond} essai${travail.plafond > 1 ? 's' : ''}.`
			: null
	);

	const enRetard = $derived(
		travail?.affectation.dueDate ? Date.now() > Date.parse(travail.affectation.dueDate) : false
	);

	function estObjet(valeur: unknown): valeur is Record<string, unknown> {
		return typeof valeur === 'object' && valeur !== null;
	}

	async function verifier(programme: Record<string, unknown>): Promise<VerdictExercice> {
		const reponse = await fetch(`/api/blockly-exercises/${exercice.id}/verifier`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(
				travail ? { programme, affectationId: travail.affectation.id } : { programme }
			)
		});
		if (reponse.status === 429) {
			throw new Error(
				'Beaucoup de vérifications d’un coup : attends une minute avant de réessayer.'
			);
		}
		const lu: unknown = await reponse.json().catch(() => null);
		// Essais comptés côté serveur : l'historique et le compte suivent, même après un refus
		if (travail) await invalidateAll();
		if (reponse.status === 409 || reponse.status === 413) {
			throw new Error(
				estObjet(lu) && typeof lu.message === 'string'
					? lu.message
					: 'Ton programme n’a pas pu être vérifié.'
			);
		}
		if (!reponse.ok || !estObjet(lu) || !estVerdict(lu.verdict)) {
			throw new Error('La vérification n’a pas pu se faire. Réessaie dans un moment.');
		}
		return lu.verdict;
	}

	function reprendre(programme: unknown, numero: number): void {
		if (editeur?.reprendre(programme)) {
			toaster.success(`Programme de l’essai ${numero} repris`);
		} else {
			toaster.error('Ce programme ne peut plus être ouvert : l’exercice a changé depuis.');
		}
	}
</script>

<SeoHead
	title={`${exercice.title} : exercice Blocs | Chiphre`}
	description="Exercice de programmation avec des blocs, vérifié tout de suite."
/>

<div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		{#if previewReturn}
			<BackLink href={previewReturn.href} label={previewReturn.label} />
		{:else}
			<BackLink href="/blocs/exercices" label="Retour aux exercices Blocs" />
		{/if}
		<div class="flex flex-wrap items-center gap-2">
			<h1 class="text-2xl font-bold">{exercice.title}</h1>
			<Badge variant="outline">{LIBELLES_NIVEAUX[exercice.level]}</Badge>
			{#if !exercice.is_public}
				<Badge variant="secondary">Privé</Badge>
			{/if}
			{#if data.prof && exercice.archived_at}
				<Badge variant="secondary">Archivé</Badge>
			{/if}
			{#if data.auteur}
				<Button variant="outline" size="sm" href="/blocs/exercices/{exercice.id}/modifier">
					<Pencil class="size-4" aria-hidden="true" /> Modifier
				</Button>
			{/if}
			{#if data.prof}
				<Button variant="outline" size="sm" href="/blocs/exercices/{exercice.id}/donner">
					<Send class="size-4" aria-hidden="true" /> Donner
				</Button>
				<Button variant="outline" size="sm" href="/blocs/exercices/{exercice.id}/resultats">
					<ChartColumn class="size-4" aria-hidden="true" /> Résultats
				</Button>
				<!-- Le travail de la classe passe par le cahier de texte (ADR 0053, mon-travail PR 4) -->
				<AddBlocklyToJournalDialog
					exerciseId={exercice.id}
					archived={Boolean(exercice.archived_at)}
				/>
			{/if}
		</div>
	</div>

	<!-- Exercice modifié par le prof : nouvelle clé, l'élève repart du nouveau départ -->
	{#key `${exercice.id}:${exercice.updated_at}`}
		<ExerciceBlocsEleve
			bind:this={editeur}
			consigne={exercice.instructions}
			configuration={exercice.configuration}
			depart={exercice.starter}
			cleSauvegarde={`chiphre:blocs:exercice:${exercice.id}:${exercice.updated_at}`}
			{verifier}
			{bloque}
		>
			{#snippet essais()}
				{#if travail}
					<section
						aria-label="Ton travail sur cet exercice"
						class="flex flex-wrap items-center gap-x-4 gap-y-2 rounded-md border border-border bg-muted px-3 py-2 text-sm"
					>
						{#if travail.reussi}
							<Badge class="bg-green-700 text-white dark:bg-green-600">
								<CircleCheck class="size-3.5" aria-hidden="true" /> Réussi
							</Badge>
						{/if}
						<span class="blocs-essais-faits">
							{#if travail.affectation.maxAttempts !== null}
								Essai{essaisFaits > 1 ? 's' : ''} : {essaisFaits} sur {travail.affectation
									.maxAttempts}
							{:else}
								{essaisFaits} essai{essaisFaits > 1 ? 's' : ''}
							{/if}
						</span>
						{#if travail.affectation.dueDate}
							<span class="flex items-center gap-1 {enRetard ? 'text-destructive' : ''}">
								<CalendarClock class="size-4" aria-hidden="true" />
								{enRetard ? 'Date limite passée' : 'Pour le'}
								{formatDeadlineFull(travail.affectation.dueDate)}
								{enRetard ? ' : tes essais sont marqués « en retard »' : ''}
							</span>
						{/if}
						<span class="text-muted-foreground">
							Chaque « Vérifier » compte comme un essai ; « Lancer » est libre.
						</span>
					</section>
				{/if}
			{/snippet}
		</ExerciceBlocsEleve>
	{/key}

	{#if travail && travail.essais.length > 0}
		<details class="rounded-md border border-border">
			<summary class="cursor-pointer px-3 py-2 text-sm font-medium">
				Mes essais ({travail.essais.length}{travail.historiqueCoupe ? ', les plus récents' : ''})
			</summary>
			<ol class="flex flex-col divide-y divide-border border-t border-border">
				{#each travail.essais as essai (essai.id)}
					<li class="flex flex-wrap items-center justify-between gap-2 px-3 py-2 text-sm">
						<span class="flex flex-wrap items-center gap-2">
							{#if essai.reussi}
								<CircleCheck class="size-4 text-green-700 dark:text-green-400" aria-hidden="true" />
							{:else}
								<CircleX class="size-4 text-destructive" aria-hidden="true" />
							{/if}
							<span class="font-medium">Essai {essai.numero}</span>
							<span>{resumeVerdict(essai.verdict)}</span>
							<span class="text-muted-foreground">{formatDeadlineFull(essai.le)}</span>
							{#if essai.enRetard}
								<Badge variant="secondary">En retard</Badge>
							{/if}
						</span>
						<Button
							variant="ghost"
							size="sm"
							onclick={() => reprendre(essai.programme, essai.numero)}
						>
							Reprendre ce programme
						</Button>
					</li>
				{/each}
			</ol>
		</details>
	{/if}
</div>
