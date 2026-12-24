<!--
	EpurePartie.svelte
	==================

	Une épure des Épures d'Achras (chantier `epures-achras`, étape 4) : la figure à compléter
	du modèle (`FigureBlock`), à la règle et au compas, avec le nombre de gestes visé et le
	nombre de gestes tracés.

	- « Vérifier » juge dans le navigateur (même juge que le bloc). Ni indice, ni corrigé.
	- Gagnée (juste, dans le budget) : la figure se fige, en vert. Juste mais trop longue ou
	  fausse : le message, rien n'est effacé, l'élève continue.
	- Si `envoyer` (élève avec consentement), chaque construction part au serveur
	  (`POST /api/games/epures`), qui la rejuge : elle compte comme une réponse (ADR 0060), et
	  l'épure gagnée peut rapporter la gidouille du jour. Une même construction, revérifiée sans
	  rien changer, ne part qu'une fois.
	- `partie` : numéro de la campagne, ou date de l'épure du jour. Celle d'hier rendue après
	  minuit (409) : `onperimee`, le parent charge celle du jour.

	Le parent change d'épure par un `{#key}` : l'état repart de zéro.

	@module components/game/epures/EpurePartie
-->
<script lang="ts">
	import FigureBlock from '#lib/components/markdown/nodes/FigureBlock.svelte';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { VerdictEpure } from '#lib/games/epures/campagne.ts';
	import {
		figurePleine,
		gestesTraces,
		jugerEpure,
		type FigureEpure,
		type JugementEpure,
		type PartieEpure
	} from '#lib/games/epures/epures.ts';
	import { parseFigure } from '#lib/ubumark/parser/figure-parser.ts';
	import { createLogger } from '#lib/utils/logger.ts';

	// =========================================================================
	// Types
	// =========================================================================

	interface Props {
		epure: FigureEpure;
		partie: PartieEpure;
		/** Élève avec consentement : la construction vérifiée part au serveur */
		envoyer: boolean;
		/** Verdict du navigateur (avancement de la campagne) */
		onverdict?: (verdict: VerdictEpure) => void;
		/** Épure gagnée, confirmée et enregistrée par le serveur */
		onenregistree?: () => void;
		/** Épure du jour d'hier, refusée par le serveur */
		onperimee?: () => void;
	}

	/** Réponse du serveur : ce qu'il est advenu de la gidouille du jour */
	type Recompense = 'versee' | 'deja_gagnee' | 'sans_ecole';

	type Envoi =
		| { etat: 'aucun' }
		| { etat: 'en-cours' }
		| { etat: 'fait'; recompense: Recompense }
		/** `reponseGardee` : seule la gidouille manque, la réponse est déjà enregistrée */
		| { etat: 'echec'; reponseGardee: boolean }
		/** Modèle modifié ou dépublié depuis le chargement de la page : renvoyer ne sert à rien */
		| { etat: 'perimee' };

	// =========================================================================
	// Constantes
	// =========================================================================

	const logger = createLogger('EpurePartie');

	/** Au-delà, un envoi est abandonné : il ne retient pas les suivants */
	const DELAI_ENVOI_MS = 15_000;

	let { epure, partie, envoyer, onverdict, onenregistree, onperimee }: Props = $props();

	// =========================================================================
	// Variables
	// =========================================================================

	const uid = $props.id();

	let construction = $state('');
	/** Change à « Recommencer » : la figure oublie aussi le trait commencé */
	let tour = $state(0);
	let jugement = $state.raw<JugementEpure | null>(null);
	let envoi = $state.raw<Envoi>({ etat: 'aucun' });
	/** Constructions déjà envoyées : revérifiées à l'identique, elles ne comptent pas deux fois */
	const envoyees = new Set<string>();
	/** Les envois partent l'un après l'autre : la révision garde l'ordre des réponses */
	let dernierEnvoi: Promise<unknown> = Promise.resolve();

	let node = $derived.by(() => {
		const lignes = ['```figure-a-completer', ...epure.source.split('\n'), '```'];
		return parseFigure(lignes, 0, lignes.length - 1);
	});
	let gestes = $derived(gestesTraces(construction));
	let pleine = $derived(figurePleine(construction));
	let gagnee = $derived(jugement?.verdict === 'gagnee');

	// =========================================================================
	// Fonctions
	// =========================================================================

	function tracer(valeur: string) {
		construction = valeur;
		jugement = null;
	}

	function recommencer() {
		tracer('');
		tour++;
	}

	function verifier() {
		// Un verdict affiché : la même construction, déjà jugée
		if (construction === '' || jugement !== null) return;
		jugement = jugerEpure(epure, construction);
		if (jugement === null) return;
		onverdict?.(jugement.verdict);
		if (!envoyer) return;
		if (jugement.verdict === 'gagnee') void envoyerGagnee();
		else envoyerReponse();
	}

	function poster(corps: PartieEpure & { construction: string; renvoi?: true }): Promise<Response> {
		return fetch('/api/games/epures', {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(corps),
			signal: AbortSignal.timeout(DELAI_ENVOI_MS)
		});
	}

	/** Fausse ou trop longue : une réponse de plus, l'élève continue sans attendre */
	function envoyerReponse() {
		if (envoyees.has(construction)) return;
		const envoyee = construction;
		envoyees.add(envoyee);
		const corps = { ...partie, construction: envoyee };
		dernierEnvoi = dernierEnvoi
			.then(() => poster(corps))
			.then((reponse) => {
				if (reponse.status === 409) onperimee?.();
				else if (!reponse.ok) throw new Error(`statut ${reponse.status}`);
			})
			.catch((e: unknown) => {
				// Revérifiée plus tard, elle repartira
				envoyees.delete(envoyee);
				logger.warn('Construction non enregistrée :', e);
			});
	}

	/**
	 * `renvoi` : le serveur a déjà enregistré la réponse, seule la gidouille est redemandée.
	 * Sans réponse du serveur (coupure, délai dépassé), on ne sait pas : tout repart. Une réponse
	 * juste comptée deux fois le même jour ne change pas un acquis ; une réponse perdue, si.
	 */
	async function envoyerGagnee(renvoi = false) {
		envoi = { etat: 'en-cours' };
		const corps = { ...partie, construction };
		try {
			await dernierEnvoi;
			const reponse = await poster(renvoi ? { ...corps, renvoi: true } : corps);
			if (reponse.status === 409) {
				// Lu seulement si le parent n'a pas pu charger la nouvelle épure
				envoi = { etat: 'perimee' };
				onperimee?.();
				return;
			}
			if (reponse.status === 404) {
				envoi = { etat: 'perimee' };
				return;
			}
			if (!reponse.ok) {
				envoi = { etat: 'echec', reponseGardee: renvoi };
				return;
			}
			const data: unknown = await reponse.json();
			const verdict =
				typeof data === 'object' && data !== null && 'verdict' in data ? data.verdict : null;
			if (verdict !== 'gagnee') {
				envoi = { etat: 'perimee' };
				return;
			}
			const recompense =
				typeof data === 'object' && data !== null && 'recompense' in data ? data.recompense : null;
			envoi =
				recompense === 'versee' || recompense === 'deja_gagnee' || recompense === 'sans_ecole'
					? { etat: 'fait', recompense }
					: { etat: 'echec', reponseGardee: true };
			onenregistree?.();
		} catch {
			envoi = { etat: 'echec', reponseGardee: renvoi };
		}
	}
