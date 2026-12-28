/**
 * Banc étendu de la carte unique (`/dev/carte-question`, chantier `corrections-modeles`)
 * ===================================================================================
 *
 * De VRAIS modèles publiés, un par sorte de case, recopiés de la prod (instantanés de
 * `scripts/export-question-templates.ts`, dans `modeles-reels/`) et tirés avec une graine
 * fixe : la même carte partout (serveur de test, `pnpm voir`). Pour chacun, des réponses
 * d'élève écrites à la main : juste, fausse TYPIQUE (l'erreur qu'un élève fait vraiment),
 * en partie juste quand il y a plusieurs cases. Le test `cas-reels.test.ts` vérifie que le
 * vrai correcteur les classe comme annoncé.
 */

import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import type { StudentAnswer } from '#lib/utils/answer-validator.ts';
import { IMPOSSIBLE_ANSWER } from '#lib/questions/impossible-answer.ts';
import { writePythonAnswer } from '#lib/questions/python/python-answer.ts';

// Types

export type CaseGroup = 'Choix' | 'Cases' | 'Calcul' | 'Gestes';

/** Une sorte de question, sur un vrai modèle */
export interface RealCase {
	/** Les 8 premiers caractères de l'id du modèle (nom du fichier) */
	id: string;
	group: CaseGroup;
	/** La sorte, telle que David la nomme */
	kind: string;
	seed: number;
	/** Une valeur par case */
	right: string[];
	wrong: string[];
	/** L'erreur typique jouée par `wrong`, en mots simples */
	wrongNote: string;
	/** Plusieurs cases : certaines justes, d'autres fausses ou vides */
	partial?: string[];
	/**
	 * Modèle inventé pour le banc (dans `modeles-inventes/`) : aucun modèle publié n'a encore
	 * cette sorte de case. À remplacer par un vrai dès qu'il y en a un.
	 */
	invented?: true;
}

/** État d'une réponse enregistrée (résultat d'un contrôle) */
export type RecordedState = 'juste' | 'fausse' | 'partielle' | 'vide';

// Constantes

const TEMPLATES = import.meta.glob<QuestionTemplate>('./modeles-reels/*.json', {
	eager: true,
	import: 'default'
});

const INVENTED_TEMPLATES = import.meta.glob<QuestionTemplate>('./modeles-inventes/*.json', {
	eager: true,
	import: 'default'
});

const PYTHON_RIGHT = writePythonAnswer({
	code: 'def multiples(n):\n    return [n, 2 * n, 3 * n, 4 * n]',
	verdict: { juste: true }
});
const PYTHON_WRONG = writePythonAnswer({
	code: 'def multiples(n):\n    return [n, 2 * n, 3 * n]',
	verdict: {
		juste: false,
		message: 'multiples(2) renvoie [2, 4, 6] au lieu de [2, 4, 6, 8].'
	}
});

