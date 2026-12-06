<!-- Banc de test : une loi dessinée sous un rendu qui coupe le curseur (énoncé de question, Q-F-1) -->
<script lang="ts">
	import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
	import { provideLawCursorOff } from '../../law-cursor';
	import StatChart from '../StatChart.svelte';

	let { scene }: { scene: StatChartScene } = $props();

	provideLawCursorOff();
</script>

<StatChart {scene} />
