/**
 * Répétition de la fermeture des fiches entre élèves.
 *
 * Joue `action` comme l'élève `userId` (rôle `authenticated`, RLS appliquée), sans les règles qui
 * ouvrent la ligne `profiles` d'un autre élève. Tout se passe dans une transaction ANNULÉE : la
 * base de test n'en garde rien. `userId` nul : appel sans session, avec les droits de `postgres`.
 */
import type { Client } from 'pg';
import { connectPostgresClient } from './postgres-client';

const REGLES_ENTRE_ELEVES = [
	'Addressee can view pending requester profile',
	'Users can view friends profiles',
	'Users can view tournament co-participants profiles',
	'students_view_classmate_profiles'
];

export async function sansReglesEntreEleves<T>(
	userId: string | null,
	action: (pg: Client) => Promise<T>
): Promise<T> {
	const pg = await connectPostgresClient();
	try {
		await pg.query('begin');
		for (const regle of REGLES_ENTRE_ELEVES) {
			await pg.query(`drop policy if exists "${regle}" on public.profiles`);
		}
		if (userId) {
			await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: userId, role: 'authenticated' })
			]);
			await pg.query('set local role authenticated');
		}
		return await action(pg);
	} finally {
		await pg.query('rollback');
		await pg.end();
	}
}
