/**
 * `.comparer L M` — comparer deux séries (outils statistiques v2, lot 5, PR (a),
 * Q111-Q114, 2026-10-03 ; 2de `2-169`). Un tableau d'indicateurs, une colonne
 * par série, sous la ligne de l'historique ; AUCUNE phrase de conclusion : la
 * comparaison écrite reste le travail de l'élève.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { actionsFor } from '../actions';
import { CalcDesk } from '../desk.svelte';
import { summarizeList } from '#lib/statistics/describe.ts';
import { formatSummary } from '#lib/statistics/format.ts';
import { describeList } from '#lib/statistics/describe.ts';
import type { ComparisonScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

// =============================================================================
// Helpers
// =============================================================================

function session(lists: Record<string, string>): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	return { atelier, engine: new WebReplEngine() };
}

const NOTES = { L: '12 ; 15 ; 9 ; 14 ; 10', M: '8 ; 17 ; 11 ; 13 ; 16 ; 7' };

const compared = (s: CalcSession, input: string) => {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return { result, scene: result.chart as ComparisonScene };
};

const refusal = (s: CalcSession, input: string) => {
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
};

// =============================================================================
// Cas nominal
// =============================================================================

describe('la commande se découvre', () => {
	it('« comparer » au catalogue, avec son exemple et son décor', () => {
		const entry = commandCatalog(new WebReplEngine()).find((c) => c.french === 'comparer');

		expect(entry?.example).toBe('.comparer L M');
		expect(entry?.exampleSetup).toBeDefined();
	});
});

describe('cas nominal', () => {
	it('la ligne d’historique dit les deux séries et leurs effectifs, sans conclusion', () => {
		const { result } = compared(session(NOTES), '.comparer L M');

		expect(result.output).toBe('Comparaison de L (5 valeurs) et M (6 valeurs)');
	});

	it('un tableau : une colonne par série, les indicateurs dans l’ordre du programme', () => {
		const { scene } = compared(session(NOTES), '.comparer L M');

		expect(scene.kind).toBe('comparaison');
		expect(scene.columns).toEqual(['L', 'M']);
		expect(scene.rows.map((r) => r.header)).toEqual([
			'Effectif',
			'Moyenne',
			'Écart type',
			'Médiane',
			'Q1',
			'Q3',
			'Écart interquartile',
			'Minimum',
			'Maximum',
			'Étendue'
		]);
		// Trois groupes : moyenne–écart type, médiane…EI, min–max–étendue
		expect(scene.rows.filter((r) => r.groupStart).map((r) => r.header)).toEqual([
			'Moyenne',
			'Médiane',
			'Minimum'
		]);
	});

	it('les valeurs écrites par « Statistiques », case par case', () => {
		const { scene } = compared(session(NOTES), '.comparer L M');
		// La ligne « Moyenne ≈ 12,17 » de « Statistiques » → la case « ≈ 12,17 »
		const fromStatistics = (definition: string) => {
			const outcome = summarizeList(definition.split(';').map((v) => Number(v)));
			if (outcome === null || !outcome.ok) throw new Error('liste invalide');
			const lines = formatSummary(outcome.value, 'fr');
			return scene.rows.map((row) => {
				const line = lines.find((l) => l.startsWith(`${row.header} `))!;
				return line.slice(row.header.length).replace(/^ : /, '').replace(/^ = /, '').trim();
			});
		};

		expect(scene.rows.map((r) => r.cells[0])).toEqual(fromStatistics(NOTES.L));
		expect(scene.rows.map((r) => r.cells[1])).toEqual(fromStatistics(NOTES.M));
		// Un écart type non décimal s'annonce approché
		expect(scene.rows[2].cells[0]).toMatch(/^≈ /);
	});

	it('une seule valeur : au singulier ; des décimaux et des négatifs', () => {
		const { result, scene } = compared(session({ A: '2,5', B: '−1 ; 3,5' }), '.comparer A B');

		expect(result.output).toBe('Comparaison de A (1 valeur) et B (2 valeurs)');
		expect(scene.rows[1].cells).toEqual(['2,5', '1,25']);
		expect(scene.rows[7].cells).toEqual(['2,5', '−1']);
	});

	it('aucune liste créée', () => {
		const s = session(NOTES);
		compared(s, '.comparer L M');

		expect(s.atelier.objects).toHaveLength(2);
	});
});

// =============================================================================
// Boîtes côte à côte (lois-post-bac L3d, phase 0 du lot 3 § 5)
// =============================================================================

/** Les cinq valeurs d'une boîte du programme : min, Q1, médiane, Q3, max */
function fiveOf(definition: string): number[] {
	const summary = describeList(definition.split(';').map((v) => Number(v.replace(',', '.'))));
	if (summary === null) throw new Error('liste vide');
	return [summary.min, summary.q1, summary.median, summary.q3, summary.max];
}

