/**
 * Le Polonais masqué — le serveur du duel par lien (lot 3b du chantier `qui-est-ce`)
 * ==================================================================================
 *
 * Module `src/lib/server/polonais-masque/duel.ts`, sur la base du lot 3a
 * (`20261219143731_polonais_duel_base.sql`). Décisions de David du 2026-12-19 :
 * docs/wip/qui-est-ce-progress.md (D3 à D5, D8, D12 à D17, D20 à D23).
 *
 * Ce que le fichier prouve :
 *   1. Créer : une invitation par élève (la seconde demande rend la même) ;
 *      jamais sans école, ni sans consentement parental.
 *   2. Lire : le créateur lit sa partie ; un élève de la même école voit
 *      « Léa te défie » ; une autre école et une partie inconnue donnent le MÊME
 *      refus, sans prénom.
 *   3. Rejoindre : même école seulement ; la partie démarre et s'annonce ; un
 *      troisième élève lit « déjà deux joueurs » ; une invitation expirée, « a
 *      expiré ».
 *   4. Jouer : l'arbitre du lot 1 ; réponse fausse corrigée, le questionneur
 *      rejoue (D3) ; coup hors tour et version périmée refusés ; chaque coup
 *      annonce un numéro de version, rien d'autre.
 *   5. Trappe : enregistrée sans coup (ni version, ni annonce, ni délai).
 *   6. Fin : devinette fausse perdue, abandon, 5 minutes sans jouer (D12) ;
 *      plus aucun coup ensuite ; bilan de fin.
 *   7. Le Polonais de l'autre n'est JAMAIS rendu avant la fin (clé absente).
 *   8. Mes défis en cours (D20).
 *   9. Effacement de nuit : `run_cleanup_all()` appelle `polonais_duels_purge()`.
 *  10. Packs (lot 4c, D29) : une partie porte son pack ; grille, questions,
 *      trappe et devinette suivent le pack de la PARTIE, jamais celui du client.
 *      Les figures en duel : lot 5c ; les courbes : lot 7c.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import {
	createDuel,
	DuelError,
	joinDuel,
	listMyDuels,
	playMove,
	readDuel,
	setTrap,
	type DuelActors,
	type DuelView
} from '#lib/server/polonais-masque/duel.ts';
import type { DuelAnnouncer } from '#lib/server/polonais-masque/announce.ts';
import {
	answerQuestion,
	questionFromKey,
	type Question
} from '#lib/games/polonais-masque/questions.ts';
import { CURVE_CARDS, isCurveCard } from '#lib/games/polonais-masque/curves.ts';
import { FIGURE_CARDS, isFigureCard } from '#lib/games/polonais-masque/figures.ts';
import { isFractionCard } from '#lib/games/polonais-masque/fractions.ts';

// ============================================================================
// TYPES
// ============================================================================

interface Annonce {
	duelId: string;
	event: string;
	payload: unknown;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();

const PAIR = questionFromKey('even') as Question;
const PLUS_DE_50 = questionFromKey('greater_than:50') as Question;

const INTROUVABLE = "Ce défi n'existe pas, ou il vient d'une autre école.";

// ============================================================================
// HELPERS
// ============================================================================

const annonces: Annonce[] = [];
const announce: DuelAnnouncer = async (duelId, event, payload) => {
	annonces.push({ duelId, event, payload });
};

function actors(userId: string, now?: () => Date): DuelActors {
	return { service, userId, announce, now };
}

/** Les clés exactes d'une vue de joueur avant la fin : une fuite sous un autre nom se verrait */
const CLES_VUE = [
	'kind',
	'duelId',
	'pack',
	'status',
	'version',
	'grid',
	'me',
	'opponentFirstName',
	'turn',
	'phase',
	'pendingQuestion',
	'exchanges',
	'trap',
	'mySecret',
	'expiresAt',
	'deadline',
	'end'
].sort();

async function erreur(promesse: Promise<unknown>): Promise<DuelError> {
	try {
		await promesse;
	} catch (e) {
		if (e instanceof DuelError) return e;
		throw e;
	}
	throw new Error('refus attendu, obtenu un succès');
}

function ilYA(minutes: number): string {
	return new Date(Date.now() - minutes * 60_000).toISOString();
}

/** Le Polonais d'un joueur, lu en service_role (décor des tests seulement). */
async function secretDe(duelId: string, player: 0 | 1): Promise<number> {
	const { data } = await service
		.from('polonais_duel_secrets')
		.select('card')
		.eq('duel_id', duelId)
		.eq('player', player)
		.single();
	return (data as { card: number }).card;
}

