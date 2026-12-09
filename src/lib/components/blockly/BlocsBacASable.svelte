<!--
  BlocsBacASable.svelte

  Page « Blocs » (`/blocs`, journal `blockly-playground`, étape 1) : blocs génériques (afficher,
  calculs, variables, conditions, boucles, texte, listes) et tortue ; console, zone de dessin
  seulement si le programme utilise la tortue, aperçu Python replié.

  Les blocs sont exécutés par `executerProgramme` (ADR 0039) : aucun JavaScript n'est exécuté
  ici, le code Python n'est qu'un aperçu. Rien n'est envoyé au serveur : le dernier programme est
  gardé dans le navigateur (`localStorage`).
-->
<script lang="ts">
	import type * as Blockly from 'blockly';
	import * as BlocklyCore from 'blockly';
	import { onDestroy } from 'svelte';
	import { Play, FastForward, Trash2 } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BlocklyWorkspace from './BlocklyWorkspace.svelte';
	import TortueCanvas from './TortueCanvas.svelte';
	import {
		executerProgramme,
		messageErreurProgramme,
		CARACTERES_SORTIES_MAX,
		SORTIES_MAX,
		type ResultatProgramme
	} from '#lib/shared/blockly/programme/interpreteur.ts';
	import { PROGRAMME_TOOLBOX } from '#lib/shared/blockly/programme/toolbox.ts';
	import { apercuPython, MESSAGES_PROGRAMME } from '#lib/shared/blockly/programme/blocs.ts';
	import {
		imageAnimation,
		rythmeAnimation,
		PAUSE_DEPART_MS
	} from '#lib/shared/blockly/tortue/index.ts';
	import { surveillerNomsDeVariables } from '#lib/shared/blockly/calcul/blocs.ts';

	// =============================================================================
	// Types
	// =============================================================================

	type Onglet = 'blocs' | 'resultat';

	// =============================================================================
	// Constantes
	// =============================================================================

	const ONGLETS: { valeur: Onglet; libelle: string }[] = [
		{ valeur: 'blocs', libelle: 'Blocs' },
		{ valeur: 'resultat', libelle: 'Résultat' }
	];

	/** Clé du dernier programme dans le navigateur. */
	const CLE_SAUVEGARDE = 'chiphre:blocs:programme';

	// =============================================================================
	// Variables
	// =============================================================================

	/** Panneau affiché sous `lg` ; au-dessus, les deux sont côte à côte. */
	let onglet = $state<Onglet>('blocs');

	let workspace = $state<Blockly.WorkspaceSvg | null>(null);

	/** Dernière exécution (null : rien lancé depuis la dernière modification). */
	let resultat = $state<ResultatProgramme | null>(null);

	/** Étape du tracé affichée ; -1 avant la première. */
	let etape = $state(-1);

	let minuterie: ReturnType<typeof setInterval> | null = null;

	/** Pause au départ, avant le premier pas. */
	let attente: ReturnType<typeof setTimeout> | null = null;

	let python = $state('');

	/** Le programme contient un bloc tortue : la zone de dessin s'affiche. */
	let aDesBlocsTortue = $state(false);

	/** Nom de variable refusé à sa création ou à son renommage (message) ; null sinon */
	let nomRefuse = $state<string | null>(null);

	/** Le programme gardé dans le navigateur a été remis en place (une seule fois). */
	let restaure = false;

	// =============================================================================
	// État dérivé
	// =============================================================================

	const enCours = $derived(resultat !== null && etape < resultat.etapes.length - 1);

	const image = $derived(
		resultat
			? imageAnimation(resultat, etape)
			: { segments: [], tortue: { x: 0, y: 0, cap: 0, styloBaisse: true } }
	);

	const avecTortue = $derived(aDesBlocsTortue || (resultat?.utiliseTortue ?? false));

	/** Message sous la console : erreur aussitôt, fin du programme une fois le tracé fini. */
	const message = $derived.by(() => {
		if (!resultat) return null;
		if (!resultat.ok) return { erreur: true, texte: messageErreurProgramme(resultat.erreur) };
		if (enCours) return null;
		if (resultat.utiliseTortue) {
			const n = resultat.segments.length;
			return {
				erreur: false,
				texte: `Programme terminé : ${n} segment${n > 1 ? 's' : ''} tracé${n > 1 ? 's' : ''}.`
			};
		}
		return { erreur: false, texte: 'Programme terminé.' };
	});

	// =============================================================================
	// Effets
	// =============================================================================

	// Noms de variables refusés dès leur création
	$effect(() => {
		const espace = workspace;
		if (!espace) return;
		return surveillerNomsDeVariables(espace, (refus) => (nomRefuse = refus));
	});

	// Dernier programme remis en place, une fois l'espace de travail prêt
	$effect(() => {
		const espace = workspace;
		if (!espace || restaure) return;
		restaure = true;
		const garde = lireSauvegarde();
		if (!garde) return;
		try {
			BlocklyCore.serialization.workspaces.load(garde, espace);
		} catch {
			// Programme gardé illisible (version précédente des blocs) : on repart d'un espace vide
			espace.clear();
			oublierSauvegarde();
		}
	});

	// =============================================================================
	// Fonctions
	// =============================================================================

	function lireSauvegarde(): object | null {
		try {
			const brut = localStorage.getItem(CLE_SAUVEGARDE);
			if (!brut) return null;
			const etat: unknown = JSON.parse(brut);
			return typeof etat === 'object' && etat !== null ? etat : null;
		} catch {
			return null;
		}
	}

	function garder(espace: Blockly.WorkspaceSvg): void {
		try {
			localStorage.setItem(
				CLE_SAUVEGARDE,
				JSON.stringify(BlocklyCore.serialization.workspaces.save(espace))
			);
		} catch {
			// Stockage plein ou refusé (navigation privée) : le programme n'est simplement pas gardé
		}
	}

	function oublierSauvegarde(): void {
		try {
			localStorage.removeItem(CLE_SAUVEGARDE);
		} catch {
			// Stockage refusé : rien à oublier
		}
	}

	function arreterAnimation(): void {
		if (attente !== null) {
			clearTimeout(attente);
			attente = null;
		}
		if (minuterie !== null) {
			clearInterval(minuterie);
			minuterie = null;
		}
	}

	/** Surligne le bloc fautif (null : retire le surlignage). */
	function surligner(id: string | null): void {
		workspace?.highlightBlock(id);
	}

	function lancer(): void {
		if (!workspace) return;
		arreterAnimation();
		surligner(null);
		const nouveau = executerProgramme(BlocklyCore.serialization.workspaces.save(workspace));
		resultat = nouveau;
		if (!nouveau.ok && 'blocId' in nouveau.erreur) surligner(nouveau.erreur.blocId);
		// Sur téléphone, on montre le résultat
		onglet = 'resultat';
		// Tortue au départ, rien de tracé, le temps de voir le quadrillage ; puis premier pas
		etape = -1;
		const derniere = nouveau.etapes.length - 1;
		if (derniere < 0) return;
		const { dureeMs, etapesParTic } = rythmeAnimation(nouveau.etapes.length);
		attente = setTimeout(() => {
			attente = null;
			etape = 0;
			if (etape >= derniere) return;
			minuterie = setInterval(() => {
				etape = Math.min(etape + etapesParTic, derniere);
				if (etape >= derniere) arreterAnimation();
			}, dureeMs);
		}, PAUSE_DEPART_MS);
	}

	function toutDeSuite(): void {
		if (!resultat) return;
		arreterAnimation();
		etape = resultat.etapes.length - 1;
	}

	function remettreAZero(): void {
		arreterAnimation();
		surligner(null);
		resultat = null;
		etape = -1;
	}

	function effacerTout(): void {
		nomRefuse = null;
		workspace?.clear();
		oublierSauvegarde();
		remettreAZero();
	}

	/** Toute modification des blocs efface le résultat, garde le programme et refait l'aperçu. */
	function handleChange(event: Blockly.Events.Abstract): void {
		remettreAZero();
		if (!workspace) return;
		// L'élève passe aux blocs : le nom refusé n'est plus d'actualité
		if (event instanceof BlocklyCore.Events.BlockBase) nomRefuse = null;
		aDesBlocsTortue = workspace.getAllBlocks(false).some((b) => b.type.startsWith('tortue_'));
		python = apercuPython(workspace);
		garder(workspace);
	}

	onDestroy(arreterAnimation);
