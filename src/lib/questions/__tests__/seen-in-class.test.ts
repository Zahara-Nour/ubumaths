/**
 * « Vu en classe » du travail libre (chantier `travail-libre`, PR 3)
 */
import { describe, expect, it } from 'vitest';
import { localIsoDate, seenLabel, seenNotionDays, seenStrokeWidth } from '../seen-in-class.ts';
import type { CatalogueNode } from '../catalogue.ts';

const NODES: CatalogueNode[] = [
	{ id: 'b1', name: 'Nombres', kind: 'branch', parent_id: null, position: 0 },
	{ id: 'n1', name: 'Fractions', kind: 'notion', parent_id: 'b1', position: 0 },
	{ id: 's1', name: 'Égalité de fractions', kind: 'subnotion', parent_id: 'n1', position: 0 },
	{ id: 'n2', name: 'Décimaux', kind: 'notion', parent_id: 'b1', position: 1 }
];

describe('seenNotionDays', () => {
	it('une notion vue : jours depuis la séance', () => {
		const days = seenNotionDays([{ nodeId: 'n2', lastDate: '2026-11-25' }], NODES, '2026-11-30');
		expect([...days]).toEqual([['n2', 5]]);
	});

	it('une sous-notion vue marque sa notion', () => {
		const days = seenNotionDays([{ nodeId: 's1', lastDate: '2026-11-30' }], NODES, '2026-11-30');
		expect([...days]).toEqual([['n1', 0]]);
	});

	it('plusieurs séances sur une notion : la plus récente', () => {
		const days = seenNotionDays(
			[
				{ nodeId: 'n1', lastDate: '2026-10-01' },
				{ nodeId: 's1', lastDate: '2026-11-28' },
				{ nodeId: 'n1', lastDate: '2026-11-02' }
			],
			NODES,
			'2026-11-30'
		);
		expect(days.get('n1')).toBe(2);
	});

	it('nœud inconnu de l’arbre ou branche : ignoré', () => {
		const days = seenNotionDays(
			[
				{ nodeId: 'inconnu', lastDate: '2026-11-30' },
				{ nodeId: 'b1', lastDate: '2026-11-30' }
			],
			NODES,
			'2026-11-30'
		);
		expect(days.size).toBe(0);
	});

	it('rien de vu : aucune notion', () => {
		expect(seenNotionDays([], NODES, '2026-11-30').size).toBe(0);
	});
});

describe('seenStrokeWidth', () => {
	it('plus épaisse quand la séance est récente, jamais sous 2 px', () => {
		expect(seenStrokeWidth(0)).toBe(7);
		expect(seenStrokeWidth(8)).toBe(6);
		expect(seenStrokeWidth(100)).toBe(2);
		expect(seenStrokeWidth(2)).toBeGreaterThan(seenStrokeWidth(30));
	});
});

describe('seenLabel', () => {
	it('aujourd’hui, hier, il y a N jours', () => {
		expect(seenLabel(0)).toBe("Vu en classe aujourd'hui");
		expect(seenLabel(1)).toBe('Vu en classe hier');
		expect(seenLabel(12)).toBe('Vu en classe il y a 12 jours');
	});
});

describe('localIsoDate', () => {
	it('la date locale, pas la date UTC', () => {
		// 30 novembre, 0 h 30 à l'heure locale : toujours le 30 quel que soit le fuseau
		expect(localIsoDate(new Date(2026, 10, 30, 0, 30))).toBe('2026-11-30');
		expect(localIsoDate(new Date(2026, 0, 5, 23, 59))).toBe('2026-01-05');
	});
});