function vraieReponse(secret: number, question: Question): boolean {
	return question.kind === 'even' ? secret % 2 === 0 : secret > 50;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Le Polonais masqué — le serveur du duel', () => {
	let ecoleId: string;
	let autreEcoleId: string;
	let lea: string;
	let tom: string;
	let zoe: string;
	let etranger: string;
	let sansEcole: string;
	let sansConsentement: string;
	let prof: string;

	async function ecole(nom: string): Promise<string> {
		const { data, error } = await service
			.from('schools')
			.insert({ name: nom, city: 'Ville ZZ', country: 'France' })
			.select('id')
			.single();
		expect(error, `décor : école ${error?.message}`).toBeNull();
		return (data as { id: string }).id;
	}

	async function personne(
		role: 'student' | 'teacher',
		prenom: string,
		ecoleDe: string | null,
		extra: Record<string, unknown> = {}
	): Promise<string> {
		const p = await TestData.profile().withRole(role).create();
		const maj = await service
			.from('profiles')
			.update({ school_id: ecoleDe, firstname: prenom, lastname: 'Zed', ...extra })
			.eq('id', p.id);
		expect(maj.error, `décor : profil ${maj.error?.message}`).toBeNull();
		return p.id;
	}

	/** Efface les parties d'un élève (chaque test part de zéro). */
	async function oublier(...eleves: string[]): Promise<void> {
		const { data } = await service
			.from('polonais_duel_players')
			.select('duel_id')
			.in('student_id', eleves);
		const ids = (data ?? []).map((r) => r.duel_id);
		if (ids.length) await service.from('polonais_duels').delete().in('id', ids);
	}

	/** Partie en cours entre Léa (0) et Tom (1), par le serveur. */
	async function duelEnCours(): Promise<string> {
		await oublier(lea, tom);
		const { duelId } = await createDuel(actors(lea));
		await joinDuel(actors(tom), duelId);
		return duelId;
	}

	beforeAll(async () => {
		ecoleId = await ecole('École ZZ Polonais serveur');
		autreEcoleId = await ecole('École ZZ Polonais serveur bis');
		lea = await personne('student', 'Léa', ecoleId);
		tom = await personne('student', 'Tom', ecoleId);
		zoe = await personne('student', 'Zoé', ecoleId);
		etranger = await personne('student', 'Noé', autreEcoleId);
		sansEcole = await personne('student', 'Ilan', null);
		sansConsentement = await personne('student', 'Inès', ecoleId, {
			consent_required: true,
			consent_granted_at: null,
			consent_grace_period_ends: ilYA(60 * 24)
		});
		prof = await personne('teacher', 'Paul', ecoleId);
	}, 120_000);

	afterAll(async () => {
		await oublier(lea, tom, zoe, etranger, sansEcole, sansConsentement);
		await cleanupAllTestData();
		await service.from('schools').delete().in('id', [ecoleId, autreEcoleId]);
	});

	// ===========================================================================
	// 1. Créer
	// ===========================================================================

	describe('créer', () => {
		it('crée une invitation, et la seconde demande rend la même', async () => {
			await oublier(lea);
			const premiere = await createDuel(actors(lea));
			expect(premiere.existing).toBe(false);
			const seconde = await createDuel(actors(lea));
			expect(seconde).toEqual({
				duelId: premiere.duelId,
				existing: true,
				pack: 'entiers-2-99'
			});

			const vue = (await readDuel(actors(lea), premiere.duelId)) as DuelView;
			expect(vue.kind).toBe('duel');
			expect(vue.status).toBe('waiting');
			expect(vue.me).toBe(0);
			expect(vue.grid).toHaveLength(24);
			expect(new Set(vue.grid).size).toBe(24);
			expect(vue.grid).toContain(vue.mySecret);
			expect(vue.opponentFirstName).toBeNull();
			expect(vue.expiresAt).not.toBeNull();
		});

		it('refuse un élève sans école, un prof, un élève sans consentement', async () => {
			expect((await erreur(createDuel(actors(sansEcole)))).status).toBe(403);
			expect((await erreur(createDuel(actors(prof)))).status).toBe(403);
			const e = await erreur(createDuel(actors(sansConsentement)));
			expect(e.status).toBe(403);
			expect(e.message).toContain('Consentement parental');
		});
	});

	// ===========================================================================
	// 2. Lire et 3. Rejoindre
	// ===========================================================================

	describe('lire et rejoindre', () => {
		it('un élève de la même école voit « Léa te défie », pas la grille', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea));
			const vue = await readDuel(actors(tom), duelId);
			expect(vue).toEqual({
				kind: 'invitation',
				duelId,
				pack: 'entiers-2-99',
				creatorFirstName: 'Léa',
				expiresAt: expect.any(String)
			});
		});

		it('autre école et partie inconnue : le même refus, sans prénom', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea));
			const inconnue = '00000000-0000-4000-8000-0000000000ff';
			for (const appel of [
				() => readDuel(actors(etranger), duelId),
				() => joinDuel(actors(etranger), duelId),
				() => readDuel(actors(tom), inconnue),
				() => joinDuel(actors(tom), inconnue),
				() => readDuel(actors(sansEcole), duelId)
			]) {
				const e = await erreur(appel());
				expect(e.status).toBe(404);
				expect(e.message).toBe(INTROUVABLE);
				expect(JSON.stringify(e.details)).not.toContain('Léa');
			}
		});

		it('rejoindre démarre la partie et l’annonce ; un troisième élève est refusé', async () => {
			await oublier(lea, tom);
			const { duelId } = await createDuel(actors(lea));
			annonces.length = 0;
			const vue = await joinDuel(actors(tom), duelId);
			expect(vue.status).toBe('playing');
			expect(vue.me).toBe(1);
			expect(vue.opponentFirstName).toBe('Léa');
			expect(vue.turn).toBe(0);
			expect(vue.deadline).not.toBeNull();
			expect(annonces).toEqual([{ duelId, event: 'moved', payload: { version: vue.version } }]);

			// Rejoindre deux fois : la même partie
			expect((await joinDuel(actors(tom), duelId)).status).toBe('playing');
			// Le créateur voit maintenant le prénom de Tom
			expect(((await readDuel(actors(lea), duelId)) as DuelView).opponentFirstName).toBe('Tom');

			for (const appel of [
				() => readDuel(actors(zoe), duelId),
				() => joinDuel(actors(zoe), duelId)
			]) {
				const e = await erreur(appel());
				expect(e.status).toBe(409);
				expect(e.message).toBe('Cette partie a déjà deux joueurs.');
			}
		});

		it('double envoi de « Rejoindre » : les deux rendent la partie', async () => {
			await oublier(lea, tom);
			const { duelId } = await createDuel(actors(lea));
			const [a, b] = await Promise.all([
				joinDuel(actors(tom), duelId),
				joinDuel(actors(tom), duelId)
			]);
			expect(a.me).toBe(1);
			expect(b.me).toBe(1);
		});

		it('3 parties en cours : une quatrième est refusée, avec un message clair', async () => {
			await oublier(lea, tom, zoe);
			for (let i = 0; i < 3; i++) {
				const { duelId } = await createDuel(actors(lea));
				await joinDuel(actors(tom), duelId);
			}
			const { duelId } = await createDuel(actors(zoe));
			const e = await erreur(joinDuel(actors(tom), duelId));
			expect(e.status).toBe(409);
			expect(e.details.code).toBe('too_many_duels');
			expect(e.message).toBe('Toi ou ton camarade avez déjà 3 parties en cours.');
		});

		it('la garde constate les 5 minutes : la fin est annoncée', async () => {
			await oublier(lea, tom);
			const { duelId: dormante } = await createDuel(actors(lea));
			await joinDuel(actors(tom), dormante);
			await service
				.from('polonais_duels')
				.update({ started_at: ilYA(7), last_move_at: ilYA(6) })
				.eq('id', dormante);
			annonces.length = 0;
			await createDuel(actors(lea));
			expect(annonces.map((a) => a.duelId)).toEqual([dormante]);
		});

		it('une invitation expirée ne se rejoint plus', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea));
			await service
				.from('polonais_duels')
				.update({ created_at: ilYA(120), expires_at: ilYA(1) })
				.eq('id', duelId);
			const e = await erreur(joinDuel(actors(tom), duelId));
			expect(e.status).toBe(410);
			expect(e.message).toBe('Ce défi a expiré.');
		});

		it('un élève sans consentement ne rejoint pas', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea));
			expect((await erreur(joinDuel(actors(sansConsentement), duelId))).status).toBe(403);
		});
	});

	// ===========================================================================
	// 4. Jouer et 7. le Polonais de l'autre
	// ===========================================================================

	describe('jouer', () => {
		it('réponse fausse corrigée : le questionneur rejoue (D3) ; juste : le tour passe', async () => {
			const duelId = await duelEnCours();
			const secretTom = await secretDe(duelId, 1);
			let vue = (await readDuel(actors(lea), duelId)) as DuelView;

			vue = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: PAIR,
				version: vue.version
			});
			expect(vue.phase).toBe('answering');
			expect(vue.pendingQuestion).toEqual(PAIR);

			// Tom répond faux
			const faux = !vraieReponse(secretTom, PAIR);
			vue = await playMove(actors(tom), duelId, {
				type: 'answer',
				value: faux,
				version: vue.version
			});
			expect(vue.exchanges).toEqual([{ asker: 0, question: PAIR, given: faux, truth: !faux }]);
			vue = await playMove(actors(lea), duelId, { type: 'end_turn', version: vue.version });
			expect(vue.turn).toBe(0);
			expect(vue.phase).toBe('asking');

			// Léa repose ; Tom répond juste ; le tour passe à Tom
			vue = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: PLUS_DE_50,
				version: vue.version
			});
			const juste = vraieReponse(secretTom, PLUS_DE_50);
			vue = await playMove(actors(tom), duelId, {
				type: 'answer',
				value: juste,
				version: vue.version
			});
			vue = await playMove(actors(lea), duelId, { type: 'end_turn', version: vue.version });
			expect(vue.turn).toBe(1);
		});

		it('coup hors tour et version périmée : refusés, la partie ne bouge pas', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(tom), duelId)) as DuelView;

			const horsTour = await erreur(
				playMove(actors(tom), duelId, { type: 'ask', question: PAIR, version: vue.version })
			);
			expect(horsTour.status).toBe(409);
			expect(horsTour.details.code).toBe('not_your_turn');

			const perimee = await erreur(
				playMove(actors(lea), duelId, { type: 'ask', question: PAIR, version: vue.version - 1 })
			);
			expect(perimee.status).toBe(409);
			expect(perimee.details.code).toBe('stale');

			const apres = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(apres.version).toBe(vue.version);
			expect(apres.phase).toBe('asking');
		});

		it('deux coups simultanés sur la même version : un seul passe', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			const resultats = await Promise.allSettled([
				playMove(actors(lea), duelId, { type: 'ask', question: PAIR, version: vue.version }),
				playMove(actors(lea), duelId, { type: 'ask', question: PLUS_DE_50, version: vue.version })
			]);
			expect(resultats.filter((r) => r.status === 'fulfilled')).toHaveLength(1);
			const apres = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(apres.version).toBe(vue.version + 1);
		});

		it('un élève qui ne joue pas ne touche à rien : même refus qu’une partie inconnue', async () => {
			const duelId = await duelEnCours();
			const avant = (await readDuel(actors(lea), duelId)) as DuelView;
			for (const intrus of [zoe, etranger]) {
				for (const appel of [
					() => playMove(actors(intrus), duelId, { type: 'resign', version: avant.version }),
					() => setTrap(actors(intrus), duelId, [avant.grid[0]])
				]) {
					const e = await erreur(appel());
					expect(e.status).toBe(404);
					expect(e.message).toBe(INTROUVABLE);
				}
			}
			const apres = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(apres.version).toBe(avant.version);
			expect(apres.status).toBe('playing');
			const { data } = await service
				.from('polonais_duel_players')
				.select('trap')
				.eq('duel_id', duelId);
			expect((data ?? []).map((r) => r.trap)).toEqual([[], []]);
		});

		it('un joueur qui perd son consentement passe en lecture seule', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			const retrait = await service
				.from('profiles')
				.update({
					consent_required: true,
					consent_granted_at: null,
					consent_grace_period_ends: ilYA(60)
				})
				.eq('id', lea);
			expect(retrait.error).toBeNull();
			try {
				const coup = await erreur(
					playMove(actors(lea), duelId, { type: 'ask', question: PAIR, version: vue.version })
				);
				expect(coup.status).toBe(403);
				expect((await erreur(setTrap(actors(lea), duelId, [vue.grid[0]]))).status).toBe(403);
				expect(((await readDuel(actors(lea), duelId)) as DuelView).version).toBe(vue.version);
			} finally {
				await service.from('profiles').update({ consent_required: false }).eq('id', lea);
			}
		});

		it('chaque coup annonce un numéro de version, rien d’autre', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			annonces.length = 0;
			const apres = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: PAIR,
				version: vue.version
			});
			expect(annonces).toEqual([{ duelId, event: 'moved', payload: { version: apres.version } }]);
		});

		it('le Polonais de l’autre n’est jamais rendu avant la fin', async () => {
			const duelId = await duelEnCours();
			const secretTom = await secretDe(duelId, 1);
			const secretLea = await secretDe(duelId, 0);
			const vueLea = (await readDuel(actors(lea), duelId)) as DuelView;
			const vueTom = (await readDuel(actors(tom), duelId)) as DuelView;
			expect(vueLea.mySecret).toBe(secretLea);
			expect(vueTom.mySecret).toBe(secretTom);
			for (const vue of [vueLea, vueTom]) {
				expect(Object.keys(vue).sort()).toEqual(CLES_VUE);
				expect(vue.end).toBeNull();
			}
			const liste = await listMyDuels(actors(lea));
			expect(liste).toHaveLength(1);
			expect(Object.keys(liste[0]).sort()).toEqual(
				['duelId', 'pack', 'status', 'opponentFirstName', 'myTurn', 'expiresAt', 'deadline'].sort()
			);
		});
	});

	// ===========================================================================
	// 5. Trappe
	// ===========================================================================

	describe('trappe', () => {
		it('enregistrée sans coup : ni version, ni annonce, ni délai', async () => {
			const duelId = await duelEnCours();
			const avant = (await readDuel(actors(lea), duelId)) as DuelView;
			const { data: duel } = await service
				.from('polonais_duels')
				.select('last_move_at')
				.eq('id', duelId)
				.single();
			annonces.length = 0;

			const [a, b] = avant.grid;
			let vue = await setTrap(actors(lea), duelId, [a, b]);
			expect(vue.trap).toEqual([
				{ card: a, afterExchange: null },
				{ card: b, afterExchange: null }
			]);
			vue = await setTrap(actors(lea), duelId, [b]);
			expect(vue.trap).toEqual([{ card: b, afterExchange: null }]);
			expect(vue.version).toBe(avant.version);
			expect(annonces).toEqual([]);

			const { data: apres } = await service
				.from('polonais_duels')
				.select('last_move_at')
				.eq('id', duelId)
				.single();
			expect(apres?.last_move_at).toBe(duel?.last_move_at);

			// Tom ne voit pas la trappe de Léa
			expect(((await readDuel(actors(tom), duelId)) as DuelView).trap).toEqual([]);
		});

		it('une carte ajoutée après une réponse est datée de cet échange (bilan D4)', async () => {
			const duelId = await duelEnCours();
			const secretTom = await secretDe(duelId, 1);
			let vue = (await readDuel(actors(lea), duelId)) as DuelView;
			vue = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: PAIR,
				version: vue.version
			});
			vue = await playMove(actors(tom), duelId, {
				type: 'answer',
				value: vraieReponse(secretTom, PAIR),
				version: vue.version
			});
			// Une carte encore possible (même parité que le Polonais de Tom), et une éliminée
			const possible = vue.grid.find((c) => c !== secretTom && c % 2 === secretTom % 2) as number;
			const eliminee = vue.grid.find((c) => c % 2 !== secretTom % 2) as number;
			vue = await setTrap(actors(lea), duelId, [possible, eliminee]);
			expect(vue.trap).toEqual([
				{ card: possible, afterExchange: 0 },
				{ card: eliminee, afterExchange: 0 }
			]);
			const fin = await playMove(actors(lea), duelId, { type: 'resign', version: vue.version });
			expect(fin.end?.wrongTraps).toEqual([
				{
					card: possible,
					exchanges: [
						{
							asker: 0,
							question: PAIR,
							given: vraieReponse(secretTom, PAIR),
							truth: vraieReponse(secretTom, PAIR)
						}
					]
				}
			]);
		});

		it('une carte hors de la grille est refusée', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			const dehors = [...Array(98).keys()].map((i) => i + 2).find((n) => !vue.grid.includes(n));
			const e = await erreur(setTrap(actors(lea), duelId, [dehors as number]));
			expect(e.status).toBe(400);
		});
	});

	// ===========================================================================
	// 6. Fin
	// ===========================================================================

	describe('fin de partie', () => {
		it('devinette fausse : perdue ; les deux Polonais et le bilan ; plus aucun coup', async () => {
			const duelId = await duelEnCours();
			const secretTom = await secretDe(duelId, 1);
			const secretLea = await secretDe(duelId, 0);
			let vue = (await readDuel(actors(lea), duelId)) as DuelView;
			// Léa passe le Polonais de Tom à la trappe avant toute question : erreur au bilan
			await setTrap(actors(lea), duelId, [secretTom]);
			const fausse = vue.grid.find((c) => c !== secretTom && c !== secretLea) as number;
			vue = await playMove(actors(lea), duelId, {
				type: 'guess',
				card: fausse,
				version: vue.version
			});

			expect(vue.status).toBe('finished');
			expect(vue.end).toEqual({
				winner: 1,
				reason: 'wrong_guess',
				opponentSecret: secretTom,
				wrongTraps: [{ card: secretTom, exchanges: [] }],
				// La gidouille (lot 6) va au gagnant, Tom : rien pour Léa
				reward: null
			});
			const vueTom = (await readDuel(actors(tom), duelId)) as DuelView;
			expect(vueTom.end?.opponentSecret).toBe(secretLea);
			expect(vueTom.end?.winner).toBe(1);

			const e = await erreur(
				playMove(actors(tom), duelId, { type: 'ask', question: PAIR, version: vueTom.version })
			);
			expect(e.status).toBe(409);
			expect(e.details.code).toBe('game_over');
			expect((await erreur(setTrap(actors(lea), duelId, []))).status).toBe(409);
		});

		it('devinette juste : gagnée', async () => {
			const duelId = await duelEnCours();
			const secretTom = await secretDe(duelId, 1);
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			const fin = await playMove(actors(lea), duelId, {
				type: 'guess',
				card: secretTom,
				version: vue.version
			});
			expect(fin.end?.winner).toBe(0);
			expect(fin.end?.reason).toBe('found');
		});

		it('abandon : l’autre gagne, à tout moment', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(tom), duelId)) as DuelView;
			const fin = await playMove(actors(tom), duelId, { type: 'resign', version: vue.version });
			expect(fin.end).toMatchObject({ winner: 0, reason: 'resigned' });
		});

		it('5 minutes sans jouer : celui qui devait jouer perd, à la relecture (D12)', async () => {
			const duelId = await duelEnCours();
			await service
				.from('polonais_duels')
				.update({ started_at: ilYA(7), last_move_at: ilYA(6) })
				.eq('id', duelId);
			annonces.length = 0;
			const vue = (await readDuel(actors(tom), duelId)) as DuelView;
			expect(vue.status).toBe('finished');
			expect(vue.end).toMatchObject({ winner: 1, reason: 'timeout' });
			expect(annonces).toEqual([{ duelId, event: 'moved', payload: { version: vue.version } }]);

			// Une fin déjà constatée n'est jamais réannoncée
			annonces.length = 0;
			await readDuel(actors(lea), duelId);
			await listMyDuels(actors(lea));
			expect(annonces).toEqual([]);
		});

		it('5 minutes sans répondre : celui qui devait répondre perd (D12)', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			await playMove(actors(lea), duelId, { type: 'ask', question: PAIR, version: vue.version });
			await service
				.from('polonais_duels')
				.update({ started_at: ilYA(7), last_move_at: ilYA(6) })
				.eq('id', duelId);
			const fin = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(fin.end).toMatchObject({ winner: 0, reason: 'timeout' });
		});

		it('un coup lu à temps mais écrit après les 5 minutes est refusé (stale)', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			// La lecture se fait à temps (horloge de la base) ; l'écriture, 6 minutes plus tard
			const plusTard = () => new Date(Date.now() + 6 * 60_000);
			const e = await erreur(
				playMove(actors(lea, plusTard), duelId, {
					type: 'ask',
					question: PAIR,
					version: vue.version
				})
			);
			expect(e.status).toBe(409);
			expect(e.details.code).toBe('stale');
			const apres = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(apres.version).toBe(vue.version);
			expect(apres.phase).toBe('asking');
		});
	});

	// ===========================================================================
	// 8. Mes défis en cours
	// ===========================================================================

	describe('mes défis en cours', () => {
		it('l’invitation ouverte et les parties en cours, avec le prénom de l’autre', async () => {
			await oublier(lea, tom, zoe);
			const { duelId: enCours } = await createDuel(actors(lea));
			await joinDuel(actors(tom), enCours);
			const { duelId: invitation } = await createDuel(actors(lea));

			const liste = await listMyDuels(actors(lea));
			expect(liste).toHaveLength(2);
			const partie = liste.find((d) => d.duelId === enCours);
			expect(partie).toMatchObject({
				status: 'playing',
				opponentFirstName: 'Tom',
				myTurn: true
			});
			expect(liste.find((d) => d.duelId === invitation)).toMatchObject({
				status: 'waiting',
				opponentFirstName: null
			});
			expect((await listMyDuels(actors(tom)))[0]).toMatchObject({ myTurn: false });
			expect(await listMyDuels(actors(zoe))).toEqual([]);
		});
	});

	// ===========================================================================
	// 10. Packs (lot 4c)
	// ===========================================================================

	describe('packs', () => {
		/** Partie de fractions en cours entre Léa (0) et Tom (1). */
		async function duelDeFractions(): Promise<{ duelId: string; vue: DuelView }> {
			await oublier(lea, tom);
			const { duelId } = await createDuel(actors(lea), 'fractions');
			const vue = await joinDuel(actors(tom), duelId);
			return { duelId, vue };
		}

		it('sans pack choisi : les entiers de 2 à 99, comme les parties d’avant les packs', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea));
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(vue.pack).toBe('entiers-2-99');
			const { data } = await service
				.from('polonais_duels')
				.select('pack')
				.eq('id', duelId)
				.single();
			expect(data?.pack).toBe('integers_2_99');
		});

		it('une invitation de fractions : grille du pack, pack lu par l’invité et dans la liste', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea), 'fractions');
			const { data } = await service
				.from('polonais_duels')
				.select('pack')
				.eq('id', duelId)
				.single();
			expect(data?.pack).toBe('fractions');

			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(vue.pack).toBe('fractions');
			expect(vue.grid).toHaveLength(24);
			expect(vue.grid.every(isFractionCard)).toBe(true);
			expect(vue.grid).toContain(vue.mySecret);

			expect(await readDuel(actors(tom), duelId)).toMatchObject({
				kind: 'invitation',
				pack: 'fractions'
			});
			expect((await listMyDuels(actors(lea)))[0]).toMatchObject({ duelId, pack: 'fractions' });
		});

		it('une invitation déjà ouverte est rendue avec SON pack, même si un autre est demandé', async () => {
			await oublier(lea);
			const premiere = await createDuel(actors(lea));
			expect(premiere).toMatchObject({ existing: false, pack: 'entiers-2-99' });
			const seconde = await createDuel(actors(lea), 'fractions');
			expect(seconde).toEqual({
				duelId: premiere.duelId,
				existing: true,
				pack: 'entiers-2-99'
			});
		});

		it('une partie de fractions se joue jusqu’au bout : question, trappe, devinette', async () => {
			const { duelId, vue: depart } = await duelDeFractions();
			expect(depart.pack).toBe('fractions');
			const entier = questionFromKey('frac_integer', 'fractions') as Question;

			let vue = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: entier,
				version: depart.version
			});
			const secretTom = await secretDe(duelId, 1);
			vue = await playMove(actors(tom), duelId, {
				type: 'answer',
				value: answerQuestion(secretTom, entier),
				version: vue.version
			});
			expect(vue.exchanges[0].question).toEqual(entier);

			// Trappe : une carte de fractions de la grille, autre que le Polonais de Tom
			const carte = depart.grid.find((c) => c !== secretTom) as number;
			const apresTrappe = await setTrap(actors(lea), duelId, [carte]);
			expect(apresTrappe.trap.map((m) => m.card)).toEqual([carte]);

			vue = await playMove(actors(lea), duelId, { type: 'end_turn', version: vue.version });
			const secretLea = await secretDe(duelId, 0);
			const fin = await playMove(actors(tom), duelId, {
				type: 'guess',
				card: secretLea,
				version: vue.version
			});
			expect(fin.status).toBe('finished');
			expect(fin.end).toMatchObject({ winner: 1, reason: 'found', opponentSecret: secretLea });
		});

		it('une question des entiers est refusée dans une partie de fractions', async () => {
			const { duelId, vue } = await duelDeFractions();
			const e = await erreur(
				playMove(actors(lea), duelId, { type: 'ask', question: PAIR, version: vue.version })
			);
			expect(e.status).toBe(400);
			expect(e.details).toMatchObject({ code: 'unknown_question' });
		});

		it('une question des fractions est refusée dans une partie des entiers', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			const e = await erreur(
				playMove(actors(lea), duelId, {
					type: 'ask',
					question: questionFromKey('frac_integer', 'fractions') as Question,
					version: vue.version
				})
			);
			expect(e.status).toBe(400);
			expect(e.details).toMatchObject({ code: 'unknown_question' });
		});

		it('une carte hors de la grille de fractions est refusée, à la trappe comme en devinette', async () => {
			const { duelId, vue } = await duelDeFractions();
			const dehors = Array.from({ length: 162 }, (_, i) => i).find((c) => !vue.grid.includes(c));
			expect(dehors).toBeDefined();
			expect((await erreur(setTrap(actors(lea), duelId, [dehors as number]))).status).toBe(400);
			const e = await erreur(
				playMove(actors(lea), duelId, {
					type: 'guess',
					card: dehors as number,
					version: vue.version
				})
			);
			expect(e.status).toBe(400);
		});
	});

	// ===========================================================================
	// 10 bis. Le pack des figures (lot 5c)
	// ===========================================================================

	describe('pack des figures', () => {
		/** Partie de figures en cours entre Léa (0) et Tom (1). */
		async function duelDeFigures(): Promise<{ duelId: string; vue: DuelView }> {
			await oublier(lea, tom);
			const { duelId } = await createDuel(actors(lea), 'figures');
			const vue = await joinDuel(actors(tom), duelId);
			return { duelId, vue };
		}

		it('une invitation de figures : rangée « figures », grille du pack, pack lu par l’invité', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea), 'figures');
			const { data } = await service
				.from('polonais_duels')
				.select('pack')
				.eq('id', duelId)
				.single();
			expect(data?.pack).toBe('figures');

			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(vue.pack).toBe('figures');
			expect(vue.grid).toHaveLength(24);
			expect(vue.grid.every(isFigureCard)).toBe(true);
			expect(vue.grid).toContain(vue.mySecret);

			expect(await readDuel(actors(tom), duelId)).toMatchObject({
				kind: 'invitation',
				pack: 'figures'
			});
			expect((await listMyDuels(actors(lea)))[0]).toMatchObject({ duelId, pack: 'figures' });
		});

		it('une partie de figures se joue jusqu’au bout : question, trappe, devinette', async () => {
			const { duelId, vue: depart } = await duelDeFigures();
			const angleDroit = questionFromKey('fig_right_angle', 'figures') as Question;
			expect(angleDroit).toBeDefined();

			let vue = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: angleDroit,
				version: depart.version
			});
			const secretTom = await secretDe(duelId, 1);
			vue = await playMove(actors(tom), duelId, {
				type: 'answer',
				value: answerQuestion(secretTom, angleDroit),
				version: vue.version
			});
			expect(vue.exchanges[0].question).toEqual(angleDroit);

			const carte = depart.grid.find((c) => c !== secretTom) as number;
			const apresTrappe = await setTrap(actors(lea), duelId, [carte]);
			expect(apresTrappe.trap.map((m) => m.card)).toEqual([carte]);

			vue = await playMove(actors(lea), duelId, { type: 'end_turn', version: vue.version });
			const secretLea = await secretDe(duelId, 0);
			const fin = await playMove(actors(tom), duelId, {
				type: 'guess',
				card: secretLea,
				version: vue.version
			});
			expect(fin.status).toBe('finished');
			expect(fin.end).toMatchObject({ winner: 1, reason: 'found', opponentSecret: secretLea });
		});

		it('une question des fractions est refusée dans une partie de figures', async () => {
			const { duelId, vue } = await duelDeFigures();
			const e = await erreur(
				playMove(actors(lea), duelId, {
					type: 'ask',
					question: questionFromKey('frac_integer', 'fractions') as Question,
					version: vue.version
				})
			);
			expect(e.status).toBe(400);
			expect(e.details).toMatchObject({ code: 'unknown_question' });
		});

		it('une question des figures est refusée dans une partie des entiers', async () => {
			const duelId = await duelEnCours();
			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			const e = await erreur(
				playMove(actors(lea), duelId, {
					type: 'ask',
					question: questionFromKey('fig_right_angle', 'figures') as Question,
					version: vue.version
				})
			);
			expect(e.status).toBe(400);
			expect(e.details).toMatchObject({ code: 'unknown_question' });
		});

		it('une carte hors de la grille de figures est refusée, à la trappe comme en devinette', async () => {
			const { duelId, vue } = await duelDeFigures();
			// Une figure du catalogue absente de la grille, puis un numéro hors du catalogue
			const dehors = FIGURE_CARDS.map((_, i) => i).find((c) => !vue.grid.includes(c));
			expect(dehors).toBeDefined();
			for (const carte of [dehors as number, FIGURE_CARDS.length]) {
				expect((await erreur(setTrap(actors(lea), duelId, [carte]))).status).toBe(400);
				const e = await erreur(
					playMove(actors(lea), duelId, { type: 'guess', card: carte, version: vue.version })
				);
				expect(e.status).toBe(400);
			}
		});
	});

	// ===========================================================================
	// 10 ter. Le pack des courbes (lot 7c)
	// ===========================================================================

	describe('pack des courbes', () => {
		/** Partie de courbes en cours entre Léa (0) et Tom (1). */
		async function duelDeCourbes(): Promise<{ duelId: string; vue: DuelView }> {
			await oublier(lea, tom);
			const { duelId } = await createDuel(actors(lea), 'courbes');
			const vue = await joinDuel(actors(tom), duelId);
			return { duelId, vue };
		}

		it('une invitation de courbes : rangée « courbes », grille du pack, pack lu par l’invité', async () => {
			await oublier(lea);
			const { duelId } = await createDuel(actors(lea), 'courbes');
			const { data } = await service
				.from('polonais_duels')
				.select('pack')
				.eq('id', duelId)
				.single();
			expect(data?.pack).toBe('courbes');

			const vue = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(vue.pack).toBe('courbes');
			expect(vue.grid).toHaveLength(24);
			expect(vue.grid.every(isCurveCard)).toBe(true);
			expect(vue.grid).toContain(vue.mySecret);

			expect(await readDuel(actors(tom), duelId)).toMatchObject({
				kind: 'invitation',
				pack: 'courbes'
			});
			expect((await listMyDuels(actors(lea)))[0]).toMatchObject({ duelId, pack: 'courbes' });
		});

		it('une partie de courbes se joue jusqu’au bout : question, trappe, devinette', async () => {
			const { duelId, vue: depart } = await duelDeCourbes();
			const croissante = questionFromKey('curve_increasing', 'courbes') as Question;
			expect(croissante).toBeDefined();

			let vue = await playMove(actors(lea), duelId, {
				type: 'ask',
				question: croissante,
				version: depart.version
			});
			const secretTom = await secretDe(duelId, 1);
			vue = await playMove(actors(tom), duelId, {
				type: 'answer',
				value: answerQuestion(secretTom, croissante),
				version: vue.version
			});
			expect(vue.exchanges[0].question).toEqual(croissante);

			const carte = depart.grid.find((c) => c !== secretTom) as number;
			const apresTrappe = await setTrap(actors(lea), duelId, [carte]);
			expect(apresTrappe.trap.map((m) => m.card)).toEqual([carte]);

			vue = await playMove(actors(lea), duelId, { type: 'end_turn', version: vue.version });
			const secretLea = await secretDe(duelId, 0);
			const fin = await playMove(actors(tom), duelId, {
				type: 'guess',
				card: secretLea,
				version: vue.version
			});
			expect(fin.status).toBe('finished');
			expect(fin.end).toMatchObject({ winner: 1, reason: 'found', opponentSecret: secretLea });
		});

		it('une question des figures est refusée dans une partie de courbes, et l’inverse', async () => {
			const { duelId, vue } = await duelDeCourbes();
			const e = await erreur(
				playMove(actors(lea), duelId, {
					type: 'ask',
					question: questionFromKey('fig_right_angle', 'figures') as Question,
					version: vue.version
				})
			);
			expect(e.status).toBe(400);
			expect(e.details).toMatchObject({ code: 'unknown_question' });

			const duelEntiers = await duelEnCours();
			const vueEntiers = (await readDuel(actors(lea), duelEntiers)) as DuelView;
			const e2 = await erreur(
				playMove(actors(lea), duelEntiers, {
					type: 'ask',
					question: questionFromKey('curve_increasing', 'courbes') as Question,
					version: vueEntiers.version
				})
			);
			expect(e2.status).toBe(400);
			expect(e2.details).toMatchObject({ code: 'unknown_question' });
		});

		it('une carte hors de la grille de courbes est refusée, à la trappe comme en devinette', async () => {
			const { duelId, vue } = await duelDeCourbes();
			// Une courbe du catalogue absente de la grille, puis un numéro hors du catalogue
			const dehors = CURVE_CARDS.map((_, i) => i).find((c) => !vue.grid.includes(c));
			expect(dehors).toBeDefined();
			for (const carte of [dehors as number, CURVE_CARDS.length]) {
				expect((await erreur(setTrap(actors(lea), duelId, [carte]))).status).toBe(400);
				const e = await erreur(
					playMove(actors(lea), duelId, { type: 'guess', card: carte, version: vue.version })
				);
				expect(e.status).toBe(400);
			}
		});
	});

	// ===========================================================================
	// 9. Effacement de nuit
	// ===========================================================================

	describe('effacement de nuit', () => {
		it('run_cleanup_all efface les parties finies depuis 30 jours', async () => {
			const vieille = await duelEnCours();
			const vue = (await readDuel(actors(lea), vieille)) as DuelView;
			await playMove(actors(lea), vieille, { type: 'resign', version: vue.version });
			await service
				.from('polonais_duels')
				.update({
					created_at: ilYA(60 * 24 * 32),
					expires_at: ilYA(60 * 24 * 32 - 60),
					started_at: ilYA(60 * 24 * 32 - 1),
					last_move_at: ilYA(60 * 24 * 32 - 2),
					finished_at: ilYA(60 * 24 * 31)
				})
				.eq('id', vieille);

			await oublier(zoe);
			const recente = (await createDuel(actors(zoe))).duelId;

			const { error } = await service.rpc('run_cleanup_all');
			expect(error).toBeNull();

			const { data } = await service
				.from('polonais_duels')
				.select('id')
				.in('id', [vieille, recente]);
			expect((data ?? []).map((r) => r.id)).toEqual([recente]);
		});
	});
});
