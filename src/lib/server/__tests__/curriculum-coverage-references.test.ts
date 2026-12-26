/**
 * Couverture d'une séance — points de CHAQUE référence, et calcul à blanc
 * ======================================================================
 *
 * Comportements validés par David (chantier `cahier-de-texte`, PR 4, 2026-12-09) :
 * - A1 : après chaque référence, l'éditeur montre les points qu'elle apporte
 *   (pastilles automatiques) → le serveur les rend référence par référence ;
 * - Q2 : une ressource taguable qui n'apporte aucun point → liste vide (« aucun
 *   point »), une ressource qui ne porte jamais de points (chapitre) → absente ;
 * - L2 : un point archivé ou disparu n'est pas montré ;
 * - A2 / A3 : calcul après une pause de frappe, sur le texte NON enregistré,
 *   sans rien écrire en base (`previewCoverage`).
 */
import { describe, it, expect } from 'vitest';
import {
	ClassNotReadableError,
	computeEntryCoverage,
	EntryNotReadableError,
	previewCoverage
} from '../curriculum-coverage';
import { createFakeSupabase, type Call } from './helpers/fake-supabase';

const ENTRY = '0e000000-0000-4000-8000-000000000001';
const CLASSE = '0c000000-0000-4000-8000-000000000001';
const AUTRE_CLASSE = '0c000000-0000-4000-8000-000000000002';
const P_TANGENTE = '11111111-1111-4111-8111-111111111111';
const P_DERIVEE = '22222222-2222-4222-8222-222222222222';
const P_ARCHIVE = '33333333-3333-4333-8333-333333333333';
const EXO = '66666666-6666-4666-8666-666666666666';
const EXO_VIDE = '66666666-6666-4666-8666-666666666667';
const SERIE = '77777777-7777-4777-8777-777777777777';
const T_SERIE = '88888888-8888-4888-8888-888888888888';
const FICHE = '99999999-9999-4999-8999-999999999999';
const CHAPITRE = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';

const POINTS = [
	{ id: P_TANGENTE, archived_at: null, grade: '1SPE' },
	{ id: P_DERIVEE, archived_at: null, grade: '1SPE' },
	{ id: P_ARCHIVE, archived_at: '2026-10-01T00:00:00Z', grade: '1SPE' }
];

function inIds(calls: Call[]): string[] {
	return (calls.find((c) => c.method === 'in')?.args[1] as string[]) ?? [];
}

function eqValue(calls: Call[], column: string): unknown {
	return calls.find((c) => c.method === 'eq' && c.args[0] === column)?.args[1];
}

interface FakeOptions {
	lesson?: string;
	/** Classe de la séance enregistrée. */
	entryClass?: string;
	/** Classes lisibles (RLS) et leur niveau. */
	classes?: Record<string, string | null>;
	/** Réponses d'autres tables (fiches), essayées avant celles du décor */
	extra?: (table: string) => { data: unknown } | undefined;
}

function fakeFor(options: FakeOptions = {}) {
	const classes = options.classes ?? { [CLASSE]: '1SPE' };
	return createFakeSupabase((table, calls) => {
		const extra = options.extra?.(table);
		if (extra) return extra;
		switch (table) {
			case 'class_journal_entries':
				return {
					data: {
						lesson_content: options.lesson ?? '',
						class_id: options.entryClass ?? CLASSE,
						classes: { grade: '1SPE' }
					}
				};
			case 'classes': {
				const id = eqValue(calls, 'id') as string;
				return { data: id in classes ? { id, grade: classes[id] } : null };
			}
			case 'journal_entry_homework':
				return { data: [] };
			case 'curriculum_point_automatismes':
				return { data: [] };
			case 'exercise_curriculum_points':
				return {
					data: [
						{ exercise_id: EXO, point_id: P_DERIVEE },
						{ exercise_id: EXO, point_id: P_ARCHIVE }
					].filter((r) => inIds(calls).includes(r.exercise_id))
				};
			case 'series':
				return { data: [{ id: SERIE, items: [{ templateId: T_SERIE, quantity: 1, delay: 20 }] }] };
			case 'question_templates':
				return { data: [{ id: T_SERIE }] };
			case 'question_template_points':
				return {
					data: [
						{ template_id: T_SERIE, point_id: P_TANGENTE, curriculum_points: { grade: '1SPE' } }
					]
				};
			case 'curriculum_points':
				return { data: POINTS.filter((p) => inIds(calls).includes(p.id)) };
			case 'journal_entry_points':
				throw new Error('Le calcul ne doit rien lire ni écrire dans journal_entry_points');
			default:
				throw new Error(`Table inattendue : ${table}`);
		}
	});
}

const TEXTE = [
	`Série [[series:${SERIE}|Tangentes]]`,
	`Exercice [[exercise:${EXO}|Dériver]]`,
	`Exercice non tagué [[exercise:${EXO_VIDE}|Sans tag]]`,
	`Fiche sans exercices choisis [[worksheet:${FICHE}|Fiche]]`,
	`Chapitre [[chapter:${CHAPITRE}|Dérivation]]`
].join('\n');

