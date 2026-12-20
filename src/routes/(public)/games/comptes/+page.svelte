<!--
	Les Comptes de Mère Ubu — jeu de récréation (chantier `comptes-mere-ubu`, étape 3)
	==================================================================================

	Deux entrées : la Campagne (15 registres, puis le registre libre ; avancement dans le
	navigateur) et le Compte du jour (élève connecté ; la même grille pour tous, classement de
	l'école). Phase 0 : docs/archive/wip/comptes-mere-ubu-progress.md § Étape 3.
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import ComptesPartie from '#lib/components/game/comptes/ComptesPartie.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { NOMBRE_REGISTRES, nouvelleGraine, type Partie } from '#lib/games/comptes/comptes.ts';
	import {
		estOuvert,
		libreOuvert,
		lireReussis,
		noterReussi,
		type Stockage
	} from '#lib/games/comptes/progression.ts';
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

	const NUMEROS = Array.from({ length: NOMBRE_REGISTRES }, (_, i) => i + 1);

	// =========================================================================
	// Variables
	// =========================================================================

	let onglet = $state<Onglet>('campagne');
	let showRules = $state(false);
	/** Lu après l'hydratation : le serveur ne connaît pas l'avancement */
	let reussis = $state<Set<number>>(new Set());
	let partie = $state<Partie>({ kind: 'registre', numero: 1 });
	/** Change à chaque nouvelle grille, même partie : recrée la grille ({#key}) */
	let tour = $state(0);
	/** Date du Compte du jour réussi (enregistré par le serveur) pendant cette visite */
	let compteReussiLe = $state<string | null>(null);
	/** Date du Compte rendu après minuit (409) : on annonce celui du jour */
	let perimeLe = $state<string | null>(null);

	let profile = $derived(page.data.profile);
	let estEleve = $derived(profile?.role === 'student');
	let peutGagner = $derived(estEleve && profile !== null && hasValidConsent(profile));
	let compteDuJour = $derived<Partie>({ kind: 'jour', date: data.date });
	let compteReussi = $derived(data.compteDuJourReussi || compteReussiLe === data.date);
	let perime = $derived(perimeLe !== null && perimeLe !== data.date);
	/** Le registre suivant est ouvert (ou c'est le registre libre qui suit) */
	let suivantOuvert = $derived(
		partie.kind !== 'registre' ||
			(partie.numero < NOMBRE_REGISTRES
				? estOuvert(reussis, partie.numero + 1)
				: libreOuvert(reussis))
	);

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
		reussis = lireReussis(stockage());
	});

	function choisir(numero: number) {
		partie = { kind: 'registre', numero };
		tour++;
	}

	function choisirLibre() {
		partie = { kind: 'libre', graine: nouvelleGraine() };
		tour++;
	}

	function registreReussi() {
		if (partie.kind === 'registre') reussis = noterReussi(stockage(), partie.numero);
	}

	function suivant() {
		if (partie.kind === 'registre' && partie.numero < NOMBRE_REGISTRES) choisir(partie.numero + 1);
		else choisirLibre();
	}

	function titreDe(p: Partie): string {
		if (p.kind === 'registre') return `Registre ${p.numero}`;
		if (p.kind === 'libre') return 'Registre libre';
		return 'Compte du jour';
	}

	async function comptePerime() {
		perimeLe = data.date;
		await invalidateAll();
	}
</script>

<SeoHead
	title="Les Comptes de Mère Ubu : grilles de nombres à rayer | Chiphre"
	description="Raye les nombres en trop pour que chaque ligne et chaque colonne donne son total. Calcul mental et raisonnement : entiers, décimaux et relatifs, sans compte."
/>

