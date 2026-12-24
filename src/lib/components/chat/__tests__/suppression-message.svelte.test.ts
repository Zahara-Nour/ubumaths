/**
 * Écart V283 — le bouton « Supprimer le message » suit la règle de la route
 * ==========================================================================
 *
 * Le chat montrait « Supprimer le message » au prof sur tout message, celui de
 * l'admin ou d'un compte supprimé compris ; la route
 * `DELETE /api/moderation/messages/[id]` répondait 403.
 *
 * Phase 0 validée par David (2026-12-24) : le prof voit le bouton sur les messages
 * d'élèves et les siens, l'admin sur tous, l'élève sur aucun ; annuaire du personnel
 * illisible → le prof ne le voit que sur les siens.
 *
 * Chemin réel : `ChatWindow` avec le vrai `ChatMessageList`, store simulé.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { Message } from '#lib/stores/chat.svelte.ts';
import ChatWindow from '../ChatWindow.svelte';

// ============================================================================
// CONSTANTES
// ============================================================================

const PROF = 'zz-prof';
const ADMIN = 'zz-admin';
const ELEVE = 'zz-eleve';
const AUTRE_ELEVE = 'zz-autre-eleve';

// ============================================================================
// MOCKS
// ============================================================================

const chatStore = vi.hoisted(() => ({
	conversations: [
		{
			id: 'zz-conversation',
			name: 'Groupe fictif',
			is_group: true,
			class_id: null,
			last_message_preview: null,
			last_message_at: null,
			unread_count: 0,
			participant_count: 4,
			other_user_firstname: null,
			other_user_lastname: null,
			other_user_avatar_url: null
		}
	],
	activeConversationId: 'zz-conversation',
	activeConversation: { id: 'zz-conversation', is_group: true, name: 'zz', participant_count: 4 },
	activeMessages: [] as unknown[],
	isLoadingMessages: false,
	staffIds: null as ReadonlySet<string> | null,
	init: vi.fn(),
	loadConversations: vi.fn(),
	setActiveConversation: vi.fn(),
	loadStaffDirectory: vi.fn(() => Promise.resolve()),
	cleanup: vi.fn(() => Promise.resolve())
}));

vi.mock('#lib/stores/chat.svelte.ts', () => ({ chatStore }));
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
// FUNCTIONS
// ============================================================================

function message(senderId: string | null): Message {
	return {
		id: 'zz-message',
		conversation_id: 'zz-conversation',
		sender_id: senderId,
		content: {
			type: 'doc',
			content: [{ type: 'paragraph', content: [{ type: 'text', text: 'zz-texte' }] }]
		},
		plain_text: 'zz-texte',
		created_at: '2026-12-24T10:00:00.000Z',
		edited_at: null,
		deleted_at: null,
		is_flagged: false,
		flag_reason: null
	};
}

/** Lecture des restrictions de `ChatWindow` : aucune. */
function supabaseSansRestriction(): SupabaseClient<Database> {
	const requete = {
		select: () => requete,
		eq: () => requete,
		or: () => requete,
		maybeSingle: () => Promise.resolve({ data: null, error: null })
	};
	return { from: () => requete } as unknown as SupabaseClient<Database>;
}

type Role = 'student' | 'teacher' | 'admin';

const COMPTES: Record<Role, string> = { student: ELEVE, teacher: PROF, admin: ADMIN };

async function afficher(role: Role, auteur: string | null): Promise<void> {
	chatStore.activeMessages = [message(auteur)];
	await render(ChatWindow, {
		userId: COMPTES[role],
		isTeacher: role !== 'student',
		isAdmin: role === 'admin',
		supabase: supabaseSansRestriction()
	});
	await expect.element(page.getByText('zz-texte')).toBeInTheDocument();
}

/** Ouvre le menu du message. */
async function ouvrirMenu(): Promise<void> {
	await userEvent.click(page.getByRole('button', { name: 'Actions sur le message' }));
	await expect.element(page.getByRole('menu')).toBeVisible();
}

const boutonSupprimer = () => page.getByRole('menuitem', { name: 'Supprimer le message' });
const boutonSignaler = () => page.getByRole('menuitem', { name: 'Signaler' });

// ============================================================================
// TESTS
// ============================================================================

describe('« Supprimer le message » dans le chat (V283)', () => {
	beforeEach(async () => {
		vi.clearAllMocks();
		// Sous 768 px, le chat montre d'abord la liste des conversations.
		await page.viewport(1200, 800);
		chatStore.staffIds = new Set([PROF, ADMIN]);
	});

	it.each([
		['teacher', 'un élève', ELEVE],
		['teacher', 'lui-même', PROF],
		['admin', 'un élève', ELEVE],
		['admin', 'le prof', PROF],
		['admin', 'lui-même', ADMIN],
		['admin', 'un compte supprimé', null]
	] as const)('%s : proposé sur un message écrit par %s', async (role, _qui, auteur) => {
		await afficher(role, auteur);
		await ouvrirMenu();
		await expect.element(boutonSupprimer()).toBeVisible();
	});

	it.each([
		['teacher', "l'admin", ADMIN],
		['teacher', 'un compte supprimé', null],
		['student', 'un autre élève', AUTRE_ELEVE],
		['student', 'le prof', PROF]
	] as const)(
		'%s : absent, « Signaler » reste, sur un message de %s',
		async (role, _qui, auteur) => {
			await afficher(role, auteur);
			await ouvrirMenu();
			await expect.element(boutonSignaler()).toBeVisible();
			await expect.element(boutonSupprimer()).not.toBeInTheDocument();
		}
	);

	it("annuaire illisible : le prof ne l'a pas sur un message d'élève", async () => {
		chatStore.staffIds = null;
		await afficher('teacher', ELEVE);
		await ouvrirMenu();
		await expect.element(boutonSignaler()).toBeVisible();
		await expect.element(boutonSupprimer()).not.toBeInTheDocument();
	});

	it('annuaire illisible : le prof le garde sur son propre message', async () => {
		chatStore.staffIds = null;
		await afficher('teacher', PROF);
		await ouvrirMenu();
		await expect.element(boutonSupprimer()).toBeVisible();
	});

	it("seul le prof fait lire l'annuaire à l'ouverture du chat", async () => {
		await afficher('teacher', ELEVE);
		expect(chatStore.loadStaffDirectory).toHaveBeenCalled();
	});

	it("choisir une conversation redemande l'annuaire (lecture manquée rattrapée)", async () => {
		await afficher('teacher', ELEVE);
		chatStore.loadStaffDirectory.mockClear();

		await userEvent.click(page.getByText('Groupe fictif'));

		expect(chatStore.setActiveConversation).toHaveBeenCalledWith('zz-conversation');
		expect(chatStore.loadStaffDirectory).toHaveBeenCalledOnce();
	});

	it.each(['student', 'admin'] as const)("%s : l'annuaire n'est pas lu", async (role) => {
		await afficher(role, AUTRE_ELEVE);
		expect(chatStore.loadStaffDirectory).not.toHaveBeenCalled();
	});
});
