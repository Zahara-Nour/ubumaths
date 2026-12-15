/**
 * Encadrés dans l'éditeur riche : aller-retour Markdown → TipTap → Markdown
 * ========================================================================
 *
 * - Encadrés de détail `> [!rappel|méthode|attention]` (ADR 0017) : l'éditeur
 *   les perdait (`> [!méthode] Titre` revenait `> Titre`) ; gardés partout.
 * - Encadrés d'activité du cahier (`> [!cours]`…, chantier cahier-de-texte,
 *   PR 2) : seulement avec `activityCallouts` ; un encadré d'activité vide
 *   n'est pas enregistré (décision de David du 2026-12-08).
 */

import { describe, it, expect } from 'vitest';
import { tipTapToMarkdown } from '../markdown-export';
import { markdownToTipTap } from '../markdown-import';

function allerRetour(md: string, activityCallouts?: boolean): string {
	return tipTapToMarkdown(markdownToTipTap(md, { activityCallouts }));
}

describe('encadrés de détail (rappel, méthode, attention)', () => {
	it.each(['rappel', 'méthode', 'attention'])('> [!%s] gardé', (word) => {
		const md = `> [!${word}]\n> On isole $x$.`;
		expect(allerRetour(md)).toBe(md);
	});

	it('texte sur la ligne du marqueur : passe à la ligne suivante, sans perte', () => {
		expect(allerRetour('> [!méthode] Titre\n> corps')).toBe('> [!méthode]\n> Titre\n> corps');
	});

	it('nœud TipTap : citation portant l’attribut callout', () => {
		const json = markdownToTipTap('> [!rappel]\n> x');
		expect(json.content?.[0]).toMatchObject({ type: 'blockquote', attrs: { callout: 'reminder' } });
	});
});

describe('encadrés d’activité (cahier)', () => {
	it.each(['cours', 'exercices', 'évaluation', 'automatismes', 'correction'])(
		'> [!%s] gardé',
		(word) => {
			const md = `> [!${word}]\n> Manuel p. 112, ex. 4`;
			expect(allerRetour(md, true)).toBe(md);
		}
	);

	it('marqueur sans accent : réécrit sous sa forme canonique', () => {
		expect(allerRetour('> [!evaluation]\n> Sujet A', true)).toBe('> [!évaluation]\n> Sujet A');
	});

	it('nœud TipTap : citation portant l’attribut activity', () => {
		const json = markdownToTipTap('> [!cours]\n> Suites', { activityCallouts: true });
		expect(json.content?.[0]).toMatchObject({ type: 'blockquote', attrs: { activity: 'lesson' } });
	});

	it('plusieurs encadrés et du texte libre entre eux', () => {
		const md = 'Début\n\n> [!cours]\n> Suites\n\nPause\n\n> [!cours]\n> Limites';
		expect(allerRetour(md, true)).toBe(md);
	});

	it('référence [[…]] dans un encadré : gardée', () => {
		const md = '> [!exercices]\n> [[worksheet:8443f4b7-1d0b-4035-9852-6ac06b63e89f#3|Exercice 3]]';
		expect(allerRetour(md, true)).toBe(md);
	});

	it('encadré d’activité vide : non enregistré', () => {
		const json = {
			type: 'doc',
			content: [
				{ type: 'paragraph', content: [{ type: 'text', text: 'Avant' }] },
				{ type: 'blockquote', attrs: { activity: 'assessment' }, content: [{ type: 'paragraph' }] },
				{ type: 'paragraph', content: [{ type: 'text', text: 'Après' }] }
			]
		};
		expect(tipTapToMarkdown(json)).toBe('Avant\n\nAprès');
	});

	it('encadré d’activité vide dans un élément de liste : non enregistré', () => {
		const json = {
			type: 'doc',
			content: [
				{
					type: 'bulletList',
					content: [
						{
							type: 'listItem',
							content: [
								{ type: 'paragraph', content: [{ type: 'text', text: 'a' }] },
								{
									type: 'blockquote',
									attrs: { activity: 'lesson' },
									content: [{ type: 'paragraph' }]
								}
							]
						}
					]
				}
			]
		};
		expect(tipTapToMarkdown(json)).not.toContain('[!cours]');
	});

	it('encadré d’activité vide dans une citation : non enregistré', () => {
		const json = {
			type: 'doc',
			content: [
				{
					type: 'blockquote',
					attrs: { activity: 'lesson' },
					content: [
						{ type: 'paragraph', content: [{ type: 'text', text: 'x' }] },
						{
							type: 'blockquote',
							attrs: { activity: 'exercises' },
							content: [{ type: 'paragraph' }]
						}
					]
				}
			]
		};
		expect(tipTapToMarkdown(json)).toBe('> [!cours]\n> x');
	});

	it.each(['> [!cours]', '> [!rappel]'])(
		'marqueur seul (%s, écrit à la main) : citation avec un paragraphe vide, jamais sans contenu',
		(md) => {
			const quote = markdownToTipTap(`a\n\n${md}\n\nb`, { activityCallouts: true }).content?.[1];
			expect(quote?.type).toBe('blockquote');
			expect(quote?.content).toEqual([{ type: 'paragraph' }]);
		}
	);

	it('hors du cahier : > [!cours] reste une citation, texte intact', () => {
		const md = '> [!cours] Les suites';
		expect(allerRetour(md)).toBe(md);
	});
});
