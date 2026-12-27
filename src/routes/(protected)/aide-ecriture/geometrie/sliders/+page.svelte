<script lang="ts">
	import { resolve } from '$app/paths';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
</script>

<svelte:head>
	<title>Geometry Demo — Sliders</title>
</svelte:head>

<div class="container mx-auto max-w-4xl space-y-6 p-4">
	<div>
		<BackLink href="/aide-ecriture/geometrie" label="Retour à la géométrie" />
		<h1 class="mt-2 text-2xl font-bold">Sliders interactifs</h1>
		<p class="text-muted-foreground">
			Les sliders permettent de contrôler dynamiquement les paramètres géométriques (rayon, angle,
			rapport). Chaque figure a sa page dédiée.
		</p>
	</div>

	<div class="grid grid-cols-1 gap-4 md:grid-cols-2">
		<a
			href={resolve('aide-ecriture/geometrie/sliders/limacon')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Limaçon de Pascal</h2>
			<p class="text-sm text-muted-foreground">
				6 constructions explorées : homothétie, double homothétie, conchoïde, implicite, pôle hors
				cercle, cas particuliers.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/epicycloide')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Rotation autour d'un point mobile</h2>
			<p class="text-sm text-muted-foreground">
				B tourne autour de A, qui parcourt un cercle : B décrit un cercle.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/conchoide')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Conchoïde de Nicomède</h2>
			<p class="text-sm text-muted-foreground">
				Deux branches via intersection droite/cercle. Boucle intérieure.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/spirographe')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Spirographe</h2>
			<p class="text-sm text-muted-foreground">
				Milieu de deux points liés par rotation. Pentagone, hexagone, étoile.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/rosace')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Rosace dynamique</h2>
			<p class="text-sm text-muted-foreground">Intersection de deux cercles avec rayon variable.</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/cercle')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Cercle dynamique</h2>
			<p class="text-sm text-muted-foreground">Rayon variable avec carré inscrit.</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/homothetie')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Homothétie variable</h2>
			<p class="text-sm text-muted-foreground">
				Rapport k contrôlant la position relative. Locus avec k négatif.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/similitude')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Similitude (rotation + homothétie)</h2>
			<p class="text-sm text-muted-foreground">
				Deux sliders : angle et rapport. Spirales et rosaces combinées.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/koch')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Flocon de Von Koch</h2>
			<p class="text-sm text-muted-foreground">
				Le curseur montre chaque étape, de 0 à 4 (768 sommets à l'étape 4).
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/integrale')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Intégrale dynamique</h2>
			<p class="text-sm text-muted-foreground">
				Aire signée sous une courbe avec bornes mobiles. Sous-régions teintées selon le signe de f.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/aire')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Aire géométrique vs intégrale</h2>
			<p class="text-sm text-muted-foreground">
				Différence visuelle entre l'aire géométrique (toujours positive) et l'intégrale signée sur
				la même courbe.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/aire-entre')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Aire entre deux courbes</h2>
			<p class="text-sm text-muted-foreground">
				Aire géométrique entre y = sin(x) et y = cos(x) sur un intervalle réactif. Cas pédagogique
				classique de Terminale.
			</p>
		</a>
		<a
			href={resolve('aide-ecriture/geometrie/sliders/integrale-improper')}
			class="rounded-lg border p-4 hover:bg-muted"
		>
			<h2 class="font-bold">Intégrales généralisées (bornes infinies)</h2>
			<p class="text-sm text-muted-foreground">
				Bornes <code>+inf</code> / <code>-inf</code> dans integrale, aire, aire_entre. 8 cas pédagogiques
				: exp, gaussienne, Cauchy, divergent, oscillant.
			</p>
		</a>
	</div>
</div>
