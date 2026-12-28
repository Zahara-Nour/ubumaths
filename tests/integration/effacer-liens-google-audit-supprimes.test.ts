/**
 * Effacement des liens Google du journal d'audit, comptes supprimés — base locale requise
 * =======================================================================================
 *
 * Rejoue la migration dans une transaction annulée, sur des lignes d'audit fictives.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';

const MIGRATION =
	'supabase/migrations/20261228163946_effacer_liens_photos_google_audit_comptes_supprimes.sql';
const PHOTO = 'https://lh3.googleusercontent.com/a/exemple-fictif=s96-c';
const BOUTIQUE = '/avatars/exemple.webp';
const SUPPRIME = crypto.randomUUID();
const SUPPRIME_SANS_GOOGLE = crypto.randomUUID();
const EXISTANT = crypto.randomUUID();

describe('effacer les liens Google de l’audit des comptes supprimés', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function audit(id: string, avant: object | null, apres: object | null) {
		await pg.query(
			`insert into public.audit_logs (table_name, record_id, action, old_values, new_values)
			 values ('profiles', $1, 'UPDATE', $2, $3)`,
			[id, avant, apres]
		);
	}

	async function lire(id: string) {
		const { rows } = await pg.query(
			`select old_values, new_values from public.audit_logs where record_id = $1 order by id`,
			[id]
		);
		return rows;
	}

	beforeAll(async () => {
		pg = await getPostgresClient();
	});
	beforeEach(async () => {
		await pg.query('begin');
	});
	afterEach(async () => {
		await pg.query('rollback');
	});

	it('compte supprimé : le lien part, la ligne et ses autres valeurs restent', async () => {
		await audit(SUPPRIME, null, { google_avatar_url: PHOTO, firstname: 'Zélie' });
		await pg.query(sql);
		expect(await lire(SUPPRIME)).toEqual([
			{ old_values: null, new_values: { firstname: 'Zélie' } }
		]);
	});

	it('lien dans les anciennes valeurs : effacé aussi', async () => {
		await audit(SUPPRIME, { avatar_url: PHOTO, firstname: 'Zélie' }, { avatar_url: null });
		await pg.query(sql);
		expect(await lire(SUPPRIME)).toEqual([{ old_values: { firstname: 'Zélie' }, new_values: {} }]);
	});

	it('compte existant, ou avatar d’ailleurs que Google : rien ne change', async () => {
		await pg.query(
			`insert into auth.users (id, instance_id, aud, role, email, raw_user_meta_data, raw_app_meta_data)
			 values ($1, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', $2, '{}', '{}')`,
			[EXISTANT, `zz-${EXISTANT}@example.test`]
		);
		await pg.query(
			`insert into public.profiles (id, email, firstname, role) values ($1, $2, 'Zélie', 'student')
			 on conflict (id) do nothing`,
			[EXISTANT, `zz-${EXISTANT}@example.test`]
		);
		await audit(EXISTANT, null, { google_avatar_url: PHOTO });
		await audit(SUPPRIME_SANS_GOOGLE, null, { avatar_url: BOUTIQUE });
		const avant = [await lire(EXISTANT), await lire(SUPPRIME_SANS_GOOGLE)];
		expect(JSON.stringify(avant[0])).toContain(PHOTO);

		await pg.query(sql);
		expect([await lire(EXISTANT), await lire(SUPPRIME_SANS_GOOGLE)]).toEqual(avant);
	});
});
