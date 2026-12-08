<!--
	Dashboard Main Page Component
	==============================

	This is the ROLE-BASED ROUTING COMPONENT for the dashboard.
	It receives the user's profile (with role) and renders the appropriate
	dashboard view based on their role.

	ROLE-BASED DASHBOARD PATTERN:
	------------------------------
	This component acts as a "router" that selects which dashboard to show:

	┌─────────────────────────────────────────────┐
	│         User accesses /dashboard           │
	└─────────────────┬───────────────────────────┘
	                  │
	                  ▼
	┌─────────────────────────────────────────────┐
	│   +layout.server.ts (authenticates user,    │
	│        fetches profile with role)           │
	└─────────────────┬───────────────────────────┘
	                  │
	                  ▼
	┌─────────────────────────────────────────────┐
	│   +page.svelte (THIS FILE - checks role)    │
	└─────────────────┬───────────────────────────┘
	                  │
	        ┌─────────┼─────────┐
	        ▼         ▼         ▼
	    Student   Teacher    Admin
	   Dashboard Dashboard Dashboard

	THREE ROLE TYPES:
	-----------------
	1. STUDENT ROLE
	   - View their own progress and assignments
	   - See classes they're enrolled in
	   - Track mastery levels and points
	   → Renders: StudentDashboard.svelte

	2. TEACHER ROLE
	   - Manage classes and students
	   - Create and review assignments
	   - View student progress across classes
	   → Renders: TeacherDashboard.svelte

	3. ADMIN ROLE
	   - Full system access
	   - User management
	   - Platform settings and analytics
	   → Renders: AdminDashboard.svelte

	ERROR HANDLING:
	---------------
	If profile.role contains an unexpected value (not student/teacher/admin),
	we show an error message asking the user to contact an administrator.
	This should never happen in production if database constraints are correct.

	DATA FLOW:
	----------
	- data.profile comes from +page.server.ts
	- data.profile.role determines which component to render
	- We pass the entire {data} object to each dashboard component
	- Each dashboard can access data.profile for user info
-->

<script lang="ts">
	import type { PageData } from './$types';
	// Import all three role-specific dashboard components
	import StudentDashboard from './StudentDashboard.svelte';
	import TeacherDashboard from './TeacherDashboard.svelte';
	import AdminDashboard from './AdminDashboard.svelte';
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { replaceState } from '$app/navigation';
	import { toaster } from '#lib/stores/toaster.svelte.ts';

	// Même nom que `WELCOME_PARAM` de `#lib/server/confirmation-welcome.ts` (module serveur)
	const WELCOME_PARAM = 'bienvenue';

	// Receive data from +page.server.ts
	// data.profile contains: { id, email, full_name, role, created_at, updated_at }
	let { data }: { data: PageData } = $props();

	// Arrivée par le lien du courriel de confirmation : bienvenue montrée une fois, puis le
	// paramètre quitte l'adresse (un rechargement ne la remontre pas).
	onMount(() => {
		if (!data.welcome) return;
		toaster.success(data.welcome);
		const clean = new URL(page.url.href);
		clean.searchParams.delete(WELCOME_PARAM);
		replaceState(clean, page.state);
	});
</script>

<!-- Set page title for browser tab -->
<svelte:head>
	<title>Dashboard - Chiphre</title>
</svelte:head>

<!--
	ROLE-BASED RENDERING:
	This if/else block acts as a "switch" statement for roles.
	Only ONE of these components will render based on data.profile.role.
-->

<!-- STUDENT DASHBOARD -->
{#if data.profile.role === 'student'}
	<!-- Student sees: assignments, progress, classes, mastery level -->
	<h1 class="sr-only">Tableau de bord</h1>
	<StudentDashboard {data} />

	<!-- TEACHER DASHBOARD -->
{:else if data.profile.role === 'teacher'}
	<!-- Teacher sees: their classes, students, assignments, quick actions -->
	<h1 class="sr-only">Tableau de bord</h1>
	<TeacherDashboard {data} />

	<!-- ADMIN DASHBOARD -->
{:else if data.profile.role === 'admin'}
	<!-- Admin sees: system stats, user management, platform settings -->
	<AdminDashboard {data} />

	<!-- ERROR STATE: Unknown role -->
{:else}
	<!-- This should never happen if database constraints are correct -->
	<!-- If it does, it indicates a data integrity issue -->
	<div class="bg-error-100-900 border-error-200-800 rounded-lg border p-6">
		<h1 class="sr-only">Tableau de bord</h1>
		<h2 class="text-error-900-50 text-lg font-semibold">Unknown Role</h2>
		<p class="text-error-700-300 mt-2">
			Your account has an unrecognized role:
			<code class="bg-error-200-800 rounded px-2 py-1 font-mono">{data.profile.role}</code>
		</p>
		<p class="text-error-600-400 mt-2 text-sm">Please contact an administrator.</p>
	</div>
{/if}