</script>

<div class="flex flex-col gap-3">
	<div class="flex flex-wrap items-center gap-2">
		<!-- Téléphone et tablette en portrait : un panneau à la fois -->
		<div
			class="flex rounded-md border border-border p-0.5 lg:hidden"
			role="tablist"
			aria-label="Panneau affiché"
		>
			{#each ONGLETS as { valeur, libelle } (valeur)}
				<button
					type="button"
					role="tab"
					id="onglet-{valeur}"
					aria-selected={onglet === valeur}
					aria-controls="panneau-{valeur}"
					class="rounded px-3 py-1.5 text-sm font-medium {onglet === valeur
						? 'bg-primary text-primary-foreground'
						: 'text-muted-foreground'}"
					onclick={() => (onglet = valeur)}
				>
					{libelle}
				</button>
			{/each}
		</div>

		<Button onclick={lancer} disabled={!workspace}>
			<Play class="size-4" aria-hidden="true" />
			Lancer
		</Button>
		{#if avecTortue}
			<Button variant="outline" onclick={toutDeSuite} disabled={!enCours}>
				<FastForward class="size-4" aria-hidden="true" />
				Tout de suite
			</Button>
		{/if}
		<Button variant="ghost" onclick={effacerTout} disabled={!workspace}>
			<Trash2 class="size-4" aria-hidden="true" />
			Effacer tout
		</Button>
	</div>

	<div class="flex flex-col gap-4 lg:flex-row">
		<!-- Masqué, jamais démonté : le programme reste en place quand on change d'onglet -->
		<div
			id="panneau-blocs"
			role="tabpanel"
			aria-labelledby="onglet-blocs"
			class="h-[65dvh] min-h-80 overflow-hidden rounded-md border border-border lg:block lg:h-[calc(100vh-12rem)] lg:flex-1 {onglet ===
			'blocs'
				? ''
				: 'hidden'}"
		>
			<BlocklyWorkspace
				bind:workspace
				toolbox={PROGRAMME_TOOLBOX}
				textes={MESSAGES_PROGRAMME}
				onchange={handleChange}
			/>
		</div>

		<div
			id="panneau-resultat"
			role="tabpanel"
			aria-labelledby="onglet-resultat"
			class="w-full flex-col gap-3 lg:flex lg:w-96 lg:flex-shrink-0 {onglet === 'resultat'
				? 'flex'
				: 'hidden'}"
		>
			<section aria-labelledby="titre-console" class="flex flex-col gap-1">
				<p id="titre-console" class="text-sm font-medium">Console</p>
				<div
					class="blocs-console max-h-80 min-h-24 overflow-y-auto rounded-md border border-border bg-muted px-3 py-2 font-mono text-sm"
					role="log"
				>
					{#if resultat && resultat.sorties.length > 0}
						<ol>
							{#each resultat.sorties as ligne, i (i)}
								<li class="break-words whitespace-pre-wrap">{ligne}</li>
							{/each}
						</ol>
						{#if resultat.sortiesTronquees}
							<p class="mt-1 text-muted-foreground">
								… affichage arrêté : la console est pleine ({SORTIES_MAX.toLocaleString('fr-FR')} lignes
								ou {CARACTERES_SORTIES_MAX.toLocaleString('fr-FR')} caractères au plus).
							</p>
						{/if}
					{:else}
						<p class="text-muted-foreground">
							{resultat ? 'Rien n’a été affiché.' : 'Ce que le programme affiche apparaît ici.'}
						</p>
					{/if}
				</div>
			</section>

			{#if avecTortue}
				<TortueCanvas segments={image.segments} tortue={image.tortue} />
			{/if}

			<p
				class="blocs-message min-h-5 text-sm {message?.erreur
					? 'text-destructive'
					: 'text-muted-foreground'}"
				role="status"
			>
				{message?.texte ?? ''}
			</p>

			<details class="rounded-md border border-border">
				<summary class="cursor-pointer px-3 py-2 text-sm font-medium">Voir en Python</summary>
				<pre class="overflow-x-auto border-t border-border px-3 py-2 text-sm"><code
						>{python || '# Pose des blocs pour voir le programme en Python.'}</code
					></pre>
			</details>
		</div>
	</div>

	{#if nomRefuse}
		<p class="text-sm text-destructive" role="alert">{nomRefuse}</p>
	{/if}
</div>
