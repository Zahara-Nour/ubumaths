<!--
  /blocs/exercices/[id]/donner — donner un exercice Blocs (journal `blockly-playground`, PR 3b ;
  mon-travail PR 4, point 8) : deux modes.
  - « Ouvrir à une classe » : l'exercice s'ouvre à la classe et ses essais s'enregistrent, sans
    arriver dans « Mon travail » (ADR 0053) ; nombre d'essais facultatif, pas de date limite (Q21) ;
    pour en faire un travail à faire : « Ajouter au cahier de texte ».
  - « Donner à des élèves choisis » : l'exercice arrive dans « Mon travail » de l'élève, date
    limite et nombre d'essais facultatifs.
  Liste des affectations, « Retirer » (les essais des élèves restent).
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import {
		Archive,
		CalendarClock,
		ChartColumn,
		Send,
		TriangleAlert,
		User,
		Users,
		X
	} from '@lucide/svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { ConfirmDialog } from '#lib/components/ui/confirm-dialog/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatDeadlineFull } from '#lib/utils/dates.ts';

	let { data } = $props();

	// =============================================================================
	// Constantes
	// =============================================================================

	const ESSAIS_MAX = 100;

	const CIBLES = [
		{ value: 'classe', label: 'Ouvrir à une classe' },
		{ value: 'eleve', label: 'Donner à des élèves choisis' }
	];

	// =============================================================================
	// Variables
	// =============================================================================

	let cible = $state<'classe' | 'eleve'>('classe');
	let classeId = $state('');
	let eleveId = $state('');
	let dateLimite = $state('');
	/** Champ nombre : Svelte y lie un nombre, `null` quand il est vide. */
	let essais = $state<number | null>(null);
	let envoi = $state(false);
	let erreur = $state<string | null>(null);

	/** Affectation dont le retrait attend la confirmation. */
	let aRetirer = $state<{ id: string; nom: string } | null>(null);
	let retrait = $state(false);

	// =============================================================================
	// État dérivé
	// =============================================================================

	const choixDesClasses = $derived(
		data.classes.map((classe) => ({
			value: classe.id,
			label: `${classe.nom} (${classe.eleves} élève${classe.eleves > 1 ? 's' : ''})`
		}))
	);

	const choixDesEleves = $derived(
		data.eleves.map((eleve) => ({
			value: eleve.id,
			label: eleve.classe ? `${eleve.nom} (${eleve.classe})` : `${eleve.nom} (hors classe)`
		}))
	);

	const pret = $derived(cible === 'classe' ? classeId !== '' : eleveId !== '');

	// =============================================================================
	// Fonctions
	// =============================================================================

	function messageDe(lu: unknown, repli: string): string {
		return typeof lu === 'object' &&
			lu !== null &&
			'message' in lu &&
			typeof lu.message === 'string'
			? lu.message
			: repli;
	}

	/** Nombre d'essais saisi : vide = pas de nombre fixé ; sinon un entier de 1 à 100. */
	function lireEssais(): number | null | 'invalide' {
		if (essais === null || essais === undefined) return null;
		if (!Number.isInteger(essais) || essais < 1 || essais > ESSAIS_MAX) return 'invalide';
		return essais;
	}

	async function donner(event: SubmitEvent): Promise<void> {
		event.preventDefault();
		if (!pret || envoi) return;
		erreur = null;
		const maxAttempts = lireEssais();
		if (maxAttempts === 'invalide') {
			erreur = `Le nombre d’essais va de 1 à ${ESSAIS_MAX} (vide : pas de nombre fixé).`;
			return;
		}
		// Date limite : élèves choisis seulement (Q21) ; pour une classe, l'échéance est celle du cahier
		const date = cible === 'eleve' && dateLimite ? new Date(dateLimite) : null;
		if (date && Number.isNaN(date.getTime())) {
			erreur = 'Date limite illisible.';
			return;
		}
		envoi = true;
		try {
			const reponse = await fetch(`/api/blockly-exercises/${data.exercice.id}/affectations`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					...(cible === 'classe'
						? { classId: classeId }
						: { studentId: eleveId, dueDate: date ? date.toISOString() : null }),
					maxAttempts
				})
			});
			const lu: unknown = await reponse.json().catch(() => null);
			if (!reponse.ok) {
				erreur = messageDe(lu, `L’exercice n’a pas pu être donné (${reponse.status}).`);
				return;
			}
			toaster.success(
				cible === 'classe' ? 'Exercice ouvert à la classe' : 'Exercice donné à l’élève'
			);
			classeId = '';
			eleveId = '';
			dateLimite = '';
			essais = null;
			await invalidateAll();
		} catch {
			erreur = 'L’exercice n’a pas pu être donné. Réessaie dans un moment.';
		} finally {
			envoi = false;
		}
	}

	async function retirer(): Promise<void> {
		if (!aRetirer || retrait) return;
		retrait = true;
		try {
			const reponse = await fetch(
				`/api/blockly-exercises/${data.exercice.id}/affectations/${aRetirer.id}`,
				{ method: 'DELETE' }
			);
			if (!reponse.ok) {
				const lu: unknown = await reponse.json().catch(() => null);
				throw new Error(messageDe(lu, `Retrait impossible (${reponse.status})`));
			}
			toaster.success('Affectation retirée ; les essais des élèves restent');
			await invalidateAll();
		} catch (e) {
			toaster.error(e instanceof Error ? e.message : 'Retrait impossible');
		} finally {
			aRetirer = null;
			retrait = false;
		}
	}

	function nomDeLAffectation(affectation: (typeof data.affectations)[number]): string {
		if (affectation.classId) return affectation.classe ?? 'Classe';
		return affectation.eleve || 'Élève';
	}
