<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { onMount } from 'svelte';
	import { friendsManager } from '#lib/stores/friends.svelte.ts';
	import { presenceManager } from '#lib/stores/presence.svelte.ts';
	import FriendsList from '#lib/components/FriendsList.svelte';
	import FriendRequests from '#lib/components/FriendRequests.svelte';
	import AddFriend from '#lib/components/AddFriend.svelte';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Users, Bell, Plus } from '@lucide/svelte';

	let addFriendModalOpen = $state(false);

	let { data } = $props();

	// Badge counts for tabs
	const pendingIncomingCount = $derived(friendsManager.pendingIncoming.length);

	onMount(async () => {
		// Initialize friends manager
		if (data.user && data.supabase) {
			// La présence d'abord : loadFriendships() lance le suivi, qui ne démarre
			// pas tant que presenceManager n'est pas initialisé (écart V252).
			presenceManager.init(data.supabase, data.user.id);
			friendsManager.init(data.supabase, data.user.id);
			await friendsManager.loadFriendships();
		}
	});

	// Cleanup effect
	$effect(() => {
		return () => {
			presenceManager.stopPresenceTracking();
		};
	});
</script>

<div class="container mx-auto max-w-4xl p-6">
	<!-- Header -->
	<div class="mb-6">
		<div class="flex items-center gap-3">
			<h1 class="text-3xl font-bold">Amis</h1>
			<Button size="icon" class="size-10 rounded-full" onclick={() => (addFriendModalOpen = true)}>
				<Plus class="size-5" />
				<span class="sr-only">Ajouter un ami</span>
			</Button>
		</div>
		<p class="mt-1 text-muted-foreground">Gérez vos amis et restez connecté avec vos camarades</p>
	</div>

	<!-- Tabs -->
	<Tabs.Root value="friends" class="space-y-4">
		<Tabs.List class="grid w-full grid-cols-2">
			<Tabs.Trigger value="friends" class="flex items-center gap-2">
				<Users class="size-4" />
				Mes amis
				<span class="ml-1 text-xs text-muted-foreground">
					({friendsManager.friendships.length})
				</span>
			</Tabs.Trigger>

			<Tabs.Trigger value="requests" class="relative flex items-center gap-2">
				<Bell class="size-4" />
				Demandes
				{#if pendingIncomingCount > 0}
					<span
						class="ml-1 flex size-5 items-center justify-center rounded-full bg-red-500 text-xs text-white"
					>
						{pendingIncomingCount}
					</span>
				{/if}
			</Tabs.Trigger>
		</Tabs.List>

		<Tabs.Content value="friends">
			{#if friendsManager.loading}
				<div class="py-12 text-center">
					<p class="text-muted-foreground">Chargement...</p>
				</div>
			{:else}
				<FriendsList />
			{/if}
		</Tabs.Content>

		<Tabs.Content value="requests">
			{#if friendsManager.loading}
				<div class="py-12 text-center">
					<p class="text-muted-foreground">Chargement...</p>
				</div>
			{:else}
				<FriendRequests />
			{/if}
		</Tabs.Content>
	</Tabs.Root>

	<!-- Add Friend Modal -->
	<Dialog.Root bind:open={addFriendModalOpen}>
		<Dialog.Content class="max-h-[85vh] max-w-2xl overflow-y-auto">
			<Dialog.Header>
				<Dialog.Title>Ajouter un ami</Dialog.Title>
				<Dialog.Description>
					Ajoutez des camarades de {lore.entities.class} ou recherchez d'autres utilisateurs
				</Dialog.Description>
			</Dialog.Header>
			{#if addFriendModalOpen}
				<AddFriend />
			{/if}
		</Dialog.Content>
	</Dialog.Root>
</div>
