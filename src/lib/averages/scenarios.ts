/**
 * Simulateur de moyennes : les scénarios à charger, et la sauvegarde sur l'appareil
 * (phase 0, choix 2 : rien ne part au serveur, seul le navigateur garde les notes).
 *
 * @module averages/scenarios
 */
import { z } from 'zod';
import type { GradeRow } from './averages.ts';

// Types

export interface SimulatorState {
	rows: GradeRow[];
	/** Barème et coefficient de la prochaine note */
	next: { outOf: string; coefficient: string };
}

export interface Scenario {
	id: string;
	title: string;
	/** Ce qu'il faut regarder, en une phrase */
	lesson: string;
	state: SimulatorState;
}

// Constantes

export const STORAGE_KEY = 'chiphre:simulateur-moyennes';
export const MAX_ROWS = 50;
/** Longueur d'une case : les champs la bornent, la relecture la vérifie */
export const MAX_FIELD_LENGTH = 20;

const FIELD = z.string().max(MAX_FIELD_LENGTH);

const STATE_SCHEMA = z.object({
	rows: z.array(z.object({ score: FIELD, outOf: FIELD, coefficient: FIELD })).max(MAX_ROWS),
	next: z.object({ outOf: FIELD, coefficient: FIELD })
});

const NEXT_ON_TWENTY = { outOf: '20', coefficient: '1' };

/** Raccourci : « 12/20 », « 8/20×3 » */
function rows(...grades: string[]): GradeRow[] {
	return grades.map((text) => {
		const [fraction, coefficient = '1'] = text.split('×');
		const [score, outOf] = fraction.split('/');
		return { score, outOf, coefficient };
	});
}

/** La page s'ouvre sur l'exemple de la phase 0 : 4/10 et 30/40 */
export const DEFAULT_STATE: SimulatorState = {
	rows: rows('4/10', '30/40'),
	next: NEXT_ON_TWENTY
};

export const SCENARIOS: Scenario[] = [
	{
		id: 'zero',
		title: 'Le 0 du début de trimestre',
		lesson:
			'Un 0 fait très mal au début ; regarde de combien chaque nouvelle note bonne te fait remonter.',
		state: { rows: rows('0/20', '13/20', '14/20'), next: NEXT_ON_TWENTY }
	},
	{
		id: 'interro',
		title: 'Petite interro sur 5, gros contrôle sur 40',
		lesson:
			'Ramenée sur 20, l’interro sur 5 pèse autant que le contrôle ; au total des points, le contrôle compte huit fois plus.',
		state: { rows: rows('2/5', '34/40', '3/5'), next: { outOf: '5', coefficient: '1' } }
	},
	{
		id: 'coefficient',
		title: 'Le coefficient 3',
		lesson:
			'Le devoir commun compte comme trois notes : compare la moyenne sans coefficients (A) et avec (B).',
		state: { rows: rows('15/20', '14/20', '8/20×3'), next: NEXT_ON_TWENTY }
	},
	{
		id: 'fin',
		title: 'Fin de trimestre',
		lesson:
			'Avec dix notes déjà là, une nouvelle note ne fait presque plus bouger la moyenne : regarde la pente de la droite.',
		state: {
			rows: rows(
				'12/20',
				'11/20',
				'14/20',
				'10/20',
				'13/20',
				'12/20',
				'15/20',
				'11/20',
				'12/20',
				'13/20'
			),
			next: NEXT_ON_TWENTY
		}
	}
];

// Functions

/** Copie d'un état, pour qu'un scénario chargé puis modifié reste intact */
export function cloneState(state: SimulatorState): SimulatorState {
	return { rows: state.rows.map((row) => ({ ...row })), next: { ...state.next } };
}

/** Relit l'état gardé sur l'appareil ; null s'il n'y en a pas ou s'il est abîmé */
export function readState(raw: string | null): SimulatorState | null {
	if (raw === null) return null;
	let json: unknown;
	try {
		json = JSON.parse(raw);
	} catch {
		return null;
	}
	const parsed = STATE_SCHEMA.safeParse(json);
	return parsed.success ? parsed.data : null;
}
