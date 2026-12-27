<script lang="ts">
	import { page } from '$app/state';
	import { studentExerciseReturnHref } from '#lib/navigation/return-links.ts';
	import StudentExerciseScreen from '#lib/components/student/exercises/StudentExerciseScreen.svelte';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<StudentExerciseScreen {data} backHref={studentExerciseReturnHref(page.url.searchParams)} />
