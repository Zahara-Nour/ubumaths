<script lang="ts">
	import { notificationStore } from '#lib/stores/notifications.svelte.ts';
	import {
		NOTIFICATION_TYPE_ICONS,
		NOTIFICATION_PRIORITY_COLORS,
		formatCreatorName,
		getRelativeTime,
		type NotificationWithDetails
	} from '#lib/types/notification.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { X, ChevronLeft, ChevronRight } from '@lucide/svelte';
	import { gotoNotification } from '#lib/navigation/goto-notification.ts';

	// Show max 5 notifications in carousel
	const MAX_NOTIFICATIONS = 5;

	let currentIndex = $state(0);

	// Get notifications to display
	const notifications = $derived(notificationStore.getTopNotifications(MAX_NOTIFICATIONS));
	const hasNotifications = $derived(notifications.length > 0);
	const currentNotification = $derived(notifications[currentIndex] || null);
	const showCarousel = $derived(notifications.length > 1);

	// Navigation handlers
	function handlePrev() {
		currentIndex = (currentIndex - 1 + notifications.length) % notifications.length;
	}

	function handleNext() {
		currentIndex = (currentIndex + 1) % notifications.length;
	}

	// Mark as read and close (optimistic UI - no await needed)
	function handleDismiss() {
		if (!currentNotification) return;

		notificationStore.markAsRead(currentNotification.id);

		// Reset index if we dismissed the last notification
		if (currentIndex >= notifications.length) {
			currentIndex = Math.max(0, notifications.length - 1);
		}
	}

	// Handle action button click (optimistic UI - no await needed)
	function handleAction() {
		if (!currentNotification?.action_url) return;

		// Capture values before state changes
		const notificationId = currentNotification.id;
		const actionUrl = currentNotification.action_url;

		// Mark as read (optimistic, fire-and-forget)
		notificationStore.markAsRead(notificationId);

		// Navigate to action URL (lien périmé : chargement complet, cf. gotoNotification)
		gotoNotification(actionUrl);
	}

	// Get priority colors
	function getPriorityColors(notification: NotificationWithDetails) {
		return NOTIFICATION_PRIORITY_COLORS[notification.priority];
	}

	// Get type icon
	function getTypeIcon(notification: NotificationWithDetails) {
		return NOTIFICATION_TYPE_ICONS[notification.type];
	}

	// Reset index when notifications change
	$effect(() => {
		if (currentIndex >= notifications.length && notifications.length > 0) {
			currentIndex = 0;
		}
	});
</script>

{#if hasNotifications && currentNotification}
	<div
		data-hors-capture
		class="sticky top-0 z-50 border-b {getPriorityColors(currentNotification)
			.border} {getPriorityColors(currentNotification).bg} shadow-sm"
	>
		<!-- Téléphone : texte et croix en haut, flèches et lien dessous. Dès md : tout sur une ligne. -->
		<div
			class="container mx-auto flex flex-wrap items-center justify-between gap-x-4 gap-y-2 px-4 py-3 md:flex-nowrap"
		>
			<!-- Left: Icon + Content (au téléphone, laisse la place de la croix : 2rem + 1rem d'écart) -->
			<div class="flex min-w-0 flex-1 basis-[calc(100%-3rem)] items-center gap-3 md:basis-0">
				<!-- Type Icon -->
				<span class="text-2xl" aria-hidden="true">
					{getTypeIcon(currentNotification)}
				</span>

				<!-- Content -->
				<div class="min-w-0 flex-1 wrap-anywhere">
					<div class="flex items-baseline gap-2">
						<!-- Creator name -->
						<span class="text-sm font-medium {getPriorityColors(currentNotification).text}">
							{formatCreatorName(currentNotification)}
						</span>

						<!-- Time -->
						<span class="text-xs opacity-60">
							{getRelativeTime(currentNotification.created_at)}
						</span>
					</div>

					<!-- Title -->
					<p class="font-semibold {getPriorityColors(currentNotification).text}">
						{currentNotification.title}
					</p>
				</div>
			</div>

			<!-- Center: Carousel Navigation (if multiple notifications) -->
			{#if showCarousel}
				<div class="order-2 flex items-center gap-2 md:order-none">
					<Button
						variant="ghost"
						size="icon"
						class="h-8 w-8"
						onclick={handlePrev}
						aria-label="Notification précédente"
					>
						<ChevronLeft class="h-4 w-4" />
					</Button>

					<span class="text-sm font-medium {getPriorityColors(currentNotification).text}">
						{currentIndex + 1}/{notifications.length}
					</span>

					<Button
						variant="ghost"
						size="icon"
						class="h-8 w-8"
						onclick={handleNext}
						aria-label="Notification suivante"
					>
						<ChevronRight class="h-4 w-4" />
					</Button>
				</div>
			{/if}

			<!-- Right: Action Buttons (au téléphone, chaque bouton se place seul dans la rangée) -->
			<div class="contents md:flex md:items-center md:gap-2">
				<!-- Action button (if available) -->
				{#if currentNotification.action_label && currentNotification.action_url}
					<Button
						variant="outline"
						size="sm"
						class="order-3 ml-auto md:order-none md:ml-0"
						onclick={handleAction}
					>
						{currentNotification.action_label}
					</Button>
				{/if}

				<!-- Mark as read button : pas au téléphone, la croix fait la même chose (V384) -->
				<Button variant="ghost" size="sm" class="hidden md:inline-flex" onclick={handleDismiss}>
					Marquer comme lue
				</Button>

				<!-- Close button -->
				<Button
					variant="ghost"
					size="icon"
					class="order-1 h-8 w-8 md:order-none"
					onclick={handleDismiss}
					aria-label="Fermer"
				>
					<X class="h-4 w-4" />
				</Button>
			</div>
		</div>
	</div>
{/if}
