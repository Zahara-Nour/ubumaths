<script lang="ts">
	import StudentWorksheetScreen from '#lib/components/student/worksheets/StudentWorksheetScreen.svelte';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<StudentWorksheetScreen {data} />
