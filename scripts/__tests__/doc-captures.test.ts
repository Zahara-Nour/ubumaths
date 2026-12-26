/**
 * `pnpm doc:captures` : la logique, sans navigateur
 * =================================================
 *
 * `scripts/doc-captures/logique.ts` lit les captures déclarées dans les docs
 * (`<!-- capture: … -->` suivi de son image), choisit les docs demandées et lit
 * les options. Le pilotage du navigateur (`scripts/doc-captures/index.ts`) se
 * vérifie en lançant la commande.
 */

import { describe, it, expect } from 'vitest';
import {
	CapturesError,
	duplicateImages,
	parseArgs,
	parseDocCaptures,
	selectDocs,
	statusProblem
} from '../doc-captures/logique';

// Constantes

const DOC = 'systeme/carnet-de-liaison.md';

// Functions

function doc(...lines: string[]): string {
	return ['---', 'verifie: 2026-12-14', '---', '', '# Carnet', '', ...lines, ''].join('\n');
}

describe('doc:captures — déclarations dans une doc', () => {
	it('une capture : page, image, texte ; prof en format ordinateur', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc(
				'<!-- capture: /prof/carnet compte=prof -->',
				'![Le carnet, côté prof](images/carnet-prof.webp)'
			)
		);
		expect(errors).toEqual([]);
		expect(captures).toEqual([
			{
				doc: DOC,
				line: 7,
				page: '/prof/carnet',
				account: 'prof',
				format: 'ordi',
				zone: null,
				status: null,
				image: 'systeme/images/carnet-prof.webp',
				alt: 'Le carnet, côté prof'
			}
		]);
	});

	it('élève et page sans compte : format téléphone ; format imposé par format=', () => {
		const { captures } = parseDocCaptures(
			DOC,
			doc(
				'<!-- capture: /carnet compte=eleve -->',
				'![a](images/a.webp)',
				'',
				'<!-- capture: /cours -->',
				'![b](images/b.webp)',
				'',
				'<!-- capture: /carnet compte=eleve format=ordi -->',
				'![c](images/c.webp)',
				'',
				'<!-- capture: /prof/carnet compte=prof format=telephone -->',
				'![d](images/d.webp)'
			)
		);
		expect(captures.map((c) => [c.account, c.format])).toEqual([
			['eleve', 'telephone'],
			[null, 'telephone'],
			['eleve', 'ordi'],
			['prof', 'telephone']
		]);
	});

	it('zone : un sélecteur, entre guillemets s’il contient des espaces', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc(
				'<!-- capture: /prof/carnet compte=prof zone="main .carnet" -->',
				'![a](images/a.webp)',
				'<!-- capture: /prof/carnet compte=prof zone=#liste -->',
				'![b](images/b.webp)'
			)
		);
		expect(errors).toEqual([]);
		expect(captures.map((c) => c.zone)).toEqual(['main .carnet', '#liste']);
	});

	it('lignes vides permises entre la déclaration et l’image ; adresse avec paramètres gardée', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc('<!-- capture: /prof/classes?onglet=eleves compte=prof -->', '', '![a](images/a.webp)')
		);
		expect(errors).toEqual([]);
		expect(captures[0]?.page).toBe('/prof/classes?onglet=eleves');
	});

	it('une image sans déclaration n’est pas une capture ; une déclaration dans du code non plus', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc(
				'![schéma fait à la main](images/schema.webp)',
				'',
				'```markdown',
				'<!-- capture: /prof/carnet compte=prof -->',
				'![a](images/a.webp)',
				'```'
			)
		);
		expect(captures).toEqual([]);
		expect(errors).toEqual([]);
	});

	it('bloc de code : fermé par la même clôture seulement (~~~ dans ``` ne le ferme pas)', () => {
		const { captures } = parseDocCaptures(
			DOC,
			doc(
				'````markdown',
				'```',
				'<!-- capture: /dans-le-code -->',
				'![a](images/a.webp)',
				'~~~',
				'````',
				'<!-- capture: /apres-le-code -->',
				'![b](images/b.webp)'
			)
		);
		expect(captures.map((c) => c.page)).toEqual(['/apres-le-code']);
	});

	it('statut= : code d’erreur attendu (page d’erreur) ; absent : null', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc(
				'<!-- capture: /une-page-absente statut=404 -->',
				'![a](images/a.webp)',
				'<!-- capture: /cours -->',
				'![b](images/b.webp)'
			)
		);
		expect(errors).toEqual([]);
		expect(captures.map((c) => c.status)).toEqual([404, null]);
	});

	it('statut= : un code d’erreur de 400 à 599 seulement', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc(
				'<!-- capture: /a statut=200 -->',
				'![a](images/a.webp)',
				'<!-- capture: /b statut=4o4 -->',
				'![b](images/b.webp)',
				'<!-- capture: /c statut=600 -->',
				'![c](images/c.webp)',
				'<!-- capture: /d statut= -->',
				'![d](images/d.webp)'
			)
		);
		expect(captures).toEqual([]);
		expect(errors).toEqual([
			`${DOC}:7 : statut= attend un code d’erreur de 400 à 599 (reçu : « 200 »)`,
			`${DOC}:9 : statut= attend un code d’erreur de 400 à 599 (reçu : « 4o4 »)`,
			`${DOC}:11 : statut= attend un code d’erreur de 400 à 599 (reçu : « 600 »)`,
			`${DOC}:13 : statut= attend un code d’erreur de 400 à 599 (reçu : «  »)`
		]);
	});

	it('la page répond-elle comme prévu ? sans statut= : moins de 400 ; avec : ce code exactement', () => {
		expect(statusProblem(200, null)).toBeNull();
		expect(statusProblem(302, null)).toBeNull();
		expect(statusProblem(404, null)).toBe('la page répond 404');
		expect(statusProblem(404, 404)).toBeNull();
		expect(statusProblem(500, 404)).toBe('la page répond 500 au lieu de 404');
		expect(statusProblem(200, 404)).toBe('la page répond 200 au lieu de 404');
		expect(statusProblem(null, null)).toBeNull();
		expect(statusProblem(null, 404)).toBe('la page ne répond pas (404 attendu)');
	});

	it('option répétée : refusée', () => {
		const { errors } = parseDocCaptures(
			DOC,
			doc('<!-- capture: /carnet compte=prof compte=eleve -->', '![a](images/a.webp)')
		);
		expect(errors).toEqual([`${DOC}:7 : option répétée « compte »`]);
	});

	it('erreurs : chacune dit la doc et la ligne, et la capture fautive est écartée', () => {
		const { captures, errors } = parseDocCaptures(
			DOC,
			doc(
				'<!-- capture: /prof/carnet compte=prof -->',
				'Du texte, pas une image.',
				'<!-- capture: https://exemple.fr/page -->',
				'![a](images/a.webp)',
				'<!-- capture: //exemple.fr/page -->',
				'![b](images/b.webp)',
				'<!-- capture: /carnet compte=parent -->',
				'![c](images/c.webp)',
				'<!-- capture: /carnet couleur=bleu -->',
				'![d](images/d.webp)',
				'<!-- capture: /carnet -->',
				'![e](images/e.png)',
				'<!-- capture: /carnet -->',
				'![f](../../src/f.webp)',
				'<!-- capture: /carnet format=tablette -->',
				'![g](images/g.webp)',
				'<!-- capture: compte=prof -->',
				'![h](images/h.webp)',
				'<!-- capture: /carnet zone= -->',
				'![i](images/i.webp)'
			)
		);
		expect(captures).toEqual([]);
		expect(errors).toEqual([
			`${DOC}:7 : la déclaration n’est pas suivie d’une image`,
			`${DOC}:9 : « https://exemple.fr/page » n’est pas une page du site (commencer par /)`,
			`${DOC}:11 : « //exemple.fr/page » n’est pas une page du site (commencer par /)`,
			`${DOC}:13 : compte= attend prof, eleve ou admin (reçu : « parent »)`,
			`${DOC}:15 : option inconnue « couleur »`,
			`${DOC}:17 : l’image doit être un .webp sous docs/ (reçu : « images/e.png »)`,
			`${DOC}:19 : l’image doit être un .webp sous docs/ (reçu : « ../../src/f.webp »)`,
			`${DOC}:21 : format= attend ordi ou telephone (reçu : « tablette »)`,
			`${DOC}:23 : « compte=prof » n’est pas une page du site (commencer par /)`,
			`${DOC}:25 : zone= vide`
		]);
	});

	it('deux déclarations pour la même image : refusé', () => {
		const first = parseDocCaptures(
			DOC,
			doc('<!-- capture: /a -->', '![a](images/a.webp)')
		).captures;
		const second = parseDocCaptures(
			'systeme/autre.md',
			doc('<!-- capture: /b -->', '![a](images/a.webp)')
		).captures;
		expect(duplicateImages([...first, ...second])).toEqual([
			'docs/systeme/images/a.webp est déclarée deux fois : systeme/carnet-de-liaison.md:7, systeme/autre.md:7'
		]);
		expect(duplicateImages(first)).toEqual([]);
		// Même fichier sur macOS, à la casse près
		const upper = parseDocCaptures(
			'systeme/autre.md',
			doc('<!-- capture: /b -->', '![a](images/A.webp)')
		).captures;
		expect(duplicateImages([...first, ...upper])).toHaveLength(1);
	});
});

