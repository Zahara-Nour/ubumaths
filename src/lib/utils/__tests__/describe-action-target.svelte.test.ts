/**
 * Dernières actions d'un signalement : lisibles, sans nom d'élève ni texte saisi.
 */
import { afterEach, describe, expect, it } from 'vitest';
import { describeActionTarget } from '../describe-action-target';

function el(html: string, selector: string): Element {
	document.body.innerHTML = html;
	const found = document.querySelector(selector);
	if (!found) throw new Error('décor absent');
	return found;
}

describe('describeActionTarget', () => {
	afterEach(() => {
		document.body.innerHTML = '';
	});

	it('l’icône d’un bouton connu donne le nom du bouton', () => {
		expect(describeActionTarget(el('<button class="flex"><i></i> Valider </button>', 'i'))).toBe(
			'bouton « Valider »'
		);
	});

	it('un bouton inconnu ne donne jamais son texte (nom d’un camarade)', () => {
		expect(describeActionTarget(el('<button>Écrire à Alix Exemple</button>', 'button'))).toBe(
			'bouton'
		);
	});

	it('ni son étiquette', () => {
		expect(
			describeActionTarget(el('<button aria-label="Profil de Alix Exemple"></button>', 'button'))
		).toBe('bouton');
	});

	it('un lien donne son chemin, sans paramètres', () => {
		expect(describeActionTarget(el('<a href="/automaths?token=x">Alix</a>', 'a'))).toBe(
			'lien /automaths'
		);
	});

	it('un lien de courriel ne donne pas l’adresse', () => {
		expect(describeActionTarget(el('<a href="mailto:alix@exemple.test">x</a>', 'a'))).toBe('lien');
	});

	it('un champ ne donne jamais ce qui est saisi', () => {
		expect(describeActionTarget(el('<input value="42" />', 'input'))).toBe('champ');
	});

	it('hors de tout contrôle : la balise', () => {
		expect(describeActionTarget(el('<p class="flex">Alix</p>', 'p'))).toBe('p');
	});
});
