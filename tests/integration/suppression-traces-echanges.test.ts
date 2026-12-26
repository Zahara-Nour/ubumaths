/**
 * Suppression d'un élève : ce qui reste de lui chez les autres (vraie base)
 * =========================================================================
 *
 * Migration 20261226115638_echanges_sans_copie_du_nom.sql :
 *   A. un échange ne recopie plus le nom du partenaire (quatre endroits) ; la ligne garde
 *      son identifiant, vidé à la suppression du compte, et l'écran dit « Élève supprimé » ;
 *   C. les notifications qui citent l'élève, ou adressées à lui seul, partent avec son
 *      compte ; celles à plusieurs destinataires restent.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData,
	latestTestVersionId
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { deleteStudentAccount } from '#lib/server/account-deletion.ts';
import { withTradePartnerNames } from '#lib/server/trade-partner-names.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();

// ============================================================================
// HELPERS
// ============================================================================

interface Traces {
	gidouilles: { reason: string; counterpart_id: string | null }[];
	cartes: { metadata: Record<string, unknown> }[];
	journal: { description: string; metadata: unknown; counterpart_id: string | null }[];
}

async function tracesDe(studentId: string): Promise<Traces> {
	const pg = await getPostgresClient();
	const lire = async (sql: string) => (await pg.query(sql, [studentId])).rows;
	return {
		gidouilles: await lire(
			`select reason, counterpart_id from gidouilles_activity
			 where student_id = $1 and reason like '%échange #%' order by delta`
		),
		cartes: await lire(`select metadata from vip_cards_activity where student_id = $1`),
		journal: await lire(
			`select description, metadata, counterpart_id from reward_events
			 where student_id = $1 and description like '%échange #%' order by description`
		)
	};
}

/** Un échange complet, chacun donnant une carte et des gidouilles, exécuté par la base. */
async function echanger(initiateur: string, partenaire: string): Promise<void> {
	const pg = await getPostgresClient();
	const carte = (id: string) => JSON.stringify({ [id]: { cardId: 'carte-test' } });
	await pg.query(`update profiles set gidouilles = 10, vip_cards = $2::jsonb where id = $1`, [
		initiateur,
		carte('carte-a')
	]);
	await pg.query(`update profiles set gidouilles = 10, vip_cards = $2::jsonb where id = $1`, [
		partenaire,
		carte('carte-b')
	]);
	const { rows } = await pg.query<{ id: string }>(
		`insert into marketplace_trades (initiator_id, partner_id, trade_type, status, current_offer,
			validated_by_initiator, validated_by_partner, confirmed_by_initiator, confirmed_by_partner)
		 values ($1, $2, 'friend', 'negotiating', $3::jsonb, true, true, true, true) returning id`,
		[
			initiateur,
			partenaire,
			JSON.stringify({
				from_initiator: { cards: ['carte-a'], gidouilles: 3 },
				from_partner: { cards: ['carte-b'], gidouilles: 2 }
			})
		]
	);
	const res = await pg.query<{ r: { success: boolean; error?: string } }>(
		`select execute_trade($1) as r`,
		[rows[0].id]
	);
	expect(res.rows[0].r).toMatchObject({ success: true });
}

async function supprimer(eleve: { id: string; email: string }): Promise<void> {
	await deleteStudentAccount(service, {
		userId: eleve.id,
		email: eleve.email,
		ipAddress: null,
		userAgent: null,
		requestedBy: null
	});
}

async function inserer(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`${table} : ${error.message}`);
	return (data as { id: string }).id;
}

async function notifier(row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from('notifications')
		.insert({
			title: 'Essai',
			message: 'Essai',
			type: 'info',
			is_system: true,
			system_event_type: 'essai',
			target_type: 'users',
			...row
		})
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return data.id;
}

// ============================================================================
// TESTS
// ============================================================================