export const REAL_CASES: RealCase[] = [
	// --- Choix
	{
		id: 'ac3e6395',
		group: 'Choix',
		kind: 'QCM, une bonne réponse',
		seed: 7,
		right: ['1'],
		wrong: ['0'],
		wrongNote: 'e⁰ = 0'
	},
	{
		id: 'fc8fb430',
		group: 'Choix',
		kind: 'QCM, plusieurs bonnes réponses',
		seed: 7,
		right: ['2;3'],
		wrong: ['1;2'],
		wrongNote: 'une bonne case cochée, une fausse'
	},
	{
		id: '043bcf7b',
		group: 'Choix',
		kind: 'Vrai / faux',
		seed: 7,
		right: ['0'],
		wrong: ['1'],
		wrongNote: 'l’inverse'
	},
	{
		id: 'choix-messages',
		group: 'Choix',
		kind: 'QCM, un message par mauvaise option',
		seed: 7,
		right: ['0'],
		wrong: ['1'],
		wrongNote: 'additionne au lieu de multiplier',
		invented: true
	},
	// --- Cases ordinaires
	{
		id: '882c436f',
		group: 'Cases',
		kind: 'Une case, un nombre',
		seed: 7,
		right: ['16'],
		wrong: ['7'],
		wrongNote: 'ajoute 1 au lieu de 10'
	},
	{
		id: '0113c53d',
		group: 'Cases',
		kind: 'Cases et choix mêlés',
		seed: 7,
		right: ['2', '0', '0', '0'],
		wrong: ['2', '1', '1', '0'],
		wrongNote: 'sens de variation inversés',
		partial: ['2', '0', '1', '']
	},
	{
		id: 'f316dfa7',
		group: 'Cases',
		kind: 'Plusieurs cases dans une formule',
		seed: 7,
		right: ['1', '9', '6', '5'],
		wrong: ['1', '6', '9', '5'],
		wrongNote: 'dixièmes et centièmes échangés',
		partial: ['1', '9', '', '']
	},
	{
		id: 'a26e6e50',
		group: 'Cases',
		kind: 'Cases sur des lignes séparées',
		seed: 7,
		right: ['28', '49'],
		wrong: ['11', '14'],
		wrongNote: 'additionne au lieu de multiplier',
		partial: ['28', '14']
	},
	{
		id: 'ef117fcd',
		group: 'Cases',
		kind: 'Cases dans un tableau',
		seed: 7,
		right: ['14', '18', '24', '28'],
		wrong: ['6', '10', '16', '20'],
		wrongNote: 'oublie la livraison',
		partial: ['14', '18', '', '']
	},
	{
		id: '87c59d92',
		group: 'Cases',
		kind: 'Énoncé long, une case',
		seed: 7,
		right: ['48'],
		wrong: ['36'],
		wrongNote: 'prend le trajet le moins cher, qui arrive en retard'
	},
	{
		id: 'b80d1619',
		group: 'Cases',
		kind: 'Un mot à écrire, mots proposés',
		seed: 4,
		right: ['cône'],
		wrong: ['pyramide'],
		wrongNote: 'pense à la pointe, pas à la face courbe'
	},
	// --- Cases de calcul
	{
		id: 'ae988cc8',
		group: 'Calcul',
		kind: 'Fraction',
		seed: 7,
		right: ['\\frac{15}{11}'],
		wrong: ['\\frac{15}{22}'],
		wrongNote: 'additionne aussi les dénominateurs'
	},
	{
		id: 'ff8082bd',
		group: 'Calcul',
		kind: 'Factorisation',
		seed: 7,
		right: ['(1+z)(1-z)'],
		wrong: ['(1-z)^2'],
		wrongNote: 'confond a² − b² et (a − b)²'
	},
	{
		id: '27d77564',
		group: 'Calcul',
		kind: 'Valeur arrondie',
		seed: 7,
		right: ['814.45'],
		wrong: ['814.4'],
		wrongNote: 'arrondi au dixième au lieu du centième'
	},
	{
		id: '6b44d220',
		group: 'Calcul',
		kind: 'Réponse avec unité',
		seed: 7,
		right: ['20\\unit{km.h^{-1}}'],
		wrong: ['20'],
		wrongNote: 'oublie l’unité'
	},
	{
		id: '834c734f',
		group: 'Calcul',
		kind: 'Ensemble de solutions',
		seed: 7,
		right: ['\\{1\\}'],
		wrong: ['\\{-1\\}'],
		wrongNote: 'erreur de signe en passant de l’autre côté'
	},
	{
		id: '9a4592bf',
		group: 'Calcul',
		kind: 'Intervalles, ensemble vide',
		seed: 2,
		right: ['\\varnothing'],
		wrong: ['\\{0\\}'],
		wrongNote: 'croit que eˣ peut valoir 0'
	},
	{
		id: '7f308eb4',
		group: 'Calcul',
		kind: 'Équation de droite',
		seed: 1,
		right: ['y=-4x+1'],
		wrong: ['y=4x+1'],
		wrongNote: 'oublie le signe du coefficient directeur'
	},
	{
		id: '71d10661',
		group: 'Calcul',
		kind: 'Vecteur',
		seed: 7,
		right: ['(-6;6)'],
		wrong: ['(6;6)'],
		wrongNote: 'oublie un signe'
	},
	{
		id: 'a1a20304',
		group: 'Calcul',
		kind: 'Case « impossible »',
		seed: 4,
		right: ['3.5'],
		wrong: [IMPOSSIBLE_ANSWER],
		wrongNote: 'choisit « pas un nombre décimal » pour 7/2'
	},
	{
		id: '756bdbb7',
		group: 'Calcul',
		kind: 'Forme imposée',
		seed: 7,
		right: ['0-3'],
		wrong: ['-3'],
		wrongNote: 'donne la valeur au lieu de la soustraction demandée'
	},
	{
		id: '82e40d16',
		group: 'Calcul',
		kind: 'Tableau de signes à compléter',
		seed: 1,
		right: ['0', '6', '-', 'z', '+', 'z', '-'],
		wrong: ['0', '6', '+', 'z', '-', 'z', '+'],
		wrongNote: 'tous les signes inversés',
		partial: ['0', '6', '-', 'z', '+', '', '']
	},
	// --- Gestes
	{
		id: 'a29bf7c7',
		group: 'Gestes',
		kind: 'Opération posée',
		seed: 7,
		right: ['71.467'],
		wrong: ['714.67'],
		wrongNote: 'virgule mal placée'
	},
	{
		id: 'aaebfe52',
		group: 'Gestes',
		kind: 'Matériel (plaques, barres, cubes)',
		seed: 7,
		right: ['197'],
		wrong: ['179'],
		wrongNote: 'dizaines et unités échangées'
	},
	{
		id: '541b3209',
		group: 'Gestes',
		kind: 'Monnaie',
		seed: 7,
		right: ['3'],
		wrong: ['5'],
		wrongNote: 'trop de pièces'
	},
	{
		id: '0e3f82a1',
		group: 'Gestes',
		kind: 'Point sur une droite graduée',
		seed: 7,
		right: ['3.5'],
		wrong: ['3'],
		wrongNote: 'oublie la demi-graduation'
	},
	{
		id: 'd478935f',
		group: 'Gestes',
		kind: 'Horloge',
		seed: 7,
		right: ['9 45'],
		wrong: ['45 5'],
		wrongNote: 'aiguilles échangées'
	},
	{
		id: 'd0dec6cb',
		group: 'Gestes',
		kind: 'Diagramme en barres',
		seed: 7,
		right: ['1', '10', '7'],
		wrong: ['1', '10', '6'],
		wrongNote: 'une barre trop basse',
		partial: ['1', '', '']
	},
	{
		id: '8683328e',
		group: 'Gestes',
		kind: 'Étiquettes à ranger',
		seed: 7,
		right: ['3', '2', '4', '0', '1'],
		wrong: ['2', '3', '4', '0', '1'],
		wrongNote: 'range −5 avant −6'
	},
	{
		id: '191eee18',
		group: 'Gestes',
		kind: 'Figure à colorier',
		seed: 7,
		right: ['1'],
		wrong: ['1, 2'],
		wrongNote: 'colorie deux parts'
	},
	{
		id: '763d1183',
		group: 'Gestes',
		kind: 'Cubes : dessiner une vue',
		seed: 7,
		right: ['011/111/111'],
		wrong: ['111/111/111'],
		wrongNote: 'une case de trop'
	},
	{
		id: 'ebc05cbb',
		group: 'Gestes',
		kind: 'Patron de cube',
		seed: 7,
		right: ['6'],
		wrong: ['5'],
		wrongNote: 'une face voisine au lieu de l’opposée'
	},
	{
		id: '2b3be6d7',
		group: 'Gestes',
		kind: 'Points dans un repère',
		seed: 7,
		right: ['0;2', '2;4', '4;6', '5;7'],
		wrong: ['2;0', '4;2', '6;4', '7;5'],
		wrongNote: 'abscisse et ordonnée échangées',
		partial: ['0;2', '2;4', '', '']
	},
	{
		id: '558c31a7',
		group: 'Gestes',
		kind: 'Cercle trigonométrique',
		seed: 7,
		right: ['2'],
		wrong: ['4'],
		wrongNote: 'place π/3 au lieu de π/6'
	},
	{
		id: '7ce9936b',
		group: 'Gestes',
		kind: 'Vecteur sur un solide',
		seed: 7,
		right: ['A/C'],
		wrong: ['C/A'],
		wrongNote: 'vecteur dans le mauvais sens'
	},
	{
		id: '2190563d',
		group: 'Gestes',
		kind: 'Programme Python',
		seed: 7,
		right: [PYTHON_RIGHT],
		wrong: [PYTHON_WRONG],
		wrongNote: 'un terme oublié'
	},
	{
		id: 'd0f7d7a8',
		group: 'Gestes',
		kind: 'Figure à compléter',
		seed: 7,
		right: ['cercle(6;5;9;5)'],
		wrong: ['cercle(6;5;8;5)'],
		wrongNote: 'rayon trop court'
	},
	{
		// Épure (figure à compléter à budget de gestes) : la réponse juste a UN trait de trop,
		// pour montrer « Construite en 4 gestes, on peut en 3. » ; la juste sans remarque est
		// déjà le cas « Figure à compléter »
		id: '815ffa21',
		group: 'Gestes',
		kind: 'Épure, un trait de trop',
		seed: 7,
		right: [
			'cercle(2;4;6;4)|cercle(6;4;2;4)|droite(4;7.46410161513775;4;0.53589838486225)|droite(2;4;4;7.46410161513775)'
		],
		wrong: ['droite(4;4;4;6)'],
		wrongNote: 'trace la médiatrice à l’œil'
	},
	{
		id: 'f3f832f3',
		group: 'Gestes',
		kind: 'Grille à rayer',
		seed: 7,
		right: ['1,1 1,2 2,3 3,3'],
		wrong: ['1,1 1,2 2,3'],
		wrongNote: 'oublie une case à rayer'
	},
	{
		id: 'traverser',
		group: 'Gestes',
		kind: 'Grille à traverser',
		seed: 51,
		right: ['1,1 2,1 3,1 3,2 4,2 4,3 3,3 3,4 4,4'],
		wrong: ['1,1 2,1 3,1 4,1 4,2 4,3 4,4'],
		wrongNote: 'passe un contrôle qui bloque son nombre',
		invented: true
	},
	{
		id: 'a7dfe502',
		group: 'Gestes',
		kind: 'Figure de travail, puis choix',
		seed: 7,
		right: ['droite(2;5;8;1)', '0'],
		wrong: ['droite(2;5;8;1)', '1'],
		wrongNote: 'trace la droite mais répond « Non »'
	}
];

