<!--
	`/calculatrice` : la calculatrice publique, pour les devoirs à la maison (décision 5 du
	chantier calculatrice), ouverte par David après essai (Q2, Q9 : elle a pris l'adresse de
	l'ancienne page du simulateur NumWorks).
-->
<script lang="ts">
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import Calculator from '#lib/components/calculator/Calculator.svelte';
</script>

<SeoHead
	title="Calculatrice en ligne pour le collège et le lycée | Chiphre"
	description="Calculatrice gratuite dans le navigateur : calculs exacts et approchés, fonctions et courbes, équations, suites, statistiques et probabilités, pour le collège et le lycée."
/>

<!-- Écran bas (téléphone couché) : la calculatrice prend tout l'écran, sous l'en-tête du site -->
<div
	class="flex h-[calc(100dvh-5rem)] min-h-[28rem] flex-col px-4 py-3 [@media(max-height:500px)]:h-dvh [@media(max-height:500px)]:min-h-0 [@media(max-height:500px)]:py-2"
>
	<h1 class="sr-only">Calculatrice</h1>
	<Calculator />
</div>
