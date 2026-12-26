/**
 * Corpus du registre des commandes — le CONTRAT de la réponse brute
 * (chantier `registre-reference`, décision D4, question Q6 ; journal
 * `docs/archive/wip/registre-reference-progress.md`).
 *
 * Une entrée = une ligne tapée par l'élève et la réponse brute écrite À
 * L'AVANCE, d'après l'ADR 0032 (la forme se choisit par le but de la
 * commande). Le registre (`WebReplEngine`, champ `answer`) et l'Atelier
 * (`runInput`, champ `latex`) sont jugés contre elle ; plus tard `pnpm math`
 * et la calculatrice.
 *
 * - `attendu` est en LaTeX. Un ensemble commence par `S =` (solutions) ou
 *   `D =` (domaine) ; un verdict s'écrit `\text{vrai}` / `\text{faux}`.
 * - `refus: true` : la ligne doit être refusée, et `attendu` est le message.
 * - `phrase: true` (Q1, `.factoriser` / `.développer`) : la ligne rend une phrase
 *   et pas de réponse, sans être refusée ; `attendu` est la phrase, texte exact.
 * - `message` (étape H) : la phrase rendue À CÔTÉ de la réponse (champ `note`
 *   du registre, note de la ligne de l'Atelier), texte exact.
 * - `decimal` / `decimalExact` (décision A du lot 2) : l'écriture décimale que
 *   le registre rend À CÔTÉ de la réponse exacte, au point, arrondie selon Q3
 *   (4 décimales, scientifique `a \times 10^{n}` au-delà, en LaTeX comme
 *   `answer`), et si elle est exacte.
 *   Absente : la ligne n'en a pas (lettres, comparaison, angle, grandeur
 *   déjà écrite en décimal).
 * - Grandeur et angle : `12~\mathrm{km}`, `90{}^{\circ}` — même nombre, même
 *   unité.
 * - Comparaison : `checkForm` (espaces, signe ×, ordre des termes…), plus un
 *   contrôle numérique qui distingue « autre écriture » de « autre valeur »
 *   (`src/lib/mathAST/cli/__tests__/registre-corpus/compare.ts`).
 *
 * ⚠️ Un attendu ne s'ajoute ni ne se change sans la validation de David
 * (page à cocher) : c'est le contrat, pas une photographie du moteur.
 */

// =============================================================================
// Types
// =============================================================================

export interface RegistreCase {
	/** `deriver-03` : stable, cité par les listes « connues fausses » */
	readonly id: string;
	/**
	 * La ligne telle que la reçoit le registre : noms français, point décimal
	 * (règle R-point : la virgule française est traduite par chaque outil)
	 */
	readonly ligne: string;
	/**
	 * La réponse brute en LaTeX ; pour un refus, le message. Une réponse qui dit
	 * sa condition : `1\\text{,}\\quad\\text{pour }x \\neq -1`
	 */
	readonly attendu: string;
	readonly refus?: true;
	/** L'écriture décimale, au point (`0.8333`, `1.0715 \times 10^{301}`) */
	readonly decimal?: string;
	/** `true` : l'écriture décimale est la valeur exacte (`=`), sinon `≈` */
	readonly decimalExact?: boolean;
	/**
	 * `attendu` est la phrase rendue À LA PLACE d'une réponse, sans refus :
	 * « Je ne sais pas factoriser « x^2+1 ». » (rien à faire, ou pas su)
	 */
	readonly phrase?: true;
	/** La phrase dite à côté de la réponse (hypothèse qui ne suffit pas, qui manque…) */
	readonly message?: string;
	/** Pourquoi cet attendu (règle de l'ADR 0032, décision du chantier) */
	readonly note?: string;
}

// =============================================================================
// Corpus
// =============================================================================