// Functions

/** Le modèle d'un cas, lu dans `modeles-reels/` (ou `modeles-inventes/`) */
export function templateOf(id: string): QuestionTemplate {
	const template =
		TEMPLATES[`./modeles-reels/${id}.json`] ?? INVENTED_TEMPLATES[`./modeles-inventes/${id}.json`];
	if (!template) throw new Error(`modèle ${id} absent de modeles-reels/ et de modeles-inventes/`);
	return template;
}

/** La question tirée, toujours la même (graine fixe) */
export function instanceOf(item: RealCase): QuestionInstance {
	const result = generateInstance(templateOf(item.id), item.seed);
	if (!result.success) throw new Error(`${item.id} : ${result.errors.join(' ; ')}`);
	return result.instance;
}

/** Tirage gardé par cas : la carte reçoit toujours le MÊME objet (son état y est attaché) */
const drawn = new Map<string, { instance: QuestionInstance } | { error: string }>();

/** La question d'un cas pour le banc ; un tirage raté devient un message, sans casser la page */
export function drawOf(item: RealCase): { instance: QuestionInstance } | { error: string } {
	let result = drawn.get(item.id);
	if (!result) {
		try {
			result = { instance: instanceOf(item) };
		} catch (error) {
			result = { error: error instanceof Error ? error.message : String(error) };
		}
		drawn.set(item.id, result);
	}
	return result;
}

/** Les états enregistrés d'un cas : « en partie juste » seulement s'il y en a un */
export function recordedStates(item: RealCase): RecordedState[] {
	return item.partial ? ['juste', 'fausse', 'partielle', 'vide'] : ['juste', 'fausse', 'vide'];
}

/** La réponse enregistrée d'un état, LaTeX compris (cases math) */
export function recordedAnswer(item: RealCase, state: RecordedState): StudentAnswer {
	const values =
		state === 'juste'
			? item.right
			: state === 'fausse'
				? item.wrong
				: state === 'partielle'
					? (item.partial ?? item.wrong)
					: item.right.map(() => '');
	return { values: [...values], latex: [...values] };
}