describe('computeEntryCoverage — points de chaque référence (A1)', () => {
	it('rend, par référence citée, les points qu’elle apporte', async () => {
		const fake = fakeFor({ lesson: TEXTE });
		const { pointsByReference } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(pointsByReference.get(`series:${SERIE}`)).toEqual([P_TANGENTE]);
		expect(pointsByReference.get(`exercise:${EXO}`)).toEqual([P_DERIVEE]);
	});

	it('Q2 : ressource taguable sans point → liste vide, fiche sans sélection comprise', async () => {
		const fake = fakeFor({ lesson: TEXTE });
		const { pointsByReference } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(pointsByReference.get(`exercise:${EXO_VIDE}`)).toEqual([]);
		expect(pointsByReference.get(`worksheet:${FICHE}`)).toEqual([]);
	});

	it('une ressource qui ne porte jamais de points (chapitre) est absente', async () => {
		const fake = fakeFor({ lesson: TEXTE });
		const { pointsByReference } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(pointsByReference.has(`chapter:${CHAPITRE}`)).toBe(false);
	});

	it('L2 : un point archivé n’est pas montré derrière la référence', async () => {
		const fake = fakeFor({ lesson: TEXTE });
		const { pointsByReference } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(pointsByReference.get(`exercise:${EXO}`)).not.toContain(P_ARCHIVE);
	});
});

describe('previewCoverage — calcul à blanc sur le texte non enregistré (A2, A3)', () => {
	it('calcule d’après les textes reçus, pas d’après la séance enregistrée', async () => {
		const fake = fakeFor({ lesson: 'Texte enregistré sans référence' });
		const { origins, pointsByReference } = await previewCoverage(fake.client as never, {
			classId: CLASSE,
			entryId: ENTRY,
			contents: [`[[series:${SERIE}|Tangentes]]`, `Revoir [[exercise:${EXO}|Dériver]]`]
		});
		expect([...origins.keys()].sort()).toEqual([P_DERIVEE, P_TANGENTE].sort());
		expect(pointsByReference.get(`series:${SERIE}`)).toEqual([P_TANGENTE]);
	});

	it('séance pas encore enregistrée : calcul sur la classe seule', async () => {
		const fake = fakeFor();
		const { origins } = await previewCoverage(fake.client as never, {
			classId: CLASSE,
			entryId: null,
			contents: [`[[series:${SERIE}|Tangentes]]`]
		});
		expect([...origins.keys()]).toEqual([P_TANGENTE]);
	});

	it('séance enregistrée sans référence : aucun point', async () => {
		const fake = fakeFor();
		const { origins } = await previewCoverage(fake.client as never, {
			classId: CLASSE,
			entryId: ENTRY,
			contents: ['Rien de cité']
		});
		expect([...origins.keys()]).toEqual([]);
	});

	it('n’écrit rien en base', async () => {
		const fake = fakeFor();
		await previewCoverage(fake.client as never, {
			classId: CLASSE,
			entryId: ENTRY,
			contents: [`[[series:${SERIE}|Tangentes]]`]
		});
		const writes = fake.queries.flatMap((q) =>
			q.calls.filter((c) => ['insert', 'update', 'upsert', 'delete'].includes(c.method))
		);
		expect(writes).toEqual([]);
	});

	it('classe illisible (RLS : zéro ligne) → ClassNotReadableError', async () => {
		const fake = fakeFor({ classes: {} });
		await expect(
			previewCoverage(fake.client as never, { classId: CLASSE, entryId: null, contents: [''] })
		).rejects.toBeInstanceOf(ClassNotReadableError);
	});

	it('séance d’une autre classe → EntryNotReadableError', async () => {
		const fake = fakeFor({ entryClass: AUTRE_CLASSE });
		await expect(
			previewCoverage(fake.client as never, { classId: CLASSE, entryId: ENTRY, contents: [''] })
		).rejects.toBeInstanceOf(EntryNotReadableError);
	});
});

describe('computeEntryCoverage — fiche citée illisible (L183)', () => {
	const FICHE_ILLISIBLE = '99999999-9999-4999-8999-999999999998';
	const VERSION = '99999999-9999-4999-8999-999999999997';

	/** La fiche a une version prête, mais sa déclinaison principale ne se lit pas */
	function fakeAvecFicheIllisible(lesson: string) {
		return fakeFor({
			lesson,
			extra: (table) => {
				if (table === 'worksheet_versions') return { data: { id: VERSION } };
				if (table === 'worksheet_tracks') return { data: null };
				return undefined;
			}
		});
	}

	const texte = [
		`Exercice [[exercise:${EXO}|Dériver]]`,
		`Fiche [[worksheet:${FICHE_ILLISIBLE}#3|Fiche]]`
	].join('\n');

	it('le reste du bilan se calcule : les autres références gardent leurs points', async () => {
		const fake = fakeAvecFicheIllisible(texte);
		const { origins, pointsByReference } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(pointsByReference.get(`exercise:${EXO}`)).toEqual([P_DERIVEE]);
		expect([...origins.keys()]).toEqual([P_DERIVEE]);
	});

	it('la fiche illisible n’apporte aucun point et n’est pas prise pour une faute de frappe', async () => {
		const fake = fakeAvecFicheIllisible(texte);
		const { pointsByReference, numerosIntrouvables } = await computeEntryCoverage(
			fake.client as never,
			ENTRY
		);
		expect(pointsByReference.get(`worksheet:${FICHE_ILLISIBLE}#3`)).toEqual([]);
		expect(numerosIntrouvables).toEqual([]);
	});
});
