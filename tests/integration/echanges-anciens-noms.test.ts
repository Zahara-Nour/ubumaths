/**
 * Anciennes lignes d'échange : le nom recopié est retiré (vraie base)
 * ====================================================================
 *
 * Migration 20261226125645_echanges_anciens_noms_retires.sql, rejouée sur des lignes écrites
 * à l'ancienne forme : plus aucun nom, le partenaire vivant est désigné, les montants et les
 * lignes voisines ne bougent pas, et la rejouer ne change rien.
 *
 * @vitest-environment node
 */
import { readFileSync } from 'node:fs';
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { withTradePartnerNames } from '#lib/server/trade-partner-names.ts';

const MIGRATION = readFileSync(
	new URL(
		'../../supabase/migrations/20261226125645_echanges_anciens_noms_retires.sql',
		import.meta.url
	),
	'utf8'
);
const DISPARU = 'dddddddd-dddd-4ddd-8ddd-dddddddddddd';
const service = createServiceRoleClient();

interface JournalRow {
	description: string;
	counterpart_id: string | null;
	amount: string | null;
	metadata: Record<string, unknown> | null;
}

describe('anciennes lignes d’échange', () => {
	let tomId: string;
	let zoeId: string;
	let echange: string;

	const lire = async () => {
		const pg = await getPostgresClient();
		const g = await pg.query(
			`select reason, counterpart_id, delta from gidouilles_activity where student_id = $1 order by delta`,
			[tomId]
		);
		const c = await pg.query(
			`select metadata from vip_cards_activity where student_id = $1 order by card_instance_id`,
			[tomId]
		);
		const j = await pg.query<JournalRow>(
			`select description, counterpart_id, amount, metadata from reward_events
			 where student_id = $1 order by description, amount`,
			[tomId]
		);
		return { gidouilles: g.rows, cartes: c.rows, journal: j.rows };
	};

	beforeAll(async () => {
		await cleanupAllTestData();
		tomId = (await TestData.profile().withFullName('Tom Inventé').create()).id;
		zoeId = (await TestData.profile().withFullName('Zoé (Zaza) Fictive').create()).id;
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ id: string }>(
			`insert into marketplace_trades (initiator_id, partner_id, trade_type, status, completed_at, final_trade)
			 values ($1, $2, 'friend', 'completed', now(), '{}') returning id`,
			[tomId, zoeId]
		);
		echange = rows[0].id;
		const court = echange.slice(0, 8);

		// Les déclencheurs recopient `reason` dans le journal, comme avant.
		await pg.query(
			`insert into gidouilles_activity (student_id, delta, reason) values
			 ($1, -3, $2), ($1, 2, $3), ($1, 5, 'Reçu de Paul Parti (échange #0badcafe)'),
			 ($1, 7, 'Donné à la classe par le prof')`,
			[
				tomId,
				`Donné à Zoé (Zaza) Fictive (échange #${court})`,
				`Reçu de Zoé (Zaza) Fictive (échange #${court})`
			]
		);
		await pg.query(
			`insert into vip_cards_activity (card_instance_id, student_id, card_template_id, action, metadata) values
			 ('c1', $1, 'carte-test', 'traded', $2::jsonb), ('c2', $1, 'carte-test', 'gained', $3::jsonb)`,
			[
				tomId,
				JSON.stringify({ trade_id: echange, traded_to: zoeId, direction: 'sent' }),
				JSON.stringify({ acquired_from: 'trade', trade_id: echange })
			]
		);
		// Forme d'avant 20261226115638 : le nom dans metadata et dans la description.
		await pg.query(
			`update vip_cards_activity set metadata = metadata || case card_instance_id
				when 'c1' then '{"traded_to_name":"Zoé (Zaza) Fictive"}'::jsonb
				else jsonb_build_object('received_from', $2::text, 'received_from_name', 'Paul Parti') end
			 where student_id = $1`,
			[tomId, DISPARU]
		);
		await pg.query(
			`update reward_events r set metadata = v.metadata, counterpart_id = null,
				description = case v.card_instance_id
					when 'c1' then 'Carte donnée à Zoé (Zaza) Fictive (échange #' || $2 || ')'
					else 'Carte reçue de Paul Parti (échange #' || $2 || ')' end
			 from vip_cards_activity v
			 where r.source_table = 'vip_cards_activity' and r.source_id = v.id and r.student_id = $1`,
			[tomId, court]
		);
	});

	afterAll(cleanupAllTestData);

	it('retire tous les noms, désigne le partenaire vivant, ne touche à rien d’autre', async () => {
		const avant = await lire();
		expect(JSON.stringify(avant)).toMatch(/Zoé/);
		expect(JSON.stringify(avant)).toMatch(/Paul/);
		expect(avant.journal).toHaveLength(6);

		const pg = await getPostgresClient();
		await pg.query(MIGRATION);
		const apres = await lire();

		expect(JSON.stringify(apres)).not.toMatch(/Zoé|Zaza|Fictive|Paul|Parti|_name/);
		expect(JSON.stringify(apres)).not.toContain(DISPARU);
		const court = echange.slice(0, 8);
		expect(apres.gidouilles.map((g) => [g.reason, g.counterpart_id, Number(g.delta)])).toEqual([
			[`Donné à un élève (échange #${court})`, zoeId, -3],
			[`Reçu d’un élève (échange #${court})`, zoeId, 2],
			['Reçu d’un élève (échange #0badcafe)', null, 5],
			['Donné à la classe par le prof', null, 7]
		]);
		expect(apres.journal.map((l) => l.amount).sort()).toEqual(
			avant.journal.map((l) => l.amount).sort()
		);
		expect(apres.cartes[0].metadata).toEqual({
			trade_id: echange,
			traded_to: zoeId,
			direction: 'sent'
		});

		const affiche = await withTradePartnerNames(apres.journal, 'description', service);
		const textes = affiche.map((l) => l.description.replace(/#\w+/, '#')).sort();
		expect(textes).toEqual(
			[
				'Carte donnée à Zoé (Zaza) Fictive (échange #)',
				'Carte reçue de Élève supprimé (échange #)',
				'Donné à Zoé (Zaza) Fictive (échange #)',
				'Donné à la classe par le prof',
				'Reçu de Zoé (Zaza) Fictive (échange #)',
				'Reçu de Élève supprimé (échange #)'
			].sort()
		);

		await pg.query(MIGRATION);
		expect(await lire()).toEqual(apres);
	});

	it('sens inverse, forme « Échange avec … » et carte donnée à un compte disparu', async () => {
		const zed = (await TestData.profile().withFullName('Zed Observé').create()).id;
		const lou = (await TestData.profile().withFullName('Lou Ancienne').create()).id;
		const pg = await getPostgresClient();
		// Zed est ici le PARTENAIRE de l'échange, Lou l'initiatrice
		const { rows } = await pg.query<{ id: string }>(
			`insert into marketplace_trades (initiator_id, partner_id, trade_type, status, completed_at, final_trade)
			 values ($1, $2, 'friend', 'completed', '2026-01-10T10:00:00Z', '{}') returning id`,
			[lou, zed]
		);
		const court = rows[0].id.slice(0, 8);
		await pg.query(
			`insert into gidouilles_activity (student_id, delta, reason, created_at) values
			 ($1, -4, 'Échange avec Lou Ancienne', '2026-01-10T10:00:01Z'),
			 ($1, 6, 'Échange avec Lou Ancienne', '2026-01-10T10:00:01Z'),
			 ($1, 8, 'Échange avec Paul Parti', '2026-01-15T10:00:00Z'),
			 ($1, 9, $2, '2026-01-10T10:00:01Z')`,
			[zed, `Reçu de Lou Ancienne (échange #${court})`]
		);
		await pg.query(
			`insert into vip_cards_activity (card_instance_id, student_id, card_template_id, action, metadata)
			 values ('c3', $1, 'carte-test', 'traded', $2::jsonb)`,
			[zed, JSON.stringify({ trade_id: rows[0].id, traded_to_name: 'Paul Parti' })]
		);
		await pg.query(
			`update vip_cards_activity set metadata = metadata || jsonb_build_object('traded_to', $2::text)
			 where student_id = $1`,
			[zed, DISPARU]
		);

		await pg.query(MIGRATION);

		const { rows: lignes } = await pg.query(
			`select a.reason, a.counterpart_id, r.description, r.counterpart_id as journal_id
			 from gidouilles_activity a
			 join reward_events r on r.source_table = 'gidouilles_activity' and r.source_id = a.id
			 where a.student_id = $1 order by a.delta`,
			[zed]
		);
		const attendu = (texte: string, id: string | null) => ({
			reason: texte,
			counterpart_id: id,
			description: texte,
			journal_id: id
		});
		expect(lignes).toEqual([
			attendu(`Donné à un élève (échange #${court})`, lou),
			attendu(`Reçu d’un élève (échange #${court})`, lou),
			attendu('Reçu d’un élève (échange #ancien)', null),
			attendu(`Reçu d’un élève (échange #${court})`, lou)
		]);
		const { rows: cartes } = await pg.query(
			`select metadata from vip_cards_activity where student_id = $1`,
			[zed]
		);
		expect(cartes).toEqual([{ metadata: { trade_id: rows[0].id } }]);
	});
});