</script>

<div
	class="flex flex-col items-stretch gap-3 rounded-md border-2 p-2 {gagnee
		? 'border-success'
		: jugement?.verdict === 'fausse'
			? 'border-destructive'
			: 'border-transparent'}"
	role="group"
	aria-labelledby="{uid}-enonce"
>
	<p id="{uid}-enonce">
		<InlineMarkdown content={epure.enonce} capitalPairs={epure.capitalPairs} />
	</p>

	<p class="text-sm text-muted-foreground" data-testid="compteur-gestes">
		Gestes : <strong class="text-foreground tabular-nums">{gestes}</strong> sur
		<strong class="text-foreground tabular-nums">{epure.budget}</strong>
	</p>

	{#if pleine && !gagnee}
		<p class="text-sm text-muted-foreground" role="status">
			La figure est pleine : efface un trait avant d’en tracer un autre.
		</p>
	{/if}

	{#key tour}
		<FigureBlock
			{node}
			answer={{
				value: construction,
				// Jamais `false` : la figure montrerait le corrigé
				isCorrect: gagnee ? true : null,
				disabled: gagnee,
				onChange: tracer
			}}
		/>
	{/key}

	<div aria-live="polite" class="space-y-1 text-center text-sm">
		{#if gagnee}
			<p class="font-medium text-foreground">
				Épure gagnée en {gestes} geste{gestes > 1 ? 's' : ''}.
			</p>
			<p class="text-muted-foreground italic">
				« La route est droite, mais la courbe est forte. » — Professeur Achras
			</p>
			{#if envoi.etat === 'en-cours'}
				<p class="text-muted-foreground">Achras vérifie ton épure…</p>
			{:else if envoi.etat === 'fait' && envoi.recompense === 'versee'}
				<p class="text-foreground">+1 gidouille : ta première épure gagnée aujourd’hui.</p>
			{:else if envoi.etat === 'fait' && envoi.recompense === 'deja_gagnee'}
				<p class="text-muted-foreground">Ta gidouille du jour est déjà gagnée.</p>
			{:else if envoi.etat === 'fait' && envoi.recompense === 'sans_ecole'}
				<p class="text-muted-foreground">
					Les gidouilles se gagnent quand tu es inscrit dans une école.
				</p>
			{:else if envoi.etat === 'perimee'}
				<p class="text-destructive">
					Cette épure a changé depuis l’ouverture de la page. Recharge la page et recommence-la.
				</p>
			{:else if envoi.etat === 'echec'}
				{@const { reponseGardee } = envoi}
				<p class="text-destructive">Gidouille non enregistrée, réessaie plus tard.</p>
				<Button variant="outline" size="sm" onclick={() => envoyerGagnee(reponseGardee)}>
					Réessayer
				</Button>
			{/if}
		{:else if jugement?.verdict === 'trop_longue'}
			<p class="font-medium text-foreground">{jugement.message}</p>
			<p class="text-muted-foreground">Efface des traits et cherche plus court.</p>
		{:else if jugement}
			<p class="text-destructive">{jugement.message}</p>
		{/if}
	</div>

	{#if !gagnee}
		<div class="flex flex-wrap items-center justify-center gap-3">
			<Button variant="outline" disabled={construction === ''} onclick={recommencer}>
				Recommencer
			</Button>
			<Button disabled={construction === ''} onclick={verifier}>Vérifier</Button>
		</div>
	{/if}
</div>
