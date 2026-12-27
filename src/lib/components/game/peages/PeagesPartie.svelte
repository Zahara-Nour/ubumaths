<!--
	PeagesPartie.svelte
	===================

	Une partie des Péages d'Empoche-les-Bains (chantier `peages`, PR 3) : la grille du bloc
	```traverser (`TraverserGrille`), tirée de la partie (campagne, et numéro, graine ou date).

	- L'élève trace son chemin de case en case ; arrivé à la sortie, « Vérifier » juge dans le
	  navigateur (même juge que le bloc : message, case où le chemin casse en rouge).
	- Son nombre reste caché (David, Q16), sauf dans une grille d'apprentissage : il s'affiche
	  après chaque case, et un contrôle qui bloque le dit aussitôt. Une fois la grille réussie, le
	  calcul s'affiche partout.
	- Juste : la grille se fige. Si `envoyer` (élève avec consentement), la réussite part au
	  serveur (`POST /api/games/peages`), qui refait le calcul avant de verser la gidouille.
	- Faux : rien de perdu ; toucher une case efface le rouge. Si `envoyer`, la grille part aussi,
	  sans rien changer à l'écran : elle compte comme une réponse (ADR 0060). Un même chemin
	  faux ne part qu'une fois, même retracé.
	- Une grille d'apprentissage ne part jamais.

	Le parent change de partie par un `{#key}` : l'état repart de zéro.

	@module components/game/peages/PeagesPartie
-->
<script lang="ts">
	import { tick } from 'svelte';
	import TraverserGrille from '#lib/components/markdown/nodes/TraverserGrille.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		estApprentissage,
		grilleDe,
		jugerPeages,
		type Partie
	} from '#lib/games/peages/peages.ts';
	import type { Case } from '#lib/ubumark/types/traverser.ts';
	import { ecrireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
	import {
		ecrireCase,
		ecrireNombre,
		type VerdictTraverser
	} from '#lib/ubumark/utils/traverser-answer.ts';
	import { casesTouchables, rangDeCase, suivre } from '#lib/ubumark/utils/traverser-moteur.ts';
	import { createLogger } from '#lib/utils/logger.ts';

	// =========================================================================
	// Types
	// =========================================================================

	interface Props {
		partie: Partie;
		/** Nom de la grille, lu par les lecteurs d'écran */
		titre: string;
		/** Élève avec consentement : la grille vérifiée part au serveur */
		envoyer: boolean;
		/** Grille juste dans le navigateur (avancement de la campagne) */
		onreussite?: () => void;
		/** Réussite enregistrée par le serveur (jour gardé) */
		onenregistre?: () => void;
		/** La grille rendue était celle d'hier (409) : la page l'annonce et charge celle du jour */
		onperime?: () => void;
	}

	/** Réponse du serveur : ce qu'il est advenu de la gidouille du jour */
	type Recompense = 'versee' | 'deja_gagnee' | 'sans_ecole';

	type Envoi =
		| { etat: 'aucun' }
		| { etat: 'en-cours' }
		| { etat: 'fait'; recompense: Recompense }
		/** `reponseGardee` : seule la gidouille manque, la réponse est déjà enregistrée */
		| { etat: 'echec'; reponseGardee: boolean };

	// =========================================================================
	// Constantes
	// =========================================================================

	const logger = createLogger('PeagesPartie');

	/** Au-delà, un envoi est abandonné : il ne retient pas les suivants */
	const DELAI_ENVOI_MS = 15_000;

	let { partie, titre, envoyer, onreussite, onenregistre, onperime }: Props = $props();

	const uid = $props.id();

	// =========================================================================
	// Variables
	// =========================================================================

	let grille = $derived(grilleDe(partie));
	let apprentissage = $derived(estApprentissage(partie));
	let compte = $derived(envoyer && !apprentissage);

	let chemin = $state<Case[]>([]);
	let verdict = $state<VerdictTraverser | null>(null);
	let envoi = $state<Envoi>({ etat: 'aucun' });
	/** Les envois partent l'un après l'autre : la révision garde l'ordre des réponses */
	let dernierEnvoi: Promise<unknown> = Promise.resolve();
	/** Chemins faux déjà envoyés : le même, retracé, ne compte pas deux fois */
	const faussesEnvoyees: string[] = [];
	let reussite = $state<HTMLParagraphElement>();

	let juste = $derived(verdict?.juste === true);
	let derniere = $derived(chemin.length > 0 ? chemin[chemin.length - 1] : null);
	let arrive = $derived(derniere?.ligne === grille?.lignes && derniere?.col === grille?.colonnes);

	/** Le calcul du chemin tracé, jusqu'au contrôle qui bloque */
	let calcul = $derived.by(() => {
		if (grille === null) return [];
		const { cases, depart, colonnes } = grille;
		return suivre(
			cases,
			depart,
			chemin.map((c) => rangDeCase(c, colonnes))
		);
	});
	/** Apprentissage : le contrôle qui vient de bloquer le nombre */
	let bloque = $derived.by(() => {
		const pas = calcul[calcul.length - 1];
		return apprentissage && pas?.bloque ? pas : null;
	});

	let faute = $derived.by((): Case | null => {
		if (bloque !== null) return derniere;
		const rang = verdict?.juste === false ? verdict.rang : undefined;
		return rang === undefined ? null : (chemin[rang] ?? null);
	});
	let touchables = $derived.by((): Case[] => {
		if (grille === null || juste) return [];
		if (bloque !== null && derniere !== null) return [derniere];
		return casesTouchables(grille, chemin);
	});

	let etat = $derived.by(() => {
		if (derniere === null) return 'Touche la case en haut à gauche pour commencer.';
		if (apprentissage) {
			const nombre = ecrireNombre(calcul[calcul.length - 1].valeur);
			return arrive ? `Tu es à la sortie avec ${nombre}.` : `Ton nombre vaut ${nombre}.`;
		}
		if (arrive) return 'Tu es à la sortie. Avec quel nombre ?';
		return `${chemin.length} case${chemin.length > 1 ? 's' : ''} dans ton chemin.`;
	});

	// =========================================================================
	// Fonctions
	// =========================================================================

	function toucher(c: Case) {
		chemin =
			derniere !== null && derniere.ligne === c.ligne && derniere.col === c.col
				? chemin.slice(0, -1)
				: [...chemin, c];
		verdict = null;
	}

	function toutEffacer() {
		chemin = [];
		verdict = null;
	}

	function verifier() {
		// Un verdict affiché : le même chemin, déjà jugé
		if (grille === null || !arrive || verdict !== null) return;
		verdict = jugerPeages(grille, chemin);
		if (!verdict.juste) {
			const texte = ecrireChemin(chemin);
			if (compte && !faussesEnvoyees.includes(texte)) {
				faussesEnvoyees.push(texte);
				envoyerFausse();
			}
			return;
		}
		onreussite?.();
		// « Vérifier » disparaît : le focus passe au message, juste avant « Grille suivante »
		void tick().then(() => reussite?.focus());
		if (compte) void envoyerReussite();
	}

	function poster(corps: { partie: Partie; chemin: Case[]; renvoi?: true }): Promise<Response> {
		return fetch('/api/games/peages', {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(corps),
			signal: AbortSignal.timeout(DELAI_ENVOI_MS)
		});
	}

	/** Chemin faux : une réponse de plus pour les révisions, l'élève continue sans attendre */
	function envoyerFausse() {
		const corps = $state.snapshot({ partie, chemin });
		dernierEnvoi = dernierEnvoi
			.then(() => poster(corps))
			.then((reponse) => {
				if (reponse.status === 409) onperime?.();
				else if (!reponse.ok) logger.warn(`Grille fausse non enregistrée (${reponse.status})`);
			})
			.catch((e: unknown) => logger.warn('Grille fausse non enregistrée :', e));
	}

	/**
	 * `renvoi` : le serveur a déjà enregistré la réponse, seule la gidouille est redemandée.
	 * Sans réponse du serveur (coupure, délai dépassé), on ne sait pas : tout repart. Une réponse
	 * juste comptée deux fois le même jour ne change pas un acquis ; une réponse perdue, si.
	 */
	async function envoyerReussite(renvoi = false) {
		envoi = { etat: 'en-cours' };
		const corps = $state.snapshot({ partie, chemin });
		try {
			await dernierEnvoi;
			const reponse = await poster(renvoi ? { ...corps, renvoi: true } : corps);
			if (reponse.status === 409) {
				envoi = { etat: 'aucun' };
				onperime?.();
				return;
			}
			if (!reponse.ok) {
				envoi = { etat: 'echec', reponseGardee: renvoi };
				return;
			}
			const data: unknown = await reponse.json();
			const recompense =
				typeof data === 'object' && data !== null && 'recompense' in data ? data.recompense : null;
			// La réussite est gardée même si la gidouille ne l'est pas (`echec` : renvoyer est sûr)
			onenregistre?.();
			envoi =
				recompense === 'versee' || recompense === 'deja_gagnee' || recompense === 'sans_ecole'
					? { etat: 'fait', recompense }
					: { etat: 'echec', reponseGardee: true };
		} catch {
			envoi = { etat: 'echec', reponseGardee: renvoi };
		}
	}
</script>

{#if grille === null}
	<p
		class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
	>
		Grille indisponible
	</p>
{:else}
	<div
		class="flex flex-col items-stretch gap-3 rounded-md border-2 p-2 {juste
			? 'border-success'
			: verdict
				? 'border-destructive'
				: 'border-transparent'}"
		role="group"
		aria-labelledby="{uid}-titre"
	>
		<p id="{uid}-titre" class="sr-only">
			{titre}. Trace le chemin qui transforme {ecrireNombre(grille.depart)} en {ecrireNombre(
				grille.cible
			)}, de la case en haut à gauche à la case en bas à droite.
		</p>
		<TraverserGrille
			{grille}
			{chemin}
			verdict={verdict === null ? null : verdict.juste}
			{faute}
			valeurs={apprentissage || juste ? calcul.map((p) => p.valeur) : null}
			{touchables}
			ontoucher={toucher}
		/>

		<div aria-live="polite" class="space-y-1 text-center text-sm">
			{#if juste}
				<p bind:this={reussite} tabindex="-1" class="font-medium text-foreground outline-none">
					Tu sors avec {ecrireNombre(grille.cible)} : le compte est bon.
				</p>
				{#if envoi.etat === 'en-cours'}
					<p class="text-muted-foreground">Mère Ubu vérifie le compte…</p>
				{:else if envoi.etat === 'fait' && envoi.recompense === 'versee'}
					<p class="text-foreground">+1 gidouille : ta première grille du jour.</p>
				{:else if envoi.etat === 'fait' && envoi.recompense === 'deja_gagnee'}
					<p class="text-muted-foreground">Ta gidouille du jour est déjà gagnée.</p>
				{:else if envoi.etat === 'fait' && envoi.recompense === 'sans_ecole'}
					<p class="text-muted-foreground">
						Les gidouilles se gagnent quand tu es inscrit dans une école.
					</p>
				{:else if envoi.etat === 'echec'}
					<p class="text-destructive">Gidouille non enregistrée, réessaie plus tard.</p>
					{@const { reponseGardee } = envoi}
					<Button variant="outline" size="sm" onclick={() => envoyerReussite(reponseGardee)}>
						Réessayer
					</Button>
				{/if}
			{:else if bloque !== null}
				<p class="text-destructive">
					La case « {ecrireCase(grille.cases[bloque.rang])} » bloque ton nombre : il vaut {ecrireNombre(
						bloque.valeur
					)}. Touche-la pour revenir en arrière.
				</p>
			{:else if verdict?.message}
				<p class="text-destructive">{verdict.message}</p>
			{:else}
				<p class="text-muted-foreground">{etat}</p>
			{/if}
		</div>

		{#if !juste}
			<div class="flex flex-wrap items-center justify-center gap-3">
				<Button variant="outline" disabled={chemin.length === 0} onclick={toutEffacer}>
					Tout effacer
				</Button>
				<Button disabled={!arrive || bloque !== null} onclick={verifier}>Vérifier</Button>
			</div>
		{/if}
	</div>
{/if}
