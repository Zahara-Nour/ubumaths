/**
 * `pnpm nuit` : la tâche de nuit unique (preuves des écarts, vérifications à
 * l'écran sur les six navigateurs, gardes de doc)
 * ==========================================================================
 *
 * Gardé ici (phase 0 validée par David le 2026-11-25) :
 * - David n'est prévenu que d'un rouge NOUVEAU : un test déjà rouge la veille,
 *   une preuve déjà cassée, une garde déjà rouge ne renotifient pas ;
 * - une preuve verte barrée ne notifie pas ;
 * - une étape qui n'a pas pu tourner est un rouge nouveau, une fois : la même
 *   panne la nuit suivante ne renotifie pas ;
 * - la veille en panne ne fait pas oublier ce qui était rouge avant elle ;
 * - le bilan dit les écarts clos, les preuves cassées, les écarts entrés au
 *   registre depuis la veille, les tests rouges et les gardes.
 *
 * Défauts corrigés (phase 0 validée par David le 2026-11-27) :
 * - une panne qui dure renotifie tous les 7 jours (rappel) ;
 * - un rouge vert au second essai est « instable » : ni rouge ni notifié ;
 * - la notification dit combien de rouges nouveaux ; la première nuit le dit ;
 * - un second `--lancer` le même jour ne touche pas au bilan de la nuit.
 *
 * Défaut 10 (validé par David le 2026-11-29 : « oui fais le ») :
 * - une nuit tuée en route (verrou laissé, aucun bilan à sa date) est dite par
 *   `pnpm nuit` dès le matin, puis par le bilan et la notification de la nuit
 *   suivante, même sans rouge nouveau ; un essai tué en route ne compte pas.
 *
 * Défaut 11 (validé par David le 2026-11-30 : « oui corrige le ») :
 * - la nuit morte est notifiée dès le DÉPART de la nuit suivante, pas à sa fin :
 *   deux nuits mortes de suite ne laissent plus David sans nouvelle ;
 * - notifiée au départ, elle ne l'est pas une seconde fois à la fin ; la
 *   notification de départ ratée, la fin la reprend (comme avant).
 *
 * Défaut 12 (validé par David le 2026-12-02 : « je te suis ») :
 * - internet coupé à 2 h (nuit du 2026-12-02, coupure d'une heure) : le
 *   `git fetch` de la préparation est réessayé, pause entre deux essais, pendant
 *   1 h 30 au plus, avant de dire la nuit en panne ; la panne dit combien
 *   d'essais ont été faits.
 *
 * Nuit du 2026-12-27 (validé par David le 2026-12-27) :
 * - une relance de Dependabot n'est dite faite que s'il l'a lue (son 👍) ; sinon elle est
 *   renvoyée une fois, puis dite « pas lue » ;
 * - une commande en échec dit sa vraie cause, pas la ligne de pnpm qui la suit.
 */

