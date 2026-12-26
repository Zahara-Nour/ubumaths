<!--
	Les Épures d'Achras — jeu de récréation (chantier `epures-achras`, étape 4)
	===========================================================================

	Deux entrées : la Campagne (20 épures, jouable sans compte ; avancement dans le navigateur) et
	l'Épure du jour (élève connecté ; la même figure pour tous, classement de l'école). Phases 0
	validées par David les 2026-12-23 et 2026-12-24.
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import EpurePartie from '#lib/components/game/epures/EpurePartie.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { NOMBRE_EPURES, type VerdictEpure } from '#lib/games/epures/campagne.ts';
	import {
		AVANCEMENT_VIDE,
		avancer,
		estOuverte,
		garderAvancement,
		lireAvancement,
		type Avancement,
		type Stockage
	} from '#lib/games/epures/progression.ts';
	import { hasValidConsent } from '#lib/utils/consent.ts';
	import type { PageData } from './$types';

	// =========================================================================
	// Types
	// =========================================================================

	type Onglet = 'campagne' | 'jour';

	let { data }: { data: PageData } = $props();

	// =========================================================================
	// Constantes
	// =========================================================================

	const NUMEROS = Array.from({ length: NOMBRE_EPURES }, (_, i) => i + 1);

	// =========================================================================
	// Variables
	// =========================================================================

	let onglet = $state<Onglet>('campagne');
	let showRules = $state(false);
	/** Lu après l'hydratation : le serveur ne connaît pas l'avancement */
	let avancement = $state.raw<Avancement>(AVANCEMENT_VIDE);
	let numero = $state(1);
	/** Change à chaque épure choisie, même la même : recrée la partie ({#key}) */
	let tour = $state(0);
	/** Le même, pour l'épure du jour (« Refaire l'épure ») */
	let tourDuJour = $state(0);
	/** Date de l'épure du jour gagnée (enregistrée par le serveur) pendant cette visite */
	let gagneeLe = $state<string | null>(null);
	/** L'épure du jour vient d'être gagnée, figure figée : on propose de la refaire */
	let aRefaire = $state(false);
	/** Date de l'épure rendue après minuit (409) : on annonce celle du jour */
	let perimeeLe = $state<string | null>(null);

	let epures = $derived(new Map((data.epures ?? []).map((e) => [e.numero, e])));
	let indisponibles = $derived(new Set(NUMEROS.filter((n) => !epures.has(n))));
	let epure = $derived(epures.get(numero));
	let suivanteOuverte = $derived(
		numero < NOMBRE_EPURES && estOuverte(avancement, numero + 1, indisponibles)
	);

	let profile = $derived(page.data.profile);
	let estEleve = $derived(profile?.role === 'student');
	let peutGagner = $derived(estEleve && profile !== null && hasValidConsent(profile));
	let jour = $derived(data.jour);
	let jourGagne = $derived(jour !== null && (jour.gagnee || gagneeLe === jour.date));
	let perimee = $derived(perimeeLe !== null && perimeeLe !== jour?.date);

	// =========================================================================
	// Fonctions
	// =========================================================================

	/** Appelée dans le navigateur seulement (après le montage, ou sur un clic) */
	function stockage(): Stockage | null {
		try {
			return window.localStorage;
		} catch {
			return null;
		}
	}

	// L'avancement vit dans le navigateur : lu une fois la page montée
	onMount(() => {
		avancement = lireAvancement(stockage());
	});

	function choisir(n: number) {
		numero = n;
		tour++;
	}

	function noter(verdict: VerdictEpure) {
		avancement = avancer(avancement, numero, verdict);
		garderAvancement(stockage(), avancement);
	}

	/** Le classement compte la réussite dès maintenant */
	async function epureDuJourGardee(date: string) {
		gagneeLe = date;
		await invalidateAll();
	}

	function noterJour(verdict: VerdictEpure) {
		perimeeLe = null;
		aRefaire = verdict === 'gagnee';
	}

	function refaire() {
		aRefaire = false;
		tourDuJour++;
	}

	async function epureDHier(date: string) {
		perimeeLe = date;
		aRefaire = false;
		await invalidateAll();
	}

	function etatDe(n: number): string {
		if (avancement.gagnees.has(n)) return ', gagnée';
		if (avancement.justes.has(n)) return ', juste mais trop longue';
		return estOuverte(avancement, n, indisponibles) ? '' : ', fermée';
	}
