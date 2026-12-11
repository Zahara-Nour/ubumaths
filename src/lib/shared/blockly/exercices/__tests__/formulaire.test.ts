import { describe, expect, it } from 'vitest';

import {
	casVide,
	corpsDepuisFormulaire,
	formulaireDepuisExercice,
	formulaireVide,
	type FormulaireExercice
} from '../formulaire';

const PROGRAMME = { blocks: { languageVersion: 0, blocks: [{ type: 'text_print', id: 'a' }] } };

function rempli(): FormulaireExercice {
	const f = formulaireVide();
	f.title = '  Table de n  ';
	f.instructions = 'Affiche la table de n.';
	f.solution = PROGRAMME;
	f.cas = [
		{ ...casVide(1), valeurs: [{ nom: 'n', texte: '4' }] },
		{ ...casVide(2), valeurs: [{ nom: 'n', texte: '7' }], cache: true }
	];
	return f;
}

describe('corpsDepuisFormulaire', () => {
	it('nominal : le corps attendu par l’API', () => {
		const lu = corpsDepuisFormulaire(rempli());
		expect(lu).toEqual({
			ok: true,
			corps: {
				title: 'Table de n',
				instructions: 'Affiche la table de n.',
				level: 'college',
				is_public: false,
				starter: {},
				solution: PROGRAMME,
				configuration: {
					mode: 'solution',
					cas: [
						{ valeurs: { n: 4 }, cache: false },
						{ valeurs: { n: 7 }, cache: true }
					],
					exigences: {
						boucle: false,
						condition: false,
						fonction: false,
						blocsMax: null,
						blocsInterdits: []
					}
				}
			}
		});
	});

	it('mode affichages : chaque cas porte ses lignes attendues', () => {
		const f = rempli();
		f.mode = 'affichages';
		f.cas[0].affichages = '4\n8\n';
		f.cas[1].affichages = '7';
		const lu = corpsDepuisFormulaire(f);
		expect(lu.ok && lu.corps.configuration.cas.map((c) => c.affichages)).toEqual([
			['4', '8'],
			['7']
		]);
	});

	it('ignore les lignes de valeur entièrement vides', () => {
		const f = rempli();
		f.cas[0].valeurs.push({ nom: ' ', texte: '' });
		const lu = corpsDepuisFormulaire(f);
		expect(lu.ok && lu.corps.configuration.cas[0].valeurs).toEqual({ n: 4 });
	});

	it('nomme chaque erreur de saisie, avec le numéro du cas', () => {
		const f = rempli();
		f.title = ' ';
		f.cas[0].valeurs = [{ nom: '', texte: '3' }];
		f.cas[1].valeurs = [
			{ nom: 'n', texte: '[1; [2]]' },
			{ nom: 'n', texte: '2' }
		];
		f.blocsMax = 'douze';
		const lu = corpsDepuisFormulaire(f);
		expect(lu.ok).toBe(false);
		expect(!lu.ok && lu.erreurs).toEqual([
			'Donne un titre.',
			'Cas 1 : donne un nom à la variable qui vaut « 3 ».',
			'Cas 2, n : Pas de liste dans une liste.',
			'Cas 2 : la variable n est donnée deux fois.',
			'Nombre de blocs au plus : écris un nombre entier entre 1 et 500 (ou laisse vide).'
		]);
	});

	it('« au plus 0 bloc » est refusé avec le nom du champ', () => {
		const f = rempli();
		f.blocsMax = '0';
		const lu = corpsDepuisFormulaire(f);
		expect(!lu.ok && lu.erreurs).toEqual([
			'Nombre de blocs au plus : écris un nombre entier entre 1 et 500 (ou laisse vide).'
		]);
	});

	it('copie d’un titre très long : reste sous la limite', () => {
		const lu = corpsDepuisFormulaire({ ...rempli(), title: 'x'.repeat(200) });
		if (!lu.ok) throw new Error('formulaire invalide');
		expect(formulaireDepuisExercice(lu.corps, { copie: true }).title.length).toBeLessThanOrEqual(
			200
		);
	});

	it('reprend les règles de la configuration : au moins un cas visible', () => {
		const f = rempli();
		f.cas.forEach((cas) => (cas.cache = true));
		const lu = corpsDepuisFormulaire(f);
		expect(!lu.ok && lu.erreurs).toEqual(['Au moins un cas doit être visible.']);
	});
});

describe('formulaireDepuisExercice', () => {
	it('relit un exercice de l’API : le corps refait est le même', () => {
		const lu = corpsDepuisFormulaire(rempli());
		if (!lu.ok) throw new Error('formulaire invalide');
		// Un exercice de l'API porte d'autres champs (id, dates) : le formulaire les ignore
		const exercice = { ...lu.corps, id: 'x', created_at: '2026-12-09' };
		const f = formulaireDepuisExercice(exercice);
		expect(corpsDepuisFormulaire(f)).toEqual(lu);
	});

	it('exigence « fonction » : relue cochée ; absente (exercice d’avant les fonctions) = décochée', () => {
		const lu = corpsDepuisFormulaire({ ...rempli(), fonction: true });
		if (!lu.ok) throw new Error('formulaire invalide');
		expect(lu.corps.configuration.exigences.fonction).toBe(true);
		expect(formulaireDepuisExercice(lu.corps).fonction).toBe(true);
		const { fonction: _, ...avant } = lu.corps.configuration.exigences;
		const ancien = {
			...lu.corps,
			configuration: { ...lu.corps.configuration, exigences: avant }
		} as unknown as typeof lu.corps;
		expect(formulaireDepuisExercice(ancien).fonction).toBe(false);
	});

	it('copie : titre suffixé, jamais public d’office', () => {
		const lu = corpsDepuisFormulaire({ ...rempli(), is_public: true });
		if (!lu.ok) throw new Error('formulaire invalide');
		const f = formulaireDepuisExercice(lu.corps, { copie: true });
		expect(f.title).toBe('Table de n (copie)');
		expect(f.is_public).toBe(false);
	});
});
