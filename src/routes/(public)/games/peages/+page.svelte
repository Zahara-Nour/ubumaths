<!--
	Les Péages d'Empoche-les-Bains — jeu de récréation (chantier `peages`, PR 3)
	============================================================================

	Quatre entrées : deux campagnes (les Péages, les Écluses de Turingrad ; avancement dans le
	navigateur) et deux grilles du jour (Péage, Écluse ; un seul classement de l'école). Tout se
	joue sans compte. Phase 0 : docs/wip/peages-progress.md § PR 3.
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import PeagesPartie from '#lib/components/game/peages/PeagesPartie.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { nouvelleGraine } from '#lib/games/comptes/comptes.ts';
	import {
		NOMBRE_GRILLES,
		estApprentissage,
		type Campagne,
		type Partie
	} from '#lib/games/peages/peages.ts';
	import {
		estOuverte,
		libreOuverte,
		lireReussies,
		noterReussie,
		type Stockage
	} from '#lib/games/peages/progression.ts';
	import { hasValidConsent } from '#lib/utils/consent.ts';
	import type { PageData } from './$types';

	// =========================================================================
	// Types
	// =========================================================================

	interface Onglet {
		kind: 'campagne' | 'jour';
		campagne: Campagne;
		nom: string;
		niveau: string;
	}

	/** Une partie de campagne : une grille numérotée ou la grille libre */
	type PartieCampagne = Exclude<Partie, { kind: 'jour' }>;

	let { data }: { data: PageData } = $props();

	// =========================================================================
	// Constantes
	// =========================================================================

	const ONGLETS: readonly Onglet[] = [
		{ kind: 'campagne', campagne: 'peages', nom: 'Les Péages', niveau: 'collège' },
		{ kind: 'campagne', campagne: 'ecluses', nom: 'Les Écluses', niveau: 'lycée' },
		{ kind: 'jour', campagne: 'peages', nom: 'Péage du jour', niveau: 'collège' },
		{ kind: 'jour', campagne: 'ecluses', nom: 'Écluse du jour', niveau: 'lycée' }
	];

	const CAMPAGNE: Record<Campagne, { titre: string; une: string; accord: string; decor: string }> =
		{
			peages: {
				titre: 'Les Péages',
				une: 'Péage',
				accord: '',
				decor: 'Relatifs : additions, soustractions, multiplications et comparaisons.'
			},
			ecluses: {
				titre: 'Les Écluses de Turingrad',
				une: 'Écluse',
				accord: 'e',
				decor:
					'Une écluse ne s’ouvre qu’aux nombres assez proches : |x − 2| < 5 se lit « x est à moins de 5 de 2 ».'
			}
		};

	// =========================================================================
	// Variables
	// =========================================================================

	let onglet = $state<Onglet>(ONGLETS[0]);
	let showRules = $state(false);
	/** Lues après l'hydratation : le serveur ne connaît pas l'avancement */
	let reussies = $state<Record<Campagne, Set<number>>>({ peages: new Set(), ecluses: new Set() });
	let parties = $state<Record<Campagne, PartieCampagne>>({
		peages: { kind: 'grille', campagne: 'peages', numero: 1 },
		ecluses: { kind: 'grille', campagne: 'ecluses', numero: 1 }
	});
	/** Change à chaque nouvelle grille, même partie : recrée la grille ({#key}) */
	let tour = $state(0);
	/** Date du jour réussi (enregistré par le serveur) pendant cette visite */
	let reussiLe = $state<string | null>(null);
	/** Date de la grille rendue après minuit (409) : on annonce celle du jour */
	let perimeLe = $state<string | null>(null);

	let profile = $derived(page.data.profile);
	let estEleve = $derived(profile?.role === 'student');
	let peutGagner = $derived(estEleve && profile !== null && hasValidConsent(profile));
	let jourReussi = $derived(data.jourReussi || reussiLe === data.date);
	let perime = $derived(perimeLe !== null && perimeLe !== data.date);

	let campagne = $derived(onglet.campagne);
	let partie = $derived(parties[campagne]);
	let nombre = $derived(NOMBRE_GRILLES[campagne]);
	let numeros = $derived(Array.from({ length: nombre }, (_, i) => i + 1));
	/** La grille suivante est ouverte (ou c'est la grille libre qui suit) */
	let suivanteOuverte = $derived(
		partie.kind === 'libre' ||
			(partie.numero < nombre
				? estOuverte(reussies[campagne], partie.numero + 1)
				: libreOuverte(reussies[campagne], campagne))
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
		const s = stockage();
		reussies = { peages: lireReussies(s, 'peages'), ecluses: lireReussies(s, 'ecluses') };
	});

	function jouer(p: PartieCampagne) {
		parties[p.campagne] = p;
		tour++;
	}

	const choisir = (numero: number) => jouer({ kind: 'grille', campagne, numero });
	const choisirLibre = () => jouer({ kind: 'libre', campagne, graine: nouvelleGraine() });

	function grilleReussie(p: PartieCampagne) {
		if (p.kind === 'grille') {
			reussies[p.campagne] = noterReussie(stockage(), p.campagne, p.numero);
		}
	}

	function suivante() {
		if (partie.kind === 'grille' && partie.numero < nombre) choisir(partie.numero + 1);
		else choisirLibre();
	}

	function titreDe(p: PartieCampagne): string {
		const { une } = CAMPAGNE[p.campagne];
		return p.kind === 'grille' ? `${une} ${p.numero}` : `${une} libre`;
	}

	async function jourPerime() {
		perimeLe = data.date;
		await invalidateAll();
	}
