<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import DslDemo from '../../DslDemo.svelte';

	const dsl = `f = courbe("y = x^3 - x", couleur="bleu")
a = slider(min=-2, max=2, valeur=-1.5, pas=0.05)
b = slider(min=-2, max=2, valeur=1.5, pas=0.05)
A = integrale(f, a, b, couleur="violet", opacite_fond=0.35)
mtexte(2.5, 2.5, "\\int_a^b (x^3 - x)\\, dx = {A:.3f}")`;
</script>

<svelte:head>
	<title>Intégrale dynamique — Sliders</title>
</svelte:head>

<div class="container mx-auto max-w-6xl space-y-6 p-4">
	<div>
		<BackLink href="/aide-ecriture/geometrie/sliders" label="Retour aux sliders" />
		<h1 class="mt-2 text-2xl font-bold">Intégrale dynamique</h1>
		<p class="text-muted-foreground">
			Les sliders contrôlent les bornes a et b. La zone violette représente l'intégrale &int;<sub
				>a</sub
			><sup>b</sup> (x<sup>3</sup> &minus; x) dx. Les régions où f est négative apparaissent en teinte
			plus claire pour distinguer le signe algébrique. Quand a &gt; b, la valeur de l'intégrale change
			de signe.
		</p>
	</div>

	<DslDemo {dsl} width={500} height={400} />
</div>
