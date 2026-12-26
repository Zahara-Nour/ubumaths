<!--
	Grille de régularité (chantier `regularite`, P5) : élève × semaine depuis
	la rentrée. Charge la grille de la classe ; le tableau (paliers, vacances,
	clavier) est dans `RegularityTable`.
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Skeleton } from '#lib/components/ui/skeleton/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import RegularityTable from './RegularityTable.svelte';
	import { sortByProjection, type ProjectionNumbers } from './projection-names.ts';

	// Types

	type Tier = 0 | 1 | 2 | 3;

	interface RegularityWeek {
		start: string;
		holiday: boolean;
	}
	interface RegularityStudent {
		id: string;
		display_name: string;
		tiers: Tier[];
	}
	interface RegularityGrid {
		weeks: RegularityWeek[];
		students: RegularityStudent[];
	}

	interface Props {
		classId: string;
		anonymized?: boolean;
		/** Numéros du mode projection, communs à la page (V298) */
		projectionNumbers?: ProjectionNumbers;
		refreshNonce?: number;
	}

	// Variables

	let { classId, anonymized = false, projectionNumbers, refreshNonce = 0 }: Props = $props();

	let data = $state<RegularityGrid | null>(null);
	// En projection, lignes rangées par numéro : l'ordre alphabétique trahirait qui est qui
	const rows = $derived(
		anonymized
			? sortByProjection(data?.students ?? [], (s) => s.id, projectionNumbers)
			: (data?.students ?? [])
	);
	let loading = $state(false);
	let error = $state<string | null>(null);
	/** Jeton de la dernière requête : une réponse périmée ne remplace pas la plus récente */
	let requestSeq = 0;

	// Functions

	async function load(forClass: string, keepGrid: boolean) {
		const seq = ++requestSeq;
		loading = true;
		error = null;
		if (!keepGrid) data = null;
		try {
			const res = await fetch(`/api/teacher/classes/${forClass}/analytics/regularity`);
			if (seq !== requestSeq) return;
			if (!res.ok) {
				const body = await res.json().catch(() => ({}));
				if (seq === requestSeq) error = body.error ?? `Erreur ${res.status}`;
				return;
			}
			const grid = (await res.json()) as RegularityGrid;
			if (seq === requestSeq) data = grid;
		} catch (e) {
			if (seq === requestSeq) error = e instanceof Error ? e.message : 'Erreur réseau';
		} finally {
			if (seq === requestSeq) loading = false;
		}
	}

	// Changement de classe : la grille de l'ancienne classe disparaît ;
	// simple actualisation : elle reste affichée pendant le chargement.
	let loadedClass: string | null = null;
	$effect(() => {
		void refreshNonce;
		const forClass = classId;
		const keepGrid = loadedClass === forClass;
		loadedClass = forClass;
		void load(forClass, keepGrid);
	});
</script>

<Card.Root>
	<Card.Header>
		<Card.Title>Régularité</Card.Title>
		<Card.Description>
			Jours actifs par semaine depuis la rentrée. Un jour est actif quand le {lore.entities.student}
			donne au moins 5 réponses en travail autonome ; les contrôles ne comptent pas.
		</Card.Description>
	</Card.Header>

	<Card.Content>
		{#if loading && !data}
			<Skeleton class="h-40 w-full" />
		{:else if error}
			<p class="text-sm text-destructive" role="alert">
				⚠ La régularité n'a pas pu être chargée : {error}
			</p>
		{:else if !data || data.students.length === 0}
			<p class="py-8 text-center text-sm text-muted-foreground">
				Aucun {lore.entities.student} dans ce {lore.entities.class}.
			</p>
		{:else}
			<!-- Remonté quand l'ordre des lignes change (nouveau tirage) : la case choisie,
				 retenue par numéro de ligne, désignerait sinon un autre élève -->
			{#key rows.map((s) => s.id).join()}
				<RegularityTable weeks={data.weeks} students={rows} {anonymized} {projectionNumbers} />
			{/key}
		{/if}
	</Card.Content>
</Card.Root>
