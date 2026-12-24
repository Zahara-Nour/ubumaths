import { describe, expect, it } from 'vitest';

import { parseCalculContent } from '../../parser/calcul-parser';
import { calculAnswerVerdict, expectedCalculAnswer } from '../../utils/calcul-answer';

// « nombre aléatoire entre a et b » dans le bloc ```calcul (outil 125).

const DE = 'nombre aléatoire entre 1 et 6';

const messages = (...lignes: string[]) =>
	parseCalculContent(lignes.join('\n'))
		.errors.map((e) => e.message)
		.join(' | ');

describe('attendu: avec du hasard', () => {
	it('somme de deux dés : acceptée en 3e, sans essais:', () => {
		expect(messages(`attendu: afficher ${DE} + ${DE}`, 'niveau: 3e')).toBe('');
	});

	it('sans niveau: 3e : refusé, le niveau nommé', () => {
		expect(messages(`attendu: afficher ${DE}`)).toMatch(/bloc de 3e \(ajouter niveau: 3e\)/);
	});

	it('100 lancers imposés : refusé, avec la solution', () => {
		expect(
			messages(`attendu: répéter 100 [ ajouter ${DE} à s ] ; afficher s`, 'niveau: 3e')
		).toMatch(/trop de cas.*répéter nombre.*essais: 1 ; 2/);
	});

	it('nombre de lancers choisi : refusé sur les essais par défaut, accepté sur 1 ; 2', () => {
		const attendu = `attendu: répéter nombre [ si ${DE} = 6 alors [ ajouter 1 à c ] ] ; afficher c`;
		expect(messages(attendu, 'niveau: 3e')).toMatch(/trop de cas.*essais: 1 ; 2/);
		expect(messages(attendu, 'niveau: 3e', 'essais: 1 ; 2')).toBe('');
	});

	it('n’affiche rien dans aucun cas : refusé ; dans certains cas : accepté', () => {
		expect(messages(`attendu: mettre a à ${DE}`, 'niveau: 3e')).toMatch(/n’affiche rien/);
		expect(messages(`attendu: si ${DE} = 6 alors [ afficher 1 ]`, 'niveau: 3e')).toBe('');
	});

	it('branche impossible : refusée', () => {
		expect(
			messages(`attendu: si ${DE} = 7 alors [ afficher 1 ] sinon [ afficher 0 ]`, 'niveau: 3e')
		).toMatch(/n’est jamais vrai/);
	});

	it('réponse attendue écrite, relue et jugée', () => {
		const attendue = expectedCalculAnswer([1, 2], `afficher ${DE} + ${DE}`, '3e');
		expect(calculAnswerVerdict(`mettre a à ${DE} ; afficher a + ${DE}`, attendue)).toEqual({
			juste: true
		});
		expect(calculAnswerVerdict('afficher nombre aléatoire entre 2 et 12', attendue).juste).toBe(
			false
		);
	});
});
