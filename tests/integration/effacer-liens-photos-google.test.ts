/**
 * Effacement des liens vers les photos Google des élèves — base locale requise
 * ===========================================================================
 *
 * Rejoue la migration dans une transaction annulée, sur des comptes fictifs : un élève venu de
 * Google, un élève qui porte un avatar d'ailleurs que Google, le compte d'un non-élève.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';

const MIGRATION = 'supabase/migrations/20261228130154_effacer_liens_photos_google_eleves.sql';
const PHOTO = 'https://lh3.googleusercontent.com/a/exemple-fictif=s96-c';
const BOUTIQUE = '/avatars/exemple.webp';
const GOOGLE = crypto.randomUUID();
const SANS_GOOGLE = crypto.randomUUID();
const ADMIN = crypto.randomUUID();

describe('effacer les liens des photos Google (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	/** Compte et profil fictifs ; le profil naît du déclencheur de l'inscription. */
	async function compte(id: string, role: string, photo: string | null) {
		const meta = {
			full_name: 'Zélie Exemple',
			...(photo && { avatar_url: photo, picture: photo })
		};
		await pg.query(
			`insert into auth.users (id, instance_id, aud, role, email, raw_user_meta_data, raw_app_meta_data)
			 values ($1, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', $2, $3, '{}')`,
			[id, `zz-${id}@example.test`, meta]
		);
		await pg.query(
			`insert into auth.identities (id, provider_id, user_id, provider, identity_data)
			 values (gen_random_uuid(), $1::uuid::text, $1::uuid, 'google', $2)`,
			[id, { sub: id, ...meta }]
		);
		await pg.query(
			`insert into public.profiles (id, email, firstname, role) values ($1, $2, 'Zélie', 'student')
			 on conflict (id) do nothing`,
			[id, `zz-${id}@example.test`]
		);
		await pg.query(
			`update public.profiles set role = $2::public.user_role, avatar_url = $3 where id = $1`,
			[id, role, photo]
		);
	}

	async function lire(id: string) {
		const { rows } = await pg.query(
			`select p.avatar_url, p.google_avatar_url, p.firstname, u.raw_user_meta_data as meta,
				(select identity_data from auth.identities where user_id = p.id) as identite,
				(select count(*)::int from public.audit_logs where record_id = p.id) as audit,
				(select count(*)::int from public.audit_logs where record_id = p.id
					and concat(old_values::text, new_values::text) like '%googleusercontent%') as audit_google
			 from public.profiles p join auth.users u on u.id = p.id where p.id = $1`,
			[id]
		);
		return rows[0];
	}

	beforeAll(async () => {
		pg = await getPostgresClient();
	});
	beforeEach(async () => {
		await pg.query('begin');
		await compte(GOOGLE, 'student', PHOTO);
		await compte(SANS_GOOGLE, 'student', BOUTIQUE);
		await compte(ADMIN, 'admin', PHOTO);
	});
	afterEach(async () => {
		await pg.query('rollback');
	});

	it('élève venu de Google : plus aucun lien, ni au profil, ni au compte, ni à l’audit', async () => {
		const avant = await lire(GOOGLE);
		expect(avant).toMatchObject({ avatar_url: PHOTO, google_avatar_url: PHOTO });
		expect(avant.meta.picture).toBe(PHOTO);
		expect(avant.audit_google).toBeGreaterThan(0);

		await pg.query(sql);

		const apres = await lire(GOOGLE);
		expect(apres).toMatchObject({ avatar_url: null, google_avatar_url: null, audit_google: 0 });
		// Le reste est intact : nom, compte, lignes d'audit (une de plus : l'effacement).
		expect(apres.firstname).toBe(avant.firstname);
		expect(apres.meta).toEqual({ full_name: 'Zélie Exemple' });
		expect(apres.identite).toEqual({ sub: GOOGLE, full_name: 'Zélie Exemple' });
		expect(apres.audit).toBe(avant.audit + 1);
	});

	it('avatar d’ailleurs que Google, et compte d’un non-élève : rien ne change', async () => {
		const avant = [await lire(SANS_GOOGLE), await lire(ADMIN)];
		await pg.query(sql);
		expect([await lire(SANS_GOOGLE), await lire(ADMIN)]).toEqual(avant);
		expect(avant[0].avatar_url).toBe(BOUTIQUE);
		expect(avant[1].google_avatar_url).toBe(PHOTO);
	});

	it('rejouée : sans effet ni erreur', async () => {
		await pg.query(sql);
		const une = await lire(GOOGLE);
		await pg.query(sql);
		expect(await lire(GOOGLE)).toEqual(une);
	});
});
