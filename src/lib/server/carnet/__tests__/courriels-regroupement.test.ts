/**
 * Passage quotidien du carnet : un courriel par adresse, quel que soit le
 * nombre d'enfants (écart D38).
 */
import { describe, it, expect, vi } from 'vitest';
import { groupByEmail } from '../courriels';

vi.mock('#lib/server/email/brevo.ts', () => ({
	sendCarnetExceptionEmail: vi.fn(),
	sendCarnetQuarterlyEmail: vi.fn()
}));
vi.mock('../envois', () => ({ sendClassMissingLinks: vi.fn() }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: vi.fn() }));

describe('groupByEmail (D38)', () => {
	it('deux enfants, la même adresse : un seul groupe, dans l’ordre du plan', () => {
		const groupes = groupByEmail([
			{ email: 'parent@example.test', enfant: 'Léa' },
			{ email: 'autre@example.test', enfant: 'Noé' },
			{ email: 'parent@example.test', enfant: 'Tom' }
		]);
		expect(groupes.map((g) => g.map((r) => r.enfant))).toEqual([['Léa', 'Tom'], ['Noé']]);
	});

	it('la casse et les espaces de l’adresse ne séparent pas un parent', () => {
		const groupes = groupByEmail([
			{ email: 'Parent@Example.test', enfant: 'Léa' },
			{ email: ' parent@example.test ', enfant: 'Tom' }
		]);
		expect(groupes).toHaveLength(1);
	});

	it('deux parents différents des mêmes enfants : un courriel chacun', () => {
		const groupes = groupByEmail([
			{ email: 'mere@example.test', enfant: 'Léa' },
			{ email: 'pere@example.test', enfant: 'Léa' },
			{ email: 'mere@example.test', enfant: 'Tom' },
			{ email: 'pere@example.test', enfant: 'Tom' }
		]);
		expect(groupes.map((g) => g.map((r) => r.email))).toEqual([
			['mere@example.test', 'mere@example.test'],
			['pere@example.test', 'pere@example.test']
		]);
	});

	it('plan vide : aucun groupe', () => {
		expect(groupByEmail([])).toEqual([]);
	});
});
