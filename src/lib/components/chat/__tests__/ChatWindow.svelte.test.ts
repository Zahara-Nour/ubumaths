/**
 * ChatWindow : quitter le chat ferme les canaux (écart L155).
 *
 * `chatStore.cleanup()` n'était jamais appelé : le canal `chat-<id>` restait
 * ouvert après le départ de la page (fuite de quota Realtime) et le store
 * restait initialisé.
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import ChatWindow from '../ChatWindow.svelte';

// ============================================================================
// MOCKS
// ============================================================================

const chatStore = vi.hoisted(() => ({
	conversations: [],
	activeConversationId: null,
	activeConversation: null,
	activeMessages: [],
	init: vi.fn(),
	loadConversations: vi.fn(),
	cleanup: vi.fn(() => Promise.resolve())
}));

vi.mock('#lib/stores/chat.svelte.ts', () => ({ chatStore }));

// Les sous-composants lisent la base : seul compte ici le cycle de vie de la fenêtre.
vi.mock('../ChatConversationList.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));
vi.mock('../ChatMessageList.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));
vi.mock('../ChatComposer.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));
vi.mock('../NewChatDialog.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));
vi.mock('../ReportMessageDialog.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));

// ============================================================================
// TESTS
// ============================================================================

describe('ChatWindow', () => {
	it('ferme les canaux du chat au démontage (L155)', async () => {
		const { unmount } = await render(ChatWindow, {
			userId: 'eleve-1',
			isTeacher: false,
			supabase: {} as SupabaseClient<Database>
		});
		expect(chatStore.init).toHaveBeenCalledOnce();

		await unmount();

		expect(chatStore.cleanup).toHaveBeenCalledOnce();
	});
});
