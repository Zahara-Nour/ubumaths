/**
 * Suppression d'un élève qui a échangé au marché (vraie base)
 * ===========================================================
 *
 * Un échange de marché exige son annonce et sa proposition (`valid_trade_relations`), dont les
 * clés sont en SET NULL : effacer l'annonce seule est refusé. Le droit à l'effacement tient
 * parce que la cascade du profil emporte aussi l'échange. Vendeur et acheteur, l'un après l'autre.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeEach, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { deleteStudentAccount } from '#lib/server/account-deletion.ts';

interface Participant {
	id: string;
	email: string;
}

async function inserer(texte: string, params: unknown[]): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(texte, params);
	return rows[0].id;
}

/** Un échange de marché terminé, posé sans passer par les gardes du marché. */
async function echangeDeMarche(): Promise<{
	echange: string;
	vendeur: Participant;
	acheteur: Participant;
}> {
	const vendeur = await TestData.profile().create();
	const acheteur = await TestData.profile().create();
	const ecole = await inserer(
		`insert into schools (name, city, country)
		 values ('Collège marché ZZ', 'Testville', 'France') returning id`,
		[]
	);
	const pg = await getPostgresClient();
	await pg.query('set session_replication_role = replica');
	try {
		const annonce = await inserer(
			`insert into marketplace_listings
			   (creator_id, school_id, listing_type, offered_gidouilles, status, completed_at, expires_at)
			 values ($1, $2, 'sell', 1, 'completed', now(), now()) returning id`,
			[vendeur.id, ecole]
		);
		const proposition = await inserer(
			`insert into marketplace_proposals
			   (listing_id, proposer_id, offered_gidouilles, status, responded_at)
			 values ($1, $2, 1, 'accepted', now()) returning id`,
			[annonce, acheteur.id]
		);
		const echange = await inserer(
			`insert into marketplace_trades
			   (initiator_id, partner_id, trade_type, listing_id, proposal_id, status, completed_at, final_trade)
			 values ($1, $2, 'marketplace', $3, $4, 'completed', now(), '{}') returning id`,
			[acheteur.id, vendeur.id, annonce, proposition]
		);
		return { echange, vendeur, acheteur };
	} finally {
		await pg.query('set session_replication_role = default');
	}
}

async function compter(table: 'profiles' | 'marketplace_trades', id: string): Promise<number> {
	const pg = await getPostgresClient();
	return (await pg.query(`select 1 from ${table} where id = $1`, [id])).rows.length;
}

describe('suppression d’un élève qui a échangé au marché', () => {
	beforeEach(cleanupAllTestData);
	afterAll(cleanupAllTestData);

	it.each(['vendeur', 'acheteur'] as const)('%s : effacé, l’autre élève reste', async (cote) => {
		const decor = await echangeDeMarche();
		const parti = decor[cote];
		const autre = decor[cote === 'vendeur' ? 'acheteur' : 'vendeur'];

		await deleteStudentAccount(createServiceRoleClient(), {
			userId: parti.id,
			email: parti.email,
			ipAddress: null,
			userAgent: null,
			requestedBy: null
		});

		expect(await compter('profiles', parti.id)).toBe(0);
		expect(await compter('marketplace_trades', decor.echange)).toBe(0);
		expect(await compter('profiles', autre.id)).toBe(1);
	});
});
