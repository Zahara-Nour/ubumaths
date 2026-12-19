<!--
  Page « Blocs » (journal `blockly-playground`, étape 1) : programmer avec des blocs généraux
  (afficher, variables, conditions, boucles, texte, listes, tortue). Sans connexion, rien n'est
  envoyé au serveur ; les blocs sont exécutés par l'interpréteur de Chiphre (ADR 0039), jamais
  par du JavaScript.
-->
<script lang="ts">
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { resolve } from '$app/paths';
	import BlocsBacASable from '#lib/components/blockly/BlocsBacASable.svelte';
</script>

<SeoHead
	title="Blocs : programmer avec des blocs, voir le programme en Python | Chiphre"
	description="Assemble des blocs pour afficher, calculer, répéter, tester et faire des listes. Le programme s’exécute dans la page et se lit aussi en Python."
/>

<div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-6">
	<div>
		<h1 class="text-2xl font-bold text-foreground">Blocs</h1>
		<p class="text-muted-foreground">
			Assemble des blocs pour écrire un programme, puis clique sur « Lancer ». Ton dernier programme
			reste sur cet appareil.
		</p>
	</div>
	<BlocsBacASable demander />
	<p class="text-sm text-muted-foreground">
		Essaie aussi
		<a href={resolve('tortue')} class="font-medium text-primary underline">La Tortue</a>
		et
		<a href={resolve('programmes-de-calcul')} class="font-medium text-primary underline"
			>Programmes de calcul</a
		>.
	</p>
</div>
