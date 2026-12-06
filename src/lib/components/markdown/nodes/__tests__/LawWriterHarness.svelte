<!-- Banc de test : une loi dessinée dans l'Atelier, qui fournit « Écrire » (L1g, Q-G-2) -->
<script lang="ts">
	import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
	import { provideLawWriter } from '../../law-writer';
	import StatChart from '../StatChart.svelte';

	let {
		scene,
		written,
		sameLaw = true
	}: { scene: StatChartScene; written: string[]; sameLaw?: boolean } = $props();

	provideLawWriter({ canWrite: () => sameLaw, write: (line) => written.push(line) });
</script>

<StatChart {scene} />
