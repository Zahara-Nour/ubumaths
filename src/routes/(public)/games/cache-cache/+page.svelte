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
	title="Cache-cache : jeu de devinette sur les nombres, les figures et les courbes | Chiphre"
	description="Trouve la carte cachée parmi 24 en posant des questions : pair ? plus grande que 1 ? un angle droit ? un axe de symétrie ? Un jeu de logique du CM2 à la 2de."
/>

<div class="container mx-auto max-w-3xl space-y-6 px-4 py-8">
	<header class="space-y-2">
		<BackLink href="/games" label="Retour aux jeux" />
		<h1 class="text-3xl font-bold">Cache-cache</h1>
		<p class="text-muted-foreground">
			À Patatovie, une carte se cache parmi 24 : un nombre, une fraction, une figure ou une courbe.
			Pose tes questions, passe à la trappe les cartes éliminées, et trouve-la avant que ton
			adversaire ne trouve la tienne.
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
				<li>Chacun a sa carte cachée, une carte de la grille, que l'autre doit trouver.</li>
				<li>À ton tour, pose une question de la liste ; ton adversaire répond oui ou non.</li>
				<li>
					Passe à la trappe (touche-les) les cartes qui ne peuvent plus être sa carte cachée. Touche
					à nouveau une carte pour l'en sortir.
				</li>
				<li>
					Quand tu penses l'avoir trouvée, devine-la : « Est-ce … ? ». Si tu te trompes, tu perds.
				</li>
				<li>
					Réponds juste aux questions de ton adversaire : une réponse fausse lui fait rejouer.
				</li>
			</ul>
		{/if}
	</header>

	<DuelList enabled={player?.role === 'student' && player.hasSchool} />

	<PolonaisMasque {player}>
		{#snippet challenge(pack)}
			<DuelChallenge {player} {pack} />
		{/snippet}
	</PolonaisMasque>
</div>