export const REGISTRE_CORPUS: Readonly<Record<string, readonly RegistreCase[]>> = {
	dériver: [
		{ id: 'deriver-01', ligne: '.dériver x^2', attendu: '2x' },
		{ id: 'deriver-02', ligne: '.dériver 3x^2-5x+2', attendu: '6x-5' },
		{
			id: 'deriver-03',
			ligne: '.dériver x*e^x',
			attendu: '(x+1)e^x',
			note: 'Réduite, exponentielle commune en facteur (ADR 0032, D1).'
		},
		{
			id: 'deriver-04',
			ligne: '.dériver (2x+1)/(x-3)',
			attendu: '-\\frac{7}{(x-3)^2}',
			note: 'Réduite : le numérateur est calculé.'
		},
		{ id: 'deriver-05', ligne: '.dériver ln(x^2+1)', attendu: '\\frac{2x}{x^2+1}' },
		{ id: 'deriver-06', ligne: '.dériver sin(x)^2', attendu: '2\\cos(x)\\sin(x)' },
		{ id: 'deriver-07', ligne: '.dériver sqrt(x)', attendu: '\\frac{1}{2\\sqrt{x}}' },
		{ id: 'deriver-08', ligne: '.dériver e^(2x+1)', attendu: '2e^{2x+1}' },
		{ id: 'deriver-09', ligne: '.dériver 1/x', attendu: '-\\frac{1}{x^2}' },
		{
			id: 'deriver-10',
			ligne: '.dériver (x^2+1)e^(-x)',
			attendu: '-(x^2-2x+1)e^{-x}',
			note: 'Exponentielle commune en facteur ; le − du terme de gauche sort de la somme en facteur (tidy-spec, 2026-10-20). Validé par David le 2026-11-01.'
		},
		{ id: 'deriver-11', ligne: '.dériver x*ln(x)', attendu: '\\ln(x)+1' },
		{
			id: 'deriver-12',
			ligne: '.dériver (3x-1)^2',
			attendu: '18x-6',
			note: 'Réduite : 6(3x−1) est une forme factorisée.'
		},
		{
			id: 'deriver-13',
			ligne: '.dériver (1/3)x^2*e^x',
			attendu: '(\\frac{x^2}{3}+\\frac{2x}{3})e^x',
			note: 'Coefficient en fraction : l’exponentielle commune sort quand même (D1), la fraction distribuée. Validé par David le 2026-11-03 (page à cocher « Exponentielle commune en facteur »).'
		},
		{
			id: 'deriver-14',
			ligne: '.dériver (1/2)x^2*e^x',
			attendu: '(\\frac{x^2}{2}+x)e^x'
		},
		{
			id: 'deriver-15',
			ligne: '.dériver (2/5)x*e^(-x)',
			attendu: '(\\frac{2}{5}-\\frac{2x}{5})e^{-x}'
		},
		{
			id: 'deriver-16',
			ligne: '.dériver (2/3)x*e^(3x)',
			attendu: '(2x+\\frac{2}{3})e^{3x}'
		},
		{
			id: 'deriver-17',
			ligne: '.dériver x^2*e^x/3',
			attendu: '(\\frac{x^2}{3}+\\frac{2x}{3})e^x',
			note: 'Division écrite après : même écriture que le coefficient devant. Validé par David le 2026-11-03 (page à cocher « Exponentielle commune en facteur »).'
		},
		{
			id: 'deriver-18',
			ligne: '.dériver x*e^x/3',
			attendu: '(\\frac{x}{3}+\\frac{1}{3})e^x'
		},
		{
			id: 'deriver-19',
			ligne: '.dériver (x+1)e^x/4',
			attendu: '(\\frac{x}{4}+\\frac{1}{2})e^x'
		},
		{
			id: 'deriver-20',
			ligne: '.dériver (x^2+1)*e^x/2',
			attendu: '(\\frac{x^2}{2}+x+\\frac{1}{2})e^x',
			note: 'Rien d’autre de factorisé (D1) : pas de (x + 1)².'
		},
		{
			id: 'deriver-21',
			ligne: '.dériver 3x*e^x/2',
			attendu: '(\\frac{3x}{2}+\\frac{3}{2})e^x'
		},
		{
			id: 'deriver-22',
			ligne: '.dériver 0.5x^2*e^x',
			attendu: '(0.5x^2+x)e^x',
			note: 'Un décimal reste décimal.'
		},
		{
			id: 'deriver-23',
			ligne: '.dériver (1/4)e^(2x)',
			attendu: '\\frac{e^{2x}}{2}',
			note: 'Un seul terme : rien à mettre en facteur.'
		}
	],

	simplifier: [
		{
			id: 'simplifier-01',
			ligne: '.simplifier (x^2-1)/(x+1)',
			attendu: '\\frac{x^2-1}{x+1}',
			note: 'Pas de simplification qui perd le domaine sans hypothèse (ADR 0032, S3).'
		},
		{ id: 'simplifier-02', ligne: '.simplifier 2x+3x', attendu: '5x' },
		{ id: 'simplifier-03', ligne: '.simplifier x^2*x^3', attendu: 'x^5' },
		{ id: 'simplifier-04', ligne: '.simplifier (x+1)^2-x^2', attendu: '2x+1' },
		{ id: 'simplifier-05', ligne: '.simplifier sqrt(12)', attendu: '2\\sqrt{3}' },
		{ id: 'simplifier-06', ligne: '.simplifier ln(e^x)', attendu: 'x' },
		{ id: 'simplifier-07', ligne: '.simplifier sin(x)^2+cos(x)^2', attendu: '1' },
		{ id: 'simplifier-08', ligne: '.simplifier 3/6', attendu: '\\frac{1}{2}' },
		{ id: 'simplifier-09', ligne: '.simplifier (2x)/4', attendu: '\\frac{x}{2}' },
		{
			id: 'simplifier-10',
			ligne: '.simplifier x/x',
			attendu: '\\frac{x}{x}',
			note: 'S3 : 1 seulement pour x ≠ 0 (bouton de l’Atelier).'
		}
	],

	résoudre: [
		{
			id: 'resoudre-01',
			ligne: '.résoudre 2x+1=7',
			attendu: 'S = \\{3\\}',
			note: 'Q2 : la réponse brute est l’ensemble des solutions, équations comprises.'
		},
		{ id: 'resoudre-02', ligne: '.résoudre 2x+1<7', attendu: 'S = ]-\\infty ; 3[' },
		{
			id: 'resoudre-03',
			ligne: '.résoudre x^2-3x+1=0',
			attendu: 'S = \\{\\frac{3-\\sqrt{5}}{2} ; \\frac{3+\\sqrt{5}}{2}\\}'
		},
		{ id: 'resoudre-04', ligne: '.résoudre x^2=4', attendu: 'S = \\{-2 ; 2\\}' },
		{ id: 'resoudre-05', ligne: '.résoudre x^2+1=0', attendu: 'S = \\emptyset' },
		{
			id: 'resoudre-06',
			ligne: '.résoudre e^x=3',
			attendu: 'S = \\{\\ln(3)\\}',
			note: 'La valeur approchée va au bouton ≈, pas dans la réponse.'
		},
		{ id: 'resoudre-07', ligne: '.résoudre ln(x)=2', attendu: 'S = \\{e^2\\}' },
		{ id: 'resoudre-08', ligne: '.résoudre x^2-5x+6<=0', attendu: 'S = [2 ; 3]' },
		{ id: 'resoudre-09', ligne: '.résoudre 3x-4>=2x+1', attendu: 'S = [5 ; +\\infty[' },
		{
			id: 'resoudre-10',
			ligne: '.résoudre (x-1)(x+2)=0',
			attendu: 'S = \\{-2 ; 1\\}',
			note: 'Solutions dans l’ordre croissant de leur valeur ; sans valeur (paramètre), ordre du calcul (David, 2026-11-01).'
		},
		{
			id: 'resoudre-11',
			ligne: '.résoudre x^2>4',
			attendu: 'S = ]-\\infty ; -2[ \\cup ]2 ; +\\infty['
		},
		{
			id: 'resoudre-12',
			ligne: '.résoudre cos(x)=sin(x)',
			attendu: 'S = \\{\\frac{\\pi}{4} + k\\pi, k \\in \\mathbb{Z}\\}',
			note: 'Famille périodique en S, comme toute équation (David, 2026-11-03).'
		},
		{
			id: 'resoudre-13',
			ligne: '.résoudre sin(x)=1/2',
			attendu: 'S = \\{\\frac{\\pi}{6} + 2k\\pi ; \\frac{5\\pi}{6} + 2k\\pi, k \\in \\mathbb{Z}\\}'
		},
		{
			id: 'resoudre-14',
			ligne: '.résoudre -x^2+x+1=0',
			attendu: 'S = \\{\\frac{1-\\sqrt{5}}{2} ; \\frac{1+\\sqrt{5}}{2}\\}',
			note: 'a < 0 : les solutions restent dans l’ordre croissant.'
		},
		{ id: 'resoudre-15', ligne: '.résoudre x^2=4 dans [0;+∞[', attendu: 'S = \\{2\\}' },
		{ id: 'resoudre-16', ligne: '.résoudre 2t+1<5 ; t', attendu: 'S = ]-\\infty ; 2[' },
		{ id: 'resoudre-17', ligne: '.résoudre x^2-4x+4=0', attendu: 'S = \\{2\\}' }
	],

	intégrer: [
		{
			id: 'integrer-01',
			ligne: '.intégrer x^2',
			attendu: '\\frac{1}{3}x^3 + C',
			note: 'Q3 : la constante est dans la réponse brute.'
		},
		{ id: 'integrer-02', ligne: '.intégrer x*e^x', attendu: '(x-1)e^x + C' },
		{ id: 'integrer-03', ligne: '.intégrer cos(x)', attendu: '\\sin(x) + C' },
		{ id: 'integrer-04', ligne: '.intégrer 1/x', attendu: '\\ln|x| + C' },
		{ id: 'integrer-05', ligne: '.intégrer e^(2x)', attendu: '\\frac{1}{2}e^{2x} + C' },
		{ id: 'integrer-06', ligne: '.intégrer 3x^2+2x', attendu: 'x^3+x^2 + C' },
		{ id: 'integrer-07', ligne: '.intégrer x^2 de 0 à 1', attendu: '\\frac{1}{3}' },
		{ id: 'integrer-08', ligne: '.intégrer e^x de 0 à 1', attendu: 'e-1' },
		{ id: 'integrer-09', ligne: '.intégrer 1/x de 1 à e', attendu: '1' },
		{ id: 'integrer-10', ligne: '.intégrer 2x+1 de -1 à 2', attendu: '6' },
		{
			id: 'integrer-11',
			ligne: '.intégrer 0.5x de 0 à 1',
			attendu: '0.25',
			note: 'Un décimal tapé reste décimal, comme `.résoudre` (R5, Q49).'
		},
		{
			id: 'integrer-12',
			ligne: '.intégrer e^(a x) de 0 à 1',
			attendu: '\\frac{e^a-1}{a} \\quad (a \\neq 0)',
			note: 'Forme réduite, et la condition que le calcul introduit (V56, Q3).'
		},
		{
			id: 'integrer-13',
			ligne: '.intégrer 1/x de 1 à a',
			refus: true,
			attendu: "Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier.",
			note: 'ln|a|, faux dès que 0 est entre 1 et a (N1, David, 2026-11-29).'
		},
		{
			id: 'integrer-14',
			ligne: '.intégrer cos(60°)*x',
			attendu: '\\frac{1}{4}x^2 + C',
			note: 'Angle remarquable : la valeur est calculée.'
		},
		{
			id: 'integrer-15',
			ligne: '.intégrer cos(20°)*x',
			attendu: '\\frac{1}{2}x^2\\cos(20~\\unit{°}) + C',
			note: 'Angle quelconque : gardé en degrés, comme `.simplifier` (`\\unit{°}` : le juge ne lit `{}^{\\circ}` qu’en fin de réponse).'
		},
		{
			id: 'integrer-16',
			ligne: '.intégrer cos(x) de 0 à 90°',
			attendu: '1',
			note: 'Une borne en degrés : 90° est π/2.'
		},
		{
			id: 'integrer-17',
			ligne: '.intégrer cos(x°)',
			attendu: '\\frac{180\\sin\\left(\\frac{1}{180}\\pi x\\right)}{\\pi} + C',
			note: 'Une variable en degrés : cos(x°) = cos(πx/180).'
		}
	],

	évaluer: [
		{ id: 'evaluer-01', ligne: '.évaluer x^2+1 en x=3', attendu: '10' },
		{ id: 'evaluer-02', ligne: '.évaluer 2x-5 en x=-1', attendu: '-7' },
		{ id: 'evaluer-03', ligne: '.évaluer x^2-3x en x=1/2', attendu: '-\\frac{5}{4}' },
		{ id: 'evaluer-04', ligne: '.évaluer sqrt(x) en x=8', attendu: '2\\sqrt{2}' },
		{ id: 'evaluer-05', ligne: '.évaluer e^x en x=0', attendu: '1' },
		{ id: 'evaluer-06', ligne: '.évaluer ln(x) en x=e^2', attendu: '2' },
		{ id: 'evaluer-07', ligne: '.évaluer (x+1)/(x-1) en x=3', attendu: '2' },
		{
			id: 'evaluer-08',
			ligne: '.évaluer 3x^2 en x=0.5',
			attendu: '0.75',
			note: 'Un décimal tapé reste décimal (ADR 0032, S1).'
		}
	],

	taylor: [
		{
			id: 'taylor-01',
			ligne: '.taylor e^x 3',
			attendu: '1+x+\\frac{1}{2}x^2+\\frac{1}{6}x^3'
		},
		{
			id: 'taylor-02',
			ligne: '.taylor sin(x) 5',
			attendu: 'x-\\frac{1}{6}x^3+\\frac{1}{120}x^5'
		},
		{
			id: 'taylor-03',
			ligne: '.taylor cos(x) 4',
			attendu: '1-\\frac{1}{2}x^2+\\frac{1}{24}x^4'
		},
		{
			id: 'taylor-04',
			ligne: '.taylor ln(1+x) 3',
			attendu: 'x-\\frac{1}{2}x^2+\\frac{1}{3}x^3'
		},
		{ id: 'taylor-05', ligne: '.taylor 1/(1-x) 3', attendu: '1+x+x^2+x^3' },
		{
			id: 'taylor-06',
			ligne: '.taylor sqrt(1+x) 2',
			attendu: '1+\\frac{1}{2}x-\\frac{1}{8}x^2'
		},
		{
			id: 'taylor-07',
			ligne: '.taylor cos(60°)*x 2',
			attendu: '\\frac{1}{2}x',
			note: 'cos(60°) = ½ : le développement calculait cos(60), en radians.'
		}
	],

	domaine: [
		{ id: 'domaine-01', ligne: '.domaine 1/x', attendu: 'D = \\mathbb{R} \\setminus \\{0\\}' },
		{ id: 'domaine-02', ligne: '.domaine sqrt(x-2)', attendu: 'D = [2 ; +\\infty[' },
		{ id: 'domaine-03', ligne: '.domaine ln(x-2)', attendu: 'D = ]2 ; +\\infty[' },
		{
			id: 'domaine-04',
			ligne: '.domaine 1/(x^2-4)',
			attendu: 'D = \\mathbb{R} \\setminus \\{-2 ; 2\\}'
		},
		{ id: 'domaine-05', ligne: '.domaine sqrt(4-x^2)', attendu: 'D = [-2 ; 2]' },
		{ id: 'domaine-06', ligne: '.domaine ln(x^2+1)', attendu: 'D = \\mathbb{R}' },
		{ id: 'domaine-07', ligne: '.domaine x^2+3', attendu: 'D = \\mathbb{R}' },
		{ id: 'domaine-08', ligne: '.domaine 1/sqrt(x)', attendu: 'D = ]0 ; +\\infty[' },
		{ id: 'domaine-09', ligne: '.domaine ln(x)/x', attendu: 'D = ]0 ; +\\infty[' }
	],

	équivalent: [
		{ id: 'equivalent-01', ligne: '.équivalent (x+1)^2 et x^2+2x+1', attendu: '\\text{vrai}' },
		{ id: 'equivalent-02', ligne: '.équivalent (x+1)^2 et x^2+1', attendu: '\\text{faux}' },
		{ id: 'equivalent-03', ligne: '.équivalent 2(x+3) et 2x+6', attendu: '\\text{vrai}' },
		{
			id: 'equivalent-04',
			ligne: '.équivalent sin(x)^2+cos(x)^2 et 1',
			attendu: '\\text{vrai}'
		},
		{
			id: 'equivalent-05',
			ligne: '.équivalent sqrt(x^2) et x',
			attendu: '\\text{faux}',
			note: '√(x²) = |x|.'
		}
	],

	calcul: [
		{ id: 'calcul-01', ligne: '2+3*4', attendu: '14' },
		{ id: 'calcul-02', ligne: '1/2+1/3', attendu: '\\frac{5}{6}' },
		{ id: 'calcul-03', ligne: 'sqrt(8)', attendu: '2\\sqrt{2}' },
		{ id: 'calcul-04', ligne: '2^10', attendu: '1024' },
		{ id: 'calcul-05', ligne: '(-3)^2', attendu: '9' },
		{
			id: 'calcul-06',
			ligne: '0.1+0.2',
			attendu: '0.3',
			note: 'Décimal gardé (S1). Point décimal : la virgule française est traduite par chaque outil (R-point).'
		},
		{ id: 'calcul-07', ligne: '3/4*8/9', attendu: '\\frac{2}{3}' },
		{ id: 'calcul-08', ligne: 'e^0', attendu: '1' },
		{ id: 'calcul-09', ligne: 'ln(e^3)', attendu: '3' },
		{ id: 'calcul-10', ligne: '10/4', attendu: '\\frac{5}{2}' }
	],

	décimal: [
		{ id: 'decimal-01', ligne: '0.5+0.25', attendu: '0.75', decimal: '0.75', decimalExact: true },
		{
			id: 'decimal-02',
			ligne: '1/3+0.5',
			attendu: '\\dfrac{5}{6}',
			decimal: '0.8333',
			decimalExact: false
		},
		{ id: 'decimal-03', ligne: '1/2+0.5', attendu: '1', decimal: '1', decimalExact: true },
		{
			id: 'decimal-04',
			ligne: '0.5/2',
			attendu: '\\dfrac{1}{4}',
			decimal: '0.25',
			decimalExact: true
		},
		{ id: 'decimal-05', ligne: '2.5x/5', attendu: '\\dfrac{x}{2}' },
		{ id: 'decimal-06', ligne: 'x/0.5', attendu: '2 x' },
		{
			id: 'decimal-07',
			ligne: '0.5(x+1)',
			attendu: '0.5 \\left( x + 1 \\right)',
			note: 'Rangée, pas développée : tidy ne distribue pas, comme 3(x+1) (tidy-spec § A.2).'
		},
		{
			id: 'decimal-08',
			ligne: '0.5(2x+4)',
			attendu: 'x + 2',
			note: 'Facteur commun qui laisse un entier : il se simplifie (tidy-decimaux).'
		},
		{ id: 'decimal-09', ligne: '0.5x+x/3', attendu: '\\dfrac{5 x}{6}' },
		{
			id: 'decimal-10',
			ligne: '0.5/x',
			attendu: '\\dfrac{1}{2 x}',
			note: 'Q9 de simplify-carte rouverte pour ce cas : le décimal se chasse sous une barre à lettre (David, 2026-11-02).'
		},
		{
			id: 'decimal-11',
			ligne: 'sqrt(0.5)',
			attendu: '\\dfrac{\\sqrt{2}}{2}',
			decimal: '0.7071',
			decimalExact: false
		},
		{ id: 'decimal-12', ligne: 'sqrt(0.25)', attendu: '0.5', decimal: '0.5', decimalExact: true },
		{
			id: 'decimal-13',
			ligne: '0.5*sqrt(2)',
			attendu: '\\dfrac{\\sqrt{2}}{2}',
			decimal: '0.7071',
			decimalExact: false
		},
		{ id: 'decimal-14', ligne: '2.50', attendu: '2.5', decimal: '2.5', decimalExact: true }
	],
	'grands nombres': [
		{
			id: 'grands-01',
			ligne: '2^40',
			attendu: '1099511627776',
			decimal: '1099511627776',
			decimalExact: true
		},
		{
			id: 'grands-02',
			ligne: '10^14+1',
			attendu: '100000000000001',
			decimal: '100000000000001',
			decimalExact: true
		},
		{
			id: 'grands-03',
			ligne: '10^15+1',
			attendu: '1000000000000001',
			decimal: '1.0000 \\times 10^{15}',
			decimalExact: false
		},
		{
			id: 'grands-04',
			ligne: '2^64',
			attendu: '18446744073709551616',
			decimal: '1.8447 \\times 10^{19}',
			decimalExact: false
		},
		{
			id: 'grands-05',
			ligne: '3*10^20',
			attendu: '3 \\times 10^{20}',
			decimal: '3 \\times 10^{20}',
			decimalExact: true
		},
		{
			id: 'grands-06',
			ligne: '2.5*10^-3',
			attendu: '2.5 \\times 10^{-3}',
			decimal: '0.0025',
			decimalExact: true,
			note: 'Q24 : une notation scientifique tapée est gardée, exposant négatif compris (David, 2026-11-02).'
		},
		{ id: 'grands-07', ligne: '12*10^2', attendu: '1200', decimal: '1200', decimalExact: true },
		{
			id: 'grands-08',
			ligne: '1.5*10^(-2)',
			attendu: '0.015',
			decimal: '0.015',
			decimalExact: true
		},
		{
			id: 'grands-09',
			ligne: '7*10^-3',
			attendu: '7 \\times 10^{-3}',
			decimal: '0.007',
			decimalExact: true
		}
	],
	plafond: [
		{
			id: 'plafond-01',
			ligne: '2^1000',
			attendu:
				'10715086071862673209484250490600018105614048117055336074437503883703510511249361224931983788156958581275946729175531468251871452856923140435984577574698574803934567774824230985421074605062371141877954182153046474983581941267398767559165543946077062914571196477686542167660429831652624386837205668069376',
			decimal: '1.0715 \\times 10^{301}',
			decimalExact: false
		},
		{
			id: 'plafond-02',
			ligne: '1000!/999!',
			attendu: '1000',
			decimal: '1000',
			decimalExact: true,
			note: 'Calcul puis mesure : le résultat est court, il se calcule (David, 2026-11-01).'
		},
		{
			id: 'plafond-03',
			ligne: '10^600/10^598',
			attendu: '100',
			decimal: '100',
			decimalExact: true
		},
		{
			id: 'plafond-04',
			ligne: '(1+1/1000)^1000',
			attendu: '\\left( 1 + 1 / 1000 \\right)^{1000}',
			decimal: '2.7169',
			decimalExact: false,
			note: "Résultat exact trop long (> 1 000 caractères) : l'écriture tapée est gardée."
		},
		{
			id: 'plafond-05',
			ligne: '1.01^365',
			attendu: '1.01^{365}',
			decimal: '37.7834',
			decimalExact: false
		},
		{
			id: 'plafond-06',
			ligne: '1000!',
			attendu: '1000!',
			decimal: '4.0239 \\times 10^{2567}',
			decimalExact: false
		}
	],
	'valeurs remarquables': [
		{
			id: 'remarquables-01',
			ligne: 'cos(60°)',
			attendu: '\\dfrac{1}{2}',
			decimal: '0.5',
			decimalExact: true
		},
		{
			id: 'remarquables-02',
			ligne: 'sin(30°)+1',
			attendu: '\\dfrac{3}{2}',
			decimal: '1.5',
			decimalExact: true
		},
		{ id: 'remarquables-03', ligne: 'tan(45°)', attendu: '1', decimal: '1', decimalExact: true },
		{
			id: 'remarquables-04',
			ligne: 'cos(-60°)',
			attendu: '\\dfrac{1}{2}',
			decimal: '0.5',
			decimalExact: true
		},
		{
			id: 'remarquables-05',
			ligne: 'cos(60)',
			attendu: '\\cos\\left( 60 \\right)',
			decimal: '-0.9524',
			decimalExact: false,
			note: "Sans °, l'angle est en radians."
		},
		{ id: 'remarquables-06', ligne: '2*45°', attendu: '90{}^{\\circ}' },
		{
			id: 'remarquables-07',
			ligne: 'cos(π/3)',
			attendu: '\\dfrac{1}{2}',
			decimal: '0.5',
			decimalExact: true
		},
		{
			id: 'remarquables-08',
			ligne: 'cos(pi/3)',
			refus: true,
			attendu: 'Écris π avec \\pi ou le symbole π.',
			note: "« pi » n'est pas π (lu p·i par le registre)."
		},
		{ id: 'remarquables-09', ligne: 'tan(π/4)', attendu: '1', decimal: '1', decimalExact: true },
		{
			id: 'remarquables-10',
			ligne: 'sin(π/5)',
			attendu: '\\sin\\left( \\dfrac{\\pi}{5} \\right)',
			decimal: '0.5878',
			decimalExact: false
		},
		{ id: 'remarquables-11', ligne: '.simplifier x cos(π/3)', attendu: '\\dfrac{x}{2}' },
		{ id: 'remarquables-12', ligne: '.simplifier cos(420°)', attendu: '\\dfrac{1}{2}' }
	],
	racines: [
		{ id: 'racines-01', ligne: 'sqrt(2)*sqrt(8)', attendu: '4', decimal: '4', decimalExact: true },
		{
			id: 'racines-02',
			ligne: '1/sqrt(2)',
			attendu: '\\dfrac{\\sqrt{2}}{2}',
			decimal: '0.7071',
			decimalExact: false
		},
		{
			id: 'racines-03',
			ligne: '1/(1+sqrt(2))',
			attendu: '\\sqrt{2} - 1',
			decimal: '0.4142',
			decimalExact: false
		},
		{
			id: 'racines-04',
			ligne: '-1+sqrt(2)',
			attendu: '\\sqrt{2} - 1',
			decimal: '0.4142',
			decimalExact: false
		},
		{
			id: 'racines-05',
			ligne: 'sqrt(21/25)',
			attendu: '\\dfrac{\\sqrt{21}}{5}',
			decimal: '0.9165',
			decimalExact: false
		},
		{
			id: 'racines-06',
			ligne: '5π/6',
			attendu: '\\dfrac{5 \\pi}{6}',
			decimal: '2.6180',
			decimalExact: false
		},
		{
			id: 'racines-07',
			ligne: 'sqrt(2)/2',
			attendu: '\\dfrac{\\sqrt{2}}{2}',
			decimal: '0.7071',
			decimalExact: false
		},
		{ id: 'racines-08', ligne: 'e^(ln(2))', attendu: '2', decimal: '2', decimalExact: true },
		{
			id: 'racines-09',
			ligne: 'ln(8)',
			attendu: '3 \\ln\\left( 2 \\right)',
			decimal: '2.0794',
			decimalExact: false
		},
		{
			id: 'racines-10',
			ligne: 'ln(2)+ln(3)',
			attendu: '\\ln\\left( 2 \\right) + \\ln\\left( 3 \\right)',
			decimal: '1.7918',
			decimalExact: false
		}
	],
	signes: [
		{ id: 'signes-01', ligne: '(6x-3)/(-9)', attendu: '\\dfrac{1 - 2 x}{3}' },
		{ id: 'signes-02', ligne: '(2x+1)/(-3)', attendu: '-\\dfrac{2 x + 1}{3}' },
		{ id: 'signes-03', ligne: '(6x+3)/9', attendu: '\\dfrac{2 x + 1}{3}' },
		{ id: 'signes-04', ligne: '(2x+4)/2', attendu: 'x + 2' },
		{ id: 'signes-05', ligne: '2x/(4x+6)', attendu: '\\dfrac{x}{2 x + 3}' },
		{
			id: 'signes-06',
			ligne: '(2x+2)/(4(x+1))',
			attendu: '\\dfrac{x + 1}{2 \\left( x + 1 \\right)}',
			note: "Réduite par 2 sans barrer x+1 (S3) : la réduction ne dépend pas de l'écriture (David, 2026-11-02)."
		},
		{ id: 'signes-07', ligne: '3(-x-1)', attendu: '-3 \\left( x + 1 \\right)' },
		{ id: 'signes-08', ligne: '(-x-1)^2', attendu: '\\left( x + 1 \\right)^2' },
		{ id: 'signes-09', ligne: 'x/(-y)', attendu: '-\\dfrac{x}{y}' },
		{ id: 'signes-10', ligne: 'x-(-3)', attendu: 'x + 3' },
		{ id: 'signes-11', ligne: '-(x+2)', attendu: '-\\left( x + 2 \\right)' },
		{
			id: 'signes-12',
			ligne: 'x/x',
			attendu: '\\dfrac{x}{x}',
			note: 'S3 : x/x gardé, la simplification changerait le domaine.'
		},
		{ id: 'signes-13', ligne: '2x+3-x+1', attendu: 'x + 4' },
		{ id: 'signes-14', ligne: '2x+3x', attendu: '5 x' },
		{ id: 'signes-15', ligne: 'x*x', attendu: 'x^2' },
		{ id: 'signes-16', ligne: 'a+b-a', attendu: 'b' },
		{ id: 'signes-17', ligne: '1/x+1/x', attendu: '\\dfrac{2}{x}' }
	],
	comparaisons: [
		{
			id: 'comparer-01',
			ligne: '2=2',
			attendu: '\\text{vrai}',
			note: 'Décision C : une égalité tapée seule répond vrai / faux.'
		},
		{ id: 'comparer-02', ligne: '2 != 3', attendu: '\\text{vrai}' },
		{ id: 'comparer-03', ligne: '1/2 != 0.5', attendu: '\\text{faux}' },
		{ id: 'comparer-04', ligne: '1/2 == 0.5', attendu: '\\text{vrai}' },
		{ id: 'comparer-05', ligne: '3! = 6', attendu: '\\text{vrai}' },
		{ id: 'comparer-06', ligne: '1<2<3', attendu: '\\text{vrai}' },
		{ id: 'comparer-07', ligne: '1<5<3', attendu: '\\text{faux}' },
		{ id: 'comparer-08', ligne: '1 < 3/2 < 2', attendu: '\\text{vrai}' },
		{ id: 'comparer-09', ligne: '2 = 2 = 3', attendu: '\\text{faux}' },
		{ id: 'comparer-10', ligne: '2>1 et 3>2', attendu: '\\text{vrai}' },
		{ id: 'comparer-11', ligne: '2<1 ou 1>2', attendu: '\\text{faux}' },
		{ id: 'comparer-12', ligne: '1/3+1/6=1/2', attendu: '\\text{vrai}' },
		{
			id: 'comparer-13',
			ligne: '2 \\approx 2',
			refus: true,
			attendu: 'Relation « ≈ » non évaluable : seules = ≠ < > ≤ ≥ se tranchent',
			note: '≈ ne se tranche pas : refus.'
		},
		{ id: 'comparer-14', ligne: 'x+x=2x', attendu: '\\text{vrai}' }
	],
	grandeurs: [
		{
			id: 'grandeurs-01',
			ligne: '12000[m]',
			attendu: '12000~\\mathrm{m}',
			note: "Une grandeur tapée seule garde son unité ; l'unité ne se choisit que par un calcul ou .convertir (David, 2026-11-02)."
		},
		{ id: 'grandeurs-02', ligne: '0.005[m]', attendu: '0.005~\\mathrm{m}' },
		{ id: 'grandeurs-03', ligne: '12[km]+500[m]', attendu: '12.5~\\mathrm{km}' },
		{ id: 'grandeurs-04', ligne: '3600[s]', attendu: '3600~\\mathrm{s}' },
		{ id: 'grandeurs-05', ligne: '1500[g]', attendu: '1500~\\mathrm{g}' },
		{ id: 'grandeurs-06', ligne: '90[km/h]*2[h]', attendu: '180~\\mathrm{km}' },
		{ id: 'grandeurs-07', ligne: '2[km]*3[km]', attendu: '6~\\mathrm{km}^{2}' },
		{ id: 'grandeurs-08', ligne: '0.25[h]', attendu: '0.25~\\mathrm{h}' },
		{
			id: 'grandeurs-09',
			ligne: '20[°C]+5[°C]',
			refus: true,
			attendu:
				'Ce calcul de températures n’a pas de sens : on soustrait deux températures (l’écart est en K), ou on ajoute un écart en K à une température, par exemple 20[°C]+5[K].'
		},
		{ id: 'grandeurs-10', ligne: '5[m] < 600[cm] < 7[m]', attendu: '\\text{vrai}' },
		{
			id: 'grandeurs-11',
			ligne: '1/3[km]',
			attendu: '\\dfrac{1}{3}~\\mathrm{km}',
			decimal: '0.3333~\\mathrm{km}',
			decimalExact: false,
			note: "L'écriture décimale garde l'unité."
		}
	],
	'valeurs approchées': [
		{
			id: 'approche-01',
			ligne: 'sqrt(2)/2',
			attendu: '\\dfrac{\\sqrt{2}}{2}',
			decimal: '0.7071',
			decimalExact: false
		},
		{
			id: 'approche-02',
			ligne: '2/7',
			attendu: '\\dfrac{2}{7}',
			decimal: '0.2857',
			decimalExact: false
		},
		{
			id: 'approche-03',
			ligne: '1/4',
			attendu: '\\dfrac{1}{4}',
			decimal: '0.25',
			decimalExact: true
		},
		{
			id: 'approche-04',
			ligne: '1/32',
			attendu: '\\dfrac{1}{32}',
			decimal: '0.0313',
			decimalExact: false
		},
		{
			id: 'approche-05',
			ligne: '-3/2',
			attendu: '-\\dfrac{3}{2}',
			decimal: '-1.5',
			decimalExact: true
		},
		{
			id: 'approche-06',
			ligne: 'e^20',
			attendu: '\\exponentialE^{20}',
			decimal: '485165195.4098',
			decimalExact: false
		},
		{
			id: 'approche-07',
			ligne: 'e^-10',
			attendu: '\\dfrac{1}{\\exponentialE^{10}}',
			decimal: '0.00004540',
			decimalExact: false
		},
		{
			id: 'approche-08',
			ligne: 'pi^20',
			refus: true,
			attendu: 'Écris π avec \\pi ou le symbole π.'
		},
		{
			id: 'approche-09',
			ligne: 'π^20',
			attendu: '\\pi^{20}',
			decimal: '8.7700 \\times 10^{9}',
			decimalExact: false,
			note: 'Écriture décimale scientifique en LaTeX, comme `answer` (David, 2026-11-02).'
		},
		{
			id: 'approche-10',
			ligne: '1/8000000',
			attendu: '\\dfrac{1}{8000000}',
			decimal: '1.25 \\times 10^{-7}',
			decimalExact: true
		},
		{
			id: 'approche-11',
			ligne: '0.3^1000',
			attendu: '0.3^{1000}',
			decimal: '1.3221 \\times 10^{-523}',
			decimalExact: false
		},
		{ id: 'approche-12', ligne: 'π', attendu: '\\pi', decimal: '3.1416', decimalExact: false },
		{ id: 'approche-13', ligne: '3', attendu: '3', decimal: '3', decimalExact: true },
		{ id: 'approche-14', ligne: '2x+1', attendu: '2 x + 1' },
		{
			id: 'approche-15',
			ligne: '100!',
			attendu:
				'93326215443944152681699238856266700490715968264381621468592963895217599993229915608941463976156518286253697920827223758251185210916864000000000000000000000000',
			decimal: '9.3326 \\times 10^{157}',
			decimalExact: false
		}
	],
	hypothèses: [
		{
			id: 'hypotheses-01',
			ligne: 'x/x avec x ≠ 0',
			attendu: '1',
			note: 'Étape H : les 12 lignes validées par David le 2026-11-29 (« je valide tout »).'
		},
		{
			id: 'hypotheses-02',
			ligne: '.simplifier (x^2-1)/(x+1) avec x ≠ -1',
			attendu: 'x-1'
		},
		{
			id: 'hypotheses-03',
			ligne: '.simplifier ln(x^2) avec x > 0',
			attendu: '2\\ln(x)',
			note: 'Le domaine rétrécit : permis parce que l’hypothèse le dit.'
		},
		{ id: 'hypotheses-04', ligne: '.simplifier ln(x^2) avec x > 1', attendu: '2\\ln(x)' },
		{ id: 'hypotheses-05', ligne: '.simplifier ln(x)-ln(x) dans ]0;+∞[', attendu: '0' },
		{ id: 'hypotheses-06', ligne: 'x/x+y/y avec x > 0 et y ≠ 0', attendu: '2' },
		{
			id: 'hypotheses-07',
			ligne: '.simplifier x/x avec x > -1',
			attendu: '\\frac{x}{x}',
			message: 'x > -1 ne garantit pas x ≠ 0 : la ligne garde l’écriture.'
		},
		{
			id: 'hypotheses-08',
			ligne: '.simplifier 2x+3x avec x > 0',
			attendu: '5x',
			message: '« x > 0 » ne change rien ici.'
		},
		{
			id: 'hypotheses-09',
			ligne: '.simplifier x/x',
			attendu: '\\frac{x}{x}',
			message:
				'On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » (ou « dans ℝ \\ {0} »).',
			note: 'Q-H1 : la phrase vient du registre.'
		},
		{
			id: 'hypotheses-10',
			ligne: '.simplifier x/x avec',
			attendu: 'Il manque ce qui suit « avec ».',
			refus: true,
			note: 'Le mot en fin de ligne était lu comme les lettres a, v, e, c.'
		},
		{
			id: 'hypotheses-11',
			ligne: '.simplifier x/x avec x > 0 et x < 5 ou x > 9',
			attendu:
				"« et » et « ou » ensemble ne se lisent pas : écris l'ensemble avec des intervalles, ∪ et ∩ (dans ]0;+∞[, dans ℝ \\ {0}, dans ]0;+∞[ ∩ ]-∞;5]).",
			refus: true
		},
		{
			id: 'hypotheses-12',
			ligne: '.simplifier x/x+y/y dans ]0;+∞[',
			attendu:
				'« dans » vaut pour une seule lettre : avec plusieurs, écris par exemple « avec x > 0 et y ≠ 0 ».',
			refus: true
		},
		{
			id: 'hypotheses-13',
			ligne: '.dériver (x^2-1)/(x+1)',
			attendu: '1\\text{,}\\quad\\text{pour }x \\neq -1',
			note: 'Choix A (David, 2026-11-29) : la dérivée dit la restriction de f que son écriture a effacée.'
		},
		{ id: 'hypotheses-14', ligne: '.dériver (x^2-1)/(x+1) avec x ≠ -1', attendu: '1' },
		{
			id: 'hypotheses-15',
			ligne: '.dériver ln(x)',
			attendu: '\\frac{1}{x}\\text{,}\\quad\\text{pour }x > 0',
			note: 'Q-H5 : une seule règle, pas d’exception pour le logarithme (1/x existe pour x < 0, ln non).'
		},
		{ id: 'hypotheses-16', ligne: '.dériver ln(x) avec x > 0', attendu: '\\frac{1}{x}' },
		{
			id: 'hypotheses-17',
			ligne: '.dériver ln(2x+1)',
			attendu: '\\frac{2}{2x+1}\\text{,}\\quad\\text{pour }x > -\\frac{1}{2}'
		},
		{
			id: 'hypotheses-18',
			ligne: '.dériver x/x avec x > -1',
			attendu: '0\\text{,}\\quad\\text{pour }x \\neq 0',
			note: 'L’hypothèse ne garantit pas x ≠ 0 : la mention dit ce qui manque, sans phrase à côté.'
		},
		{
			id: 'hypotheses-19',
			ligne: '.dériver ln(sin(x)+2)',
			attendu: '\\frac{\\cos(x)}{\\sin(x)+2}',
			note: 'Une condition toujours vraie ne se dit pas : sin(x) + 2 > 0 pour tout x (David, 2026-11-29).'
		},
		{
			id: 'hypotheses-20',
			ligne: '.dériver ln(sin(x)+1)',
			attendu: '\\frac{\\cos(x)}{\\sin(x)+1}\\text{,}\\quad\\text{pour }\\sin(x)+1 > 0',
			note: 'La borne est touchée (sin(x) = −1) : la condition reste dite.'
		}
	],

	factoriser: [
		{
			id: 'factoriser-01',
			ligne: '.factoriser x^2-4',
			attendu: '(x-2)(x+2)'
		},
		{
			id: 'factoriser-02',
			ligne: '.factoriser 3x+6',
			attendu: '3(x+2)'
		},
		{
			id: 'factoriser-03',
			ligne: '.factoriser x^2+2x+1',
			attendu: '(x+1)^2'
		},
		{
			id: 'factoriser-04',
			ligne: '.factoriser x^2-5x+6',
			attendu: '(x-2)(x-3)'
		},
		{
			id: 'factoriser-05',
			ligne: '.factoriser 4x^2-9',
			attendu: '(2x-3)(2x+3)'
		},
		{
			id: 'factoriser-06',
			ligne: '.factoriser 2x^2-8',
			attendu: '2(x-2)(x+2)'
		},
		{
			id: 'factoriser-07',
			ligne: '.factoriser (x+1)(x+2)+(x+1)(x-3)',
			attendu: '(2x-1)(x+1)'
		},
		{
			id: 'factoriser-08',
			ligne: '.factoriser x^3-x',
			attendu: 'x(x-1)(x+1)'
		},
		{
			id: 'factoriser-09',
			ligne: '.factoriser x*e^x+e^x',
			attendu: '(x+1)e^x'
		},
		{
			id: 'factoriser-10',
			ligne: '.factoriser x^2+1',
			attendu: 'Je ne sais pas factoriser « x^2+1 ».',
			phrase: true
		},
		{
			id: 'factoriser-11',
			ligne: '.factoriser (x+1)(x-1)',
			attendu: '« (x+1)(x-1) » n’est pas une somme : il n’y a rien à factoriser.',
			phrase: true
		},
		{
			id: 'factoriser-12',
			ligne: '.factoriser (x^2-x)/x',
			attendu: '\\frac{x(x-1)}{x}',
			message:
				'On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » (ou « dans ℝ \\ {0} »).',
			note: 'Le domaine est gardé (ADR 0032, S3) ; la phrase propose la simplification.'
		}
	],

	développer: [
		{
			id: 'developper-01',
			ligne: '.développer (2x-1)(x+3)',
			attendu: '2x^2+5x-3'
		},
		{
			id: 'developper-02',
			ligne: '.développer (x+1)^2',
			attendu: 'x^2+2x+1'
		},
		{
			id: 'developper-03',
			ligne: '.développer (a+b)^2',
			attendu: 'a^2+2ab+b^2'
		},
		{
			id: 'developper-04',
			ligne: '.développer (x-3)(x+3)',
			attendu: 'x^2-9'
		},
		{
			id: 'developper-05',
			ligne: '.développer 3(x+2)',
			attendu: '3x+6'
		},
		{
			id: 'developper-06',
			ligne: '.développer (x+1)^3',
			attendu: 'x^3+3x^2+3x+1'
		},
		{
			id: 'developper-07',
			ligne: '.développer x(x+1)-2(x-3)',
			attendu: 'x^2-x+6'
		},
		{
			id: 'developper-08',
			ligne: '.développer (2x+1)^2-(x-3)^2',
			attendu: '3x^2+10x-8'
		},
		{
			id: 'developper-09',
			ligne: '.développer (0.5x+1)^2',
			attendu: '0.25x^2+x+1'
		},
		{
			id: 'developper-10',
			ligne: '.développer 2x+3',
			attendu: '« 2x+3 » est déjà développée et réduite.',
			phrase: true
		},
		{
			id: 'developper-11',
			ligne: '.développer (x+1)^2=4',
			attendu:
				'On développe une expression, pas une équation. Pour la résoudre : .résoudre (x+1)^2=4',
			refus: true,
			note: 'Q-FD1 (David, 2026-11-29) : `.factoriser` accepte une équation, `.développer` la refuse.'
		},
		{
			id: 'developper-12',
			ligne: '.développer x(1/x-1) avec x ≠ 0',
			attendu: '-x+1'
		}
	],
	// Q1, `.limite` (validées par David le 2026-11-30) : la VALEUR seule (Q-L1) ; l'Atelier
	// écrit la formule autour (`\\lim … = 2`), jugée sur son membre de droite
	limite: [
		{ id: 'limite-01', ligne: '.limite (x^2-1)/(x-1) en 1', attendu: '2' },
		{ id: 'limite-02', ligne: '.limite sin(x)/x en 0', attendu: '1' },
		{ id: 'limite-03', ligne: '.limite 1/x en 0+', attendu: '+\\infty' },
		{ id: 'limite-04', ligne: '.limite 1/x en 0-', attendu: '-\\infty' },
		{ id: 'limite-05', ligne: '.limite 1/x en +∞', attendu: '0' },
		{ id: 'limite-06', ligne: '.limite 1/x^2 en 0', attendu: '+\\infty' },
		{ id: 'limite-07', ligne: '.limite e^x en -∞', attendu: '0' },
		{ id: 'limite-08', ligne: '.limite e^x/x en +∞', attendu: '+\\infty' },
		{ id: 'limite-09', ligne: '.limite ln(x) en 0', attendu: '-\\infty' },
		{ id: 'limite-10', ligne: '.limite x*ln(x) en 0', attendu: '0' },
		{ id: 'limite-11', ligne: '.limite ln(x)/x en +∞', attendu: '0' },
		{ id: 'limite-12', ligne: '.limite (1+1/x)^x en +∞', attendu: 'e' },
		{ id: 'limite-13', ligne: '.limite (2x^2+1)/(x^2-3) en +∞', attendu: '2' },
		{ id: 'limite-14', ligne: '.limite x^2-x en +∞', attendu: '+\\infty' },
		{ id: 'limite-15', ligne: '.limite sqrt(x+1)-sqrt(x) en +∞', attendu: '0' },
		{ id: 'limite-16', ligne: '.limite (1-cos(x))/x^2 en 0', attendu: '\\frac{1}{2}' },
		{ id: 'limite-17', ligne: '.limite (x+1)/(x^2-1) en -1', attendu: '-\\frac{1}{2}' },
		{ id: 'limite-18', ligne: '.limite tan(x) en π/2-', attendu: '+\\infty' },
		{ id: 'limite-19', ligne: '.limite x^2+1 en 3', attendu: '10' },
		{ id: 'limite-20', ligne: '.limite sin(k*x)/x en 0', attendu: 'k' },
		{
			id: 'limite-21',
			ligne: '.limite 1/(x^2+k) en 0',
			attendu: '\\frac{1}{k}\\text{,}\\quad\\text{pour }k \\neq 0'
		},
		{
			id: 'limite-22',
			ligne: '.limite 1/x en 0',
			phrase: true,
			attendu: 'Pas de limite en 0 : à gauche -∞, à droite +∞.'
		},
		{
			id: 'limite-23',
			ligne: '.limite sin(x) en +∞',
			phrase: true,
			attendu: "Pas de limite en +∞ : l'expression oscille sans se rapprocher d'aucune valeur."
		},
		{
			id: 'limite-24',
			ligne: '.limite sqrt(x) en -1',
			phrase: true,
			attendu: "Pas de limite en -1 : l'expression n'est pas définie au voisinage de -1."
		},
		{
			id: 'limite-25',
			ligne: '.limite e^(a*x) en +∞',
			phrase: true,
			attendu: 'Je ne sais pas calculer cette limite : elle peut dépendre du signe de a.'
		},
		{
			id: 'limite-26',
			ligne: '.limite 1/x',
			refus: true,
			attendu: 'Il manque le point : .limite 1/x en 0, par exemple.'
		},
		{
			id: 'limite-27',
			ligne: '.limite 1/x en +∞ à droite',
			refus: true,
			attendu: "À l'infini, pas de côté à préciser : .limite 1/x en +∞."
		},
		{
			id: 'limite-28',
			ligne: '.limite a*t en 2',
			refus: true,
			attendu:
				'Plusieurs lettres (« a », « t ») : écris la variable après « en », par exemple « .limite … en t=2 ».'
		}
	],

	réciproque: [
		// Q1 du chantier (phase 0 validée par David le 2026-11-30) : la réponse dit la formule
		// ET ses deux ensembles, départ → arrivée (Q-R1) ; sans nom donné, ni `f` ni `f⁻¹`.
		{
			id: 'reciproque-01',
			ligne: '.réciproque 2x+3',
			attendu: '\\frac{x-3}{2}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}'
		},
		{
			id: 'reciproque-02',
			ligne: '.réciproque x^3',
			attendu: '\\sqrt[3]{x}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}'
		},
		{
			id: 'reciproque-03',
			ligne: '.réciproque x^2 sur [0;+∞[',
			attendu: '\\sqrt{x}\\text{,}\\quad [0 ; +\\infty[ \\to [0 ; +\\infty['
		},
		{
			id: 'reciproque-04',
			ligne: '.réciproque x^2 sur ]-∞;0]',
			attendu: '-\\sqrt{x}\\text{,}\\quad [0 ; +\\infty[ \\to ]-\\infty ; 0]'
		},
		{
			id: 'reciproque-05',
			ligne: '.réciproque x^2 sur [0;2]',
			attendu: '\\sqrt{x}\\text{,}\\quad [0 ; 4] \\to [0 ; 2]',
			note: 'Départ f(I) = [0 ; 4], arrivée I = [0 ; 2].'
		},
		{
			id: 'reciproque-06',
			ligne: '.réciproque e^x',
			attendu: '\\ln(x)\\text{,}\\quad ]0 ; +\\infty[ \\to \\mathbb{R}'
		},
		{
			id: 'reciproque-07',
			ligne: '.réciproque ln(x)',
			attendu: 'e^x\\text{,}\\quad \\mathbb{R} \\to ]0 ; +\\infty['
		},
		{
			id: 'reciproque-08',
			ligne: '.réciproque 1/x',
			attendu:
				'\\frac{1}{x}\\text{,}\\quad \\mathbb{R} \\setminus \\left\\{ 0 \\right\\} \\to \\mathbb{R} \\setminus \\left\\{ 0 \\right\\}'
		},
		{
			id: 'reciproque-09',
			ligne: '.réciproque sqrt(x)',
			attendu: 'x^2\\text{,}\\quad [0 ; +\\infty[ \\to [0 ; +\\infty[',
			note: '`x²` seul ferait croire à ℝ : les ensembles font partie de la réponse (Q-R1).'
		},
		{
			id: 'reciproque-10',
			ligne: '.réciproque sqrt(x+2)',
			attendu: 'x^2-2\\text{,}\\quad [0 ; +\\infty[ \\to [-2 ; +\\infty['
		},
		{
			id: 'reciproque-11',
			ligne: '.réciproque (2x+1)/(x-3)',
			attendu:
				'\\frac{3x+1}{x-2}\\text{,}\\quad \\mathbb{R} \\setminus \\left\\{ 2 \\right\\} \\to \\mathbb{R} \\setminus \\left\\{ 3 \\right\\}',
			note: 'La fonction vit sur ℝ∖{3}, sa réciproque sur ℝ∖{2} (exemple de David, Q-R1).'
		},
		{
			id: 'reciproque-12',
			ligne: '.réciproque x^2-4x+1 sur [2;+∞[',
			attendu: '\\sqrt{x+3}+2\\text{,}\\quad [-3 ; +\\infty[ \\to [2 ; +\\infty['
		},
		{
			id: 'reciproque-13',
			ligne: '.réciproque e^(2x)+1',
			attendu: '\\frac{\\ln(x-1)}{2}\\text{,}\\quad ]1 ; +\\infty[ \\to \\mathbb{R}'
		},
		{
			id: 'reciproque-14',
			ligne: '.réciproque ln(x-1)',
			attendu: 'e^x+1\\text{,}\\quad \\mathbb{R} \\to ]1 ; +\\infty['
		},
		{
			id: 'reciproque-15',
			ligne: '.réciproque 0.5x+1',
			attendu: '2x-2\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}'
		},
		{
			id: 'reciproque-16',
			ligne: '.réciproque 3t-1',
			attendu: '\\frac{t+1}{3}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}',
			note: 'La lettre tapée est gardée (Q-R2).'
		},
		{
			id: 'reciproque-17',
			ligne: '.réciproque x',
			attendu: 'x\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}'
		},
		{
			id: 'reciproque-18',
			ligne: '.réciproque x^2',
			refus: true,
			attendu:
				"Cette fonction n'est pas bijective sur ℝ : -1 et 1 ont la même image, 1 : 1 aurait deux antécédents, et la réciproque ne saurait pas lequel choisir. Mais elle est bijective sur chacun de ces intervalles, avec une réciproque différente : sur ]-∞ ; 0] : $-\\sqrt{x}$ ; sur [0 ; +∞[ : $\\sqrt{x}$. Choisis un intervalle, par exemple .réciproque x^2 sur [0 ; +∞[."
		},
		{
			id: 'reciproque-19',
			ligne: '.réciproque sin(x)',
			refus: true,
			attendu:
				"Cette fonction n'est pas bijective sur ℝ : 0 et π ont la même image, 0 : 0 aurait plusieurs antécédents. Elle l'est sur une infinité d'intervalles, par exemple [−π/2 ; π/2]. Sa réciproque y est la fonction arcsin, que Chiphre ne sait pas encore calculer."
		},
		{
			id: 'reciproque-20',
			ligne: '.réciproque x^3+x',
			refus: true,
			attendu: 'Je ne sais pas calculer la réciproque de cette fonction algébriquement.'
		},
		{
			id: 'reciproque-21',
			ligne: '.réciproque 5',
			refus: true,
			attendu: "Une fonction constante n'a pas de réciproque."
		},
		{
			id: 'reciproque-22',
			ligne: '.réciproque a*x+b',
			refus: true,
			attendu: "Le résultat dépend de a et b : donne-leur une valeur (a = 2) pour l'étudier."
		},
		{
			id: 'reciproque-23',
			ligne: '.réciproque',
			refus: true,
			attendu: 'Écris la fonction après la commande : .réciproque f, ou .réciproque f sur [0;+∞[.'
		},
		{
			id: 'reciproque-24',
			ligne: '.réciproque x^2 sur [2;0]',
			refus: true,
			attendu: "L'intervalle est vide."
		},
		{
			id: 'reciproque-25',
			ligne: '.réciproque x=2',
			refus: true,
			attendu: "On cherche la réciproque d'une fonction, pas d'une équation."
		}
	],
	refus: [
		{
			id: 'refus-01',
			ligne: '.foo x',
			refus: true,
			attendu: "« .foo » n'est pas une commande. Peut-être : « .loi » ou « .domaine » ?"
		},
		{
			id: 'refus-02',
			ligne: '.dériver',
			refus: true,
			// V217, phrase validée par David le 2026-12-07
			attendu: 'Rien à dériver : écris une expression après « dériver », comme dériver x^3.'
		},
		{
			id: 'refus-03',
			ligne: '.résoudre x^2+',
			refus: true,
			attendu: 'Expression incomplète : il manque quelque chose à la fin'
		},
		{
			id: 'refus-04',
			ligne: '.intégrer 1/x de -1 à 1',
			refus: true,
			attendu:
				"L'intégrale diverge ou n'est pas définie sur [-1 ; 1] : la primitive n'y est pas définie (x ≈ 0)"
		}
	]
};

/** Toutes les entrées, dans l'ordre du corpus */
export const REGISTRE_CASES: readonly RegistreCase[] = Object.values(REGISTRE_CORPUS).flat();
