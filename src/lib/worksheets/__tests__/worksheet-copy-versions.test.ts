/**
 * La copie de l'élève ne change pas d'une version de la fiche à l'autre (ADR 0050)
 * ================================================================================
 *
 * « Nouvelle version » recopie sections et lignes : elles ont de NOUVEAUX ids, mais gardent leur
 * référence fixe (`line_id`). Valeurs tirées et ordre mélangé sont calculés sur elle : la même
 * affectation passée de la v1 à la v2 donne à l'élève la même copie pour chaque exercice présent
 * dans les deux. Témoin : mêmes ids, références différentes → une autre copie (la graine dépend
 * bien de `line_id`, pas de l'id).
 */
import { describe, it, expect } from 'vitest';
import { assignmentCopyScope, buildWorksheetCopy, type WorksheetForCopy } from '../worksheet-copy';

// ============================================================================
// FIXTURES
// ============================================================================

/** Lignes : référence fixe, section (référence), position */
const LINES = [
	{ line: 'L1', section: 'S1', position: 1 },
	{ line: 'L2', section: 'S1', position: 2 },
	{ line: 'L3', section: 'S1', position: 3 },
	{ line: 'L4', section: 'S1', position: 4 },
	{ line: 'L5', section: 'S1', position: 5 },
	{ line: 'L6', section: 'S1', position: 6 }
];

const ASSIGNMENT = {
	id: 'aff-1',
	worksheet_id: 'fiche-1',
	guidance_level: 'guided',
	individualized: true
};

function exerciseContent(line: string) {
	return {
		id: `ex-${line}`,
		title: `Titre ${line}`,
		shared: { variables: [{ name: 'a', expression: '{{2..99999}}' }] },
		variations: [{ label: 'guided', statement_md: `${line} : {{a}}`, solution_md: '{{a}}' }]
	};
}

/**
 * Une version de la fiche : `idOf` donne l'id de chaque ligne ou section, `refOf` sa référence
 * fixe.
 */
function version(idOf: (ref: string) => string, refOf: (ref: string) => string): WorksheetForCopy {
	return {
		id: 'fiche-1',
		title: 'Fiche',
		description: null,
		type: 'worksheet',
		config: { shuffle_exercises: true },
		sections: [
			{ id: idOf('S1'), line_id: refOf('S1'), title: 'A', instructions: null, position: 1 }
		],
		worksheet_exercises: LINES.map((l) => ({
			id: idOf(l.line),
			line_id: refOf(l.line),
			exercise_id: `ex-${l.line}`,
			position: l.position,
			points: null,
			section_id: idOf(l.section),
			custom_instructions: null,
			variation_index: null,
			exercise: exerciseContent(l.line)
		}))
	} as unknown as WorksheetForCopy;
}

/** La copie d'un élève : énoncés dans l'ordre affiché */
function copyOf(ws: WorksheetForCopy, studentId: string): string[] {
	const copy = buildWorksheetCopy(ws, assignmentCopyScope(ASSIGNMENT, { studentId }));
	const ordered = copy.exercise_order
		? copy.exercise_order.map((index) => copy.exercises[index])
		: copy.exercises;
	return ordered.map((e) => e.statement);
}

const STUDENTS = ['eleve-1', 'eleve-2', 'eleve-3'];

/** v1 : l'id est la référence fixe (toute ligne d'avant les versions, toute ligne neuve) */
const V1 = version(
	(ref) => `v1-${ref}`,
	(ref) => `v1-${ref}`
);
/** v2 : nouveaux ids, mêmes références */
const V2 = version(
	(ref) => `v2-${ref}`,
	(ref) => `v1-${ref}`
);
/** Témoin : ids de la v1, autres références */
const TEMOIN = version(
	(ref) => `v1-${ref}`,
	(ref) => `autre-${ref}`
);

// ============================================================================
// TESTS
// ============================================================================

describe('copie : la référence fixe, pas l’id de la ligne', () => {
	it('v1 → v2 : même copie pour chaque élève (valeurs et ordre)', () => {
		for (const studentId of STUDENTS) {
			expect(copyOf(V2, studentId)).toEqual(copyOf(V1, studentId));
		}
	});

	it('témoin : mêmes ids, autres références → une autre copie', () => {
		const differentes = STUDENTS.filter(
			(studentId) => copyOf(TEMOIN, studentId).join() !== copyOf(V1, studentId).join()
		);
		expect(differentes).toEqual(STUDENTS);
	});

	it('témoin d’ordre : la graine de la section suit sa référence', () => {
		// Mêmes valeurs (mêmes références de lignes), seule la référence de la section change
		const autreSection = version(
			(ref) => `v1-${ref}`,
			(ref) => (ref === 'S1' ? 'autre-S1' : `v1-${ref}`)
		);
		const ordres = (ws: WorksheetForCopy) => STUDENTS.map((s) => copyOf(ws, s).join('|'));
		expect(ordres(autreSection)).not.toEqual(ordres(V1));
		// … mais chaque élève garde ses valeurs : seul l'ordre a bougé
		for (const studentId of STUDENTS) {
			expect([...copyOf(autreSection, studentId)].sort()).toEqual(
				[...copyOf(V1, studentId)].sort()
			);
		}
	});
});
