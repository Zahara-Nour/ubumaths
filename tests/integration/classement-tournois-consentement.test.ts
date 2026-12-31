/**
 * Classement d'un tournoi de démineur : consentement parental et prénom seul
 * ==========================================================================
 *
 * Décisions de David (2026-12-28) :
 *   1. un élève sans consentement parental valide voit le tournoi, mais aucun autre participant :
 *      ni par le classement, ni par les parties du tournoi, ni par leur fiche ;
 *   2. les autres élèves lisent le prénom des participants, sans leur nom ;
 *   3. le prof garde prénom et nom.
 *
 * La rivale est d'une autre classe que les lecteurs : seule la règle « co-participants de
 * tournoi » ouvre sa fiche.
 *
 * Sans la migration `classement_tournois_consentement`, les cas « sans consentement », « grâce
 * dépassée » et « sans nom » sont rouges ; les autres sont des témoins.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { sansReglesEntreEleves } from '../helpers/database/profils-fermes';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const NOM_ECOLE = 'zz-école tournois consentement';
const NOM_TOURNOI = 'zz-tournoi consentement';

/** Consentement de chaque lecteur, tous élèves ; valeurs SQL */
const ELEVES = {
	sansConsentement: { requis: true, accorde: 'null', grace: 'null' },
	graceDepassee: { requis: true, accorde: 'null', grace: "now() - interval '1 day'" },
	graceEnCours: { requis: true, accorde: 'null', grace: "now() + interval '1 day'" },
	accorde: { requis: true, accorde: 'now()', grace: 'null' },
	nonRequis: { requis: false, accorde: 'null', grace: 'null' }
} as const;
type Eleve = keyof typeof ELEVES;
const FERMES: Eleve[] = ['sansConsentement', 'graceDepassee'];
const OUVERTS: Eleve[] = ['graceEnCours', 'accorde', 'nonRequis'];