import { spawn, spawnSync } from 'node:child_process';
import { createServer } from 'node:http';
import { existsSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { afterEach, describe, it, expect } from 'vitest';
import {
	countAlerts,
	commentId,
	deliveredNotice,
	deadNight,
	failureLine,
	relaunchUntilRead,
	faillesLine,
	faillesPrBody,
	formatSummary,
	installedVersions,
	isMonday,
	majorBumps,
	lockMajors,
	lockMajorBumps,
	auditFixFailed,
	parseAudit,
	parseDependencyPrs,
	parseFaillesPr,
	toRelaunch,
	parseOverrides,
	coveredOverrides,
	overrideChanges,
	liftedPins,
	pinnedLines,
	restorePins,
	removeOverrides,
	lockVersions,
	lockRegressions,
	prState,
	gitLockLeft,
	isNight,
	lockIsStale,
	lockText,
	readLock,
	mergeReplay,
	nightVerifsArgs,
	SURFACES_BEFORE_WEBKIT,
	SURFACES_DURING_WEBKIT,
	surfaceCount,
	webkitHold,
	webkitRunaway,
	notificationPhrase,
	notifiedOutages,
	readSauvegarde,
	struckIds,
	newGaps,
	newReds,
	parseReverify,
	parseArgs,
	playwrightTests,
	processTree,
	readReplay,
	redsToNotify,
	staleDays,
	withPatience,
	triageCommand,
	triageDecision,
	triageLine,
	triageNote,
	type FaillesData,
	type Night
} from '../nuit/logique.ts';
import { parseArgs as parsePrevenirArgs } from '../prevenir/logique.ts';
import { VERIFS_PROJECTS } from '../../e2e/verifs/projets.ts';

const TEST_A = 'iphone › atelier.spec.ts › barre de l’Atelier';
const TEST_B = 'ordinateur-chrome › carnet.spec.ts › carnet › première page';

function night(changes: Partial<Night> = {}): Night {
	return {
		date: '2026-11-26',
		commit: 'abc1234',
		proofs: {
			ok: true,
			data: { struck: [], pushFailure: null, broken: [], open: ['V35', 'L9'] }
		},
		verifs: { ok: true, data: { tests: { [TEST_A]: 'green', [TEST_B]: 'green' } } },
		guards: { ok: true, data: [{ name: 'docs:check-links', ok: true, detail: '' }] },
		...changes
	};
}

function verifs(tests: Record<string, 'green' | 'red' | 'skipped'>): Night['verifs'] {
	return { ok: true, data: { tests } };
}

describe('playwrightTests', () => {
	const report = {
		suites: [
			{
				title: 'atelier.spec.ts',
				file: 'atelier.spec.ts',
				specs: [
					{
						title: 'barre de l’Atelier',
						file: 'atelier.spec.ts',
						tests: [
							{ projectName: 'iphone', status: 'unexpected' },
							{ projectName: 'ordinateur-chrome', status: 'expected' }
						]
					}
				],
				suites: [
					{
						title: 'carnet',
						file: 'atelier.spec.ts',
						specs: [
							{
								title: 'première page',
								file: 'atelier.spec.ts',
								tests: [
									{ projectName: 'iphone', status: 'skipped' },
									{ projectName: 'android', status: 'flaky' }
								]
							}
						]
					}
				]
			}
		]
	};

	it('un verdict par test et par navigateur, groupes compris', () => {
		expect(playwrightTests(report)).toEqual({
			'iphone › atelier.spec.ts › barre de l’Atelier': 'red',
			'ordinateur-chrome › atelier.spec.ts › barre de l’Atelier': 'green',
			'iphone › atelier.spec.ts › carnet › première page': 'skipped',
			'android › atelier.spec.ts › carnet › première page': 'red'
		});
	});

	it.each([[null], ['texte'], [{}], [{ suites: 'x' }], [{ suites: [{ specs: [{}] }] }]])(
		'compte rendu illisible : null (%j)',
		(value) => {
			expect(playwrightTests(value)).toBeNull();
		}
	);

	it('un fichier qui ne se charge pas est un rouge, pas un silence', () => {
		const broken = { ...report, errors: [{ message: 'SyntaxError: x\n    at carnet.spec.ts:3' }] };
		expect(playwrightTests(broken)).toMatchObject({
			'erreur de chargement › SyntaxError: x': 'red'
		});
	});

	it('deux tests de même nom : le pire verdict est gardé', () => {
		const spec = (status: string): unknown => ({
			title: 't',
			file: 'a.spec.ts',
			tests: [{ projectName: 'iphone', status }]
		});
		const twice = {
			suites: [{ title: 'a.spec.ts', specs: [spec('unexpected'), spec('expected')] }]
		};
		expect(playwrightTests(twice)).toEqual({ 'iphone › a.spec.ts › t': 'red' });
	});

	it('aucun test joué : null, une suite vide ne prouve rien', () => {
		expect(playwrightTests({ suites: [] })).toBeNull();
	});
});

describe('newReds', () => {
	it('tout vert : rien', () => {
		expect(newReds([night()], night())).toEqual([]);
	});

	it('un test passé du vert au rouge est nouveau', () => {
		const current = night({ verifs: verifs({ [TEST_A]: 'red', [TEST_B]: 'green' }) });
		expect(newReds([night()], current)).toEqual([`test rouge : ${TEST_A}`]);
	});

	it('un test déjà rouge la veille ne l’est pas', () => {
		const red = night({ verifs: verifs({ [TEST_A]: 'red', [TEST_B]: 'green' }) });
		expect(newReds([red], red)).toEqual([]);
	});

	it('un test neuf qui arrive rouge est nouveau', () => {
		const current = night({ verifs: verifs({ [TEST_A]: 'green', 'x › neuf': 'red' }) });
		expect(newReds([night()], current)).toEqual(['test rouge : x › neuf']);
	});

	it('première nuit : tout rouge est nouveau', () => {
		const current = night({ verifs: verifs({ [TEST_A]: 'red' }) });
		expect(newReds([], current)).toEqual([`test rouge : ${TEST_A}`]);
	});

	it('une preuve verte barrée ne compte pas', () => {
		const current = night({
			proofs: { ok: true, data: { struck: ['L9'], pushFailure: null, broken: [], open: ['V35'] } }
		});
		expect(newReds([night()], current)).toEqual([]);
	});

	it('une preuve cassée est nouvelle une fois', () => {
		const broken = night({
			proofs: {
				ok: true,
				data: {
					struck: [],
					pushFailure: null,
					broken: [{ id: 'L9', detail: 'fichier absent : x' }],
					open: ['V35', 'L9']
				}
			}
		});
		expect(newReds([night()], broken)).toEqual(['preuve cassée : L9 (fichier absent : x)']);
		expect(newReds([broken], broken)).toEqual([]);
	});

	it('des lignes barrées qui ne sont pas parties sur main : nouveau une fois', () => {
		const stuck = night({
			proofs: {
				ok: true,
				data: { struck: ['L9'], pushFailure: 'push refusé', broken: [], open: ['V35'] }
			}
		});
		expect(newReds([night()], stuck)).toEqual([
			'lignes barrées mais pas poussées sur main (push refusé) : L9'
		]);
		expect(newReds([stuck], stuck)).toEqual([]);
	});

	it('une garde de doc rouge est nouvelle une fois', () => {
		const red = night({
			guards: { ok: true, data: [{ name: 'docs:check-links', ok: false, detail: 'lien cassé' }] }
		});
		expect(newReds([night()], red)).toEqual(['garde de doc rouge : docs:check-links']);
		expect(newReds([red], red)).toEqual([]);
	});

	it('une étape qui n’a pas tourné est nouvelle une fois', () => {
		const down = night({ verifs: { ok: false, failure: 'le serveur ne démarre pas' } });
		expect(newReds([night()], down)).toEqual([
			'vérifications à l’écran pas jouées : le serveur ne démarre pas'
		]);
		expect(newReds([down, night()], down)).toEqual([]);
	});

	it('la veille en panne ne fait pas oublier le rouge d’avant-veille', () => {
		const red = night({ verifs: verifs({ [TEST_A]: 'red', [TEST_B]: 'green' }) });
		const down = night({ verifs: { ok: false, failure: 'panne' } });
		// Nuits passées : la plus récente d'abord.
		expect(newReds([down, red], red)).toEqual([]);
	});

	it('trois pannes à la fois : trois lignes', () => {
		const down = night({
			proofs: { ok: false, failure: 'a' },
			verifs: { ok: false, failure: 'b' },
			guards: { ok: false, failure: 'c' }
		});
		expect(newReds([night()], down)).toHaveLength(3);
	});
});

describe('redsToNotify', () => {
	const red = night({ verifs: verifs({ [TEST_A]: 'red', [TEST_B]: 'green' }) });

	it('les rouges nouveaux de la nuit', () => {
		expect(redsToNotify([night()], red)).toEqual([`test rouge : ${TEST_A}`]);
	});

	it('une notification pas partie la veille est reprise, sans doublon', () => {
		const unsent = { ...red, pending: [`test rouge : ${TEST_A}`] };
		expect(redsToNotify([unsent], red)).toEqual([`test rouge : ${TEST_A}`]);
		const other = night({ verifs: verifs({ [TEST_A]: 'red', [TEST_B]: 'red' }) });
		expect(redsToNotify([unsent], other)).toEqual([
			`test rouge : ${TEST_A}`,
			`test rouge : ${TEST_B}`
		]);
	});

	it('notification partie la veille : rien à reprendre', () => {
		expect(redsToNotify([red], red)).toEqual([]);
	});
});

describe('readReplay', () => {
	it('le bilan de `pnpm ecarts rejouer --json`', () => {
		const lines = [
			{ id: 'V35', outcome: 'red' },
			{ id: 'L9', outcome: 'broken', detail: 'fichier absent' },
			{ id: 'D1', outcome: 'manual' },
			{ id: 'M2', outcome: 'green' }
		];
		expect(readReplay(lines)).toEqual(lines);
	});

	it.each([
		[null],
		[{}],
		[[{ id: 'V35' }]],
		[[{ id: 'V35', outcome: 'failed' }]],
		[[{ outcome: 'red' }]]
	])('verdict inconnu ou forme inattendue : null, jamais un vert par défaut (%j)', (value) => {
		expect(readReplay(value)).toBeNull();
	});
});

describe('staleDays', () => {
	it('nuit de ce matin ou d’hier : 0', () => {
		expect(staleDays('2026-11-26', '2026-11-26')).toBe(0);
		expect(staleDays('2026-11-25', '2026-11-26')).toBe(0);
	});

	it('au-delà : le nombre de nuits manquées', () => {
		expect(staleDays('2026-11-23', '2026-11-26')).toBe(2);
		expect(staleDays('2026-10-30', '2026-11-02')).toBe(2);
	});
});

describe('newGaps', () => {
	it('les écarts ouverts absents de la veille', () => {
		const current = night({
			proofs: {
				ok: true,
				data: { struck: [], pushFailure: null, broken: [], open: ['V35', 'L9', 'E83'] }
			}
		});
		expect(newGaps([night()], current)).toEqual(['E83']);
	});

	it('première nuit, ou preuves pas jouées : aucun', () => {
		expect(newGaps([], night())).toEqual([]);
		expect(newGaps([night()], night({ proofs: { ok: false, failure: 'x' } }))).toEqual([]);
	});
});

describe('formatSummary', () => {
	it('dit les clos, les cassées, les nouveaux écarts, les rouges et les gardes', () => {
		const current = night({
			proofs: {
				ok: true,
				data: {
					struck: ['L9'],
					pushFailure: null,
					broken: [{ id: 'V35', detail: 'aucun test joué' }],
					open: ['V35', 'E83']
				}
			},
			verifs: verifs({ [TEST_A]: 'red', [TEST_B]: 'green', 'x › y': 'skipped' }),
			guards: {
				ok: true,
				data: [
					{ name: 'docs:check-links', ok: true, detail: '' },
					{ name: 'docs:check-refs', ok: false, detail: 'renvoi cassé : a.md' }
				]
			}
		});
		const text = formatSummary(current, [night()]);
		expect(text).toContain('Nuit du 2026-11-26 (main abc1234)');
		expect(text).toContain('Rouges nouveaux (3)');
		expect(text).toContain('clos cette nuit (1) : L9');
		expect(text).toContain('V35 (aucun test joué)');
		expect(text).toContain('entrés au registre depuis la veille (1) : E83');
		expect(text).toContain('1 vert, 1 rouge, 1 sauté');
		expect(text).toContain(TEST_A);
		expect(text).toContain('docs:check-refs');
		expect(text).toContain('renvoi cassé : a.md');
	});

	it('nuit sans rien à dire : le dit en une ligne', () => {
		expect(formatSummary(night(), [night()])).toContain('Aucun rouge nouveau.');
	});

	it('une étape en panne est nommée avec sa cause', () => {
		const down = night({ verifs: { ok: false, failure: 'le serveur ne démarre pas' } });
		expect(formatSummary(down, [night()])).toContain('pas jouées : le serveur ne démarre pas');
	});
});

describe('sauvegarde de la base : la première étape de la nuit', () => {
	const faite: Night['sauvegarde'] = {
		ok: true,
		data: {
			lines: [
				'2026-11-26 : 99 comptes, 316 tables, 800000 lignes, 409 fichiers déposés, 60,0 Mo chiffrés',
				'répétition de restauration : sauvegarde du 2026-11-26 restaurée, 316 tables identiques'
			]
		}
	};
	const ratee: Night['sauvegarde'] = { ok: false, failure: 'mot de passe absent du trousseau' };

	it('lit le résultat de la commande', () => {
		expect(readSauvegarde({ ok: true, lignes: ['a', 'b'] }, 0)).toEqual({
			ok: true,
			data: { lines: ['a', 'b'] }
		});
		expect(readSauvegarde({ ok: false, lignes: ['a'], echec: 'suspecte' }, 1)).toEqual({
			ok: false,
			failure: 'suspecte'
		});
	});

	it('sans résultat lisible, ou sortie en échec : une panne, jamais un succès par défaut', () => {
		expect(readSauvegarde(null, 1)).toEqual({ ok: false, failure: 'aucun résultat (code 1)' });
		expect(readSauvegarde({ ok: 'oui' }, 0)).toEqual({
			ok: false,
			failure: 'aucun résultat (code 0)'
		});
		expect(readSauvegarde(null, null)).toEqual({
			ok: false,
			failure:
				'aucun résultat (arrêtée au délai) ; si la répétition tournait, la pile de test contient peut-être les données restaurées : pnpm db:test:reset'
		});
		expect(readSauvegarde({ ok: true, lignes: ['a'] }, 1)).toEqual({
			ok: false,
			failure: 'aucun résultat (code 1)'
		});
	});

	it('le bilan la montre en premier, avec ses lignes', () => {
		const text = formatSummary(night({ sauvegarde: faite }), [night()]);
		expect(text).toContain(
			'Sauvegarde de la base : 2026-11-26 : 99 comptes, 316 tables, 800000 lignes, 409 fichiers déposés, 60,0 Mo chiffrés\n  répétition de restauration : sauvegarde du 2026-11-26 restaurée, 316 tables identiques'
		);
		expect(text.indexOf('Sauvegarde de la base')).toBeLessThan(text.indexOf('Écarts'));
	});

	it('un bilan d’avant l’étape reste lisible, sans ligne de sauvegarde', () => {
		expect(isNight(night())).toBe(true);
		expect(formatSummary(night(), [night()])).not.toContain('Sauvegarde');
	});

	it('en échec : rouge nouveau la première nuit, puis rappel tous les 7 jours', () => {
		const current = night({ date: '2026-11-26', sauvegarde: ratee });
		expect(newReds([night({ date: '2026-11-25', sauvegarde: faite })], current)).toEqual([
			'sauvegarde de la base en échec : mot de passe absent du trousseau'
		]);
		expect(formatSummary(current, [night()])).toContain(
			'Sauvegarde de la base : ⚠️ sauvegarde de la base en échec : mot de passe absent du trousseau'
		);
		const veille = night({ date: '2026-11-25', sauvegarde: ratee, outages: ['sauvegarde'] });
		expect(newReds([veille], current)).toEqual([]);
		const ancienne = night({ date: '2026-11-19', sauvegarde: ratee, outages: ['sauvegarde'] });
		expect(newReds([ancienne], current)).toEqual([
			'rappel (panne depuis le 2026-11-19) : sauvegarde de la base en échec : mot de passe absent du trousseau'
		]);
		expect(notifiedOutages([ancienne], current)).toEqual(['sauvegarde']);
	});

	it('une nuit sans l’étape (essai, bilan ancien) ne coupe pas une panne qui dure', () => {
		const current = night({ date: '2026-11-26', sauvegarde: ratee });
		const previous = [
			night({ date: '2026-11-25' }),
			night({ date: '2026-11-24', sauvegarde: ratee, outages: ['sauvegarde'] })
		];
		expect(newReds(previous, current)).toEqual([]);
	});

	it('un bilan relu du disque garde l’étape, et refuse une étape abîmée', () => {
		expect(isNight(night({ sauvegarde: faite }))).toBe(true);
		expect(isNight(night({ sauvegarde: ratee }))).toBe(true);
		expect(isNight({ ...night(), sauvegarde: { ok: true, data: { lines: [3] } } })).toBe(false);
	});
});

describe('formatSummary — docs à revérifier (signal, jamais un rouge)', () => {
	const reverifier: Night['reverifier'] = {
		ok: true,
		data: {
			total: 12,
			docs: [
				{ doc: 'docs/systeme/a.md', verifie: '2026-12-08', count: 71 },
				{ doc: 'docs/systeme/b.md', verifie: '2026-12-09', count: 1 }
			]
		}
	};

	it('le total, puis les premières avec leur date et leur nombre de fichiers', () => {
		const text = formatSummary(night({ reverifier }), [night()]);
		expect(text).toContain('Docs à revérifier : 12 (code modifié après leur date verifie:)');
		expect(text).toContain('systeme/a.md — revérifiée le 2026-12-08, 71 fichiers modifiés depuis');
		expect(text).toContain('systeme/b.md — revérifiée le 2026-12-09, 1 fichier modifié depuis');
		expect(text).toContain('… et 10 autres');
	});

	it('ne fait jamais un rouge nouveau', () => {
		expect(newReds([night()], night({ reverifier }))).toEqual([]);
	});

	it('aucune doc : une ligne', () => {
		const none = night({ reverifier: { ok: true, data: { total: 0, docs: [] } } });
		expect(formatSummary(none, [night()])).toContain('Docs à revérifier : aucune');
	});

	it('pas relevé : la cause ; absent des bilans d’avant : rien', () => {
		const down = night({ reverifier: { ok: false, failure: 'sortie illisible' } });
		expect(formatSummary(down, [night()])).toContain(
			'Docs à revérifier : pas relevées : sortie illisible'
		);
		expect(formatSummary(night(), [night()])).not.toContain('Docs à revérifier');
	});

	it('parseReverify lit la dernière ligne de la commande, refuse le reste', () => {
		const json =
			'{"total":1,"docs":[{"doc":"docs/systeme/a.md","verifie":"2026-12-08","count":3}]}';
		expect(parseReverify(`> bruit de pnpm\n${json}\n`)).toEqual({
			total: 1,
			docs: [{ doc: 'docs/systeme/a.md', verifie: '2026-12-08', count: 3 }]
		});
		expect(parseReverify('pas du json')).toBeNull();
		expect(parseReverify('{"total":1}')).toBeNull();
	});

	it('isNight relit le relevé, refuse un relevé abîmé', () => {
		expect(isNight(JSON.parse(JSON.stringify(night({ reverifier }))))).toBe(true);
		expect(isNight({ ...night(), reverifier: { ok: true, data: { total: '12' } } })).toBe(false);
	});
});

describe('isNight', () => {
	it('relit ce qui a été écrit', () => {
		const written: unknown = JSON.parse(JSON.stringify(night()));
		expect(isNight(written)).toBe(true);
		const down: unknown = JSON.parse(
			JSON.stringify(night({ guards: { ok: false, failure: 'x' } }))
		);
		expect(isNight(down)).toBe(true);
		expect(isNight({ ...night(), pending: ['test rouge : x'] })).toBe(true);
		expect(isNight({ ...night(), pending: 'x' })).toBe(false);
	});

	it.each([[null], [{}], [{ date: '2026-11-26' }], [{ ...night(), verifs: { ok: true } }]])(
		'fichier abîmé : refusé (%j)',
		(value) => {
			expect(isNight(value)).toBe(false);
		}
	);
});

describe('processTree', () => {
	const ps = '  10   1\n  11  10\n  12  11\n  20   1\n  21  20\n';

	it('le processus et toute sa descendance, pas ses voisins', () => {
		expect(processTree(ps, 10)).toEqual([10, 11, 12]);
	});

	it('processus sans enfant, ou absent : lui seul', () => {
		expect(processTree(ps, 12)).toEqual([12]);
		expect(processTree('', 99)).toEqual([99]);
	});
});

describe('parseArgs', () => {
	it('sans argument : le dernier bilan', () => {
		expect(parseArgs([])).toEqual({ command: 'show' });
	});

	it('--lancer, avec ou sans --essai', () => {
		expect(parseArgs(['--lancer'])).toEqual({ command: 'run', trial: false });
		expect(parseArgs(['--lancer', '--essai'])).toEqual({ command: 'run', trial: true });
	});

	it.each([[['--essai']], [['lancer']], [['--lancer', '--force']]])(
		'faute de frappe : usage (%j)',
		(args) => {
			expect(parseArgs(args)).toBeNull();
		}
	);
});

describe('rappel d’une panne qui dure', () => {
	const down = (date: string, outages?: Night['outages']): Night =>
		night({
			date,
			verifs: { ok: false, failure: 'le port 5190 est déjà pris' },
			...(outages === undefined ? {} : { outages })
		});
	const reminder =
		'rappel (panne depuis le 2026-11-01) : vérifications à l’écran pas jouées : le port 5190 est déjà pris';

	it('notifiée le 1er : rien du 2 au 7, rappel le 8', () => {
		const first = down('2026-11-01', ['verifs']);
		const nights = [first];
		for (let day = 2; day <= 7; day++) {
			const current = down(`2026-11-0${day}`);
			expect(newReds(nights, current)).toEqual([]);
			nights.unshift(current);
		}
		expect(newReds(nights, down('2026-11-08'))).toEqual([reminder]);
		expect(notifiedOutages(nights, down('2026-11-08'))).toEqual(['verifs']);
	});

	it('nuit d’avant la règle (sans `outages`) : le début de la panne compte comme notifié', () => {
		const nights = [down('2026-11-07'), down('2026-11-01'), night({ date: '2026-10-31' })];
		expect(newReds(nights, down('2026-11-08'))).toEqual([reminder]);
	});

	it('rappelée le 8 : rien jusqu’au 14, rappel le 15', () => {
		const nights = [down('2026-11-14'), down('2026-11-08', ['verifs']), down('2026-11-01')];
		expect(newReds(nights, down('2026-11-14'))).toEqual([]);
		expect(newReds(nights, down('2026-11-15'))).toEqual([reminder]);
	});

	it('Mac éteint plusieurs nuits : rappel dès que 7 jours sont passés', () => {
		expect(newReds([down('2026-11-01', ['verifs'])], down('2026-11-10'))).toEqual([reminder]);
	});

	it('une nuit saine entre deux : la nouvelle panne est notifiée comme neuve', () => {
		const nights = [night({ date: '2026-11-05' }), down('2026-11-01', ['verifs'])];
		expect(newReds(nights, down('2026-11-06'))).toEqual([
			'vérifications à l’écran pas jouées : le port 5190 est déjà pris'
		]);
		expect(notifiedOutages(nights, down('2026-11-06'))).toEqual(['verifs']);
	});

	it('push refusé chaque nuit : rappel au bout de 7 jours', () => {
		const stuck = (date: string, outages?: Night['outages']): Night =>
			night({
				date,
				proofs: {
					ok: true,
					data: { struck: ['L9'], pushFailure: 'push refusé', broken: [], open: ['V35'] }
				},
				...(outages === undefined ? {} : { outages })
			});
		expect(notifiedOutages([night({ date: '2026-10-31' })], stuck('2026-11-01'))).toEqual(['push']);
		expect(newReds([stuck('2026-11-01', ['push'])], stuck('2026-11-07'))).toEqual([]);
		expect(newReds([stuck('2026-11-01', ['push'])], stuck('2026-11-08'))).toEqual([
			'rappel (panne depuis le 2026-11-01) : lignes barrées mais pas poussées sur main (push refusé) : L9'
		]);
	});

	it('aucune panne : aucune notée', () => {
		expect(notifiedOutages([night()], night())).toEqual([]);
	});

	it('relu du disque avec `outages`', () => {
		expect(isNight({ ...night(), outages: ['verifs', 'push'] })).toBe(true);
		expect(isNight({ ...night(), outages: ['autre'] })).toBe(false);
	});
});

describe('mergeReplay : second essai des rouges', () => {
	it('un rouge vert au second essai devient instable, un rouge rouge le reste', () => {
		const first = { [TEST_A]: 'red', [TEST_B]: 'red', 'x › y': 'green' } as const;
		const replay = { [TEST_A]: 'green', [TEST_B]: 'red' } as const;
		expect(mergeReplay(first, replay)).toEqual({
			[TEST_A]: 'flaky',
			[TEST_B]: 'red',
			'x › y': 'green'
		});
	});

	it('absent du second essai (fichier qui ne se charge pas) : rouge', () => {
		expect(mergeReplay({ [TEST_A]: 'red' }, {})).toEqual({ [TEST_A]: 'red' });
	});

	it('un instable ne compte pas comme rouge nouveau, ni dans le bilan', () => {
		const current = night({ verifs: verifs({ [TEST_A]: 'flaky', [TEST_B]: 'green' }) });
		expect(newReds([night()], current)).toEqual([]);
		const text = formatSummary(current, [night()]);
		expect(text).toContain('1 vert, 0 rouge, 1 instable, 0 sauté');
		expect(text).toContain(`instable (vert au second essai) : ${TEST_A}`);
	});

	it('second essai pas joué : le bilan le dit', () => {
		const current = night({
			verifs: { ok: true, data: { tests: { [TEST_A]: 'red' }, replay: 'délai dépassé' } }
		});
		expect(formatSummary(current, [night()])).toContain('second essai pas joué : délai dépassé');
		expect(isNight(current)).toBe(true);
	});
});

describe('notification et première nuit', () => {
	it('la phrase dit combien, sans rien du contenu', () => {
		expect(notificationPhrase(['a'])).toBe('bilan de la nuit à lire (1 rouge nouveau)');
		expect(notificationPhrase(['a', 'b'])).toBe('bilan de la nuit à lire (2 rouges nouveaux)');
		expect(notificationPhrase(Array.from({ length: 44 }, String)).length).toBeLessThanOrEqual(80);
	});

	it('première nuit : le bilan dit que tout rouge compte comme nouveau', () => {
		const current = night({ verifs: verifs({ [TEST_A]: 'red' }) });
		expect(formatSummary(current, [])).toContain(
			'Première nuit : tout rouge compte comme nouveau.'
		);
		expect(formatSummary(current, [night()])).not.toContain('Première nuit');
	});

	it('seule la ligne « envoyé » de `pnpm prevenir` fait foi', () => {
		expect(deliveredNotice(0, '✅ envoyé : Session « tache-de-nuit » : …')).toBe(true);
		expect(deliveredNotice(0, '⏸ déjà envoyé il y a 2 min')).toBe(true);
		expect(deliveredNotice(0, '⚠️ réseau coupé : pas envoyé')).toBe(false);
		expect(deliveredNotice(1, '✅ envoyé')).toBe(false);
	});
});

describe('struckIds', () => {
	it('les écarts que `pnpm ecarts rejouer --barrer` dit avoir barrés', () => {
		const output = 'V35 rouge\nBarré dans le registre : L9, M40. À commiter.\n';
		expect(struckIds(output)).toEqual(['L9', 'M40']);
	});

	it('rien de barré : null', () => {
		expect(struckIds('V35 rouge\n')).toBeNull();
	});
});

describe('navigateurs de la nuit : WebKit à part, en dernier (2026-12-05)', () => {
	it('sans NUIT_VERIFS : d’abord tous les projets sauf ceux de WebKit', () => {
		expect(nightVerifsArgs([], VERIFS_PROJECTS, 'main')).toEqual([
			'--project=ordi-chrome',
			'--project=ordi-firefox',
			'--project=android',
			'--project=firefox-390'
		]);
	});

	it('puis ceux de WebKit, à part', () => {
		expect(nightVerifsArgs([], VERIFS_PROJECTS, 'webkit')).toEqual([
			'--project=ordi-safari',
			'--project=iphone'
		]);
	});

	it('un fichier dans NUIT_VERIFS : joué sur les mêmes projets, dans chaque partie', () => {
		expect(nightVerifsArgs(['carnet.spec.ts'], VERIFS_PROJECTS, 'main')).toEqual([
			'--project=ordi-chrome',
			'--project=ordi-firefox',
			'--project=android',
			'--project=firefox-390',
			'carnet.spec.ts'
		]);
		expect(nightVerifsArgs(['carnet.spec.ts'], VERIFS_PROJECTS, 'webkit')).toEqual([
			'--project=ordi-safari',
			'--project=iphone',
			'carnet.spec.ts'
		]);
	});

	it('des projets nommés dans NUIT_VERIFS : joués tels quels dans la première partie, pas de seconde', () => {
		expect(
			nightVerifsArgs(['--project=iphone', 'carnet.spec.ts'], VERIFS_PROJECTS, 'main')
		).toEqual(['--project=iphone', 'carnet.spec.ts']);
		expect(nightVerifsArgs(['--project', 'ordi-safari'], VERIFS_PROJECTS, 'main')).toEqual([
			'--project',
			'ordi-safari'
		]);
		expect(nightVerifsArgs(['--project=iphone'], VERIFS_PROJECTS, 'webkit')).toBeNull();
	});
});

describe('garde de WindowServer avant et pendant WebKit (Playwright #43066)', () => {
	it('compteur illisible : WebKit pas joué, dit pourquoi', () => {
		expect(webkitHold(null, 1_000)).toMatch(/compteur des images de WindowServer illisible/);
		expect(webkitHold(1_000, null)).toMatch(/compteur des images de WindowServer illisible/);
	});

	it('peu d’images gardées depuis le début de la nuit : WebKit joué', () => {
		expect(webkitHold(30_000, 30_000 + SURFACES_BEFORE_WEBKIT)).toBeNull();
	});

	it('trop d’images gardées avant WebKit : pas joué, avec le compte', () => {
		expect(webkitHold(30_000, 30_000 + SURFACES_BEFORE_WEBKIT + 1)).toBe(
			`WindowServer garde déjà ${SURFACES_BEFORE_WEBKIT + 1} images de plus qu’au début de la nuit (au plus ${SURFACES_BEFORE_WEBKIT})`
		);
	});

	it('pendant WebKit : arrêté au-delà de la limite, rien en deçà', () => {
		expect(webkitRunaway(30_000, 30_000 + SURFACES_DURING_WEBKIT)).toBeNull();
		expect(webkitRunaway(30_000, 30_000 + SURFACES_DURING_WEBKIT + 1)).toBe(
			`arrêté : WindowServer a gardé ${SURFACES_DURING_WEBKIT + 1} images pendant WebKit (au plus ${SURFACES_DURING_WEBKIT})`
		);
		expect(webkitRunaway(30_000, null)).toBeNull();
	});

	it('le compteur de ioclasscount', () => {
		expect(surfaceCount('IOSurface = 47675\n')).toBe(47_675);
		expect(surfaceCount('rien\n')).toBeNull();
	});
});

describe('bilan : WebKit pas joué ou arrêté', () => {
	it('la raison est gardée et relue', () => {
		const current = night({
			verifs: { ok: true, data: { tests: { [TEST_A]: 'green' }, webkit: 'arrêté : trop d’images' } }
		});
		expect(formatSummary(current, [night()])).toContain('⚠️ WebKit : arrêté : trop d’images');
	});
});

describe('réseau coupé à la préparation (défaut 12)', () => {
	const pauses: number[] = [];
	const sleep = async (ms: number): Promise<void> => {
		pauses.push(ms);
	};
	afterEach(() => {
		pauses.length = 0;
	});

	it('réseau revenu au troisième essai : réussite, deux pauses', async () => {
		let tries = 0;
		const result = await withPatience(
			async () => (++tries === 3 ? null : 'arrêtée (délai dépassé)'),
			{ tries: 18, pauseMs: 1000, sleep }
		);
		expect(result).toBeNull();
		expect(tries).toBe(3);
		expect(pauses).toEqual([1000, 1000]);
	});

	it('premier essai bon : aucune pause', async () => {
		const result = await withPatience(async () => null, { tries: 18, pauseMs: 1000, sleep });
		expect(result).toBeNull();
		expect(pauses).toEqual([]);
	});

	it('réseau jamais revenu : la dernière cause, avec le nombre d’essais, pas de pause après le dernier', async () => {
		let tries = 0;
		const result = await withPatience(async () => `cause ${++tries}`, {
			tries: 4,
			pauseMs: 1000,
			sleep
		});
		expect(result).toBe('cause 4 (4 essais)');
		expect(tries).toBe(4);
		expect(pauses).toHaveLength(3);
	});

	it('un .lock laissé dans le dépôt : arrêt au premier essai, sans attendre', async () => {
		let tries = 0;
		const failure =
			"error: cannot lock ref 'refs/remotes/origin/main': Unable to create '/depot/.git/refs/remotes/origin/main.lock': File exists.";
		const seen: number[] = [];
		const result = await withPatience(
			async () => {
				tries++;
				return failure;
			},
			{
				tries: 18,
				pauseMs: 1000,
				sleep,
				hopeless: gitLockLeft,
				onFailure: (_, rank) => seen.push(rank)
			}
		);
		expect(result).toBe(failure);
		expect(tries).toBe(1);
		expect(pauses).toEqual([]);
		expect(seen).toEqual([1]);
	});

	it('la sortie entière de git fetch : la ligne du .lock est la cause, pas le conseil qui la suit (L277)', () => {
		// Sortie de `git fetch --quiet origin main` (git 2.54), rejouée le 2026-12-27.
		const line =
			"error: cannot lock ref 'refs/remotes/origin/main': Unable to create '/depot/.git/refs/remotes/origin/main.lock': File exists.";
		const output = `${line}\n\nAnother git process seems to be running in this repository, or the lock file may be stale\n`;
		expect(failureLine(output)).toBe(line);
		expect(gitLockLeft(failureLine(output))).toBe(true);
	});

	it('une coupure de réseau n’est pas un .lock laissé', () => {
		expect(gitLockLeft('arrêtée (délai dépassé)')).toBe(false);
		expect(
			gitLockLeft(
				"fatal: unable to access 'https://github.com/x/y.git/': Could not resolve host: github.com"
			)
		).toBe(false);
	});

	it('chaque essai raté est dit, avec son rang', async () => {
		const seen: string[] = [];
		await withPatience(async () => 'coupé', {
			tries: 3,
			pauseMs: 1000,
			sleep,
			onFailure: (failure, rank) => seen.push(`${rank} ${failure}`)
		});
		expect(seen).toEqual(['1 coupé', '2 coupé', '3 coupé']);
	});

	it('zéro essai : refusé', async () => {
		await expect(
			withPatience(async () => null, { tries: 0, pauseMs: 1000, sleep })
		).rejects.toThrow();
	});

	it('un seul essai permis : la cause telle quelle', async () => {
		const result = await withPatience(async () => 'cause', { tries: 1, pauseMs: 1000, sleep });
		expect(result).toBe('cause');
	});
});

describe('failureLine : la vraie cause d’un échec (nuit du 2026-12-27)', () => {
	it('saute la pile et la ligne de pnpm : « Navigateur absent », pas « Command failed »', () => {
		const output = [
			'Error: Navigateur absent (firefox) : pnpm exec playwright install firefox',
			'    at assertEnginesInstalled (file:///depot/playwright.verifs.config.ts:67:9)',
			'    at ModuleJob.run (node:internal/modules/esm/module_job:343:25)',
			'[ELIFECYCLE] Command failed with exit code 1.',
			''
		].join('\n');
		expect(failureLine(output)).toBe(
			'Error: Navigateur absent (firefox) : pnpm exec playwright install firefox'
		);
	});
	it('sinon la dernière ligne ; rien d’autre que pnpm : sa ligne ; sortie vide : vide', () => {
		expect(failureLine('un\nfatal: deux\n')).toBe('fatal: deux');
		expect(failureLine('[ELIFECYCLE] Command failed with exit code 1.\n')).toBe(
			'[ELIFECYCLE] Command failed with exit code 1.'
		);
		expect(failureLine('\n')).toBe('');
	});
});

describe('relance de Dependabot : dite faite seulement si elle est lue (2026-12-27)', () => {
	/** `readAt` : le nombre de regards après lequel le commentaire `id` a son 👍. */
	const play = async (
		sends: Array<string | null>,
		readAt: Record<string, number>
	): Promise<{ outcome: string; sent: number; slept: number }> => {
		let sent = 0;
		let slept = 0;
		const looks: Record<string, number> = {};
		const outcome = await relaunchUntilRead({
			send: async () => sends[sent++] ?? null,
			isRead: async (id) => {
				looks[id] = (looks[id] ?? 0) + 1;
				return looks[id] >= (readAt[id] ?? Infinity);
			},
			sleep: async () => {
				slept++;
			}
		});
		return { outcome, sent, slept };
	};

	it('lue : un seul commentaire, et une pause avant de regarder', async () => {
		expect(await play(['a', 'b'], { a: 1 })).toEqual({ outcome: 'read', sent: 1, slept: 1 });
	});
	it('pas lue en une minute : renvoyée une fois', async () => {
		expect(await play(['a', 'b'], { b: 2 })).toEqual({ outcome: 'read', sent: 2, slept: 6 });
	});
	it('la première lue en retard, pendant l’attente de la seconde : lue', async () => {
		expect((await play(['a', 'b'], { a: 5 })).outcome).toBe('read');
	});
	it('jamais lue : deux commentaires, pas un de plus', async () => {
		expect(await play(['a', 'b', 'c'], {})).toEqual({ outcome: 'unread', sent: 2, slept: 8 });
	});
	it('refusée d’emblée : refusée ; seconde refusée : pas lue', async () => {
		expect((await play([null], {})).outcome).toBe('refused');
		expect((await play(['a', null], {})).outcome).toBe('unread');
	});
	it('numéro du commentaire dans la réponse de `gh pr comment`', () => {
		expect(commentId('https://github.com/moi/depot/pull/4685#issuecomment-8108085896\n')).toBe(
			'8108085896'
		);
		expect(commentId('autre chose')).toBeNull();
	});
});

describe('lockIsStale', () => {
	const HOUR = 3_600_000;

	it('processus vivant et verrou récent : une nuit tourne', () => {
		expect(lockIsStale({ alive: true, ageMs: HOUR })).toBe(false);
	});

	it('processus disparu, ou verrou de plus de 8 h : périmé', () => {
		expect(lockIsStale({ alive: false, ageMs: HOUR })).toBe(true);
		expect(lockIsStale({ alive: true, ageMs: 9 * HOUR })).toBe(true);
	});
});

describe('nuit morte en route (défaut 10)', () => {
	const HOUR = 3_600_000;
	const dead = { alive: false, ageMs: 6 * HOUR, date: '2026-11-29', trial: false };

	it('le verrou garde le processus, la date et l’essai', () => {
		expect(lockText(21004, '2026-11-29', false)).toBe('21004 2026-11-29\n');
		expect(lockText(21004, '2026-11-29', true)).toBe('21004 2026-11-29 essai\n');
		expect(readLock('21004 2026-11-29\n', '2026-11-30')).toEqual({
			pid: 21004,
			date: '2026-11-29',
			trial: false
		});
		expect(readLock('21004 2026-11-29 essai\n', '2026-11-30').trial).toBe(true);
	});

	it('ancien verrou (le processus seul) : la date est celle du fichier', () => {
		expect(readLock('21004\n', '2026-11-29')).toEqual({
			pid: 21004,
			date: '2026-11-29',
			trial: false
		});
	});

	it('verrou périmé sans bilan à sa date : la nuit est morte', () => {
		expect(deadNight(dead, ['2026-11-27', '2026-11-28'])).toBe('2026-11-29');
	});

	it('nuit qui tourne, bilan écrit, ou essai : rien de mort', () => {
		expect(deadNight({ ...dead, alive: true, ageMs: HOUR }, [])).toBeNull();
		expect(deadNight(dead, ['2026-11-29'])).toBeNull();
		expect(deadNight({ ...dead, trial: true }, [])).toBeNull();
		expect(deadNight(null, [])).toBeNull();
	});

	it('la notification part même sans rouge nouveau, et dit la nuit morte', () => {
		expect(notificationPhrase([], '2026-11-29')).toBe('nuit du 29 nov. morte en route, sans bilan');
		const both = notificationPhrase(Array.from({ length: 44 }, String), '2026-11-29');
		expect(both).toBe(
			'nuit du 29 nov. morte en route ; bilan de la nuit à lire (44 rouges nouveaux)'
		);
		expect(both.length).toBeLessThanOrEqual(80);
	});

	it('la phrase d’une nuit morte passe la garde de `pnpm prevenir` (ni chemin ni adresse)', () => {
		for (const month of ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12']) {
			const date = `2026-${month}-28`;
			for (const reds of [[], Array.from({ length: 44 }, String)]) {
				const phrase = notificationPhrase(reds, date);
				expect(() => parsePrevenirArgs(['geste', phrase]), phrase).not.toThrow();
			}
		}
	});

	it('le bilan de la nuit suivante le dit ; le fichier reste lisible', () => {
		const current = night({ date: '2026-11-30', died: '2026-11-29' });
		expect(formatSummary(current, [night()])).toContain(
			'⚠️ La nuit du 2026-11-29 est morte en route, sans bilan'
		);
		expect(formatSummary(night(), [])).not.toContain('morte en route');
		expect(isNight(current)).toBe(true);
		expect(isNight({ ...current, died: 3 })).toBe(false);
	});
});

describe('failles : la 4e étape de la nuit', () => {
	const auditJson: unknown = JSON.parse(
		readFileSync(resolve(__dirname, '../../tests/fixtures/nuit/audit-extrait.json'), 'utf8')
	);

	it.each([
		['2026-12-07', true],
		['2026-12-08', false],
		['2026-12-06', false],
		['2026-12-14', true]
	])('lundi : %s → %s', (date, monday) => {
		expect(isMonday(date)).toBe(monday);
	});

	describe('montées majeures entre deux jeux de planchers', () => {
		it('>=7.5.21 → >=8.0.2 : majeure', () => {
			expect(majorBumps({ tar: '>=7.5.21' }, { tar: '>=8.0.2' }, {})).toEqual(['tar 7 → 8']);
		});
		it('^3.4.12 → ^3.4.18 : pas une majeure', () => {
			expect(majorBumps({ 'dompurify@3': '^3.4.12' }, { 'dompurify@3': '^3.4.18' }, {})).toEqual(
				[]
			);
		});
		it('plancher inchangé ou retiré : rien', () => {
			expect(majorBumps({ tar: '>=7.5.21', a: '1.0.0' }, { tar: '>=7.5.21' }, {})).toEqual([]);
		});
		it('clé neuve : comparée à la version installée avant', () => {
			const installed = { tar: ['7.5.22'], minimatch: ['11.0.5'] };
			expect(majorBumps({}, { tar: '>=8.0.0' }, installed)).toEqual(['tar 7 → 8']);
			expect(majorBumps({}, { minimatch: '>=11.0.7' }, installed)).toEqual([]);
		});
		it('clé neuve à sélecteur : comparée aux seules versions qu’elle relève (semver, 2026-12-21)', () => {
			const installed = { semver: ['7.8.5', '5.7.2'] };
			const floors = { 'semver@<5.7.3': '^5.7.3', 'semver@>=7.0.0 <7.8.6': '^7.8.6' };
			expect(majorBumps({}, floors, installed)).toEqual([]);
			// Une vraie montée reste vue, même à côté d'une version déjà haute.
			expect(majorBumps({}, { 'semver@<7.8.6': '^7.8.6' }, installed)).toEqual(['semver 5 → 7']);
		});
		it('clé neuve dont le sélecteur ne prend aucune version installée, ou illisible : la plus basse', () => {
			const installed = { foo: ['5.0.0', '7.0.0'] };
			expect(majorBumps({}, { 'foo@>=8.0.0 <8.1.0': '^8.1.0' }, installed)).toEqual(['foo 5 → 8']);
			expect(majorBumps({}, { 'foo@5 || 7': '^7.0.1' }, installed)).toEqual(['foo 5 → 7']);
		});
		it('clé neuve, version installée inconnue : à relire', () => {
			expect(majorBumps({}, { 'cookie@<0.7.0': '>=0.7.0' }, {})).toEqual(['cookie ? → 0']);
		});
		it('valeur sans numéro (workspace:*, latest) : à relire', () => {
			expect(majorBumps({}, { foo: 'workspace:*' }, { foo: ['1.0.0'] })).toEqual(['foo 1 → ?']);
			expect(majorBumps({ foo: '1.0.0' }, { foo: 'latest' }, {})).toEqual(['foo 1 → ?']);
		});
		it('clé avec portée et sélecteur : le nom du paquet seul', () => {
			expect(majorBumps({}, { '@scope/pkg@2': '>=3.0.0' }, { '@scope/pkg': ['2.1.0'] })).toEqual([
				'@scope/pkg 2 → 3'
			]);
		});
	});

	describe('majeures résolues dans pnpm-lock.yaml', () => {
		const lock = (versions: string[]): string =>
			[
				"lockfileVersion: '9.0'",
				'',
				'importers:',
				'  .:',
				'    dependencies:',
				'      tar:',
				'        version: 7.5.22',
				'',
				'packages:',
				'',
				...versions.flatMap((v) => [`  ${v}:`, '    resolution: {integrity: x}', '']),
				'snapshots:',
				'',
				'  tar@7.5.22:',
				'    dependencies: {}'
			].join('\n');

		it('relève les majeures de chaque paquet, 0.x compté par mineure, portée comprise', () => {
			const majors = lockMajors(
				lock(['tar@7.5.22', "'@scope/pkg@2.1.0'", 'cookie@0.6.0', 'cookie@0.7.1', 'tar@6.2.1'])
			);
			expect(majors).toEqual({
				tar: ['6', '7'],
				'@scope/pkg': ['2'],
				cookie: ['0.6', '0.7']
			});
		});
		it('une majeure apparue pour un paquet déjà là : à relire', () => {
			const before = lockMajors(lock(['tar@7.5.22', 'esbuild@0.27.0', 'a@1.0.0']));
			const after = lockMajors(lock(['tar@8.0.2', 'esbuild@0.28.1', 'a@1.2.0', 'neuf@3.0.0']));
			expect(lockMajorBumps(before, after)).toEqual(['tar 7 → 8', 'esbuild 0.27 → 0.28']);
		});
		it('même majeure, paquet neuf ou disparu : rien', () => {
			const before = lockMajors(lock(['tar@7.5.22', 'b@1.0.0']));
			const after = lockMajors(lock(['tar@7.5.24', 'neuf@3.0.0']));
			expect(lockMajorBumps(before, after)).toEqual([]);
		});
	});

	describe('pnpm audit --fix sans effet', () => {
		const fixable = parseAudit(auditJson) ?? [];
		it('échec, worktree propre, faille corrigeable : erreur', () => {
			expect(auditFixFailed(1, true, fixable)).toBe(true);
		});
		it('succès, ou rien modifié sans faille corrigeable, ou worktree modifié : pas une erreur', () => {
			expect(auditFixFailed(0, true, fixable)).toBe(false);
			expect(auditFixFailed(1, false, fixable)).toBe(false);
			expect(auditFixFailed(1, true, [])).toBe(false);
			expect(
				auditFixFailed(
					1,
					true,
					fixable.map((a) => ({ ...a, patched: '' }))
				)
			).toBe(false);
		});
	});

	it('lit les planchers de pnpm-workspace.yaml (guillemets, sélecteurs, commentaires)', () => {
		const yaml = [
			'packages:',
			'  - x',
			'overrides:',
			"  esbuild: '>=0.28.1'",
			'  parse5: 7.2.1',
			'  # commentaire',
			'  dompurify@3: ^3.4.12',
			"  cookie@<0.7.0: '>=0.7.0'",
			'',
			'minimumReleaseAge: 4320',
			'  autre: 1'
		].join('\n');
		expect(parseOverrides(yaml)).toEqual({
			esbuild: '>=0.28.1',
			parse5: '7.2.1',
			'dompurify@3': '^3.4.12',
			'cookie@<0.7.0': '>=0.7.0'
		});
		expect(parseOverrides('packages: []\n')).toEqual({});
	});

	describe('planchers fusionnés après audit --fix (un par avis, 2026-12-08)', () => {
		// Les planchers de la PR des failles du 2026-12-07 (#3739), avec les anciens.
		const before = {
			tar: '>=7.5.21',
			'glob@13': '^14.0.4',
			'minimatch@10': '^11.0.5',
			'cross-spawn@7': '^7.1.2'
		};
		const added = {
			'fast-xml-parser@<=5.12.0': '^5.12.1',
			'minimatch@>=11.0.0 <=11.0.6': '^11.0.7',
			'minimatch@>=11.0.3 <=11.0.7': '^11.0.8',
			'minimatch@>=7.4.0 <=11.0.7': '^11.0.8',
			'tar@<8.0.0': '^8.0.0',
			'tar@<8.0.2': '^8.0.2',
			'tar@>=7.0.0 <7.5.24': '^7.5.24',
			'tar@>=7.0.0 <8.0.0': '^8.0.0',
			'tar@>=7.5.0 <8.0.0': '^8.0.0',
			'tar@>=7.5.22 <8.0.0': '^8.0.0',
			'tar@>=7.5.5 <8.0.0': '^8.0.0'
		};
		const after = { ...before, ...added };

		it('le 7 décembre : 11 planchers neufs → 3, anciens tar et minimatch@10 retirés', () => {
			const removed = coveredOverrides(before, after);
			const kept = Object.keys(after).filter((k) => !removed.includes(k));
			expect(kept.sort()).toEqual(
				[
					'glob@13',
					'cross-spawn@7',
					'fast-xml-parser@<=5.12.0',
					'minimatch@>=7.4.0 <=11.0.7',
					'tar@<8.0.2'
				].sort()
			);
		});
		it('un paquet que audit --fix ne touche pas reste tel quel', () => {
			const old = { 'dompurify@3': '^3.4.12', dompurify: '>=3.4.18' };
			expect(coveredOverrides(old, { ...old, 'tar@<8.0.0': '^8.0.0' })).toEqual([]);
		});
		it('plancher qui mène moins haut : pas retiré par celui qui couvre moins de versions', () => {
			const next = { 'x@<2.0.0': '^2.0.0', 'x@<1.5.0': '^1.5.0' };
			expect(coveredOverrides({}, next)).toEqual(['x@<1.5.0']);
			// L'inverse : couvre plus de versions mais mène moins haut → les deux restent.
			expect(coveredOverrides({}, { 'y@<3.0.0': '^2.5.0', 'y@<2.0.0': '^3.0.0' })).toEqual([]);
		});
		it('deux planchers identiques : un seul reste', () => {
			const next = { 'z@>=1.0.0 <1.2.0': '^1.2.0', 'z@>=1.0.0 <=1.1.9': '^1.2.0' };
			expect(coveredOverrides({}, next)).toHaveLength(1);
		});
		it('deux planchers qui se couvrent l’un l’autre : un seul retiré', () => {
			expect(coveredOverrides({}, { 'x@<2.0.0': '^2.0.0', x: '^2.0.0' })).toEqual(['x@<2.0.0']);
		});
		it('version figée, sélecteur illisible (||) : jamais retiré, ne couvre rien', () => {
			const next = {
				parse5: '7.2.1',
				'parse5@<8.0.0': '^8.0.0',
				'q@<1.0.0 || >=2.0.0 <2.1.0': '^2.1.0',
				'q@<3.0.0': '^3.0.0'
			};
			const removed = coveredOverrides({}, next);
			expect(removed).not.toContain('parse5');
			expect(removed).not.toContain('q@<1.0.0 || >=2.0.0 <2.1.0');
		});

		it('retire les lignes et le commentaire juste au-dessus, garde celui d’un voisin', () => {
			const yaml = [
				'overrides:',
				"  tar: '>=7.5.21'",
				'  # glob 13 et minimatch 10 : commentaire de glob',
				'  glob@13: ^14.0.4',
				'  minimatch@10: ^11.0.5',
				'  # cross-spawn 7.0.x : commentaire',
				'  cross-spawn@7: ^7.1.2',
				'  # commentaire de tar 8',
				"  'tar@<8.0.0': ^8.0.0",
				"  'tar@<8.0.2': ^8.0.2",
				'',
				'minimumReleaseAge: 4320'
			].join('\n');
			expect(removeOverrides(yaml, ['tar', 'minimatch@10', 'tar@<8.0.0']).split('\n')).toEqual([
				'overrides:',
				'  # glob 13 et minimatch 10 : commentaire de glob',
				'  glob@13: ^14.0.4',
				'  # cross-spawn 7.0.x : commentaire',
				'  cross-spawn@7: ^7.1.2',
				'  # commentaire de tar 8',
				"  'tar@<8.0.2': ^8.0.2",
				'',
				'minimumReleaseAge: 4320'
			]);
		});

		it('versions résolues de pnpm-lock.yaml : nom@version de packages:, triées', () => {
			const lock = [
				'packages:',
				'',
				'  tar@8.1.2:',
				'    resolution: {integrity: x}',
				"  '@scope/pkg@2.1.0':",
				'    resolution: {integrity: y}',
				'',
				'snapshots:',
				'',
				'  tar@8.1.2: {}'
			].join('\n');
			expect(lockVersions(lock)).toEqual(['@scope/pkg@2.1.0', 'tar@8.1.2']);
		});

		it('fusion gardée : aucune version apparue, une version disparue remplacée plus haut', () => {
			// Le 2026-12-08 : la liste complète gardait minimatch 11.0.5 (touché), la fusion non.
			const full = ['minimatch@11.0.10', 'minimatch@11.0.5', 'tar@8.1.3'];
			expect(lockRegressions(full, ['minimatch@11.0.10', 'tar@8.1.3'])).toEqual([]);
		});
		it('fusion refusée : version apparue, ou disparue sans version plus haute', () => {
			const full = ['a@2.0.0', 'b@1.5.0', 'b@1.0.0'];
			expect(lockRegressions(full, ['a@2.0.0', 'b@1.0.0'])).toEqual([
				'b@1.5.0 disparue sans version plus haute'
			]);
			expect(lockRegressions(full, ['a@2.0.1', 'b@1.5.0', 'b@1.0.0'])).toEqual(['a@2.0.1 apparue']);
		});

		it('planchers retirés : listés dans la PR', () => {
			expect(overrideChanges({ tar: '>=7.5.21' }, { 'tar@<8.0.2': '^8.0.2' })).toEqual([
				'tar@<8.0.2 : (aucun) → ^8.0.2',
				'tar : >=7.5.21 → (retiré)'
			]);
		});
	});

	describe('épinglages exacts respectés (parse5, #4746 du 2026-12-28)', () => {
		const yamlBefore = [
			'overrides:',
			'  # parse5 et jsdom : ne pas relever sans essai sur Vercel',
			'  parse5: 7.2.1',
			'  jsdom: 26.1.0',
			'  semver@>=7.0.0 <7.8.6: ^7.8.6',
			'',
			'minimumReleaseAge: 4320'
		].join('\n');
		const withLine = (...lines: string[]): string =>
			yamlBefore.replace('^7.8.6\n', `^7.8.6\n${lines.join('\n')}\n`);
		const lifted = (yaml: string) => liftedPins(parseOverrides(yamlBefore), parseOverrides(yaml));

		it('#4746 : le plancher de parse5 est retiré, le fichier redevient celui d’avant', () => {
			const yaml = withLine('  parse5@>=7.0.0 <8.1.1: ^8.1.1');
			expect(lifted(yaml)).toEqual([
				{ key: 'parse5@>=7.0.0 <8.1.1', name: 'parse5', pin: '7.2.1' }
			]);
			expect(restorePins(yamlBefore, yaml, ['parse5@>=7.0.0 <8.1.1'])).toBe(yamlBefore);
		});
		it('le plancher d’un autre paquet, posé la même nuit, reste', () => {
			const yaml = withLine('  parse5@>=7.0.0 <8.1.1: ^8.1.1', '  tar@<8.0.2: ^8.0.2');
			const keys = lifted(yaml).map((l) => l.key);
			expect(restorePins(yamlBefore, yaml, keys)).toBe(withLine('  tar@<8.0.2: ^8.0.2'));
		});
		it('épinglage réécrit sur place : sa ligne d’avant revient', () => {
			const yaml = yamlBefore.replace('parse5: 7.2.1', 'parse5: ^8.1.1');
			expect(lifted(yaml)).toEqual([{ key: 'parse5', name: 'parse5', pin: '7.2.1' }]);
			expect(restorePins(yamlBefore, yaml, ['parse5'])).toBe(yamlBefore);
		});
		it('un plancher (^, >=) n’est pas un épinglage : il se relève', () => {
			expect(lifted(withLine('  semver@>=7.0.0 <7.9.0: ^7.9.0'))).toEqual([]);
			expect(liftedPins({ tar: '>=7.5.21' }, { tar: '>=8.0.2' })).toEqual([]);
		});
		it('épinglage d’une seule majeure : le plancher d’une autre majeure passe', () => {
			const before = { 'x@3': '3.3.1' };
			expect(liftedPins(before, { ...before, 'x@>=4.0.0 <4.2.0': '^4.2.0' })).toEqual([]);
			expect(liftedPins(before, { ...before, 'x@<3.4.0': '^3.4.0' })).toHaveLength(1);
		});
		it('sélecteur illisible, préversion épinglée : dans le doute, l’épinglage gagne', () => {
			const before = { q: '1.0.0-beta.1' };
			expect(liftedPins(before, { ...before, 'q@<1.0.0 || >=2.0.0 <2.1.0': '^2.1.0' })).toEqual([
				{ key: 'q@<1.0.0 || >=2.0.0 <2.1.0', name: 'q', pin: '1.0.0-beta.1' }
			]);
		});
		it('commentaire en fin de ligne : l’épinglage est reconnu, sa ligne reste entière', () => {
			const before = "overrides:\n  parse5: 7.2.1 # ESM\n  jsdom: '26.1.0' # idem";
			expect(parseOverrides(before)).toEqual({ parse5: '7.2.1', jsdom: '26.1.0' });
			const yaml = `${before}\n  parse5@<8.1.1: ^8.1.1`;
			const pins = liftedPins(parseOverrides(before), parseOverrides(yaml));
			expect(pins).toEqual([{ key: 'parse5@<8.1.1', name: 'parse5', pin: '7.2.1' }]);
			expect(restorePins(before, yaml, ['parse5@<8.1.1'])).toBe(before);
		});
		it('rien de changé : aucun', () => {
			expect(lifted(yamlBefore)).toEqual([]);
		});

		it('ligne du bilan : paquet, version épinglée, avis, une seule fois par paquet', () => {
			const advisory = {
				module: 'parse5',
				severity: 'high',
				patched: '>=8.1.1',
				ghsa: 'GHSA-wp8c-jm64-5g84',
				title: '',
				installed: ['7.2.1']
			};
			const pins = [
				{ key: 'parse5@>=7.0.0 <8.1.1', name: 'parse5', pin: '7.2.1' },
				{ key: 'parse5@<8.0.0', name: 'parse5', pin: '7.2.1' }
			];
			const pinned = pinnedLines(pins, [advisory, { ...advisory, module: 'tar' }]);
			expect(pinned).toEqual(['parse5 7.2.1 (high, GHSA-wp8c-jm64-5g84)']);
			const current = night({
				failles: { ok: true, data: { open: 0, severe: 0, pr: null, pinned } }
			});
			expect(isNight(JSON.parse(JSON.stringify(current)))).toBe(true);
			expect(formatSummary(current, [night()])).toContain(
				'  épinglé, à trier : parse5 7.2.1 (high, GHSA-wp8c-jm64-5g84)'
			);
		});
		it('champ abîmé : la nuit n’est pas relue', () => {
			const data = { open: 0, severe: 0, pr: null, pinned: 'parse5' };
			expect(isNight({ ...night(), failles: { ok: true, data } })).toBe(false);
		});
	});

	describe('pnpm audit --json (extrait réel)', () => {
		it('lit paquet, gravité, version corrigée, avis, version installée', () => {
			const advisories = parseAudit(auditJson);
			expect(advisories).not.toBeNull();
			expect(advisories?.map((a) => [a.module, a.severity, a.patched])).toEqual([
				['minimatch', 'high', '>=11.0.7'],
				['minimatch', 'moderate', '>=11.0.8'],
				['tar', 'high', '>=8.0.0']
			]);
			expect(advisories?.[2].ghsa).toMatch(/^GHSA-/);
			expect(installedVersions(advisories ?? [])).toEqual({
				minimatch: ['11.0.5'],
				tar: ['7.5.22']
			});
		});
		it('aucune faille : liste vide, pas une erreur', () => {
			expect(parseAudit({ advisories: {}, metadata: {} })).toEqual([]);
		});
		it.each([[null], ['x'], [{}], [{ advisories: { 1: { module_name: 3 } } }]])(
			'forme inattendue : refusée (%j)',
			(value) => {
				expect(parseAudit(value)).toBeNull();
			}
		);
	});

	it('compte les alertes ouvertes et les graves (high, critical)', () => {
		expect(countAlerts('high\nmoderate\ncritical\nlow\n\n')).toEqual({ open: 4, severe: 2 });
		expect(countAlerts('')).toEqual({ open: 0, severe: 0 });
	});

	describe('état de la PR des failles', () => {
		const ok = { status: 'COMPLETED', conclusion: 'SUCCESS' };
		it('verte, rouge, en cours', () => {
			expect(prState([ok, { status: 'COMPLETED', conclusion: 'SKIPPED' }])).toBe('green');
			expect(prState([ok, { status: 'COMPLETED', conclusion: 'FAILURE' }])).toBe('red');
			expect(prState([ok, { status: 'IN_PROGRESS', conclusion: '' }])).toBe('pending');
			expect(prState([{ state: 'SUCCESS' }])).toBe('green');
			expect(prState([{ state: 'FAILURE' }])).toBe('red');
			expect(prState([{ state: 'PENDING' }])).toBe('pending');
		});
		it('un rouge l’emporte sur un en cours ; aucune vérification : en cours', () => {
			expect(
				prState([
					{ status: 'IN_PROGRESS', conclusion: '' },
					{ status: 'COMPLETED', conclusion: 'FAILURE' }
				])
			).toBe('red');
			expect(prState([])).toBe('pending');
		});
		it('la PR est celle de la branche chore/failles-*', () => {
			const list = [
				{ number: 5, url: 'u5', headRefName: 'chore/autre', statusCheckRollup: [ok] },
				{ number: 7, url: 'u7', headRefName: 'chore/failles-2026-12-07', statusCheckRollup: [ok] }
			];
			expect(parseFaillesPr(list)).toEqual({ number: 7, url: 'u7', state: 'green' });
			expect(parseFaillesPr([])).toBeNull();
			expect(() => parseFaillesPr({})).toThrow();
		});
	});

	describe('mises à jour de dépendances ouvertes (David, 2026-12-26)', () => {
		const now = new Date('2026-12-26T02:00:00Z');
		const check = (conclusion: string, completedAt: string): unknown => ({
			status: 'COMPLETED',
			conclusion,
			completedAt
		});
		const pr = (changes: Record<string, unknown>): Record<string, unknown> => ({
			number: 1,
			title: 'chore(deps): bump chalk',
			headRefName: 'dependabot/npm_and_yarn/chalk-6.0.1',
			author: { login: 'app/dependabot', is_bot: true },
			createdAt: '2026-12-01T05:00:00Z',
			mergeable: 'MERGEABLE',
			statusCheckRollup: [check('SUCCESS', '2026-12-25T05:00:00Z')],
			...changes
		});
		const relaunched = (changes: Record<string, unknown>): boolean =>
			toRelaunch(parseDependencyPrs([pr(changes)], now)).length === 1;

		it('garde celles de Dependabot et la PR des failles, avec leur âge', () => {
			const list = [
				pr({ number: 1 }),
				pr({
					number: 2,
					headRefName: 'chore/failles-2026-12-21',
					author: { login: 'quelquun' },
					createdAt: '2026-12-21T02:00:00Z'
				}),
				pr({ number: 3, headRefName: 'feat/x', author: { login: 'quelquun' } })
			];
			const found = parseDependencyPrs(list, now);
			expect(found.map((p) => [p.number, p.dependabot, p.days, p.state])).toEqual([
				[1, true, 24, 'green'],
				[2, false, 5, 'green']
			]);
			expect(() => parseDependencyPrs({}, now)).toThrow();
		});
		it('relancée : rouge, en conflit, ou verte sur une CI de plus de 7 jours', () => {
			expect(relaunched({ statusCheckRollup: [check('FAILURE', '2026-12-25T05:00:00Z')] })).toBe(
				true
			);
			expect(relaunched({ mergeable: 'CONFLICTING' })).toBe(true);
			expect(relaunched({ statusCheckRollup: [check('SUCCESS', '2026-12-10T05:00:00Z')] })).toBe(
				true
			);
		});
		it('pas relancée : verte et récente, CI en cours, ou PR des failles (pas à Dependabot)', () => {
			expect(relaunched({})).toBe(false);
			expect(relaunched({ statusCheckRollup: [{ status: 'IN_PROGRESS', conclusion: '' }] })).toBe(
				false
			);
			expect(
				relaunched({
					headRefName: 'chore/failles-2026-12-21',
					author: { login: 'quelquun' },
					mergeable: 'CONFLICTING'
				})
			).toBe(false);
		});

		const summary = (dependencies: FaillesData['dependencies']): string =>
			formatSummary(
				night({
					failles: { ok: true, data: { open: 0, severe: 0, pr: null, dependencies } }
				}),
				[night()]
			);
		it('bilan : celles ouvertes depuis plus de 7 jours, et les relancées', () => {
			const text = summary({
				waiting: [
					{ number: 3531, title: 'bump a', state: 'green', days: 25 },
					{ number: 4376, title: 'failles', state: 'conflict', days: 8 }
				],
				relaunched: [4466],
				refused: [4201]
			});
			expect(text).toContain('Mises à jour ouvertes depuis plus de 7 jours : 2');
			expect(text).toContain('  #3531 bump a (verte, 25 jours)');
			expect(text).toContain('  #4376 failles (en conflit, 8 jours)');
			expect(text).toContain('  relancées : #4466');
			expect(text).toContain('  ⚠️ relance refusée : #4201');
		});
		it('bilan : une relance pas lue est nommée, même seule, et n’est pas « relancée »', () => {
			const text = summary({ waiting: [], relaunched: [], refused: [], unread: [4685] });
			expect(text).toContain('  ⚠️ relance pas lue par Dependabot : #4685');
			expect(text).not.toContain('relancées');
		});
		it('bilan d’un essai : « à relancer », rien n’a été écrit', () => {
			const text = summary({ waiting: [], relaunched: [4466], refused: [], trial: true });
			expect(text).toContain('  à relancer (essai) : #4466');
			expect(text).not.toContain('relancées');
		});
		it('bilan : rien en attente ni relancé, ou bilan d’avant : pas de ligne', () => {
			expect(summary({ waiting: [], relaunched: [], refused: [] })).not.toContain('Mises à jour');
			expect(summary(undefined)).not.toContain('Mises à jour');
		});
		it('isNight : champ accepté, refusé s’il est mal formé ; aucune notification', () => {
			const data = {
				open: 0,
				severe: 0,
				pr: null,
				dependencies: {
					waiting: [{ number: 1, title: 't', state: 'red' as const, days: 9 }],
					relaunched: [1],
					refused: []
				}
			};
			const good = night({ failles: { ok: true, data } });
			expect(isNight(JSON.parse(JSON.stringify(good)))).toBe(true);
			expect(newReds([night()], good)).toEqual([]);
			const withUnread = (unread: unknown): unknown => ({
				...good,
				failles: { ok: true, data: { ...data, dependencies: { ...data.dependencies, unread } } }
			});
			expect(isNight(withUnread([2]))).toBe(true);
			expect(isNight(withUnread('x'))).toBe(false);
			const bad = { ...data, dependencies: { waiting: 'x' } };
			expect(isNight({ ...good, failles: { ok: true, data: bad } })).toBe(false);
		});
	});

	describe('ligne du bilan', () => {
		const base: FaillesData = { open: 4, severe: 2, pr: null };
		const line = (changes: Partial<FaillesData>): string => {
			const text = formatSummary(night({ failles: { ok: true, data: { ...base, ...changes } } }), [
				night()
			]);
			return text.split('\n').find((l) => l.startsWith('Failles')) ?? '';
		};
		it('sans PR', () => {
			expect(line({})).toBe('Failles : 4 ouvertes (2 graves) · PR des failles : aucune');
			expect(faillesLine(base)).toBe(line({}));
		});
		it('PR verte, rouge, en cours', () => {
			const pr = { number: 12, url: 'u' };
			expect(line({ pr: { ...pr, state: 'green' } })).toContain('PR des failles : #12 verte');
			expect(line({ pr: { ...pr, state: 'red' } })).toContain('PR des failles : #12 rouge');
			expect(line({ pr: { ...pr, state: 'pending' } })).toContain('PR des failles : #12 en cours');
		});
		it('ouverte cette nuit : auto-merge, ou à relire', () => {
			expect(line({ opened: { number: 13, url: 'u', review: [] } })).toContain(
				'#13 ouverte cette nuit (auto-merge)'
			);
			expect(line({ opened: { number: 13, url: 'u', review: ['tar 7 → 8'] } })).toContain(
				'#13 ouverte cette nuit (à relire : tar 7 → 8)'
			);
		});
		it('1 faille, 0 grave : singulier', () => {
			expect(line({ open: 1, severe: 0 })).toContain('1 ouverte (0 grave)');
		});
		it('essai : ce que audit --fix changerait', () => {
			const text = formatSummary(
				night({ failles: { ok: true, data: { ...base, preview: ['tar : >=7.5.21 → >=8.0.2'] } } }),
				[night()]
			);
			expect(text).toContain('audit --fix changerait : tar : >=7.5.21 → >=8.0.2');
		});
		it('étape en panne : nommée avec sa cause', () => {
			const text = formatSummary(night({ failles: { ok: false, failure: 'gh : pas de réseau' } }), [
				night()
			]);
			expect(text).toContain('Failles : failles pas relevées : gh : pas de réseau');
		});
		it('nuit d’avant sans le champ : pas de ligne Failles', () => {
			expect(formatSummary(night(), [night()])).not.toContain('Failles');
		});
	});

	it('texte de la PR : chaque faille, les planchers, la ligne de doc', () => {
		const advisories = parseAudit(auditJson) ?? [];
		const body = faillesPrBody(advisories, ['tar : >=7.5.21 → >=8.0.2'], ['tar 7 → 8']);
		expect(body).toContain('tar');
		expect(body).toContain('>=8.0.0');
		expect(body).toContain('high');
		expect(body).toContain('GHSA-');
		expect(body).toContain('tar : >=7.5.21 → >=8.0.2');
		expect(body).toContain('à relire : tar 7 → 8');
		expect(body).toContain(
			'Doc-inchangée: planchers de sécurité, aucun comportement décrit ne change'
		);
		expect(faillesPrBody(advisories, [], [])).not.toContain('à relire');
		expect(faillesPrBody(advisories, [], [], ['Planchers non fusionnés : x'])).toContain(
			'Planchers non fusionnés : x'
		);
	});

	it('une panne des failles se notifie comme les autres, une PR rouge non', () => {
		const down = night({ failles: { ok: false, failure: 'gh : 401' } });
		expect(notifiedOutages([night()], down)).toEqual(['failles']);
		expect(newReds([night()], down)[0]).toContain('failles pas relevées : gh : 401');
		const red = night({
			failles: { ok: true, data: { open: 1, severe: 1, pr: { number: 3, url: 'u', state: 'red' } } }
		});
		expect(newReds([night()], red)).toEqual([]);
	});

	it('isNight : avec et sans failles', () => {
		const data: FaillesData = { open: 0, severe: 0, pr: null };
		expect(isNight(night())).toBe(true);
		expect(isNight(JSON.parse(JSON.stringify(night({ failles: { ok: true, data } }))))).toBe(true);
		expect(isNight(night({ failles: { ok: false, failure: 'x' } }))).toBe(true);
		expect(isNight({ ...night(), failles: { ok: true, data: { open: 'x' } } })).toBe(false);
		expect(isNight({ ...night(), failles: 3 })).toBe(false);
		expect(isNight({ ...night(), outages: ['failles'] })).toBe(true);
	});
});

describe('tri du matin', () => {
	const reds = (n: number) => Array.from({ length: n }, (_, i) => `test rouge : t${i}`);

	it('aucun rouge nouveau : pas de session', () => {
		expect(triageDecision([], [], '2026-12-07')).toBeNull();
	});

	it('pannes et gardes de doc seules : pas de session (ni test rouge, ni preuve cassée)', () => {
		expect(
			triageDecision(
				['vérifications à l’écran : en panne (port pris)', 'garde de doc rouge : docs:check-links'],
				[],
				'2026-12-07'
			)
		).toBeNull();
		expect(
			triageDecision(['preuve cassée : V35 (x)', 'garde de doc rouge : y'], [], '2026-12-07')
		).toMatchObject({ open: true });
	});

	it('des rouges nouveaux : session trier-nuit-<date>, branche et worktree à elle', () => {
		expect(triageDecision(reds(4), ['main', 'ecarts-divers'], '2026-12-07')).toEqual({
			open: true,
			subject: 'trier-nuit-2026-12-07',
			branch: 'test/verifs-nuit-2026-12-07'
		});
	});

	it('beaucoup de rouges nouveaux (113, nuit du 2026-12-10) : le tri s’ouvre quand même', () => {
		expect(triageDecision(reds(113), [], '2026-12-10')).toEqual({
			open: true,
			subject: 'trier-nuit-2026-12-10',
			branch: 'test/verifs-nuit-2026-12-10'
		});
	});

	it('le tri de la veille encore ouvert : pas de second', () => {
		expect(triageDecision(reds(2), ['trier-nuit-2026-12-06'], '2026-12-07')).toEqual({
			open: false,
			reason: 'trier-nuit-2026-12-06 encore ouvert'
		});
	});

	it('commande : PATH de launchd complété, install dans le worktree, Claude depuis le dépôt principal', () => {
		const c = triageCommand('2026-12-07', "/d/l'ubu", '/d/wt', ['/h/.local/bin', '/n/bin']);
		expect(c).toBe(
			`export PATH='/h/.local/bin:/n/bin':"$PATH" && cd '/d/wt' && pnpm install --prefer-offline && cd '/d/l'\\''ubu' && exec claude '/trier-nuit 2026-12-07' -n 'trier-nuit-2026-12-07' --remote-control 'trier-nuit-2026-12-07'; echo '⛔ lancement de trier-nuit-2026-12-07 raté'; exec zsh -l`
		);
	});

	it('ligne du bilan et mot de la notification', () => {
		expect(triageLine({ open: true, subject: 'trier-nuit-2026-12-07', branch: 'b' })).toBe(
			'Tri du matin : session trier-nuit-2026-12-07 ouverte (tmux, Remote Control)'
		);
		expect(triageLine({ open: false, reason: 'x encore ouvert' })).toBe(
			'Tri du matin : pas ouvert (x encore ouvert)'
		);
		expect(triageLine('tmux refusé')).toBe('⚠️ Tri du matin : pas ouvert, tmux refusé');
		expect(triageNote({ open: true, subject: 's', branch: 'b' })).toBe('tri du matin ouvert');
		expect(triageNote({ open: false, reason: 'r' })).toBe('pas de tri du matin');
		expect(triageNote('panne')).toBe('tri du matin en panne');
	});

	it('le bilan montre la ligne du tri ; isNight l’accepte', () => {
		const n = night({ triage: 'Tri du matin : pas ouvert (x)' });
		expect(formatSummary(n, [night({ date: '2026-11-25' })])).toContain(
			'Tri du matin : pas ouvert (x)'
		);
		expect(isNight(JSON.parse(JSON.stringify(n)))).toBe(true);
		expect(isNight({ ...night(), triage: 3 })).toBe(false);
	});
});

// Chaque test lance le vrai script (tsx, git fetch d'une référence absente) : 4 à 5 s
// mesurées le 2026-12-13, au bord de la limite de 5 s de vitest sur une machine chargée.
describe('pnpm nuit (le script)', { timeout: 30_000 }, () => {
	const TSX = resolve(__dirname, '../../node_modules/.bin/tsx');
	const INDEX = resolve(__dirname, '../nuit/index.ts');
	let state = '';

	afterEach(() => {
		if (state !== '') rmSync(state, { recursive: true, force: true });
		state = '';
	});

	function nuit(args: string[]): { status: number | null; out: string } {
		const result = spawnSync(TSX, [INDEX, ...args], {
			encoding: 'utf8',
			// Filet : si la garde du second lancement manquait, la nuit s'arrêterait à la
			// préparation (worktree et commit introuvables) au lieu de jouer pour de vrai.
			env: {
				...process.env,
				NUIT_ETAT: state,
				NUIT_TRI: 'non',
				NUIT_WORKTREE: join(state, 'pas-de-worktree'),
				NUIT_REF: 'refs/nuit/inexistante',
				// … et sa notification ne partirait pas (canal ntfy absent).
				PREVENIR_CANAL: join(state, 'pas-de-canal'),
				PREVENIR_ETAT: join(state, 'prevenir')
			},
			timeout: 30_000
		});
		return { status: result.status, out: `${result.stdout}${result.stderr}` };
	}

	function localToday(): string {
		return new Date().toLocaleDateString('sv-SE');
	}

	it('sans nuit : le dit', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		const { status, out } = nuit([]);
		expect(status).toBe(0);
		expect(out).toContain('Aucune nuit jouée');
	});

	it('affiche le bilan de la dernière nuit écrite', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		const current = night({ date: localToday(), verifs: verifs({ [TEST_A]: 'red' }) });
		writeFileSync(join(state, `${localToday()}.json`), JSON.stringify(current));
		const { status, out } = nuit([]);
		expect(status).toBe(0);
		expect(out).toContain(`Nuit du ${localToday()} (main abc1234)`);
		expect(out).toContain(`rouge : ${TEST_A}`);
	});

	it('--lancer une seconde fois le même jour : refusé, bilan de la nuit intact', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		const file = join(state, `${localToday()}.json`);
		const written = JSON.stringify(night({ date: localToday() }));
		writeFileSync(file, written);
		const { status, out } = nuit(['--lancer']);
		expect(status).toBe(1);
		expect(out).toContain('déjà jouée');
		expect(out).toContain('--essai');
		expect(readFileSync(file, 'utf8')).toBe(written);
		expect(readdirSync(state).sort()).toEqual([`${localToday()}.json`]);
	});

	it('verrou d’une nuit morte, sans bilan : `pnpm nuit` le dit', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		writeFileSync(join(state, '2026-11-28.json'), JSON.stringify(night({ date: '2026-11-28' })));
		// PID 999999 : aucun processus (au-delà de la limite de macOS et de Linux).
		writeFileSync(join(state, 'verrou'), '999999 2026-11-29\n');
		const { status, out } = nuit([]);
		expect(status).toBe(0);
		expect(out).toContain('⚠️ La nuit du 2026-11-29 est morte en route, sans bilan');
		expect(out).toContain('Nuit du 2026-11-28');
	});

	it('--lancer après une nuit morte : le bilan la dit, gardée si la notification échoue', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		writeFileSync(join(state, 'verrou'), '999999 2026-11-28\n');
		const { out } = nuit(['--lancer']);
		expect(out).toContain('⚠️ La nuit du 2026-11-28 est morte en route, sans bilan');
		const written: unknown = JSON.parse(readFileSync(join(state, `${localToday()}.json`), 'utf8'));
		expect(written).toMatchObject({ died: '2026-11-28', diedPending: '2026-11-28' });
		expect(readdirSync(state)).not.toContain('verrou');
	});

	it('--lancer après une nuit morte : notifiée dès le départ, une seule fois', async () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		writeFileSync(join(state, 'verrou'), '999999 2026-11-28\n');
		writeFileSync(join(state, 'canal'), 'canal-de-test');
		const bilan = join(state, `${localToday()}.json`);
		// Faux ntfy : chaque message reçu, et si le bilan de la nuit existait déjà à ce moment
		const received: Array<{ body: string; bilanWritten: boolean }> = [];
		const server = createServer((request, response) => {
			let body = '';
			request.on('data', (chunk: Buffer) => (body += chunk.toString()));
			request.on('end', () => {
				received.push({ body, bilanWritten: existsSync(bilan) });
				response.end('{}');
			});
		});
		await new Promise<void>((done) => server.listen(0, '127.0.0.1', done));
		const address = server.address();
		const port = typeof address === 'object' && address !== null ? address.port : 0;
		try {
			const child = spawn(TSX, [INDEX, '--lancer'], {
				env: {
					...process.env,
					NUIT_ETAT: state,
					NUIT_TRI: 'non',
					NUIT_WORKTREE: join(state, 'pas-de-worktree'),
					NUIT_REF: 'refs/nuit/inexistante',
					PREVENIR_CANAL: join(state, 'canal'),
					PREVENIR_ETAT: join(state, 'prevenir'),
					NTFY_SERVEUR: `http://127.0.0.1:${port}`
				}
			});
			await new Promise<void>((done) => child.on('close', () => done()));
		} finally {
			server.close();
		}
		// La préparation échoue ici : ses trois étapes en panne font un bilan à notifier. Deux
		// messages : la nuit morte au départ, puis le bilan, qui ne la redit pas.
		expect(received.map((r) => r.body)).toEqual([
			expect.stringContaining('nuit du 28 nov. morte en route, sans bilan'),
			expect.stringContaining('bilan de la nuit à lire')
		]);
		expect(received[1].body).not.toContain('morte en route');
		expect(received[0].bilanWritten).toBe(false);
		const written: unknown = JSON.parse(readFileSync(bilan, 'utf8'));
		expect(written).toMatchObject({ died: '2026-11-28' });
		expect(written).not.toHaveProperty('diedPending');
	}, 60_000);

	it('--lancer --essai après une nuit morte : la nuit morte reste à dire', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		writeFileSync(join(state, 'verrou'), '999999 2026-11-28\n');
		expect(nuit(['--lancer', '--essai']).out).not.toContain('morte en route');
		expect(readFileSync(join(state, 'verrou'), 'utf8')).toBe('999999 2026-11-28\n');
		expect(nuit([]).out).toContain('⚠️ La nuit du 2026-11-28 est morte en route, sans bilan');
	});

	it('verrou d’un essai mort : `pnpm nuit` n’en dit rien', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		writeFileSync(join(state, '2026-11-28.json'), JSON.stringify(night({ date: '2026-11-28' })));
		writeFileSync(join(state, 'verrou'), '999999 2026-11-29 essai\n');
		expect(nuit([]).out).not.toContain('morte en route');
	});

	it('argument inconnu : usage, code 2', () => {
		state = mkdtempSync(join(tmpdir(), 'nuit-'));
		expect(nuit(['--lancer', '--force']).status).toBe(2);
	});
});
