<script lang="ts">
	import PolonaisMasque from '#lib/components/game/polonais-masque/PolonaisMasque.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';

	let showRules = $state(false);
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

	<PolonaisMasque />
</div>