describe('les boîtes à moustaches sous le tableau', () => {
	it('une boîte par liste, nommée, dans l’ordre tapé, quartiles du programme', () => {
		const { scene } = compared(session(NOTES), '.comparer M L');

		expect(scene.boxes?.kind).toBe('boite-a-moustaches');
		expect(scene.boxes?.boxes.map((b) => b.name)).toEqual(['M', 'L']);
		expect(scene.boxes?.boxes.map((b) => b.values)).toEqual([fiveOf(NOTES.M), fiveOf(NOTES.L)]);
		// Un seul axe, qui couvre toutes les valeurs
		expect(scene.boxes!.xMin).toBeLessThanOrEqual(7);
		expect(scene.boxes!.xMax).toBeGreaterThanOrEqual(17);
		// Aucune phrase de conclusion (Q112) : la description dit les boîtes, pas qui « gagne »
		expect(scene.boxes!.description).not.toMatch(/plus (grand|petit|dispers)|meilleur/);
	});

	it('de 3 à 5 listes : une colonne et une boîte chacune', () => {
		const lists = {
			A: '12 ; 15 ; 9 ; 14 ; 10',
			B: '8 ; 17 ; 11 ; 13 ; 16 ; 7',
			C: '10 ; 10 ; 11',
			D: '2,5 ; 20',
			E: '5 ; 6 ; 7 ; 8'
		};
		const three = compared(session(lists), '.comparer A B C');
		expect(three.result.output).toBe(
			'Comparaison de A (5 valeurs), B (6 valeurs) et C (3 valeurs)'
		);
		expect(three.scene.columns).toEqual(['A', 'B', 'C']);
		expect(three.scene.boxes?.boxes).toHaveLength(3);

		const five = compared(session(lists), '.comparer A B C D E');
		expect(five.scene.columns).toEqual(['A', 'B', 'C', 'D', 'E']);
		expect(five.scene.boxes?.boxes.map((b) => b.name)).toEqual(['A', 'B', 'C', 'D', 'E']);
		expect(five.scene.boxes?.bands).toHaveLength(5);
		expect(five.scene.boxes?.boxes[3].values).toEqual(fiveOf(lists.D));
	});

	it('une liste d’une seule valeur : boîte réduite à un trait', () => {
		const { scene } = compared(session({ A: '7', B: '1 ; 9' }), '.comparer A B');

		expect(scene.boxes?.boxes[0].values).toEqual([7, 7, 7, 7, 7]);
	});

	it('le tableau de deux listes ne change pas : les boîtes s’ajoutent dessous', () => {
		const { scene } = compared(session(NOTES), '.comparer L M');

		expect(scene.columns).toEqual(['L', 'M']);
		expect(scene.rows).toHaveLength(10);
		expect(scene.boxes?.boxes).toHaveLength(2);
	});
});

// =============================================================================
// Erreurs
// =============================================================================

