/**
 * logError — ce que le journal des erreurs garde, et ce que l'alerte critique montre
 *
 * - Une adresse courriel ne reste en clair nulle part dans `context` : le masquage
 *   ne regardait que les NOMS de clés (password, token…), jamais les valeurs.
 * - Le message d'une erreur critique est un texte venu du navigateur : il est
 *   échappé avant d'entrer dans le HTML de la notification aux admins.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const insertMock = vi.fn();
const createSystemNotificationMock = vi.fn();

vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({
		from: () => ({
			insert: (row: Record<string, unknown>) => {
				insertMock(row);
				return {
					select: () => ({
						single: async () => ({
							data: { id: 'err-1', severity: row.severity, error_signature: 'sig' },
							error: null
						})
					})
				};
			}
		})
	})
}));
vi.mock('#lib/server/notifications.ts', () => ({
	createSystemNotification: (...args: unknown[]) => createSystemNotificationMock(...args)
}));

import { logError } from '../errorMonitoring';

type Client = Parameters<typeof logError>[0];
const unusedClient = {} as Client;

/** Ligne écrite dans `error_logs` par le dernier appel. */
const insertedRow = () => insertMock.mock.calls.at(-1)?.[0] as Record<string, unknown>;

describe('logError — journal des erreurs', () => {
	beforeEach(() => {
		insertMock.mockReset();
		createSystemNotificationMock.mockReset();
		createSystemNotificationMock.mockResolvedValue({ success: true });
	});

	it('masque une adresse courriel dans les valeurs du contexte, même imbriquées', async () => {
		await logError(unusedClient, {
			error_type: 'server_load',
			severity: 'error',
			message: 'Profil introuvable',
			url: '/dashboard',
			context: {
				user_email: 'ada.lovelace@example.com',
				detail: { note: 'écrire à eleve-12@college.fr' },
				emails: ['x@y.org']
			}
		});

		const serialized = JSON.stringify(insertedRow().context);
		expect(serialized).not.toMatch(/@example\.com|@college\.fr|x@y\.org/);
		expect(serialized).toContain('[email]@[domain]');
	});

	it('masque le jeton d’un lien personnel dans les valeurs du contexte (url d’un gel)', async () => {
		const jeton = 'AbCdEfGhJkMnPqRsTuVwXyZ0123456789_-abcdefg';
		await logError(unusedClient, {
			error_type: 'client_js',
			severity: 'warning',
			message: 'Gel de la page',
			url: '/auth/register/invitation/[token]',
			context: {
				drift: 1200,
				url: `https://chiph.re/auth/register/invitation/${jeton}`,
				pages: [`https://chiph.re/carnet/${jeton}`]
			}
		});

		const serialized = JSON.stringify(insertedRow().context);
		expect(serialized).not.toContain(jeton);
		expect(serialized).toContain('/auth/register/invitation/[token]');
		expect(serialized).toContain('/carnet/[token]');
	});

	it('masque le jeton du carnet de liaison dans l’URL et le message (ADR 0040)', async () => {
		const jeton = 'AbCdEfGhJkMnPqRsTuVwXyZ0123456789_-abcdefg';
		await logError(unusedClient, {
			error_type: 'client_js',
			severity: 'error',
			message: `Échec de https://chiph.re/carnet/confirmer/${jeton}?/confirm`,
			url: `https://chiph.re/carnet/${jeton}?bienvenue`
		});

		const ligne = JSON.stringify(insertedRow());
		expect(ligne).not.toContain(jeton);
		expect(insertedRow().url).toBe('https://chiph.re/carnet/[token]?bienvenue');
		expect(insertedRow().message).toContain('/carnet/confirmer/[token]?/confirm');
	});

	it('masque le jeton dans la pile et le fichier d’une erreur de script inline (L214)', async () => {
		const jeton = 'AbCdEfGhJkMnPqRsTuVwXyZ0123456789_-abcdefg';
		const cours = 'Kq7Zt2Lm9Xw4Pb8Rn3Vy';
		await logError(unusedClient, {
			error_type: 'client_js',
			severity: 'error',
			message: 'x is not defined',
			url: `https://chiph.re/carnet/${jeton}`,
			stack_trace: `ReferenceError: x is not defined\n    at https://chiph.re/carnet/${jeton}:12:5\n    at https://chiph.re/cours/${cours}:3:1`,
			file_path: `https://chiph.re/carnet/${jeton}`
		});

		const ligne = JSON.stringify(insertedRow());
		expect(ligne).not.toContain(jeton);
		expect(ligne).not.toContain(cours);
		expect(insertedRow().stack_trace).toContain('https://chiph.re/carnet/[token]:12:5');
		expect(insertedRow().stack_trace).toContain('https://chiph.re/cours/[token]:3:1');
		expect(insertedRow().file_path).toBe('https://chiph.re/carnet/[token]');
	});

	it('masque une adresse courriel dans l’URL', async () => {
		await logError(unusedClient, {
			error_type: 'client_js',
			severity: 'error',
			message: 'Erreur',
			url: '/auth/login?email=ada@example.com'
		});

		expect(insertedRow().url).toBe('/auth/login?email=[email]@[domain]');
	});

	it('échappe le message d’une erreur critique dans la notification aux admins', async () => {
		await logError(unusedClient, {
			error_type: 'client_js',
			severity: 'critical',
			message: '<a href="https://piege.example">Cliquez ici</a>',
			url: '/<b>page</b>'
		});

		expect(createSystemNotificationMock).toHaveBeenCalledTimes(1);
		const [notice] = createSystemNotificationMock.mock.calls[0] as [{ message: string }];
		expect(notice.message).not.toContain('<a href');
		expect(notice.message).toContain('&lt;a href=');
		expect(notice.message).toContain('/&lt;b&gt;page&lt;/b&gt;');
	});
});