describe('traces d’un élève chez les autres', () => {
	beforeAll(cleanupAllTestData);
	afterAll(cleanupAllTestData);

	it('un échange ne recopie le nom nulle part, le nom se lit à l’affichage', async () => {
		const lea = await TestData.profile().withFullName('Zoé Fictive').create();
		const tom = await TestData.profile().withFullName('Tom Inventé').create();
		await echanger(lea.id, tom.id);

		for (const [eleve, autre] of [
			[lea, tom],
			[tom, lea]
		]) {
			const traces = await tracesDe(eleve.id);
			expect(traces.gidouilles).toHaveLength(2);
			expect(traces.cartes).toHaveLength(2);
			// deux lignes de gidouilles et deux de cartes, recopiées dans le journal
			expect(traces.journal).toHaveLength(4);
			expect(JSON.stringify(traces)).not.toMatch(/Zoé|Fictive|Tom|Inventé|_name/);
			for (const ligne of [...traces.gidouilles, ...traces.journal]) {
				expect(ligne.counterpart_id).toBe(autre.id);
			}

			const affiche = await withTradePartnerNames(traces.journal, 'description', service);
			expect(affiche.map((l) => l.description.replace(/#\w+/, '#')).sort()).toEqual(
				[
					`Carte donnée à ${autre.full_name} (échange #)`,
					`Carte reçue de ${autre.full_name} (échange #)`,
					`Donné à ${autre.full_name} (échange #)`,
					`Reçu de ${autre.full_name} (échange #)`
				].sort()
			);
		}
	});

	it('compte supprimé : le partenaire garde ses lignes et lit « Élève supprimé »', async () => {
		const lea = await TestData.profile().withFullName('Zoé Fictive').create();
		const tom = await TestData.profile().withFullName('Tom Inventé').create();
		await echanger(lea.id, tom.id);
		await supprimer(lea);

		const traces = await tracesDe(tom.id);
		expect(traces.gidouilles).toHaveLength(2);
		expect(traces.journal).toHaveLength(4);
		for (const ligne of [...traces.gidouilles, ...traces.journal]) {
			expect(ligne.counterpart_id).toBeNull();
		}
		const affiche = await withTradePartnerNames(traces.gidouilles, 'reason', service);
		for (const ligne of affiche) expect(ligne.reason).toMatch(/ Élève supprimé \(échange #/);

		// Tom garde ce qu'il a reçu : 10 + 3 - 2
		const { data } = await service.from('profiles').select('gidouilles').eq('id', tom.id).single();
		expect(Number(data?.gidouilles)).toBe(11);
	});

	it('notifications : citées ou adressées à lui seul, elles partent ; les autres restent', async () => {
		const lea = await TestData.profile().create();
		const tom = await TestData.profile().create();
		const pourLea = await notifier({ target_user_ids: [lea.id] });
		const chezTom = await notifier({ target_user_ids: [tom.id], about_user_id: lea.id });
		const chezLesProfs = await notifier({
			target_type: 'role',
			target_roles: ['teacher'],
			about_user_id: lea.id
		});
		const pourTom = await notifier({ target_user_ids: [tom.id] });
		const pourLesDeux = await notifier({ target_user_ids: [lea.id, tom.id] });

		await supprimer(lea);

		const { data, error } = await service
			.from('notifications')
			.select('id')
			.in('id', [pourLea, chezTom, chezLesProfs, pourTom, pourLesDeux]);
		expect(error).toBeNull();
		expect((data ?? []).map((n) => n.id).sort()).toEqual([pourTom, pourLesDeux].sort());

		await service.from('notifications').delete().in('id', [pourTom, pourLesDeux]);
	});

	it('signalement d’erreur : la notification du prof part avec l’élève qu’elle nomme', async () => {
		const prof = await TestData.profile().withRole('teacher').create();
		const lea = await TestData.profile().withFullName('Zoé Fictive').create();
		const exercice = (await TestData.exercise(prof.id).create()) as { id: string };
		const fiche = await inserer('worksheets', {
			title: 'Fiche essai',
			type: 'worksheet',
			status: 'published',
			created_by: prof.id
		});
		const exerciceDeFiche = await inserer('worksheet_exercises', {
			worksheet_id: fiche,
			exercise_id: exercice.id,
			exercise_version_id: await latestTestVersionId(exercice.id),
			position: 0
		});
		const devoir = await inserer('worksheet_assignments', {
			worksheet_id: fiche,
			status: 'active',
			title: 'Devoir essai',
			available_from: new Date(Date.now() - 86_400_000).toISOString(),
			created_by: prof.id
		});
		await inserer('worksheet_error_reports', {
			assignment_id: devoir,
			worksheet_exercise_id: exerciceDeFiche,
			student_id: lea.id,
			description: 'Coquille dans la question 1'
		});

		const chezLeProf = async () => {
			const { data, error } = await service
				.from('notifications')
				.select('message')
				.contains('target_user_ids', [prof.id])
				.eq('system_event_type', 'error_reported');
			if (error) throw new Error(error.message);
			return data;
		};
		expect(await chezLeProf()).toHaveLength(1);
		await supprimer(lea);
		expect(await chezLeProf()).toHaveLength(0);
	});
});