</script>

<svelte:head>
	<title>Donner « {data.exercice.title} » – Chiphre</title>
</svelte:head>

<div class="mx-auto flex w-full max-w-3xl flex-col gap-6 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices/{data.exercice.id}" label="Retour à l’exercice" />
		<h1 class="text-2xl font-bold">Donner « {data.exercice.title} »</h1>
		<p class="text-sm text-muted-foreground">
			Chaque « Vérifier » sur l’exercice ouvert ou donné compte comme un essai, que tu retrouves
			dans les résultats.
		</p>
	</div>

	{#if data.exercice.is_public}
		<p
			class="flex items-start gap-2 rounded-md border border-border bg-muted px-3 py-2 text-sm"
			role="note"
		>
			<TriangleAlert class="mt-0.5 size-4 shrink-0" aria-hidden="true" />
			<span>
				Exercice public : les élèves peuvent aussi l’essayer sans compte, sans limite. Seuls les
				essais faits connectés comptent dans les résultats.
			</span>
		</p>
	{/if}

	{#if data.exercice.archive}
		<p
			class="flex items-start gap-2 rounded-md border border-border bg-muted px-3 py-2 text-sm"
			role="note"
		>
			<Archive class="mt-0.5 size-4 shrink-0" aria-hidden="true" />
			<span>
				{data.auteur
					? 'Exercice archivé : il ne se donne plus. Désarchive-le dans « Mes exercices » pour le donner.'
					: 'Exercice archivé par son auteur : il ne se donne plus.'}
				Ce qui a déjà été donné continue.
			</span>
		</p>
	{:else}
		<form class="flex flex-col gap-4 rounded-lg border border-border bg-card p-4" onsubmit={donner}>
			<h2 class="text-lg font-semibold">Ouvrir ou donner l’exercice</h2>

			<div class="flex flex-col gap-2">
				<Label for="donner-cible">Comment ?</Label>
				<MySelect
					id="donner-cible"
					items={CIBLES}
					bind:value={() => cible, (valeur) => (cible = valeur === 'eleve' ? 'eleve' : 'classe')}
					triggerAriaLabel={`Mode : ${cible === 'classe' ? 'ouvrir à une classe' : 'donner à des élèves choisis'}`}
				/>
				<p class="text-xs text-muted-foreground">
					{#if cible === 'classe'}
						L’exercice s’ouvre à la classe, sans arriver dans « Mon travail ». Pour en faire un
						travail à faire, avec une échéance, utilise « Ajouter au cahier de texte » sur la page
						de l’exercice.
					{:else}
						L’exercice arrive dans « Mon travail » de l’élève. Un élève à la fois.
					{/if}
				</p>
			</div>

			{#if cible === 'classe'}
				<div class="flex flex-col gap-2">
					<Label for="donner-classe">Classe</Label>
					{#if choixDesClasses.length === 0}
						<p class="text-sm text-muted-foreground">Tu n’as pas encore de classe.</p>
					{:else}
						<MySelect
							id="donner-classe"
							items={choixDesClasses}
							bind:value={classeId}
							placeholder="Choisis une classe"
							triggerAriaLabel={`Classe : ${choixDesClasses.find((c) => c.value === classeId)?.label ?? 'aucune choisie'}`}
						/>
					{/if}
				</div>
			{:else}
				<div class="flex flex-col gap-2">
					<Label for="donner-eleve">Élève</Label>
					{#if choixDesEleves.length === 0}
						<p class="text-sm text-muted-foreground">Aucun élève inscrit.</p>
					{:else}
						<MySelect
							id="donner-eleve"
							items={choixDesEleves}
							bind:value={eleveId}
							placeholder="Choisis un élève"
							triggerAriaLabel={`Élève : ${choixDesEleves.find((e) => e.value === eleveId)?.label ?? 'aucun choisi'}`}
						/>
					{/if}
				</div>
			{/if}

			<div class="grid gap-4 sm:grid-cols-2">
				{#if cible === 'eleve'}
					<div class="flex flex-col gap-2">
						<Label for="donner-date">Date limite (facultative)</Label>
						<Input id="donner-date" type="datetime-local" bind:value={dateLimite} />
						<p class="text-xs text-muted-foreground">
							Après la date, les essais restent permis, marqués « en retard ».
						</p>
					</div>
				{/if}
				<div class="flex flex-col gap-2">
					<Label for="donner-essais">Nombre d’essais (facultatif)</Label>
					<Input
						id="donner-essais"
						type="number"
						inputmode="numeric"
						min="1"
						max={ESSAIS_MAX}
						placeholder="Pas de nombre fixé"
						bind:value={essais}
					/>
					<p class="text-xs text-muted-foreground">De 1 à {ESSAIS_MAX}.</p>
				</div>
			</div>

			{#if erreur}
				<p class="text-sm text-destructive" role="alert">{erreur}</p>
			{/if}

			<div>
				<Button type="submit" disabled={!pret || envoi}>
					<Send class="size-4" aria-hidden="true" />
					{envoi ? 'Envoi…' : cible === 'classe' ? 'Ouvrir à la classe' : 'Donner'}
				</Button>
			</div>
		</form>
	{/if}

	<section aria-labelledby="donner-liste" class="flex flex-col gap-3">
		<div class="flex flex-wrap items-center justify-between gap-2">
			<h2 id="donner-liste" class="text-lg font-semibold">Déjà donné à</h2>
			{#if data.affectations.length > 0}
				<Button variant="outline" size="sm" href="/blocs/exercices/{data.exercice.id}/resultats">
					<ChartColumn class="size-4" aria-hidden="true" /> Résultats
				</Button>
			{/if}
		</div>
		{#if data.affectations.length === 0}
			<p class="text-sm text-muted-foreground">Personne pour l’instant.</p>
		{:else}
			<ul class="flex flex-col gap-2">
				{#each data.affectations as affectation (affectation.id)}
					<li
						class="flex flex-wrap items-center justify-between gap-2 rounded-md border border-border bg-card p-3"
					>
						<div class="flex min-w-0 flex-col gap-1">
							<p class="flex items-center gap-2 font-medium">
								{#if affectation.classId}
									<Users class="size-4 shrink-0" aria-hidden="true" />
								{:else}
									<User class="size-4 shrink-0" aria-hidden="true" />
								{/if}
								{nomDeLAffectation(affectation)}
							</p>
							<p class="flex flex-wrap items-center gap-x-3 text-xs text-muted-foreground">
								{#if affectation.dueDate}
									<span class="flex items-center gap-1">
										<CalendarClock class="size-3" aria-hidden="true" />
										Pour le {formatDeadlineFull(affectation.dueDate)}
									</span>
								{:else}
									<span>Sans date limite</span>
								{/if}
								<span>
									{affectation.maxAttempts === null
										? 'Pas de nombre d’essais fixé'
										: `${affectation.maxAttempts} essai${affectation.maxAttempts > 1 ? 's' : ''}`}
								</span>
							</p>
						</div>
						<Button
							variant="ghost"
							size="sm"
							onclick={() =>
								(aRetirer = { id: affectation.id, nom: nomDeLAffectation(affectation) })}
							aria-label={`Retirer l’exercice à ${nomDeLAffectation(affectation)}`}
						>
							<X class="size-4" aria-hidden="true" /> Retirer
						</Button>
					</li>
				{/each}
			</ul>
		{/if}
	</section>
</div>

{#if aRetirer}
	<ConfirmDialog
		open={aRetirer !== null}
		title="Retirer cet exercice ?"
		description={`« ${data.exercice.title} » ne sera plus donné à ${aRetirer.nom}. Les essais déjà faits restent, dans les résultats et chez les élèves.`}
		confirmLabel="Retirer"
		cancelLabel="Annuler"
		variant="destructive"
		onConfirm={retirer}
		onCancel={() => (aRetirer = null)}
	/>
{/if}
