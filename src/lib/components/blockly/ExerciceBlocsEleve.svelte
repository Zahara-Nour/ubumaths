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
		mode: ConfigurationExercice['mode'];
		casVisibles: { valeurs: Record<string, ValeurDeDepart>; affichages?: string[] }[];
		casCaches: number;
		exigences: ConfigurationExercice['exigences'];
	}
</script>

<script lang="ts">
	import type * as Blockly from 'blockly';
	import * as BlocklyCore from 'blockly';
	import { CircleCheck, CircleX, ShieldCheck } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import BlocsBacASable from './BlocsBacASable.svelte';
	import type { VerdictCas, VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';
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
	}

	let {
		consigne,
		configuration,
		depart,
		cleSauvegarde,
		verifier,
		nom = 'exercice'
	}: Props = $props();

	// =============================================================================
	// Variables
	// =============================================================================

	let workspace = $state<Blockly.WorkspaceSvg | null>(null);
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

	async function handleVerifier(): Promise<void> {
		if (!workspace || verification) return;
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

	function titreDuCas(cas: VerdictCas, rang: number): string {
		if (cas.cache) return `Cas ${rang} (caché)`;
		return cas.valeurs ? `Cas ${rang} : ${resumeDesValeurs(cas.valeurs)}` : `Cas ${rang}`;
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

	<BlocsBacASable
		{depart}
		{cleSauvegarde}
		{nom}
		valeursDeDepart={valeursLancees}
		bind:workspace
		bind:onglet
		onprogramme={handleProgramme}
	>
		{#snippet actions()}
			<Button variant="secondary" onclick={handleVerifier} disabled={!workspace || verification}>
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
				{#if erreurVerification}
					<p class="text-sm text-destructive" role="alert">{erreurVerification}</p>
				{:else if verdict}
					{#if verdict.etape === 'programme' || verdict.etape === 'figes'}
						<p class="blocs-verdict text-sm text-destructive">{verdict.message}</p>
					{:else if verdict.etape === 'exigences'}
						<div class="blocs-verdict text-sm">
							<p class="font-medium text-destructive">
								Pas encore : ton programme ne respecte pas tout.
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
												<p class="mb-1 font-sans font-medium">Ton programme</p>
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
				{/if}
			</div>
		{/snippet}
	</BlocsBacASable>
</div>