</script>

<SeoHead
	title="Les Péages d’Empoche-les-Bains : grilles à traverser | Chiphre"
	description="Trouve le chemin qui mène ton nombre à la valeur demandée. Relatifs, comparaisons, distances et valeur absolue, du collège à la Seconde, sans compte."
/>

<div class="container mx-auto max-w-3xl space-y-6 px-4 py-8">
	<header class="space-y-2">
		<BackLink href="/games" label="Retour aux jeux" />
		<h1 class="text-3xl font-bold">Les Péages d’Empoche-les-Bains</h1>
		<p class="text-muted-foreground">
			Mère Ubu fait payer chaque passage à ses guichets. Trouve le chemin qui mène ton nombre à la
			valeur demandée.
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
				<li>
					Pars de la case en haut à gauche, passe d’une case à sa voisine et sors par la case en bas
					à droite. Chaque case sert une fois au plus.
				</li>
				<li>Touche la dernière case de ton chemin pour l’effacer.</li>
				<li>Une case « passe si » ne change pas le nombre : elle le laisse passer ou le bloque.</li>
				<li>À la sortie, vérifie : si le chemin est faux, tu vois où il casse.</li>
				<li>Chaque grille n’a qu’un seul bon chemin.</li>
			</ul>
		{/if}
	</header>

	<div class="grid grid-cols-2 gap-2 sm:grid-cols-4" role="group" aria-label="Choisir une partie">
		{#each ONGLETS as o (o.nom)}
			<button
				type="button"
				class="onglet"
				aria-pressed={onglet.nom === o.nom}
				onclick={() => (onglet = o)}
			>
				{o.nom} <span class="block text-xs">({o.niveau})</span>
			</button>
		{/each}
	</div>

	{#if !profile}
		<p class="text-sm text-muted-foreground">
			<a href="/auth/login" class="text-primary underline-offset-4 hover:underline">Connecte-toi</a>
			pour gagner des gidouilles et entrer au classement de ton école.
		</p>
	{:else if estEleve && !peutGagner}
		<p class="text-sm text-muted-foreground">
			Consentement parental requis pour gagner des gidouilles et entrer au classement.
		</p>
	{/if}

	{#if onglet.kind === 'campagne'}
		<section class="space-y-4" aria-labelledby="titre-campagne">
			<div class="space-y-1">
				<h2 id="titre-campagne" class="text-xl font-semibold">{CAMPAGNE[campagne].titre}</h2>
				<p class="text-sm text-muted-foreground">{CAMPAGNE[campagne].decor}</p>
			</div>
			<ol class="grid grid-cols-5 gap-2 sm:grid-cols-8">
				{#each numeros as numero (numero)}
					{@const ouverte = estOuverte(reussies[campagne], numero)}
					{@const reussie = reussies[campagne].has(numero)}
					<li>
						<button
							type="button"
							class="grille w-full"
							class:grille-reussie={reussie}
							aria-current={partie.kind === 'grille' && partie.numero === numero
								? 'true'
								: undefined}
							disabled={!ouverte}
							aria-label="{CAMPAGNE[campagne].une} {numero}{reussie
								? `, réussi${CAMPAGNE[campagne].accord}`
								: ouverte
									? ''
									: `, fermé${CAMPAGNE[campagne].accord}`}"
							onclick={() => choisir(numero)}
						>
							{numero}
						</button>
					</li>
				{/each}
				<li class="col-span-2">
					<button
						type="button"
						class="grille w-full"
						aria-current={partie.kind === 'libre' ? 'true' : undefined}
						disabled={!libreOuverte(reussies[campagne], campagne)}
						onclick={choisirLibre}
					>
						Libre
					</button>
				</li>
			</ol>
			<p class="text-sm text-muted-foreground">
				Une grille réussie ouvre la suivante. Ton avancement est gardé sur cet appareil.
			</p>

			<h3 class="text-lg font-medium">{titreDe(partie)}</h3>
			{#if estApprentissage(partie)}
				<p class="text-sm text-muted-foreground">
					Pour apprendre : ton nombre s’affiche après chaque case. Ensuite, à toi de le calculer.
				</p>
			{/if}
			{#key `${campagne}-${tour}`}
				<PeagesPartie
					{partie}
					titre={titreDe(partie)}
					envoyer={peutGagner}
					onreussite={() => grilleReussie(partie)}
				/>
			{/key}
			<div class="flex justify-center">
				<button type="button" class="grille px-4" disabled={!suivanteOuverte} onclick={suivante}>
					{partie.kind === 'grille' && partie.numero < nombre
						? 'Grille suivante'
						: 'Nouvelle grille libre'}
				</button>
			</div>
		</section>
	{:else}
		<section class="space-y-4" aria-labelledby="titre-jour">
			<h2 id="titre-jour" class="text-xl font-semibold">{onglet.nom} ({onglet.niveau})</h2>
			<p class="text-sm text-muted-foreground">
				La même grille pour tous, une nouvelle chaque jour.
				{#if peutGagner}
					Péage ou Écluse : une seule grille réussie suffit pour que ta journée compte.
				{/if}
			</p>
			{#if perime}
				<p class="font-medium" role="status">
					Cette grille était celle d’hier : voici celle du jour.
				</p>
			{/if}
			{#if jourReussi}
				<p class="font-medium">Ta journée compte déjà au classement. Tu peux encore jouer.</p>
			{/if}
			{#key `${campagne}-${data.date}`}
				<PeagesPartie
					partie={{ kind: 'jour', campagne, date: data.date }}
					titre={onglet.nom}
					envoyer={peutGagner}
					onenregistre={() => (reussiLe = data.date)}
					onperime={jourPerime}
				/>
			{/key}

			{#if peutGagner}
				<h3 class="text-lg font-medium">Classement de l’école, ce mois-ci</h3>
				{#if data.classement === null}
					<p class="text-sm text-muted-foreground">Classement indisponible pour le moment.</p>
				{:else if data.classement.length === 0}
					<p class="text-sm text-muted-foreground">
						Personne n’a encore réussi de grille du jour ce mois-ci.
					</p>
				{:else}
					<ol class="divide-y divide-border rounded-md border border-border">
						{#each data.classement as ligne, i (i)}
							<li class="flex items-center gap-3 px-3 py-2" class:font-semibold={ligne.is_me}>
								<span class="w-8 text-muted-foreground">{ligne.rank}</span>
								<span class="flex-1">{ligne.firstname ?? 'Élève'}{ligne.is_me ? ' (toi)' : ''}</span
								>
								<span>{ligne.wins} jour{ligne.wins > 1 ? 's' : ''}</span>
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
		min-height: 2.75rem;
		padding: 0.25rem 0.5rem;
		border-radius: 0.375rem;
		border: 1px solid var(--color-border);
	}
	.onglet[aria-pressed='true'] {
		background: var(--color-primary);
		color: var(--color-primary-foreground);
		border-color: var(--color-primary);
	}
	.grille {
		min-height: 2.75rem;
		min-width: 2.75rem;
		border-radius: 0.375rem;
		border: 1px solid var(--color-border);
		font-variant-numeric: tabular-nums;
	}
	.grille:disabled {
		opacity: 0.4;
		cursor: not-allowed;
	}
	.grille[aria-current='true'] {
		border-color: var(--color-primary);
		border-width: 2px;
	}
	.grille-reussie {
		background: color-mix(in srgb, var(--color-success) 25%, transparent);
	}
</style>