describe('doc:captures — docs demandées', () => {
	const all = ['systeme/carnet-de-liaison.md', 'systeme/evaluations.md', 'pratiques/tests.md'];

	it('sans nom : toutes', () => {
		expect(selectDocs(all, [])).toEqual(all);
	});

	it('par nom court, par chemin sous docs/ ou depuis la racine', () => {
		expect(selectDocs(all, ['carnet-de-liaison'])).toEqual(['systeme/carnet-de-liaison.md']);
		expect(selectDocs(all, ['systeme/evaluations.md'])).toEqual(['systeme/evaluations.md']);
		expect(selectDocs(all, ['docs/pratiques/tests.md'])).toEqual(['pratiques/tests.md']);
	});

	it('nom inconnu : refusé, avec le nom', () => {
		expect(() => selectDocs(all, ['carnet'])).toThrow(CapturesError);
		expect(() => selectDocs(all, ['carnet'])).toThrow('« carnet »');
	});
});

describe('doc:captures — options', () => {
	it('par défaut : toutes les docs, pour de vrai, port du worktree', () => {
		expect(parseArgs([])).toEqual({ docs: [], dryRun: false, port: null });
	});

	it('docs, --essai, --port', () => {
		expect(parseArgs(['carnet-de-liaison', '--essai', '--port', '5177'])).toEqual({
			docs: ['carnet-de-liaison'],
			dryRun: true,
			port: 5177
		});
	});

	it('option inconnue, port invalide : refusés', () => {
		expect(() => parseArgs(['--vite'])).toThrow(CapturesError);
		expect(() => parseArgs(['--port', 'abc'])).toThrow(CapturesError);
	});
});
