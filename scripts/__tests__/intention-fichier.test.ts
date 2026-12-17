/**
 * Intention d'un fichier de modèle recalée sur la base (chantier `intention-modele`, PR 3, R3)
 */

import { describe, expect, it } from 'vitest';
import { syncIntentFile } from '../lib/intention-fichier';

// Fixtures

/** Fichier comme ceux de `scripts/questions/` (tabulations, `options` multi-lignes) */
function file(options: Record<string, unknown> | null, title = 'Cours : une définition'): string {
	const lines = [
		'{',
		'\t"id": "11111111-1111-4111-8111-111111111111",',
		`\t"title": ${JSON.stringify(title)},`,
		'\t"grades": ["1_SPE"],',
		'\t"level": 1,'
	];
	if (options) {
		lines.push(`\t"options": ${JSON.stringify(options, null, '\t').replace(/\n/g, '\n\t')},`);
	}
	lines.push('\t"variations": [{ "statement": "Énoncé $\\\\{x\\\\}$" }]', '}', '');
	return lines.join('\n');
}

function optionsOf(text: string): unknown {
	return (JSON.parse(text) as { options?: unknown }).options;
}

// Tests

describe('syncIntentFile', () => {
	it('ancien marqueur, Cours en base : intent écrit, marqueur retiré', () => {
		const result = syncIntentFile(file({ courseQuestion: true }), 'course');
		expect(result.kind).toBe('changed');
		if (result.kind !== 'changed') return;
		expect(optionsOf(result.text)).toEqual({ intent: 'course' });
		expect(result.from).toBeNull();
		expect(result.to).toBe('course');
	});

	it('ancien marqueur, Démonstration en base (arbitrage) : la base gagne', () => {
		const result = syncIntentFile(file({ courseQuestion: true }), 'proof');
		expect(result.kind === 'changed' && optionsOf(result.text)).toEqual({ intent: 'proof' });
	});

	it('Méthode posée en base par la migration, fichier sans intention : recalé', () => {
		const result = syncIntentFile(file({ orderIndependent: true }), 'method');
		expect(result.kind === 'changed' && optionsOf(result.text)).toEqual({
			intent: 'method',
			orderIndependent: true
		});
	});

	it('application en base, ancien marqueur seul : bloc options retiré', () => {
		const result = syncIntentFile(file({ courseQuestion: true }), null);
		expect(result.kind).toBe('changed');
		if (result.kind !== 'changed') return;
		expect(optionsOf(result.text)).toBeUndefined();
		expect(JSON.parse(result.text)).toHaveProperty('variations');
	});

	it('fichier sans bloc options, Cours en base : bloc ajouté', () => {
		const result = syncIntentFile(file(null), 'course');
		expect(result.kind === 'changed' && optionsOf(result.text)).toEqual({ intent: 'course' });
	});

	it('déjà d’accord avec la base : inchangé (ordre des clés compris)', () => {
		expect(syncIntentFile(file({ intent: 'method' }), 'method').kind).toBe('unchanged');
		expect(syncIntentFile(file({ courseCard: true, intent: 'course' }), 'course').kind).toBe(
			'unchanged'
		);
		expect(syncIntentFile(file(null), null).kind).toBe('unchanged');
	});

	it('modèle absent de la base : ancien marqueur → Cours, ou Méthode par le titre', () => {
		const cours = syncIntentFile(file({ courseQuestion: true }), undefined);
		expect(cours.kind === 'changed' && optionsOf(cours.text)).toEqual({ intent: 'course' });
		const methode = syncIntentFile(file({ courseQuestion: true }, 'Méthode : résoudre'), undefined);
		expect(methode.kind === 'changed' && optionsOf(methode.text)).toEqual({ intent: 'method' });
	});

	it('modèle absent de la base : intention du fichier gardée', () => {
		expect(syncIntentFile(file({ intent: 'proof' }), undefined).kind).toBe('unchanged');
	});

	it('le reste du fichier ne bouge pas', () => {
		const before = file({ courseQuestion: true });
		const result = syncIntentFile(before, 'course');
		if (result.kind !== 'changed') throw new Error('attendu : changé');
		const strip = (t: string) => t.replace(/\t"options": \{[^}]*\},\n/, '');
		expect(strip(result.text)).toBe(strip(before));
	});

	it('options à null : traitées comme vides', () => {
		const text = file(null).replace('\t"level": 1,', '\t"level": 1,\n\t"options": null,');
		expect(syncIntentFile(text, null).kind).toBe('unchanged');
		const result = syncIntentFile(text, 'course');
		expect(result.kind === 'changed' && optionsOf(result.text)).toEqual({ intent: 'course' });
	});

	it('bloc options en dernière clé, retiré : virgule de la ligne d’avant retirée', () => {
		const text = '{\n\t"id": "x",\n\t"options": {\n\t\t"courseQuestion": true\n\t}\n}\n';
		const result = syncIntentFile(text, null);
		expect(result.kind === 'changed' && JSON.parse(result.text)).toEqual({ id: 'x' });
	});

	it('bloc options en première clé, retiré : virgule qui suit retirée', () => {
		const text = '{\n\t"options": {\n\t\t"courseQuestion": true\n\t},\n\t"id": "x"\n}\n';
		const result = syncIntentFile(text, null);
		expect(result.kind === 'changed' && JSON.parse(result.text)).toEqual({ id: 'x' });
	});

	it('JSON illisible ou options non objet : erreur, jamais une écriture', () => {
		expect(syncIntentFile('{ pas du json', 'course').kind).toBe('error');
		expect(syncIntentFile('{"options": 3}', 'course').kind).toBe('error');
	});
});
