<script lang="ts">
	/**
	 * Evoland - Page principale du jeu
	 * Port du jeu Haxe original vers TypeScript/Svelte 5
	 */

	import EvolandGame from '#lib/games/evoland/components/EvolandGame.svelte';
	// Police Press Start 2P (pixel art) servie par Chiphre, plus par Google Fonts :
	// aucune adresse IP d'élève ne part chez Google (écart D49)
	import '@fontsource/press-start-2p/latin-400.css';
</script>

<svelte:head>
	<title>Evoland | Chiphre</title>
	<meta name="description" content="Evoland - Un jeu d'aventure rétro éducatif" />
</svelte:head>

<main class="evoland-page">
	<EvolandGame />
</main>

<style>
	.evoland-page {
		min-height: 100vh;
		display: flex;
		align-items: center;
		justify-content: center;
		background-color: #000;
	}

	/* Ensure the game canvas is focused and receives keyboard events */
	:global(.evoland-page:focus-within) {
		outline: none;
	}
</style>