</script>

<SeoHead
	title="Les Épures d’Achras : constructions à la règle et au compas | Chiphre"
	description="Médiatrice, bissectrice, hauteur, parallèle : construis chaque figure à la règle et au compas avec le moins de gestes possible. 20 épures, sans compte."
/>

<div class="container mx-auto max-w-3xl space-y-6 px-4 py-8">
	<header class="space-y-2">
		<BackLink href="/games" label="Retour aux jeux" />
		<h1 class="text-3xl font-bold">Les Épures d’Achras</h1>
		<p class="text-muted-foreground">
			Le Professeur Achras, gouverneur du Bedonstan, n’aime pas le gâchis de crayon. Construis
			chaque figure à la règle et au compas, avec le moins de gestes possible.
		</p>
		<button
			type="button"
			class="min-h-6 py-1 text-sm text-primary underline-offset-4 hover:underline"
			aria-expanded={showRules}
			aria-controls="regles"
			onclick={() => (showRules = !showRules)}
		>
			{showRules ? 'Masquer les règles' : 'Comment jouer ?'}
		</button>
		{#if showRules}
			<ul id="regles" class="list-inside list-disc space-y-1 text-sm text-muted-foreground">
				<li>Règle : touche deux points, la droite passe par les deux.</li>
				<li>Compas : touche le centre, puis un point du cercle.</li>
				<li>Report : prends un écartement entre deux points, puis touche un centre.</li>
				<li>
					Un geste, c’est un trait encore là à la fin. Un trait effacé ou un point ne compte pas.
				</li>
				<li>
					Pars des points de la figure et des croisements : un point placé à l’œil est refusé.
				</li>
				<li>
					L’épure est gagnée si elle tient dans le nombre de gestes. Juste mais plus longue, elle
					ouvre quand même la suivante.
				</li>
			</ul>
		{/if}
	</header>

	<div class="flex gap-2" role="group" aria-label="Choisir une partie">
		<button
			type="button"
			class="onglet"
			aria-pressed={onglet === 'campagne'}
			onclick={() => (onglet = 'campagne')}
		>
			Campagne
		</button>
		<button
			type="button"
			class="onglet"
			aria-pressed={onglet === 'jour'}
			onclick={() => (onglet = 'jour')}
		>
			Épure du jour
		</button>
	</div>

	{#if !profile}
		<p class="text-sm text-muted-foreground">
			<a href="/auth/login" class="text-primary underline-offset-4 hover:underline">Connecte-toi</a>
			pour gagner des gidouilles et jouer l’épure du jour.
		</p>
	{:else if estEleve && !peutGagner}
		<p class="text-sm text-muted-foreground">
			Consentement parental requis pour gagner des gidouilles et jouer l’épure du jour.
		</p>
	{/if}

	{#if onglet === 'jour'}
		<section class="space-y-4" aria-labelledby="titre-jour">
			<h2 id="titre-jour" class="text-xl font-semibold">Épure du jour</h2>
			{#if !estEleve}
				<p class="text-sm text-muted-foreground">
					{profile
						? 'L’épure du jour est réservée aux élèves.'
						: 'Connecte-toi pour jouer l’épure du jour.'}
				</p>
			{:else if jour === null}
				<p class="text-sm text-muted-foreground">Consentement parental requis pour cette action.</p>
			{:else}
				<p class="text-sm text-muted-foreground">
					La même figure pour toute l’école, une nouvelle chaque jour. Pour qu’elle compte au
					classement, tiens dans le nombre de gestes.
				</p>
				{#if perimee}
					<p class="font-medium" role="status">
						Cette épure était celle d’hier : voici celle du jour.
					</p>
				{/if}
				{#if jourGagne}
					<p class="font-medium">Épure du jour gagnée. Tu peux la refaire.</p>
				{/if}
				{#if jour.epure}
					{@const { date, epure: figure } = jour}
					{#key `${date}/${tourDuJour}`}
						<EpurePartie
							epure={figure}
							partie={{ date, empreinte: figure.empreinte }}
							envoyer={true}
							onverdict={noterJour}
							onenregistree={() => epureDuJourGardee(date)}
							onperimee={() => epureDHier(date)}
						/>
					{/key}
					{#if aRefaire}
						<div class="flex justify-center">
							<button type="button" class="numero px-4" onclick={refaire}> Refaire l’épure </button>
						</div>
					{/if}
				{:else}
					<p
						class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
					>
						L’épure du jour est indisponible pour le moment. Joue la campagne en attendant.
					</p>
				{/if}

				<h3 class="text-lg font-medium">Classement de l’école, ce mois-ci</h3>
				{#if jour.classement === null}
					<p class="text-sm text-muted-foreground">Classement indisponible pour le moment.</p>
				{:else if jour.classement.length === 0}
					<p class="text-sm text-muted-foreground">
						Personne n’a encore gagné d’épure du jour ce mois-ci.
					</p>
				{:else}
					<ol class="divide-y divide-border rounded-md border border-border">
						{#each jour.classement as ligne, i (i)}
							<li class="flex items-center gap-3 px-3 py-2" class:font-semibold={ligne.is_me}>
								<span class="w-8 text-muted-foreground">{ligne.rank}</span>
								<span class="flex-1">{ligne.firstname ?? 'Élève'}{ligne.is_me ? ' (toi)' : ''}</span
								>
								<span>{ligne.wins} épure{ligne.wins > 1 ? 's' : ''}</span>
							</li>
						{/each}
					</ol>
				{/if}
			{/if}
		</section>
	{:else if data.epures === null}
		<p class="text-destructive" role="alert">
			Les épures n’ont pas pu être chargées. Recharge la page dans un instant.
		</p>
	{:else}
		<section class="space-y-4" aria-labelledby="titre-campagne">
			<h2 id="titre-campagne" class="text-xl font-semibold">Campagne</h2>
			<ol class="grid grid-cols-5 gap-2 sm:grid-cols-10">
				{#each NUMEROS as n (n)}
					<li>
						<button
							type="button"
							class="numero w-full"
							class:numero-gagne={avancement.gagnees.has(n)}
							class:numero-juste={avancement.justes.has(n)}
							aria-current={numero === n ? 'true' : undefined}
							disabled={!estOuverte(avancement, n, indisponibles)}
							aria-label="Épure {n}{etatDe(n)}"
							onclick={() => choisir(n)}
						>
							{n}
						</button>
					</li>
				{/each}
			</ol>
			<p class="text-sm text-muted-foreground">
				Une épure juste ouvre la suivante. Vert : gagnée. Pointillés : juste, mais trop longue. Ton
				avancement est gardé sur cet appareil.
			</p>

			<h3 class="text-lg font-medium">Épure {numero}</h3>
			{#if epure}
				{#key tour}
					<EpurePartie {epure} partie={{ numero }} envoyer={peutGagner} onverdict={noter} />
				{/key}
			{:else}
				<p
					class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
				>
					Cette épure est indisponible pour le moment. Passe à la suivante.
				</p>
			{/if}
			{#if numero < NOMBRE_EPURES}
				<div class="flex justify-center">
					<button
						type="button"
						class="numero px-4"
						disabled={!suivanteOuverte}
						onclick={() => choisir(numero + 1)}
					>
						Épure suivante
					</button>
				</div>
			{/if}
		</section>
	{/if}
</div>

<style>
	.onglet {
		min-height: 2.75rem;
		padding: 0 1rem;
		border-radius: 0.375rem;
		border: 1px solid var(--color-border);
	}
	.onglet[aria-pressed='true'] {
		background: var(--color-primary);
		color: var(--color-primary-foreground);
		border-color: var(--color-primary);
	}
	.numero {
		min-height: 2.75rem;
		min-width: 2.75rem;
		border-radius: 0.375rem;
		border: 1px solid var(--color-border);
		font-variant-numeric: tabular-nums;
	}
	.numero:disabled {
		opacity: 0.4;
		cursor: not-allowed;
	}
	.numero[aria-current='true'] {
		border-color: var(--color-primary);
		border-width: 2px;
	}
	.numero-gagne {
		background: color-mix(in srgb, var(--color-success) 25%, transparent);
	}
	.numero-juste {
		border-style: dashed;
		border-color: var(--color-success);
	}
</style>