<div class="container mx-auto max-w-3xl space-y-6 px-4 py-8">
	<header class="space-y-2">
		<BackLink href="/games" label="Retour aux jeux" />
		<h1 class="text-3xl font-bold">Les Comptes de Mère Ubu</h1>
		<p class="text-muted-foreground">
			Mère Ubu a trouvé des écritures falsifiées dans les registres d’Empoche-les-Bains. Raye les
			nombres en trop : chaque ligne et chaque colonne doit donner son total.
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
				<li>Le total de chaque ligne est à sa droite, celui de chaque colonne en dessous.</li>
				<li>Touche un nombre pour le rayer ; touche-le encore pour le remettre.</li>
				<li>
					Quand tu penses avoir fini, vérifie : les totaux qui ne tombent pas juste passent en
					rouge.
				</li>
				<li>Chaque grille n’a qu’une seule façon d’être rayée.</li>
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
			Compte du jour
		</button>
	</div>

	{#if !profile}
		<p class="text-sm text-muted-foreground">
			<a href="/auth/login" class="text-primary underline-offset-4 hover:underline">Connecte-toi</a>
			pour gagner des gidouilles et jouer le Compte du jour.
		</p>
	{:else if estEleve && !peutGagner}
		<p class="text-sm text-muted-foreground">
			Consentement parental requis pour gagner des gidouilles et jouer le Compte du jour.
		</p>
	{/if}

	{#if onglet === 'campagne'}
		<section class="space-y-4" aria-labelledby="titre-campagne">
			<h2 id="titre-campagne" class="text-xl font-semibold">Campagne</h2>
			<ol class="grid grid-cols-5 gap-2 sm:grid-cols-8">
				{#each NUMEROS as numero (numero)}
					{@const ouvert = estOuvert(reussis, numero)}
					<li>
						<button
							type="button"
							class="registre"
							class:registre-reussi={reussis.has(numero)}
							aria-current={partie.kind === 'registre' && partie.numero === numero
								? 'true'
								: undefined}
							disabled={!ouvert}
							aria-label="Registre {numero}{reussis.has(numero)
								? ', réussi'
								: ouvert
									? ''
									: ', fermé'}"
							onclick={() => choisir(numero)}
						>
							{numero}
						</button>
					</li>
				{/each}
				<li class="col-span-2">
					<button
						type="button"
						class="registre w-full"
						aria-current={partie.kind === 'libre' ? 'true' : undefined}
						disabled={!libreOuvert(reussis)}
						onclick={choisirLibre}
					>
						Libre
					</button>
				</li>
			</ol>
			<p class="text-sm text-muted-foreground">
				Un registre réussi ouvre le suivant. Ton avancement est gardé sur cet appareil.
			</p>

			<h3 class="text-lg font-medium">{titreDe(partie)}</h3>
			{#key tour}
				<ComptesPartie
					{partie}
					titre={titreDe(partie)}
					envoyer={peutGagner}
					onreussite={registreReussi}
				/>
			{/key}
			<div class="flex justify-center">
				<button type="button" class="registre px-4" disabled={!suivantOuvert} onclick={suivant}>
					{partie.kind === 'registre' && partie.numero < NOMBRE_REGISTRES
						? 'Registre suivant'
						: 'Nouvelle grille libre'}
				</button>
			</div>
		</section>
	{:else}
		<section class="space-y-4" aria-labelledby="titre-jour">
			<h2 id="titre-jour" class="text-xl font-semibold">Compte du jour</h2>
			{#if !estEleve}
				<p class="text-sm text-muted-foreground">
					{profile
						? 'Le Compte du jour est réservé aux élèves.'
						: 'Connecte-toi pour jouer le Compte du jour.'}
				</p>
			{:else if !peutGagner}
				<p class="text-sm text-muted-foreground">Consentement parental requis pour cette action.</p>
			{:else}
				<p class="text-sm text-muted-foreground">
					La même grille pour toute l’école, une nouvelle chaque jour.
				</p>
				{#if perime}
					<p class="font-medium" role="status">
						Ce Compte était celui d’hier : voici celui du jour.
					</p>
				{/if}
				{#if compteReussi}
					<p class="font-medium">Compte du jour réussi. Tu peux le rejouer.</p>
				{/if}
				{#key data.date}
					<ComptesPartie
						partie={compteDuJour}
						titre="Compte du jour"
						envoyer={true}
						onenregistre={() => (compteReussiLe = data.date)}
						onperime={comptePerime}
					/>
				{/key}

				<h3 class="text-lg font-medium">Classement de l’école, ce mois-ci</h3>
				{#if data.classement === null}
					<p class="text-sm text-muted-foreground">Classement indisponible pour le moment.</p>
				{:else if data.classement.length === 0}
					<p class="text-sm text-muted-foreground">
						Personne n’a encore réussi de Compte du jour ce mois-ci.
					</p>
				{:else}
					<ol class="divide-y divide-border rounded-md border border-border">
						{#each data.classement as ligne, i (i)}
							<li class="flex items-center gap-3 px-3 py-2" class:font-semibold={ligne.is_me}>
								<span class="w-8 text-muted-foreground">{ligne.rank}</span>
								<span class="flex-1">{ligne.firstname ?? 'Élève'}{ligne.is_me ? ' (toi)' : ''}</span
								>
								<span>{ligne.wins} Compte{ligne.wins > 1 ? 's' : ''}</span>
							</li>
						{/each}
					</ol>
				{/if}
			{/if}
		</section>
	{/if}
</div>

<style>
	.onglet {
		min-height: 2.5rem;
		padding: 0 1rem;
		border-radius: 0.375rem;
		border: 1px solid var(--color-border);
	}
	.onglet[aria-pressed='true'] {
		background: var(--color-primary);
		color: var(--color-primary-foreground);
		border-color: var(--color-primary);
	}
	.registre {
		min-height: 2.75rem;
		min-width: 2.75rem;
		border-radius: 0.375rem;
		border: 1px solid var(--color-border);
		font-variant-numeric: tabular-nums;
	}
	.registre:disabled {
		opacity: 0.4;
		cursor: not-allowed;
	}
	.registre[aria-current='true'] {
		border-color: var(--color-primary);
		border-width: 2px;
	}
	.registre-reussi {
		background: color-mix(in srgb, var(--color-success) 25%, transparent);
	}
</style>