describe('erreurs : un message, rien de dessiné', () => {
	it('une liste qualitative, avec sa cause', () => {
		expect(refusal(session({ L: '12 ; 2x ; 9', M: '1 ; 2' }), '.comparer L M')).toBe(
			'L est une liste qualitative (à cause de « 2x ») : comparer demande des nombres.'
		);
		expect(refusal(session({ L: '1 ; 2', M: 'oui ; non' }), '.comparer L M')).toBe(
			'M est une liste qualitative : comparer demande des nombres.'
		);
	});

	it('une liste inconnue ou vide', () => {
		expect(refusal(session(NOTES), '.comparer L Z')).toBe(
			'« Z » n’est pas une liste de l’atelier.'
		);
		expect(refusal(session({ L: '1 ; 2', M: '' }), '.comparer L M')).toBe(
			'« M » n’a pas encore de valeurs.'
		);
	});

	it('une liste en erreur : son message, pas un tableau (plus de 200 valeurs, virgules)', () => {
		const many = Array.from({ length: 201 }, (_, i) => i).join(' ; ');
		const s = session({ L: '1 ; 2', M: many });
		const message = refusal(s, '.comparer L M');

		expect(message).toBe(s.atelier.get('M')!.message);
		expect(
			actionsFor(s.atelier.get('L')!, s.atelier, 'M').find((a) => a.id === 'compare:M')
				?.disabledReason
		).toBe(message);
		const commas = session({ L: '1 ; 2', M: '12, 15, 9' });
		expect(refusal(commas, '.comparer L M')).toMatch(/points-virgules/);
	});

	it('la même liste deux fois', () => {
		expect(refusal(session(NOTES), '.comparer L L')).toBe(
			'Compare des listes différentes : .comparer L M.'
		);
		expect(refusal(session({ ...NOTES, N: '1 ; 2' }), '.comparer L M L')).toBe(
			'Compare des listes différentes : .comparer L M.'
		);
	});

	it('une mauvaise syntaxe', () => {
		const usage = 'Écris la commande ainsi : .comparer L M (de 2 à 5 listes)';
		expect(refusal(session(NOTES), '.comparer L')).toBe(usage);
		expect(refusal(session(NOTES), '.comparer')).toBe(usage);
	});

	it('plus de 5 listes (lois-post-bac L3d, § 5)', () => {
		const lists = Object.fromEntries(['A', 'B', 'C', 'D', 'E', 'F'].map((n) => [n, '1 ; 2']));
		expect(refusal(session(lists), '.comparer A B C D E F')).toBe(
			'Compare au plus 5 listes à la fois : .comparer A B C D E.'
		);
	});

	it('une liste qualitative parmi trois : refusée, rien de dessiné', () => {
		expect(refusal(session({ ...NOTES, N: 'oui ; non' }), '.comparer L M N')).toBe(
			'N est une liste qualitative : comparer demande des nombres.'
		);
	});
});

// =============================================================================
// Carte d'une liste
// =============================================================================

describe('l’action « Comparer avec M »', () => {
	it('sur la carte d’une liste de nombres, pour la partenaire choisie ; au plus 15 actions (Q119, « Propriétés » le 2026-10-23, « Ouvrir dans Python » le 2026-10-24, « Histogramme » et « Diagramme en points » au lot 3 de lois-post-bac, Q-L3-1, § 4)', () => {
		const s = session(NOTES);
		const actions = actionsFor(s.atelier.get('L')!, s.atelier, 'M');
		const compare = actions.find((a) => a.id === 'compare:M');

		expect(compare?.label).toBe('Comparer avec M');
		expect(compare?.disabledReason).toBeUndefined();
		expect(actions.length).toBeLessThanOrEqual(15);
	});

	it('partenaire qualitative : visible, désactivée, avec sa raison', () => {
		const s = session({ L: '1 ; 2', M: 'oui ; non' });
		const compare = actionsFor(s.atelier.get('L')!, s.atelier, 'M').find(
			(a) => a.id === 'compare:M'
		);

		// La MÊME raison que la commande (revue)
		expect(compare?.disabledReason).toBe(refusal(s, '.comparer L M'));
		expect(compare?.disabledReason).toBe(
			'M est une liste qualitative : comparer demande des nombres.'
		);
	});

	it('le clic compare tout de suite : une ligne d’historique et son tableau', () => {
		const s = session(NOTES);
		const desk = new CalcDesk(s.atelier, s.engine);

		desk.draft = '.croiser L N';
		expect(desk.runFromPanel('compare:M', 'L')).toBe('ok');
		const last = desk.entries.at(-1)!;
		expect(last.chart?.kind).toBe('comparaison');
		// Le brouillon de l'élève survit au clic (revue)
		expect(desk.draft).toBe('.croiser L N');
	});
});
