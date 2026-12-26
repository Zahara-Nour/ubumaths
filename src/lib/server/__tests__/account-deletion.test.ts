/**
 * Suppression d'un compte : journal en échec
 * ===========================================
 *
 * Par l'admin, rien n'est supprimé sans trace de qui l'a demandé ; par l'élève lui-même,
 * une panne du journal ne bloque pas son droit à l'effacement.
 */
import { describe, it, expect, vi } from 'vitest';
import { deleteStudentAccount } from '../account-deletion';

const ELEVE = '550e8400-e29b-41d4-a716-446655440010';
const ADMIN = '550e8400-e29b-41d4-a716-446655440001';

function clientSansJournal() {
	const rpc = vi.fn(async () => ({ data: { storage_paths: {} }, error: null }));
	const deleteUser = vi.fn(async () => ({ data: {}, error: null }));
	const single = vi.fn(async () => ({ data: null, error: { message: 'panne' } }));
	const client = {
		from: vi.fn(() => ({ insert: () => ({ select: () => ({ single }) }) })),
		rpc,
		auth: { admin: { deleteUser } }
	};
	return { client: client as never, rpc, deleteUser };
}

function demande(requestedBy: string | null) {
	return {
		userId: ELEVE,
		email: 'eleve@exemple.test',
		ipAddress: null,
		userAgent: null,
		requestedBy
	};
}

describe('deleteStudentAccount : journal en échec', () => {
	it('par l’admin : 500, rien n’est effacé', async () => {
		const { client, rpc, deleteUser } = clientSansJournal();
		await expect(deleteStudentAccount(client, demande(ADMIN))).rejects.toMatchObject({
			status: 500
		});
		expect(rpc).not.toHaveBeenCalled();
		expect(deleteUser).not.toHaveBeenCalled();
	});

	it('par l’élève : la suppression va au bout', async () => {
		const { client, deleteUser } = clientSansJournal();
		await deleteStudentAccount(client, demande(null));
		expect(deleteUser).toHaveBeenCalledWith(ELEVE);
	});
});
