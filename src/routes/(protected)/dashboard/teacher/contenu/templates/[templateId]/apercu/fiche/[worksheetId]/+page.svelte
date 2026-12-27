<script lang="ts">
	import StudentWorksheetScreen from '#lib/components/student/worksheets/StudentWorksheetScreen.svelte';
	import { templatePreviewHref } from '#lib/navigation/return-links.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

{#key data.worksheet.worksheet_id}
	<StudentWorksheetScreen {data} previewBackHref={templatePreviewHref(data.templateId)} />
{/key}
