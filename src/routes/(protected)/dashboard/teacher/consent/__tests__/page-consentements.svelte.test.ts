/**
 * La ligne d'un élève sur la page « Consentements parentaux » du prof (V331)
 * =========================================================================
 *
 * Un élève dispensé porte « Dispensé », jamais le code `not_required`, et
 * « Envoyer » n'est pas proposé : il n'y a pas d'accord à demander.
 */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { ComponentProps } from 'svelte';
import ConsentPage from '../+page.svelte';
import type { StudentConsentInfo } from '../+page.server.ts';

type PageData = ComponentProps<typeof ConsentPage>['data'];

async function renderStudent(overrides: Partial<StudentConsentInfo>) {
	const student: StudentConsentInfo = {
		id: '550e8400-e29b-41d4-a716-446655440001',
		firstname: 'Camille',
		lastname: 'Fictif',
		email: null,
		avatar_url: null,
		grade: '2',
		consent_required: true,
		consent_granted_at: null,
		consent_grace_period_ends: null,
		age_declaration: null,
		age_declared_at: null,
		parent_email: 'parent@example.test',
		consent_status: 'pending',
		email_count: 0,
		last_email_sent_at: null,
		...overrides
	};
	const data = {
		classes: [{ id: 'classe-1', name: '2nde A', students: [student] }],
		emailServiceReady: true,
		stats: { total: 1, granted: 0, pending: 0, graceCount: 0 }
	} as unknown as PageData;
	return await render(ConsentPage, { props: { data } as ComponentProps<typeof ConsentPage> });
}

const sendButton = () => page.getByRole('button', { name: /Envoyer|Renvoyer/ });

describe('élève dispensé', () => {
	const exempted: Partial<StudentConsentInfo> = {
		consent_required: false,
		consent_status: 'not_required',
		age_declaration: '15_plus',
		age_declared_at: '2026-10-01T10:00:00Z'
	};

	it('porte « Dispensé », pas le code anglais', async () => {
		await renderStudent(exempted);
		await expect.element(page.getByText('Dispensé', { exact: true })).toBeInTheDocument();
		await expect.element(page.getByText('not_required')).not.toBeInTheDocument();
	});

	it('n’a pas de bouton « Envoyer » ; l’adresse et l’annulation restent', async () => {
		await renderStudent(exempted);
		await expect.element(page.getByText('parent@example.test')).toBeInTheDocument();
		await expect
			.element(page.getByRole('button', { name: 'Annuler la déclaration' }))
			.toBeInTheDocument();
		await expect.element(sendButton()).not.toBeInTheDocument();
	});
});

describe('les autres états ne changent pas', () => {
	it('en attente : « Envoyer » est proposé', async () => {
		await renderStudent({});
		await expect.element(sendButton()).toBeEnabled();
	});

	it('accordé : pas de bouton « Envoyer »', async () => {
		await renderStudent({
			consent_status: 'granted',
			consent_granted_at: '2026-10-01T10:00:00Z'
		});
		await expect.element(page.getByText('parent@example.test')).toBeInTheDocument();
		await expect.element(sendButton()).not.toBeInTheDocument();
	});
});
