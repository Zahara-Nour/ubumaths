<!--
	ComptesPartie.svelte
	====================

	Une partie des Comptes de Mère Ubu (chantier `comptes-mere-ubu`, étape 3) : la grille du
	bloc ```rayer (`RayerGrille`), tirée de la partie (registre, graine, date).

	- L'élève touche un nombre pour le rayer, le retouche pour le remettre ; « Vérifier » juge
	  la grille dans le navigateur (même juge que le bloc : message et totaux faux en rouge).
	- Juste : la grille se fige, cadre vert. Si `envoyer` (élève avec consentement), la réussite
	  part au serveur (`POST /api/games/comptes`), qui la rejuge avant de verser la gidouille
	  du jour.
	- Faux : rien de perdu ; retoucher une case efface le rouge. Si `envoyer`, la grille part aussi
	  au serveur, sans rien changer à l'écran : elle compte comme une réponse (ADR 0060). Une même
	  grille fausse, revérifiée sans rien toucher, ne part qu'une fois.

	Le parent change de partie par un `{#key}` : l'état repart de zéro.

	@module components/game/comptes/ComptesPartie
-->
<script lang="ts">
	import { tick } from 'svelte';
	import RayerGrille from '#lib/components/markdown/nodes/RayerGrille.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { grilleDe, jugerComptes, type Partie } from '#lib/games/comptes/comptes.ts';
	import type { Case } from '#lib/ubumark/types/rayer.ts';
	import { createLogger } from '#lib/utils/logger.ts';
	import type { VerdictRayer } from '#lib/ubumark/utils/rayer-answer.ts';

	// =========================================================================
	// Types
	// =========================================================================

	interface Props {
		partie: Partie;
		/** Nom de la grille, lu par les lecteurs d'écran */
		titre: string;
		/** Élève avec consentement : la grille validée part au serveur */
		envoyer: boolean;
		/** Grille juste dans le navigateur (avancement de la campagne) */
		onreussite?: () => void;
		/** Réussite enregistrée par le serveur (Compte du jour gardé) */
		onenregistre?: () => void;
		/** Le Compte rendu était celui d'hier (409) : la page l'annonce et charge celui du jour */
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

	const logger = createLogger('ComptesPartie');

	/** Au-delà, un envoi est abandonné : il ne retient pas les suivants */
	const DELAI_ENVOI_MS = 15_000;

	let { partie, titre, envoyer, onreussite, onenregistre, onperime }: Props = $props();

	// =========================================================================
	// Variables
	// =========================================================================

	let grille = $derived(grilleDe(partie));
	const uid = $props.id();

	let rayees = $state<Case[]>([]);
	let verdict = $state<VerdictRayer | null>(null);
	let envoi = $state<Envoi>({ etat: 'aucun' });
	/** Les envois partent l'un après l'autre : la révision garde l'ordre des réponses */
	let dernierEnvoi: Promise<unknown> = Promise.resolve();
	let reussite = $state<HTMLParagraphElement>();

	let juste = $derived(verdict?.juste === true);
	let etat = $derived(
		rayees.length === 0
			? 'Touche un nombre pour le rayer.'
			: `${rayees.length} case${rayees.length > 1 ? 's rayées' : ' rayée'}.`
	);

	// =========================================================================
	// Fonctions
	// =========================================================================

	function toucher(c: Case) {
		const deja = rayees.some((r) => r.ligne === c.ligne && r.col === c.col);
		rayees = deja ? rayees.filter((r) => r.ligne !== c.ligne || r.col !== c.col) : [...rayees, c];
		verdict = null;
	}

	function toutRemettre() {
		rayees = [];
		verdict = null;
	}

	function verifier() {
		// Un verdict affiché : la même grille, déjà jugée
		if (grille === null || rayees.length === 0 || verdict !== null) return;
		verdict = jugerComptes(grille, rayees);
		if (!verdict.juste) {
			if (envoyer) envoyerFausse();
			return;
		}
		onreussite?.();
		// « Vérifier » disparaît : le focus passe au message, juste avant « Registre suivant »
		void tick().then(() => reussite?.focus());
		if (envoyer) void envoyerReussite();
	}

	function poster(corps: { partie: Partie; rayees: Case[]; renvoi?: true }): Promise<Response> {
		return fetch('/api/games/comptes', {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(corps),
			signal: AbortSignal.timeout(DELAI_ENVOI_MS)
		});
	}

	/** Grille fausse : une réponse de plus pour les révisions, l'élève continue sans attendre */
	function envoyerFausse() {
		const corps = $state.snapshot({ partie, rayees });
		dernierEnvoi = dernierEnvoi
			.then(() => poster(corps))
			.then((reponse) => {
				if (!reponse.ok) logger.warn(`Grille fausse non enregistrée (${reponse.status})`);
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
		const corps = $state.snapshot({ partie, rayees });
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
			{titre}. Raye des nombres pour que chaque ligne et chaque colonne donne son total : le total
			d’une ligne est à sa droite, celui d’une colonne en dessous.
		</p>
		<RayerGrille
			echelle={grille.echelle}
			valeurs={grille.valeurs}
			totauxLignes={grille.totauxLignes}
			totauxColonnes={grille.totauxColonnes}
			{rayees}
			verdict={verdict === null ? null : verdict.juste}
			lignesFausses={verdict?.lignesFausses ?? []}
			colonnesFausses={verdict?.colonnesFausses ?? []}
			ontoucher={toucher}
			verrouille={juste}
		/>

		<div aria-live="polite" class="space-y-1 text-center text-sm">
			{#if juste}
				<p bind:this={reussite} tabindex="-1" class="font-medium text-foreground outline-none">
					Les comptes tombent juste.
				</p>
				<p class="text-muted-foreground italic">
					« Voilà enfin des registres présentables, mon ami. » — Mère Ubu
				</p>
				{#if envoi.etat === 'en-cours'}
					<p class="text-muted-foreground">Mère Ubu vérifie les comptes…</p>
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
			{:else if verdict?.message}
				<p class="text-destructive">{verdict.message}</p>
			{:else}
				<p class="text-muted-foreground">{etat}</p>
			{/if}
		</div>

		{#if !juste}
			<div class="flex flex-wrap items-center justify-center gap-3">
				<Button variant="outline" disabled={rayees.length === 0} onclick={toutRemettre}>
					Tout remettre
				</Button>
				<Button disabled={rayees.length === 0} onclick={verifier}>Vérifier</Button>
			</div>
		{/if}
	</div>
{/if}
