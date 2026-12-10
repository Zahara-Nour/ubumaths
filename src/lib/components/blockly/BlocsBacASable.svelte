<!--
  BlocsBacASable.svelte

  Page « Blocs » (`/blocs`, journal `blockly-playground`, étape 1) : blocs génériques (afficher,
  calculs, variables, conditions, boucles, texte, listes) et tortue ; console, zone de dessin
  seulement si le programme utilise la tortue, aperçu Python replié.

  Les blocs sont exécutés par `executerProgramme` (ADR 0039) : aucun JavaScript n'est exécuté
  ici, le code Python n'est qu'un aperçu. Rien n'est envoyé au serveur : le dernier programme est
  gardé dans le navigateur (`localStorage`).

  Sert aussi aux exercices Blocs (PR 2c) : programme de départ (`depart`, « Recommencer » le
  remet à la place d'« Effacer tout »), valeurs de départ d'un cas pour « Lancer », programme
  gardé par exercice (`cleSauvegarde`), menu « Figer ce bloc » (`figer`, formulaire du prof).

  « Demander un nombre » (`demander`, page « Blocs » seulement ; journal `blockly-suites`, Q4 A) :
  le programme s'arrête à la question, un champ s'ouvre dans la console ; chaque réponse relance
  le programme depuis le début avec les réponses déjà données et la même graine de hasard.
-->
<script lang="ts">
	import type * as Blockly from 'blockly';
	import * as BlocklyCore from 'blockly';
	import { onDestroy, tick, untrack, type Snippet } from 'svelte';
	import { Play, FastForward, Trash2, RotateCcw, CircleStop } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BlocklyWorkspace from './BlocklyWorkspace.svelte';
	import TortueCanvas from './TortueCanvas.svelte';
	import {
		executerProgramme,
		messageErreurProgramme,
		CARACTERES_SORTIES_MAX,
		SORTIES_MAX,
		type ResultatProgramme,
		type Valeur
	} from '#lib/shared/blockly/programme/interpreteur.ts';
	import {
		PROGRAMME_TOOLBOX,
		PROGRAMME_TOOLBOX_EXERCICE
	} from '#lib/shared/blockly/programme/toolbox.ts';
	import { lireNombreEcrit } from '#lib/shared/blockly/nombres.ts';
	import { createRandomSource } from '#lib/utils/random.ts';
	import { apercuPython, MESSAGES_PROGRAMME } from '#lib/shared/blockly/programme/blocs.ts';
	import {
		imageAnimation,
		rythmeAnimation,
		PAUSE_DEPART_MS
	} from '#lib/shared/blockly/tortue/index.ts';
	import { surveillerNomsDeVariables } from '#lib/shared/blockly/calcul/blocs.ts';
	import { marquerFiges, permettreDeFiger } from './figer.ts';

	// =============================================================================
	// Types
	// =============================================================================

	type Onglet = 'blocs' | 'resultat';

	interface Props {
		/** Programme de départ (exercice) : chargé si rien n'est gardé ; « Recommencer » le remet. */
		depart?: Record<string, unknown> | null;
		/** Clé du programme gardé dans le navigateur ; null : rien n'est gardé. */
		cleSauvegarde?: string | null;
		/** Valeurs données aux variables avant « Lancer » (cas visible d'un exercice). */
		valeursDeDepart?: Readonly<Record<string, Valeur>>;
		/**
		 * Bouton « Recommencer » (remet `depart`) ; faux : « Effacer tout » vide l'espace (éditeurs
		 * du formulaire du prof, où `depart` n'est que le programme déjà écrit).
		 */
		recommencer?: boolean;
		/** Menu « Figer ce bloc » (programme de départ, formulaire du prof). */
		figer?: boolean;
		/** Programme montré sans pouvoir le changer (essai d'un élève relu par le prof) ; « Lancer » reste. */
		lectureSeule?: boolean;
		/** « Demander un nombre » proposé et permis (page « Blocs » seulement, jamais un exercice). */
		demander?: boolean;
		/** Nom du panneau, pour distinguer deux éditeurs sur une page. */
		nom?: string;
		/** Hauteur de l'éditeur (classes Tailwind). */
		classeHauteur?: string;
		/** Panneau montré sur téléphone (le parent passe au résultat après « Vérifier »). */
		onglet?: Onglet;
		/** L'espace de travail, pour lire le programme (« Vérifier »). */
		workspace?: Blockly.WorkspaceSvg | null;
		/** Appelé à chaque modification, avec le programme sérialisé. */
		onprogramme?: (etat: Record<string, unknown>) => void;
		/** Boutons ajoutés après ceux de l'éditeur. */
		actions?: Snippet;
		/** En tête du panneau de résultat (choix du cas lancé). */
		enTete?: Snippet;
		/** Sous le message du programme (verdict). */
		apres?: Snippet;
	}

	// =============================================================================
	// Constantes
	// =============================================================================

	const ONGLETS: { valeur: Onglet; libelle: string }[] = [
		{ valeur: 'blocs', libelle: 'Blocs' },
		{ valeur: 'resultat', libelle: 'Résultat' }
	];

	/** Clé du dernier programme de la page « Blocs » dans le navigateur. */
	const CLE_SAUVEGARDE = 'chiphre:blocs:programme';

	const HAUTEUR_PAGE = 'h-[65dvh] min-h-80 lg:h-[calc(100vh-12rem)]';

	// =============================================================================
	// Variables
	// =============================================================================

	let {
		depart = null,
		cleSauvegarde = CLE_SAUVEGARDE,
		valeursDeDepart = undefined,
		recommencer = true,
		figer = false,
		lectureSeule = false,
		demander = false,
		nom = 'blocs',
		classeHauteur = HAUTEUR_PAGE,
		onglet = $bindable('blocs'),
		workspace = $bindable(null),
		onprogramme = undefined,
		actions = undefined,
		enTete = undefined,
		apres = undefined
	}: Props = $props();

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

	/** Réponses données depuis « Lancer », dans l'ordre des questions (rejeu). */
	let reponses: number[] = [];

	/** Graine du hasard de l'exécution en cours : chaque relance retire les mêmes nombres. */
	let graine = 0;

	/** Texte du champ de réponse. */
	let reponseSaisie = $state('');

	/** Réponse refusée (« Écris un nombre ») ; le champ reste. */
	let reponseRefusee = $state(false);

	/** « Arrêter » pendant une question. */
	let arrete = $state(false);

	let champReponse = $state<HTMLInputElement | null>(null);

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

	/** Question qui attend sa réponse ; null sinon. */
	const question = $derived(
		resultat && !resultat.ok && resultat.erreur.type === 'question' && !arrete
			? resultat.erreur
			: null
	);

	/** Message sous la console : erreur aussitôt, fin du programme une fois le tracé fini. */
	const message = $derived.by(() => {
		if (!resultat) return null;
		if (!resultat.ok && resultat.erreur.type === 'question') {
			return arrete ? { erreur: false, texte: 'Programme arrêté.' } : null;
		}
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

	// Dernier programme remis en place (sinon le programme de départ), une fois l'espace prêt
	$effect(() => {
		const espace = workspace;
		if (!espace || restaure) return;
		restaure = true;
		// Une seule fois : ni `depart` ni les rappels ne doivent relancer le chargement
		untrack(() => charger(espace));
	});

	function charger(espace: Blockly.WorkspaceSvg): void {
		const garde = lireSauvegarde();
		if (garde) {
			try {
				BlocklyCore.serialization.workspaces.load(garde, espace);
				marquerFiges(espace);
				return;
			} catch {
				// Programme gardé illisible (version précédente des blocs) : on repart du départ
				espace.clear();
				oublierSauvegarde();
			}
		}
		chargerDepart(espace);
	}

	// Menu « Figer ce bloc » : les drapeaux ne lèvent aucun événement, on prévient à la main
	$effect(() => {
		const espace = workspace;
		if (!espace || !figer) return;
		return permettreDeFiger(espace, () => apresModification(espace));
	});

	// =============================================================================
	// Fonctions
	// =============================================================================

	function chargerDepart(espace: Blockly.WorkspaceSvg): void {
		if (!depart) return;
		try {
			BlocklyCore.serialization.workspaces.load(depart, espace);
		} catch {
			// Départ illisible (blocs retirés depuis) : espace vide plutôt qu'une page cassée
			espace.clear();
		}
		marquerFiges(espace);
		apresModification(espace);
	}

	function lireSauvegarde(): object | null {
		if (cleSauvegarde === null) return null;
		try {
			const brut = localStorage.getItem(cleSauvegarde);
			if (!brut) return null;
			const etat: unknown = JSON.parse(brut);
			return typeof etat === 'object' && etat !== null ? etat : null;
		} catch {
			return null;
		}
	}

	function garder(espace: Blockly.WorkspaceSvg): void {
		if (cleSauvegarde === null) return;
		try {
			localStorage.setItem(
				cleSauvegarde,
				JSON.stringify(BlocklyCore.serialization.workspaces.save(espace))
			);
		} catch {
			// Stockage plein ou refusé (navigation privée) : le programme n'est simplement pas gardé
		}
	}

	function oublierSauvegarde(): void {
		if (cleSauvegarde === null) return;
		try {
			localStorage.removeItem(cleSauvegarde);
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
		reponses = [];
		graine = Math.floor(Math.random() * 2 ** 31);
		etape = -1;
		executer();
	}

	/**
	 * Exécute le programme depuis le début avec les réponses déjà données. Le tracé repart d'où il
	 * en était (`etape`) : une relance après une réponse ne redessine pas ce qui est déjà vu.
	 */
	function executer(): void {
		if (!workspace) return;
		arreterAnimation();
		surligner(null);
		arrete = false;
		reponseSaisie = '';
		reponseRefusee = false;
		const nouveau = executerProgramme(BlocklyCore.serialization.workspaces.save(workspace), {
			valeursDeDepart,
			demander,
			reponses,
			alea: createRandomSource(graine)
		});
		resultat = nouveau;
		if (!nouveau.ok && 'blocId' in nouveau.erreur) surligner(nouveau.erreur.blocId);
		// Sur téléphone, on montre le résultat
		onglet = 'resultat';
		const derniere = nouveau.etapes.length - 1;
		if (!nouveau.ok && nouveau.erreur.type === 'question') {
			// En attente : le tracé fait jusque-là s'affiche d'un coup, le champ prend la main
			etape = derniere;
			void tick().then(() => champReponse?.focus());
			return;
		}
		if (etape >= derniere) return;
		const { dureeMs, etapesParTic } = rythmeAnimation(nouveau.etapes.length - Math.max(0, etape));
		// Au premier lancement : tortue au départ, le temps de voir le quadrillage ; puis premier pas
		const pause = etape < 0 ? PAUSE_DEPART_MS : 0;
		attente = setTimeout(() => {
			attente = null;
			etape = Math.max(etape, 0);
			if (etape >= derniere) return;
			minuterie = setInterval(() => {
				etape = Math.min(etape + etapesParTic, derniere);
				if (etape >= derniere) arreterAnimation();
			}, dureeMs);
		}, pause);
	}

	function repondre(event: SubmitEvent): void {
		event.preventDefault();
		const n = lireNombreEcrit(reponseSaisie);
		if (n === null) {
			reponseRefusee = true;
			champReponse?.focus();
			return;
		}
		reponses = [...reponses, n];
		executer();
	}

	function arreter(): void {
		arrete = true;
		surligner(null);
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
		reponses = [];
		arrete = false;
		reponseSaisie = '';
		reponseRefusee = false;
	}

	/**
	 * Remplace le programme par un autre (« Reprendre ce programme » d'un essai). Faux si le
	 * programme est illisible (blocs retirés depuis) : le programme en cours revient, intact.
	 */
	export function chargerProgramme(programme: unknown): boolean {
		const espace = workspace;
		if (!espace || typeof programme !== 'object' || programme === null) return false;
		const enCours = BlocklyCore.serialization.workspaces.save(espace);
		nomRefuse = null;
		remettreAZero();
		espace.clear();
		try {
			BlocklyCore.serialization.workspaces.load(programme, espace);
		} catch {
			espace.clear();
			BlocklyCore.serialization.workspaces.load(enCours, espace);
			marquerFiges(espace);
			apresModification(espace);
			return false;
		}
		marquerFiges(espace);
		apresModification(espace);
		return true;
	}

	/** « Effacer tout » (page « Blocs ») ou « Recommencer » (exercice : le départ revient). */
	function effacerTout(): void {
		nomRefuse = null;
		workspace?.clear();
		oublierSauvegarde();
		remettreAZero();
		if (!workspace) return;
		if (recommencer) chargerDepart(workspace);
		else apresModification(workspace);
	}

	/** Garde le programme, refait l'aperçu et prévient le parent. */
	function apresModification(espace: Blockly.WorkspaceSvg): void {
		aDesBlocsTortue = espace.getAllBlocks(false).some((b) => b.type.startsWith('tortue_'));
		python = apercuPython(espace);
		garder(espace);
		onprogramme?.(BlocklyCore.serialization.workspaces.save(espace));
	}

	/** Toute modification des blocs efface le résultat, garde le programme et refait l'aperçu. */
	function handleChange(event: Blockly.Events.Abstract): void {
		remettreAZero();
		if (!workspace) return;
		// L'élève passe aux blocs : le nom refusé n'est plus d'actualité
		if (event instanceof BlocklyCore.Events.BlockBase) nomRefuse = null;
		// Un bloc collé depuis un figé garde ses drapeaux : son contour suit
		if (event instanceof BlocklyCore.Events.BlockCreate) marquerFiges(workspace);
		apresModification(workspace);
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
					id="{nom}-onglet-{valeur}"
					aria-selected={onglet === valeur}
					aria-controls="{nom}-panneau-{valeur}"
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
		{#if lectureSeule}
			<!-- Lecture seule : ni « Recommencer » ni « Effacer tout » -->
		{:else if depart && recommencer}
			<Button variant="ghost" onclick={effacerTout} disabled={!workspace}>
				<RotateCcw class="size-4" aria-hidden="true" />
				Recommencer
			</Button>
		{:else}
			<Button variant="ghost" onclick={effacerTout} disabled={!workspace}>
				<Trash2 class="size-4" aria-hidden="true" />
				Effacer tout
			</Button>
		{/if}
		{@render actions?.()}
	</div>

	<div class="flex flex-col gap-4 lg:flex-row">
		<!-- Masqué, jamais démonté : le programme reste en place quand on change d'onglet -->
		<div
			id="{nom}-panneau-blocs"
			role="tabpanel"
			aria-labelledby="{nom}-onglet-blocs"
			class="{classeHauteur} overflow-hidden rounded-md border border-border lg:block lg:flex-1 {onglet ===
			'blocs'
				? ''
				: 'hidden'}"
		>
			<BlocklyWorkspace
				bind:workspace
				readonly={lectureSeule}
				toolbox={demander ? PROGRAMME_TOOLBOX : PROGRAMME_TOOLBOX_EXERCICE}
				textes={MESSAGES_PROGRAMME}
				onchange={handleChange}
			/>
		</div>

		<div
			id="{nom}-panneau-resultat"
			role="tabpanel"
			aria-labelledby="{nom}-onglet-resultat"
			class="w-full flex-col gap-3 lg:flex lg:w-96 lg:flex-shrink-0 {onglet === 'resultat'
				? 'flex'
				: 'hidden'}"
		>
			{@render enTete?.()}

			<section aria-labelledby="{nom}-titre-console" class="flex flex-col gap-1">
				<p id="{nom}-titre-console" class="text-sm font-medium">Console</p>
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
				{#if question}
					<form
						class="flex flex-col gap-1 rounded-md border border-border px-3 py-2 text-sm"
						onsubmit={repondre}
					>
						<label for="{nom}-reponse" class="font-mono break-words whitespace-pre-wrap">
							{question.question || 'Un nombre ?'}
						</label>
						<div class="flex flex-wrap items-center gap-2">
							<input
								id="{nom}-reponse"
								bind:this={champReponse}
								bind:value={reponseSaisie}
								oninput={() => (reponseRefusee = false)}
								inputmode="decimal"
								autocomplete="off"
								maxlength="30"
								aria-invalid={reponseRefusee}
								aria-describedby={reponseRefusee ? `${nom}-reponse-refusee` : undefined}
								class="w-32 rounded-md border border-input bg-background px-2 py-1 font-mono"
							/>
							<Button type="submit" size="sm">Valider</Button>
							<Button type="button" size="sm" variant="ghost" onclick={arreter}>
								<CircleStop class="size-4" aria-hidden="true" />
								Arrêter
							</Button>
						</div>
						{#if reponseRefusee}
							<p id="{nom}-reponse-refusee" class="text-destructive" role="alert">
								Écris un nombre.
							</p>
						{/if}
					</form>
				{/if}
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

			{@render apres?.()}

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

<style>
	/* Bloc figé par le prof (exercice) : contour en pointillés */
	/* Classe : `CLASSE_FIGE` de figer.ts */
	:global(.chiphre-bloc-fige > .blocklyPath) {
		stroke: var(--color-foreground);
		stroke-dasharray: 5 3;
		stroke-width: 2px;
	}
</style>
