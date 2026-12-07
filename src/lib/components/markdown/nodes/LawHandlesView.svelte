<!--
	LawHandlesView — le dessin d'une loi et les poignées de son aire
	===============================================================

	Chantier lois-post-bac, L1g (phase 0 : `docs/wip/lois-post-bac-phase0-lot1.md`
	§ 6g, validée le 2026-12-06). La loi seule (F repliée) ; avec F à côté,
	`LawCdfPair` fait de même à côté du curseur. Le dessin seul change (Q-G-1) :
	la ligne tapée reste telle quelle.

	@module components/markdown/nodes/LawHandlesView
-->
<script lang="ts">
	import type { LawHandles } from '#lib/ubumark/utils/law-handles.ts';
	import type { BarScene, DensityScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
	import { handleStateFor } from '../law-handle-state.svelte';
	import LawHandlesControls from './LawHandlesControls.svelte';
	import StatChart from './StatChart.svelte';

	interface Props {
		lawChart: DensityScene | BarScene;
		handles: LawHandles;
	}

	let { lawChart, handles }: Props = $props();

	// Une autre loi (une autre ligne) : le parent refait le composant (`{#key}`)
	// svelte-ignore state_referenced_locally
	const handleState = handleStateFor(handles);
</script>

<StatChart
	scene={handleState.shown(lawChart)}
	handles={{
		marks: handleState.marks,
		focused: handleState.focused,
		grab: (role, x) => handleState.grab(role, x)
	}}
/>
<LawHandlesControls {handleState} />
