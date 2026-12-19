<script lang="ts">
	import { page } from '$app/state';
	import DuelChallenge from '#lib/components/game/polonais-masque/DuelChallenge.svelte';
	import DuelList from '#lib/components/game/polonais-masque/DuelList.svelte';
	import PolonaisMasque from '#lib/components/game/polonais-masque/PolonaisMasque.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { hasValidConsent } from '#lib/utils/consent.ts';

	let showRules = $state(false);

	/** Duel (lot 3c) : ce qu'il faut savoir du compte ; null pour un visiteur */
	const player = $derived(
		page.data.profile
			? {
					role: page.data.profile.role,
					hasSchool: Boolean(page.data.profile.school_id),
					canPlay: hasValidConsent(page.data.profile)
				}
			: null
	);
</script>

<SeoHead
	title="Le Polonais masqué : jeu de devinette sur les nombres | Chiphre"
	description="Démasque le nombre caché parmi 24 en posant des questions : pair, multiple de 3, chiffre des unités… Un jeu de logique sur les entiers, pour le CM2 et la 6e."
/>

<div class="container mx-auto max-w-3xl space-y-6 px-4 py-8">
	<header class="space-y-2">
		<BackLink href="/games" label="Retour aux jeux" />
		<h1 class="text-3xl font-bold">Le Polonais masqué</h1>
		<p class="text-muted-foreground">
			À Patatovie, on range les nombres par familles. Un Polonais s'est glissé parmi 24 nombres.
			Démasque-le avant que ton adversaire ne démasque le tien.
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
				<li>Chacun a son Polonais, un nombre de la grille, que l'autre doit trouver.</li>
				<li>À ton tour, pose une question de la liste ; ton adversaire répond oui ou non.</li>
				<li>
					Passe à la trappe (touche-les) les nombres qui ne peuvent plus être le Polonais. Touche à
					nouveau un nombre pour l'en sortir.
				</li>
				<li>
					Quand tu penses l'avoir trouvé, démasque le Polonais : « Est-ce … ? ». Si tu te trompes,
					tu perds.
				</li>
				<li>
					Réponds juste aux questions de ton adversaire : une réponse fausse lui fait rejouer.
				</li>
			</ul>
		{/if}
	</header>

	<DuelList enabled={player?.role === 'student' && player.hasSchool} />

	<PolonaisMasque>
		{#snippet challenge(pack)}
			<DuelChallenge {player} {pack} />
		{/snippet}
	</PolonaisMasque>
</div>
