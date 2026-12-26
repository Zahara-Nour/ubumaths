<!--
	`/moyennes` : le simulateur de moyennes, pour les élèves, sans compte (phase 0 validée le
	2026-12-11, journal `docs/archive/wip/simulateur-moyennes-progress.md`).
-->
<script lang="ts">
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import AverageSimulator from '#lib/components/averages/AverageSimulator.svelte';
</script>

<SeoHead
	title="Simulateur de moyennes : sur 20, total des points, coefficients | Chiphre"
	description="Calcule ta moyenne de trois façons (notes ramenées sur 20, avec coefficients, total des points), vois l'effet d'une nouvelle note et la note qu'il te faut pour gagner un point."
/>

<div class="mx-auto flex w-full max-w-5xl flex-col gap-6 px-4 py-6">
	<div>
		<h1 class="text-2xl font-bold text-foreground">Simulateur de moyennes</h1>
		<p class="text-muted-foreground">
			Il y a plusieurs façons de calculer une moyenne, et elles ne donnent pas le même résultat.
			Tape tes notes, compare, puis regarde ce que changerait ta prochaine note.
		</p>
	</div>
	<AverageSimulator />
</div>
