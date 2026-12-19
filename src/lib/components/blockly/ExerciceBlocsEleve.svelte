<!--
  ExerciceBlocsEleve.svelte

  Page d'un exercice Blocs côté élève (journal `blockly-playground`, PR 2c) : consigne, ce que le
  programme doit respecter, éditeur avec le programme de départ (blocs figés compris), « Lancer »
  avec les valeurs d'un cas visible, « Vérifier » (un verdict par cas), « Recommencer ».

  La vérification est fournie par le parent : l'appel au serveur sur la page de l'exercice, la
  vérification dans le navigateur dans « Essayer » du formulaire du prof (il a la solution).
-->
<script lang="ts" module>
	import type {
		ConfigurationExercice,
		ValeurDeDepart
	} from '#lib/shared/blockly/exercices/configuration.ts';

	/** Ce que l'élève reçoit de la configuration (jamais un cas caché). */
	export interface ConfigurationEleve {
		casVisibles: { valeurs: Record<string, ValeurDeDepart>; affichages?: string[] }[];
		casCaches: number;
		exigences: ConfigurationExercice['exigences'];
	}
</script>

<script lang="ts">
	import type { Snippet } from 'svelte';
	import type * as Blockly from 'blockly';
	import * as BlocklyCore from 'blockly';
	import { CircleCheck, ShieldCheck } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import BlocsBacASable from './BlocsBacASable.svelte';
	import VerdictBlocs from './VerdictBlocs.svelte';
	import type { VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';
	import { exigencesEnPhrases, resumeDesValeurs } from '#lib/shared/blockly/exercices/saisie.ts';

	// =============================================================================
	// Types
	// =============================================================================

	interface Props {
		consigne: string;
		configuration: ConfigurationEleve;
		depart: Record<string, unknown>;
		/** Clé du programme gardé dans le navigateur, par exercice ; null : rien gardé. */
		cleSauvegarde: string | null;
		/** Vérifie le programme ; lève une `Error` au message lisible si c'est impossible. */
		verifier: (programme: Record<string, unknown>) => Promise<VerdictExercice>;
		/** Nom du panneau (deux éditeurs sur une page). */
		nom?: string;
		/** « Vérifier » refusé d'avance (essais épuisés) : le message dit pourquoi. */
		bloque?: string | null;
		/** Sous les boutons : essais faits, badge « Réussi » (exercice donné). */
		essais?: Snippet;
	}

	let {
		consigne,
		configuration,
		depart,
		cleSauvegarde,
		verifier,
		nom = 'exercice',
		bloque = null,
		essais = undefined
	}: Props = $props();

	// =============================================================================
	// Variables
	// =============================================================================

	let workspace = $state<Blockly.WorkspaceSvg | null>(null);
	let bacASable = $state<ReturnType<typeof BlocsBacASable> | null>(null);
	let onglet = $state<'blocs' | 'resultat'>('blocs');

	/** Rang du cas visible lancé par « Lancer ». */
	let casLance = $state('0');

	let verdict = $state<VerdictExercice | null>(null);
	let erreurVerification = $state<string | null>(null);
	let verification = $state(false);

	/** Version du programme : un verdict revenu après une modification est ignoré. */
	let version = 0;

	// =============================================================================
	// État dérivé
	// =============================================================================

	const phrases = $derived(exigencesEnPhrases(configuration.exigences));

	const valeursLancees = $derived(configuration.casVisibles[Number(casLance)]?.valeurs ?? {});

	const choixDesCas = $derived(
		configuration.casVisibles.map((cas, i) => ({
			value: String(i),
			label: `Cas ${i + 1} : ${resumeDesValeurs(cas.valeurs)}`
		}))
	);

	const totalDesCas = $derived(configuration.casVisibles.length + configuration.casCaches);

	// =============================================================================
	// Fonctions
	// =============================================================================

	/** Le programme change : l'ancien verdict ne vaut plus. */
	function handleProgramme(): void {
		version += 1;
		verdict = null;
		erreurVerification = null;
	}

	/** « Reprendre ce programme » : un essai revient dans l'éditeur. Faux s'il est illisible. */
	export function reprendre(programme: unknown): boolean {
		const repris = bacASable?.chargerProgramme(programme) ?? false;
		handleProgramme();
		onglet = 'blocs';
		return repris;
	}

	async function handleVerifier(): Promise<void> {
		if (!workspace || verification || bloque) return;
		verification = true;
		erreurVerification = null;
		verdict = null;
		workspace.highlightBlock(null);
		const versionVerifiee = version;
		try {
			const nouveau = await verifier(BlocklyCore.serialization.workspaces.save(workspace));
			// Programme modifié pendant la vérification : ce verdict ne le concerne plus
			if (versionVerifiee !== version) return;
			verdict = nouveau;
			const fautif =
				nouveau.etape === 'cas' ? nouveau.cas.find((c) => c.blocId !== undefined)?.blocId : null;
			if (fautif) workspace.highlightBlock(fautif);
		} catch (e) {
			if (versionVerifiee !== version) return;
			erreurVerification = e instanceof Error ? e.message : 'Vérification impossible.';
		} finally {
			verification = false;
			// Sur téléphone, on montre le verdict
			onglet = 'resultat';
		}
	}
</script>

<div class="flex flex-col gap-4">
	<section aria-labelledby="{nom}-consigne" class="flex flex-col gap-2">
		<h2 id="{nom}-consigne" class="sr-only">Consigne</h2>
		{#if consigne.trim()}
			<p class="whitespace-pre-wrap">{consigne}</p>
		{/if}
		{#if phrases.length > 0}
			<ul class="flex flex-col gap-1 text-sm text-muted-foreground" aria-label="Ton programme doit">
				{#each phrases as phrase (phrase)}
					<li class="flex items-center gap-2">
						<ShieldCheck class="size-4 shrink-0" aria-hidden="true" />
						{phrase}
					</li>
				{/each}
			</ul>
		{/if}
		<p class="text-sm text-muted-foreground">
			« Vérifier » essaie ton programme sur {totalDesCas} cas{configuration.casCaches > 0
				? `, dont ${configuration.casCaches} caché${configuration.casCaches > 1 ? 's' : ''}`
				: ''}.
		</p>
	</section>

	{@render essais?.()}

	<BlocsBacASable
		bind:this={bacASable}
		{depart}
		{cleSauvegarde}
		{nom}
		valeursDeDepart={valeursLancees}
		bind:workspace
		bind:onglet
		onprogramme={handleProgramme}
	>
		{#snippet actions()}
			<Button
				variant="secondary"
				onclick={handleVerifier}
				disabled={!workspace || verification || bloque !== null}
			>
				<CircleCheck class="size-4" aria-hidden="true" />
				{verification ? 'Vérification…' : 'Vérifier'}
			</Button>
		{/snippet}

		{#snippet enTete()}
			{#if configuration.casVisibles.length > 1}
				<MySelect
					items={choixDesCas}
					bind:value={casLance}
					triggerAriaLabel={`« Lancer » avec le ${choixDesCas[Number(casLance)]?.label ?? 'cas 1'}`}
				/>
			{:else if Object.keys(valeursLancees).length > 0}
				<p class="text-sm text-muted-foreground">
					« Lancer » part de : {resumeDesValeurs(valeursLancees)}
				</p>
			{/if}
		{/snippet}

		{#snippet apres()}
			<div aria-live="polite" class="flex flex-col gap-2">
				{#if bloque}
					<p class="text-sm font-medium text-destructive">{bloque}</p>
				{/if}
				{#if erreurVerification}
					<p class="text-sm text-destructive" role="alert">{erreurVerification}</p>
				{:else if verdict}
					<VerdictBlocs {verdict} />
				{/if}
			</div>
		{/snippet}
	</BlocsBacASable>
</div>
