/**
 * Traces de suppression déjà en base : réduites comme les neuves (vraie base)
 * ===========================================================================
 *
 * Migration 20261226164145_suppression_traces_en_base.sql, rejouée sur des traces écrites à
 * l'ancienne forme : ce qui désigne l'élève part, le reste et les traces encore utiles à la
 * tâche du dimanche ne bougent pas, et la rejouer ne change rien.
 *
 * @vitest-environment node
 */
import { readFileSync } from 'node:fs';
import { describe, it, expect, beforeEach, afterAll } from 'vitest';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

const MIGRATION = readFileSync(
	new URL(
		'../../supabase/migrations/20261226164145_suppression_traces_en_base.sql',
		import.meta.url
	),
	'utf8'
);
const DISPARU = 'dddddddd-dddd-4ddd-8ddd-dddddddddddd';
const EMPREINTE = 'zz-empreinte-traces-en-base';
const IP = '192.0.2.40';
const NAVIGATEUR = 'zz-navigateur-fictif';
const NOMS = { messages_deleted: 4, storage_paths: { 'chat-attachments': ['zz/a.png'] } };
const SANS_NOMS = { messages_deleted: 4, storage_paths: {} };
const VIDE = { messages_deleted: 4, storage_paths: { 'chat-attachments': [] } };

interface Trace {
	user_id: string | null;
	ip_address: string | null;
	user_agent: string | null;
	cleanup_result: unknown;
	storage_removed_at: Date | null;
	email_hash: string;
}

async function poser(
	statut: string,
	userId: string | null,
	resultat: unknown,
	retires: boolean
): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into account_deletion_audit
		   (user_id, email_hash, status, cleanup_result, ip_address, user_agent, storage_removed_at)
		 values ($1, $2, $3, $4::jsonb, $5::inet, $6, case when $7 then now() end) returning id`,
		[userId, EMPREINTE, statut, resultat ? JSON.stringify(resultat) : null, IP, NAVIGATEUR, retires]
	);
	return rows[0].id;
}

async function lire(id: string): Promise<Trace> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<Trace>('select * from account_deletion_audit where id = $1', [
		id
	]);
	return rows[0];
}

async function migrer(): Promise<void> {
	const pg = await getPostgresClient();
	await pg.query(MIGRATION);
}

async function nettoyer(): Promise<void> {
	await cleanupAllTestData();
	const pg = await getPostgresClient();
	await pg.query('delete from account_deletion_audit where email_hash = $1', [EMPREINTE]);
}

beforeEach(nettoyer);
afterAll(nettoyer);

describe('traces de suppression déjà en base', () => {
	it('réussie : ni IP, ni navigateur, ni noms de fichiers ; le reste demeure', async () => {
		const id = await poser('completed', null, NOMS, true);
		await migrer();
		const trace = await lire(id);
		expect(trace).toMatchObject({ ip_address: null, user_agent: null, email_hash: EMPREINTE });
		expect(trace.cleanup_result).toEqual(SANS_NOMS);
		expect(trace.storage_removed_at).not.toBeNull();
	});

	it('réussie, fichiers encore à retirer : la liste reste, l’IP part', async () => {
		const id = await poser('completed', null, NOMS, false);
		await migrer();
		const trace = await lire(id);
		expect(trace).toMatchObject({ ip_address: null, storage_removed_at: null });
		expect(trace.cleanup_result).toEqual(NOMS);
	});

	it('en échec, compte disparu : l’identifiant part, l’IP reste (un an au plus)', async () => {
		const sansListe = await poser('failed', DISPARU, null, false);
		const listeVide = await poser('failed', DISPARU, VIDE, false);
		await migrer();
		expect(await lire(sansListe)).toMatchObject({ user_id: null, ip_address: IP });
		const vide = await lire(listeVide);
		expect(vide.user_id).toBeNull();
		// Datée : sans identifiant, la tâche du dimanche la relirait sans fin
		expect(vide.storage_removed_at).not.toBeNull();
	});

	it('en échec, fichiers à retirer ou compte vivant : rien ne bouge', async () => {
		const eleve = await TestData.profile().create();
		const ids = [
			await poser('failed', DISPARU, NOMS, false),
			await poser('failed', eleve.id, NOMS, false),
			await poser('failed', eleve.id, null, false),
			await poser('requested', eleve.id, NOMS, false)
		];
		const avant = await Promise.all(ids.map(lire));
		await migrer();
		expect(await Promise.all(ids.map(lire))).toEqual(avant);
	});

	it('rejouée : rien ne change', async () => {
		const ids = [
			await poser('completed', null, NOMS, true),
			await poser('failed', DISPARU, VIDE, false)
		];
		await migrer();
		const apres = await Promise.all(ids.map(lire));
		await migrer();
		expect(await Promise.all(ids.map(lire))).toEqual(apres);
	});
});