async function connecter(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion : ${error.message}`);
	return client;
}

describe('Classement d’un tournoi de démineur : qui lit quoi', () => {
	let ecole: string;
	let tournoi: string;
	let rivale: string;
	let prof: SupabaseClient<Database>;
	const ids = {} as Record<Eleve, string>;
	const clients = {} as Record<Eleve, SupabaseClient<Database>>;

	const classement = (c: SupabaseClient<Database>) =>
		c
			.from('minesweeper_tournament_standings')
			.select('student_id, firstname, lastname, position')
			.eq('tournament_id', tournoi)
			.order('position');
	const parties = (c: SupabaseClient<Database>) =>
		c.from('minesweeper_tournament_games').select('student_id').eq('tournament_id', tournoi);

	beforeAll(async () => {
		await cleanupAllTestData();
		const pg = await getPostgresClient();
		await pg.query('delete from minesweeper_tournaments where name = $1', [NOM_TOURNOI]);
		await pg.query('delete from schools where name = $1', [NOM_ECOLE]);
		const un = async (sql: string, valeurs: unknown[]) =>
			(await pg.query<{ id: string }>(sql, valeurs)).rows[0].id;

		ecole = await un(
			`insert into schools (name, city, country) values ($1, 'zz', 'zz') returning id`,
			[NOM_ECOLE]
		);
		const compteProf = await TestData.profile().withRole('teacher').create();
		const classes: string[] = [];
		for (const nom of ['zz-A', 'zz-B']) {
			classes.push(
				await un(
					`insert into classes (name, join_code, school_id)
					 values ($1, 'ZZ' || substr(md5(random()::text), 1, 8), $2) returning id`,
					[nom, ecole]
				)
			);
		}
		tournoi = await un(
			`insert into minesweeper_tournaments
			   (creator_id, creator_role, scope, name, difficulty, start_date, end_date, status)
			 values ($1, 'teacher', 'classes', $2, 'beginner',
			   now() - interval '1 day', now() + interval '1 day', 'active') returning id`,
			[compteProf.id, NOM_TOURNOI]
		);
		for (const classe of classes) {
			await pg.query(
				'insert into minesweeper_tournament_classes (tournament_id, class_id) values ($1, $2)',
				[tournoi, classe]
			);
		}

		/** Élève inscrit, avec une partie gagnée ; le consentement se règle après (garde d'écriture) */
		const inscrire = async (classe: string, prenom: string, score: number) => {
			const compte = await TestData.profile().withRole('student').create();
			await pg.query(
				`update profiles set school_id = $1, firstname = $2, lastname = 'Nomfictif',
				        consent_required = false where id = $3`,
				[ecole, prenom, compte.id]
			);
			await pg.query(
				`insert into class_members (class_id, student_id, status) values ($1, $2, 'active')`,
				[classe, compte.id]
			);
			await pg.query(
				`insert into minesweeper_tournament_games
				   (tournament_id, student_id, game_number, seed, status, time_seconds, grid_3bv, score, completed_at)
				 values ($1, $2, 1, $4, 'won', 30, 20, $3, now())`,
				[tournoi, compte.id, score, `tournament-${tournoi}-game-1`]
			);
			return compte;
		};

		rivale = (await inscrire(classes[1], 'Rivale', 200)).id;
		let score = 100;
		for (const nom of Object.keys(ELEVES) as Eleve[]) {
			const { requis, accorde, grace } = ELEVES[nom];
			const compte = await inscrire(classes[0], nom, score--);
			await pg.query(
				`update profiles set consent_required = $1, consent_granted_at = ${accorde},
				        consent_grace_period_ends = ${grace} where id = $2`,
				[requis, compte.id]
			);
			ids[nom] = compte.id;
			clients[nom] = await connecter(compte.email);
		}
		prof = await connecter(compteProf.email);
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query('delete from minesweeper_tournaments where name = $1', [NOM_TOURNOI]);
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [ecole]);
	});

	describe.each(FERMES)('%s', (nom) => {
		it('classement : aucun autre participant', async () => {
			const { data, error } = await classement(clients[nom]);
			expect(error).toBeNull();
			expect(data!.filter((l) => l.student_id !== ids[nom])).toEqual([]);
		});

		it('parties : les siennes seulement', async () => {
			const { data, error } = await parties(clients[nom]);
			expect(error).toBeNull();
			expect(data).toEqual([{ student_id: ids[nom] }]);
		});

		it('fiche d’une co-participante d’une autre classe : fermée', async () => {
			const { data, error } = await clients[nom].from('profiles').select('id').eq('id', rivale);
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('le tournoi reste visible', async () => {
			const { data } = await clients[nom]
				.from('minesweeper_tournaments')
				.select('id')
				.eq('id', tournoi);
			expect(data).toHaveLength(1);
		});
	});

	describe.each(OUVERTS)('%s', (nom) => {
		it('classement complet, la rivale en tête', async () => {
			const { data, error } = await classement(clients[nom]);
			expect(error).toBeNull();
			expect(data).toHaveLength(6);
			expect(data![0]).toMatchObject({ student_id: rivale, firstname: 'Rivale', position: 1 });
			expect((await parties(clients[nom])).data).toHaveLength(6);
		});

		it('sans nom', async () => {
			const { data } = await classement(clients[nom]);
			expect(data!.map((l) => l.lastname)).toEqual(Array(6).fill(null));
		});
	});

	it('prof : prénom et nom de chacun', async () => {
		const { data, error } = await classement(prof);
		expect(error).toBeNull();
		expect(data).toHaveLength(6);
		expect(data![0]).toMatchObject({ firstname: 'Rivale', lastname: 'Nomfictif' });
	});

	describe('sans les règles de `profiles` entre élèves', () => {
		const lire = (qui: string | null) =>
			sansReglesEntreEleves(qui, async (pg) => {
				const { rows } = await pg.query<{ firstname: string; lastname: string | null }>(
					`select firstname, lastname from minesweeper_tournament_standings
					 where tournament_id = $1 order by position`,
					[tournoi]
				);
				return rows;
			});

		it('un élève lit toujours le prénom de tous les participants, sans leur nom', async () => {
			const lignes = await lire(ids.accorde);
			expect(lignes).toHaveLength(Object.keys(ELEVES).length + 1);
			expect(lignes[0]).toEqual({ firstname: 'Rivale', lastname: null });
		});

		it('un élève sans consentement ne lit que sa ligne', async () => {
			expect(await lire(ids.sansConsentement)).toHaveLength(1);
		});

		/** `finalize_tournament` lit cette vue sans session : zéro ligne = aucune récompense. */
		it('sans session, la distribution des récompenses voit tous les participants', async () => {
			expect(await lire(null)).toHaveLength(Object.keys(ELEVES).length + 1);
		});
	});
});
