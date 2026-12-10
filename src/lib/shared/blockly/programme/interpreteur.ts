/**
 * Interpréteur des programmes de la page « Blocs » (ADR 0039) : parcourt l'état sérialisé d'un
 * espace de travail Blockly et applique chaque bloc connu. Aucun code n'est généré ni évalué : un
 * bloc inconnu est refusé avant toute exécution.
 *
 * Moteur à part de `creerMoteur` (programmes de calcul, tortue des questions), qui n'en dépend
 * pas : valeurs typées (nombre, texte, vrai / faux, liste) et règles strictes — une variable
 * sans valeur ou une entrée vide sont des erreurs, jamais 0 (journal `blockly-playground`, § 3).
 *
 * Listes numérotées à partir de 1, partagées comme en Python (ajouter à une liste la change pour
 * toutes les variables qui la désignent).
 *
 * Fonctions (journal `blockly-suites`, phase 0 validée le 2026-12-10) : blocs de Blockly
 * « pour … » et « pour … renvoyer », retrouvés par leur nom sans tenir compte des majuscules (comme
 * Blockly). Les paramètres ne vivent que dans l'appel : la variable du même nom retrouve ensuite
 * sa valeur. Les autres variables sont communes à tout le programme (comme Scratch).
 *
 * « Demander un nombre » (même journal, Q4 A) : page « Blocs » seulement (`demander`), par rejeu.
 * L'exécution s'arrête à la première question sans réponse (erreur `question`) ; la page relance
 * le programme depuis le début avec les réponses déjà données (`reponses`) et le même hasard
 * (`alea`, fourni par la page). Hors de la page (exercices), le bloc est refusé avant de lancer.
 *
 * Sans dépendance à Blockly : s'exécute aussi bien dans le navigateur que sous Node (correction).
 */

import { egauxCalcul, nomDeVariable, nomsDesVariables } from '../calcul/interpreteur';
import { lirePiles, ProgrammeIllisible, type BlocLu } from '../lecture';
import { ecrireSansExposant, toursEntiers } from '../nombres';
import { DISTANCE_MAX, type EtapeTortue, type EtatTortue } from '../tortue/interpreteur';
import { arrondir, type Segment } from '../tortue/segments';

// =============================================================================
// Types
// =============================================================================

export type Valeur = number | string | boolean | Valeur[];

/** Sorte d'une valeur, telle que la nomment les messages. */
export type Sorte = 'nombre' | 'texte' | 'condition' | 'liste';

export type ErreurProgramme =
	| { type: 'vide' }
	| { type: 'programme-illisible' }
	| { type: 'trop-long' }
	| { type: 'nombre-trop-grand' }
	| { type: 'calcul-impossible'; blocId: string }
	| { type: 'trop-loin' }
	| { type: 'trop-de-variables' }
	| { type: 'bloc-inconnu'; typeBloc: string; blocId: string }
	| { type: 'division-par-zero'; blocId: string }
	| { type: 'variable-sans-valeur'; nom: string; blocId: string }
	| { type: 'entree-vide'; blocId: string }
	| { type: 'type'; attendu: Sorte; recu: Sorte; typeBloc: string; blocId: string }
	| { type: 'entier-attendu'; valeur: number; blocId: string }
	| { type: 'hors-liste'; rang: number; longueur: number; blocId: string }
	| { type: 'pas-nul'; blocId: string }
	| { type: 'liste-trop-grande'; blocId: string }
	| { type: 'texte-trop-long'; blocId: string }
	| { type: 'trop-d-appels' }
	| { type: 'fonction-inconnue'; nom: string; blocId: string }
	| { type: 'parametre-sans-valeur'; parametre: string; fonction: string; blocId: string }
	| { type: 'rendre-hors-fonction'; blocId: string }
	| { type: 'fonction-sans-resultat'; nom: string; blocId: string }
	/** Pas une faute : le programme attend la réponse à cette question (page « Blocs »). */
	| { type: 'question'; question: string; blocId: string }
	| { type: 'trop-de-questions' }
	| { type: 'bloc-non-permis'; blocId: string };

interface Execution {
	/** Lignes de la console, dans l'ordre (au plus `SORTIES_MAX`). */
	sorties: string[];
	/** Des affichages ont été perdus au-delà de `SORTIES_MAX` lignes ou de `CARACTERES_SORTIES_MAX`. */
	sortiesTronquees: boolean;
	/** Le programme contient une instruction de la tortue (active) : la zone de dessin s'affiche. */
	utiliseTortue: boolean;
	segments: Segment[];
	tortue: EtatTortue;
	etapes: EtapeTortue[];
	pas: number;
}

export type ResultatProgramme = (
	{ ok: true; erreur?: undefined } | { ok: false; erreur: ErreurProgramme }
) &
	Execution;

export interface OptionsProgramme {
	/** Tirage au hasard dans [0 ; 1[ (par défaut `Math.random`) : fixé pour les tests et la correction. */
	alea?: () => number;
	limitePas?: number;
	/**
	 * Valeurs données à des variables avant l'exécution, par nom (exercices : « n vaut 4 au
	 * départ »). Un nom absent du programme est ignoré ; les listes sont copiées.
	 */
	valeursDeDepart?: Readonly<Record<string, Valeur>>;
	/** « Demander un nombre » permis (page « Blocs ») ; refusé sinon, avant toute exécution. */
	demander?: boolean;
	/** Réponses déjà données, dans l'ordre des questions (rejeu). */
	reponses?: readonly number[];
}

/** Entrées d'instructions d'un bloc ; les autres entrées portent des valeurs. */
type SorteDeBloc = 'instruction' | 'valeur';

// =============================================================================
// Constantes
// =============================================================================

/** Nombre maximal de pas (blocs exécutés, tours de boucle, opérations) avant l'arrêt. */
export const LIMITE_PAS_PROGRAMME = 200_000;

/** Lignes de console gardées au plus. */
export const SORTIES_MAX = 1_000;

/**
 * Caractères de console gardés au plus, toutes lignes comprises : 1 000 lignes de 10 000
 * caractères pèseraient 10 Mo par lancement (et par cas, dans « Vérifier », ouvert sans compte).
 */
export const CARACTERES_SORTIES_MAX = 100_000;

/** Éléments d'une liste au plus. */
export const TAILLE_LISTE_MAX = 10_000;

/** Caractères d'un texte au plus. */
export const LONGUEUR_TEXTE_MAX = 10_000;

/** Variables différentes au plus dans un programme. */
export const VARIABLES_MAX_PROGRAMME = 50;

/** Appels de fonction imbriqués au plus (une fonction qui s'appelle elle-même). */
export const APPELS_IMBRIQUES_MAX = 200;

/** Questions posées au plus dans une exécution (« demander un nombre » dans une boucle sans fin). */
export const QUESTIONS_MAX = 50;

/** Bloc permis sur la page « Blocs » seulement (`OptionsProgramme.demander`). */
const DEMANDER = 'demander_nombre';

/** Blocs de la page « Blocs » seulement : jamais dans un exercice (ni proposés, ni à interdire). */
export const BLOCS_PAGE_SEULEMENT: ReadonlySet<string> = new Set([DEMANDER]);

/**
 * Blocs en cours d'exécution imbriqués au plus (évaluations et piles d'instructions, toutes
 * fonctions comprises). Garde de la pile de JavaScript : 200 appels dont chacun imbrique une
 * expression profonde la déborderaient vers 1 400 niveaux sous Node (revue de la PR (a),
 * `blockly-suites`) ; la borne, la même partout, fait que serveur et navigateur rendent le même
 * verdict. Atteinte dans une fonction → `trop-d-appels` ; hors fonction, la lecture (1 000
 * niveaux d'entrées) la rend presque inatteignable → illisible.
 */
const IMBRICATION_EXECUTION_MAX = 1_000;

/** Chiffres significatifs affichés : 0,1 + 0,2 s'écrit 0,3. */
const CHIFFRES_AFFICHES = 12;

/** Imbrication de listes au-delà de laquelle l'affichage et l'égalité s'arrêtent. */
const PROFONDEUR_MAX = 50;

const INSTRUCTIONS_TORTUE: ReadonlySet<string> = new Set([
	'tortue_avancer',
	'tortue_reculer',
	'tortue_gauche',
	'tortue_droite',
	'tortue_lever_stylo',
	'tortue_baisser_stylo'
]);

const INSTRUCTIONS: ReadonlySet<string> = new Set([
	'text_print',
	'variables_set',
	'math_change',
	'controls_if',
	'controls_repeat',
	'controls_repeat_ext',
	'controls_whileUntil',
	'controls_for',
	'liste_ajouter',
	'procedures_callnoreturn',
	'procedures_ifreturn',
	...INSTRUCTIONS_TORTUE
]);

/** Définitions de fonction : toujours en tête de pile, jamais exécutées à leur place. */
const DEFINITIONS: ReadonlySet<string> = new Set([
	'procedures_defnoreturn',
	'procedures_defreturn'
]);

/** Blocs valeurs (une pile qui commence par l'un d'eux ne fait rien : ignorée). */
export const VALEURS: ReadonlySet<string> = new Set([
	'math_number',
	'text',
	'logic_boolean',
	'variables_get',
	'math_arithmetic',
	'math_modulo',
	'math_random_int',
	'logic_compare',
	'logic_operation',
	'logic_negate',
	'text_join',
	'text_length',
	'lists_create_with',
	'lists_length',
	'liste_element',
	'procedures_callreturn',
	DEMANDER
]);

/** Tous les blocs que le moteur sait exécuter : la boîte à outils n'en propose pas d'autre. */
export const BLOCS_PROGRAMME: ReadonlySet<string> = new Set([
	...INSTRUCTIONS,
	...VALEURS,
	...DEFINITIONS
]);

/** Entrées qui portent des instructions : DO, DO0, DO1…, ELSE, STACK (corps d'une fonction). */
const ENTREE_INSTRUCTIONS = /^(?:DO\d*|ELSE|STACK)$/;

const OPERATIONS = ['ADD', 'MINUS', 'MULTIPLY', 'DIVIDE', 'POWER'] as const;

const NOMS_DES_SORTES: Readonly<Record<Sorte, string>> = {
	nombre: 'un nombre',
	texte: 'un texte',
	condition: 'une condition (vrai ou faux)',
	liste: 'une liste'
};

// =============================================================================
// Fonctions — valeurs
// =============================================================================

export function sorteDe(valeur: Valeur): Sorte {
	if (typeof valeur === 'number') return 'nombre';
	if (typeof valeur === 'string') return 'texte';
	if (typeof valeur === 'boolean') return 'condition';
	return 'liste';
}

/** Nombre à la française, sans exposant ni bruit de la machine (0,1 + 0,2 → 0,3). */
export function ecrireNombre(n: number): string {
	return ecrireSansExposant(Number(n.toPrecision(CHIFFRES_AFFICHES)));
}

/**
 * Écriture d'une valeur dans la console : nombres à la française, vrai / faux, listes entre
 * crochets séparées par « ; ». Une liste qui se contient elle-même s'écrit `[…]` à l'endroit
 * où elle revient.
 */
export function ecrireValeur(
	valeur: Valeur,
	compter: () => void = () => {},
	deja: ReadonlySet<Valeur[]> = new Set()
): string {
	if (typeof valeur === 'number') return ecrireNombre(valeur);
	if (typeof valeur === 'string') return valeur;
	if (typeof valeur === 'boolean') return valeur ? 'vrai' : 'faux';
	if (deja.has(valeur) || deja.size >= PROFONDEUR_MAX) return '[…]';
	const vus = new Set(deja).add(valeur);
	let ecrit = '[';
	for (let i = 0; i < valeur.length; i++) {
		// Un pas par élément écrit : afficher une grande liste en boucle reste borné
		compter();
		if (i > 0) ecrit += ' ; ';
		ecrit += ecrireValeur(valeur[i], compter, vus);
		// Une liste énorme ne fabrique pas un texte énorme
		if (ecrit.length > LONGUEUR_TEXTE_MAX) return ecrit.slice(0, LONGUEUR_TEXTE_MAX) + '…]';
	}
	return ecrit + ']';
}

/**
 * Égalité : nombres à la marge du calcul, textes exacts, listes élément par élément. `compter`
 * est appelé à chaque comparaison : deux listes faites de morceaux partagés (`a = [a, a]` répété)
 * demanderaient un nombre exponentiel de comparaisons, le moteur les arrête au nombre de pas
 * (revue de la PR 1a). Au-delà de `PROFONDEUR_MAX` niveaux, deux listes sont dites différentes.
 */
export function egales(
	a: Valeur,
	b: Valeur,
	compter: () => void = () => {},
	profondeur = 0
): boolean {
	compter();
	if (typeof a === 'number' && typeof b === 'number') return egauxCalcul(a, b);
	if (Array.isArray(a) && Array.isArray(b)) {
		if (a === b) return true;
		if (a.length !== b.length || profondeur >= PROFONDEUR_MAX) return false;
		return a.every((x, i) => egales(x, b[i], compter, profondeur + 1));
	}
	return a === b;
}

// =============================================================================
// Fonctions — messages
// =============================================================================

export function messageErreurProgramme(erreur: ErreurProgramme): string {
	switch (erreur.type) {
		case 'vide':
			return 'Ajoute des blocs pour écrire ton programme.';
		case 'programme-illisible':
			return 'Programme illisible.';
		case 'trop-long':
			return `Programme trop long : il a été arrêté après ${LIMITE_PAS_PROGRAMME.toLocaleString('fr-FR')} pas (il ne s’arrête peut-être jamais).`;
		case 'nombre-trop-grand':
			return 'Un nombre est devenu trop grand pour être calculé.';
		case 'calcul-impossible':
			return 'Ce calcul n’a pas de résultat (par exemple, une puissance d’un nombre négatif par un nombre non entier).';
		case 'trop-loin':
			return 'La tortue est partie trop loin.';
		case 'trop-de-variables':
			return `${VARIABLES_MAX_PROGRAMME} variables au plus.`;
		case 'bloc-inconnu':
			return 'Ce bloc n’est pas pris en charge ici.';
		case 'division-par-zero':
			return 'Division par zéro : on ne peut pas diviser par 0.';
		case 'variable-sans-valeur':
			return `La variable « ${erreur.nom} » n’a pas encore de valeur : utilise d’abord « mettre ${erreur.nom} à… ».`;
		case 'entree-vide':
			return 'Il manque une valeur dans ce bloc.';
		case 'type':
			return messageDeType(erreur);
		case 'entier-attendu':
			return `${ecrireNombre(erreur.valeur)} : il faut ici un nombre entier.`;
		case 'hors-liste':
			if (erreur.rang < 1) {
				return `Élément n° ${ecrireNombre(erreur.rang)} : les éléments sont numérotés à partir de 1.`;
			}
			return erreur.longueur === 0
				? `Élément n° ${ecrireNombre(erreur.rang)} : la liste est vide.`
				: `Élément n° ${ecrireNombre(erreur.rang)} : la liste n’a que ${erreur.longueur} élément${erreur.longueur > 1 ? 's' : ''}.`;
		case 'pas-nul':
			return 'Le pas ne peut pas valoir 0 : la boucle ne finirait jamais.';
		case 'liste-trop-grande':
			return `Une liste a ${TAILLE_LISTE_MAX.toLocaleString('fr-FR')} éléments au plus.`;
		case 'texte-trop-long':
			return `Un texte a ${LONGUEUR_TEXTE_MAX.toLocaleString('fr-FR')} caractères au plus.`;
		case 'trop-d-appels':
			return 'Trop d’appels imbriqués : le programme a été arrêté.';
		case 'fonction-inconnue':
			return `La fonction « ${erreur.nom} » n’existe pas (ou son bloc est désactivé).`;
		case 'parametre-sans-valeur':
			return `Il manque la valeur du paramètre « ${erreur.parametre} » dans cet appel de « ${erreur.fonction} ».`;
		case 'rendre-hors-fonction':
			return 'Le bloc « si … renvoyer » ne s’utilise que dans une fonction.';
		case 'fonction-sans-resultat':
			return `La fonction « ${erreur.nom} » ne rend pas de résultat : elle ne peut pas servir de valeur.`;
		case 'question':
			return erreur.question;
		case 'trop-de-questions':
			return `Plus de ${QUESTIONS_MAX} questions : le programme a été arrêté.`;
		case 'bloc-non-permis':
			return 'Ce bloc n’est pas permis ici.';
	}
}

function messageDeType(erreur: Extract<ErreurProgramme, { type: 'type' }>): string {
	const attendu = NOMS_DES_SORTES[erreur.attendu];
	const recu = NOMS_DES_SORTES[erreur.recu];
	if (erreur.typeBloc === 'math_arithmetic' && erreur.recu === 'texte') {
		return `On ne calcule qu’avec des nombres, pas avec un texte : pour coller des textes, utilise « joindre ».`;
	}
	return `Ce bloc attend ${attendu}, il a reçu ${recu}.`;
}

// =============================================================================
// Fonctions — lecture et vérification
// =============================================================================

/** Arrêt de l'exécution sur une erreur. */
class Arret extends Error {
	constructor(readonly erreur: ErreurProgramme) {
		super(erreur.type);
	}
}

/** « si … renvoyer » : sortie de la fonction en cours, avec son résultat éventuel. */
class Retour extends Error {
	constructor(readonly valeur: Valeur | undefined) {
		super('retour');
	}
}

interface Parametre {
	nom: string;
	/** Identifiant de la variable Blockly du paramètre. */
	id: string;
}

/** Nom d'une fonction (champ NAME d'une définition) ; illisible s'il manque. */
function nomDeDefinition(definition: BlocLu): string {
	const nom = definition.champs.NAME;
	if (typeof nom !== 'string' || nom === '') throw new ProgrammeIllisible();
	return nom;
}

/** Nom de la fonction appelée (`extraState.name` d'un appel) ; illisible s'il manque. */
function nomAppele(appel: BlocLu): string {
	const extra = appel.extra;
	if (typeof extra !== 'object' || extra === null) throw new ProgrammeIllisible();
	const nom: unknown = (extra as Record<string, unknown>).name;
	if (typeof nom !== 'string' || nom === '') throw new ProgrammeIllisible();
	return nom;
}

/** Paramètres d'une définition (`extraState.params`) ; illisible si l'un est mal formé. */
function parametresDe(definition: BlocLu): Parametre[] {
	const extra = definition.extra;
	if (extra === undefined || extra === null) return [];
	if (typeof extra !== 'object') throw new ProgrammeIllisible();
	const brut: unknown = (extra as Record<string, unknown>).params;
	if (brut === undefined) return [];
	if (!Array.isArray(brut)) throw new ProgrammeIllisible();
	return brut.map((p: unknown) => {
		if (typeof p !== 'object' || p === null) throw new ProgrammeIllisible();
		const { name, id } = p as Record<string, unknown>;
		if (typeof name !== 'string' || typeof id !== 'string') throw new ProgrammeIllisible();
		return { nom: name, id };
	});
}

/** Premier bloc inconnu (ou à une place qui n'est pas la sienne) d'une pile, désactivés compris. */
function premierBlocInconnu(bloc: BlocLu | undefined, attendu: SorteDeBloc): BlocLu | null {
	for (let courant = bloc; courant; courant = courant.suivant) {
		const connus = attendu === 'instruction' ? INSTRUCTIONS : VALEURS;
		if (!connus.has(courant.type)) return courant;
		for (const [nom, entree] of Object.entries(courant.entrees)) {
			const inconnu = premierBlocInconnu(
				entree,
				ENTREE_INSTRUCTIONS.test(nom) ? 'instruction' : 'valeur'
			);
			if (inconnu) return inconnu;
		}
		// Une valeur n'a pas de suivant
		if (attendu === 'valeur') return null;
	}
	return null;
}

/** Premier bloc inconnu d'une définition de fonction : corps (STACK) et résultat (RETURN). */
function premierInconnuDeDefinition(definition: BlocLu): BlocLu | null {
	// Rien ne s'accroche sous une définition dans Blockly : un état forgé est refusé
	if (definition.suivant) return definition;
	for (const [nom, entree] of Object.entries(definition.entrees)) {
		if (nom !== 'STACK' && nom !== 'RETURN') return definition;
		const inconnu = premierBlocInconnu(entree, nom === 'STACK' ? 'instruction' : 'valeur');
		if (inconnu) return inconnu;
	}
	return null;
}

function* tousLesBlocs(bloc: BlocLu | undefined): Generator<BlocLu> {
	for (let courant = bloc; courant; courant = courant.suivant) {
		yield courant;
		for (const entree of Object.values(courant.entrees)) yield* tousLesBlocs(entree);
	}
}

/** Copie profonde d'une valeur donnée au départ : le programme ne change pas celle de l'appelant. */
function copieDe(valeur: Valeur): Valeur {
	return Array.isArray(valeur) ? valeur.map(copieDe) : valeur;
}

/** Nombre entier ≥ 0 d'un champ d'état de mutateur (`itemCount`, `elseIfCount`), 0 sinon. */
function compteDe(extra: unknown, cle: string): number {
	if (typeof extra !== 'object' || extra === null) return 0;
	const brut: unknown = (extra as Record<string, unknown>)[cle];
	return typeof brut === 'number' && Number.isInteger(brut) && brut >= 0 ? brut : 0;
}

// =============================================================================
// Fonctions — exécution
// =============================================================================

/**
 * Exécute un programme de la page « Blocs ». Ne lève jamais : un état mal formé, un bloc inconnu,
 * une erreur d'exécution ou un programme trop long rendent une erreur, avec ce qui a déjà été
 * affiché et tracé.
 */
export function executerProgramme(
	etat: unknown,
	options: OptionsProgramme = {}
): ResultatProgramme {
	const alea = options.alea ?? Math.random;
	const limitePas = options.limitePas ?? LIMITE_PAS_PROGRAMME;

	const sorties: string[] = [];
	let caracteresAffiches = 0;
	let sortiesTronquees = false;
	let utiliseTortue = false;
	const tortue: EtatTortue = { x: 0, y: 0, cap: 0, styloBaisse: true };
	const segments: Segment[] = [];
	const etapes: EtapeTortue[] = [];
	let pas = 0;

	const rendu = (erreur?: ErreurProgramme): ResultatProgramme => {
		const execution = { sorties, sortiesTronquees, utiliseTortue, segments, tortue, etapes, pas };
		return erreur ? { ok: false, erreur, ...execution } : { ok: true, ...execution };
	};

	// Lecture et vérification, avant toute exécution
	let piles: BlocLu[];
	let noms: Map<string, string>;
	/** Définitions actives, par nom en minuscules. */
	const definitions = new Map<string, BlocLu>();
	try {
		piles = lirePiles(etat, VALEURS);
		noms = nomsDesVariables(etat);
		for (const pile of piles) {
			const inconnu = DEFINITIONS.has(pile.type)
				? premierInconnuDeDefinition(pile)
				: premierBlocInconnu(pile, 'instruction');
			if (inconnu) {
				return rendu({ type: 'bloc-inconnu', typeBloc: inconnu.type, blocId: inconnu.id });
			}
		}
		const vues = new Set<string>();
		for (const pile of piles) {
			for (const bloc of tousLesBlocs(pile)) {
				// Désactivés compris, comme un bloc inconnu
				if (bloc.type === DEMANDER && !options.demander) {
					return rendu({ type: 'bloc-non-permis', blocId: bloc.id });
				}
				if (INSTRUCTIONS_TORTUE.has(bloc.type) && bloc.actif) utiliseTortue = true;
				if (bloc.champs.VAR === undefined) continue;
				// Lève ProgrammeIllisible pour une variable absente de l'état
				nomDeVariable(bloc, noms);
				vues.add(idDeVariable(bloc));
			}
		}
		if (vues.size > VARIABLES_MAX_PROGRAMME) return rendu({ type: 'trop-de-variables' });
		for (const pile of piles) {
			if (!DEFINITIONS.has(pile.type)) continue;
			// Lus même désactivés : une forme fausse reste illisible
			const cle = nomDeDefinition(pile).toLowerCase();
			parametresDe(pile);
			if (!pile.actif) continue;
			// Blockly n'en laisse pas deux du même nom
			if (definitions.has(cle)) throw new ProgrammeIllisible();
			definitions.set(cle, pile);
		}
	} catch {
		return rendu({ type: 'programme-illisible' });
	}
	if (!piles.some((pile) => [...tousLesBlocs(pile)].some((b) => b.actif))) {
		return rendu({ type: 'vide' });
	}

	/** Variables, par identifiant Blockly : deux noms proches (« Côté », « cote ») restent distincts. */
	const variables = new Map<string, Valeur>();
	const departs = options.valeursDeDepart ?? {};
	for (const [id, nom] of noms) {
		// `hasOwn` : une variable nommée « constructor » ne lit pas le prototype
		if (Object.hasOwn(departs, nom)) variables.set(id, copieDe(departs[nom]));
	}

	function idDeVariable(bloc: BlocLu): string {
		const champ = bloc.champs.VAR;
		if (
			typeof champ === 'object' &&
			champ !== null &&
			'id' in champ &&
			typeof champ.id === 'string'
		) {
			return champ.id;
		}
		throw new ProgrammeIllisible();
	}

	/** Définitions des appels en cours, de la plus ancienne à la plus récente. */
	const appelsEnCours: BlocLu[] = [];

	/**
	 * Exécute la fonction appelée par `appel` ; rend son résultat (`undefined` pour une fonction
	 * sans résultat). Les arguments sont calculés avant l'appel, avec les valeurs de l'appelant ;
	 * les paramètres retrouvent ensuite leur valeur d'avant (ou aucune).
	 */
	function appeler(appel: BlocLu): Valeur | undefined {
		const nom = nomAppele(appel);
		const definition = definitions.get(nom.toLowerCase());
		if (!definition) throw new Arret({ type: 'fonction-inconnue', nom, blocId: appel.id });
		const parametres = parametresDe(definition);
		const valeurs = parametres.map((parametre, k) => {
			const entree = appel.entrees[`ARG${k}`];
			if (!entree) {
				throw new Arret({
					type: 'parametre-sans-valeur',
					parametre: parametre.nom,
					fonction: nomDeDefinition(definition),
					blocId: appel.id
				});
			}
			return evaluer(entree);
		});
		if (appelsEnCours.length >= APPELS_IMBRIQUES_MAX) throw new Arret({ type: 'trop-d-appels' });

		const avant = parametres.map((parametre) => variables.get(parametre.id));
		parametres.forEach((parametre, k) => variables.set(parametre.id, valeurs[k]));
		appelsEnCours.push(definition);
		try {
			try {
				executerPile(definition.entrees.STACK);
			} catch (sortie) {
				if (sortie instanceof Retour) return sortie.valeur;
				throw sortie;
			}
			return definition.type === 'procedures_defreturn'
				? valeurDe(definition, 'RETURN')
				: undefined;
		} finally {
			appelsEnCours.pop();
			parametres.forEach((parametre, k) => {
				const valeur = avant[k];
				if (valeur === undefined) variables.delete(parametre.id);
				else variables.set(parametre.id, valeur);
			});
		}
	}

	/** « si … renvoyer » : sort de la fonction en cours si la condition est vraie. */
	function siRendre(bloc: BlocLu): void {
		const definition = appelsEnCours.at(-1);
		if (!definition) throw new Arret({ type: 'rendre-hors-fonction', blocId: bloc.id });
		if (!conditionDe(bloc, 'CONDITION')) return;
		throw new Retour(
			definition.type === 'procedures_defreturn' ? valeurDe(bloc, 'VALUE') : undefined
		);
	}

	/** Blocs en cours d'exécution, imbriqués (`IMBRICATION_EXECUTION_MAX`). */
	let imbrication = 0;

	/** Entre dans un bloc ; le `finally` de l'appelant en ressort. */
	function entrer(): void {
		if (imbrication >= IMBRICATION_EXECUTION_MAX) {
			throw appelsEnCours.length > 0
				? new Arret({ type: 'trop-d-appels' })
				: new ProgrammeIllisible();
		}
		imbrication++;
	}

	const reponses = options.reponses ?? [];
	let questions = 0;

	/**
	 * « demander un nombre » : la réponse déjà donnée (l'échange s'écrit dans la console, comme
	 * `input` en Python), sinon arrêt sur la question.
	 */
	function demanderNombre(bloc: BlocLu): number {
		const entree = bloc.entrees.QUESTION;
		const question = entree ? ecrireValeur(evaluer(entree), compterUnPas) : '';
		if (questions >= QUESTIONS_MAX) throw new Arret({ type: 'trop-de-questions' });
		const reponse = reponses[questions];
		questions++;
		if (reponse === undefined) throw new Arret({ type: 'question', question, blocId: bloc.id });
		const n = fini(reponse, bloc);
		afficher(question === '' ? ecrireNombre(n) : `${question} ${ecrireNombre(n)}`);
		return n;
	}

	function compterUnPas(): void {
		if (pas >= limitePas) throw new Arret({ type: 'trop-long' });
		pas++;
	}

	function fini(n: number, bloc: BlocLu): number {
		if (Number.isNaN(n)) throw new Arret({ type: 'calcul-impossible', blocId: bloc.id });
		if (!Number.isFinite(n)) throw new Arret({ type: 'nombre-trop-grand' });
		// −0 s'affiche 0
		return n === 0 ? 0 : n;
	}

	function erreurDeType(bloc: BlocLu, attendu: Sorte, valeur: Valeur): Arret {
		return new Arret({
			type: 'type',
			attendu,
			recu: sorteDe(valeur),
			typeBloc: bloc.type,
			blocId: bloc.id
		});
	}

	/** Valeur de l'entrée `nom` de `bloc` ; une entrée vide est une erreur, signalée sur `bloc`. */
	function valeurDe(bloc: BlocLu, nom: string): Valeur {
		const entree = bloc.entrees[nom];
		if (!entree) throw new Arret({ type: 'entree-vide', blocId: bloc.id });
		return evaluer(entree);
	}

	function nombreDe(bloc: BlocLu, nom: string): number {
		const valeur = valeurDe(bloc, nom);
		if (typeof valeur !== 'number') throw erreurDeType(bloc, 'nombre', valeur);
		return valeur;
	}

	function conditionDe(bloc: BlocLu, nom: string): boolean {
		const valeur = valeurDe(bloc, nom);
		if (typeof valeur !== 'boolean') throw erreurDeType(bloc, 'condition', valeur);
		return valeur;
	}

	function listeDe(bloc: BlocLu, nom: string): Valeur[] {
		const valeur = valeurDe(bloc, nom);
		if (!Array.isArray(valeur)) throw erreurDeType(bloc, 'liste', valeur);
		return valeur;
	}

	function entierDe(bloc: BlocLu, nom: string): number {
		const valeur = nombreDe(bloc, nom);
		const entier = Math.round(valeur);
		if (Math.abs(valeur - entier) > 1e-9) {
			throw new Arret({ type: 'entier-attendu', valeur, blocId: bloc.id });
		}
		return entier;
	}

	function lireVariable(bloc: BlocLu): Valeur {
		const valeur = variables.get(idDeVariable(bloc));
		if (valeur === undefined) {
			throw new Arret({
				type: 'variable-sans-valeur',
				nom: nomDeVariable(bloc, noms),
				blocId: bloc.id
			});
		}
		return valeur;
	}

	function texteBorne(bloc: BlocLu, texte: string): string {
		if (texte.length > LONGUEUR_TEXTE_MAX)
			throw new Arret({ type: 'texte-trop-long', blocId: bloc.id });
		return texte;
	}

	/**
	 * Valeurs des entrées ADD0…ADDn d'un bloc à nombre d'entrées variable (`itemCount`) ; au-delà
	 * de `TAILLE_LISTE_MAX` entrées, refusé avant de rien évaluer.
	 */
	function morceaux(bloc: BlocLu): Valeur[] {
		const n = Math.max(
			compteDe(bloc.extra, 'itemCount'),
			...Object.keys(bloc.entrees).map((nom) =>
				/^ADD(\d+)$/.exec(nom) ? Number(nom.slice(3)) + 1 : 0
			)
		);
		if (n > TAILLE_LISTE_MAX) {
			throw new Arret(
				bloc.type === 'text_join'
					? { type: 'texte-trop-long', blocId: bloc.id }
					: { type: 'liste-trop-grande', blocId: bloc.id }
			);
		}
		const valeurs: Valeur[] = [];
		for (let k = 0; k < n; k++) valeurs.push(valeurDe(bloc, `ADD${k}`));
		return valeurs;
	}

	function evaluer(bloc: BlocLu): Valeur {
		entrer();
		try {
			// Un pas par bloc évalué, feuilles comprises (revue de la PR 1a)
			compterUnPas();
			switch (bloc.type) {
				case 'math_number': {
					const brut = bloc.champs.NUM;
					const n = typeof brut === 'number' || typeof brut === 'string' ? Number(brut) : NaN;
					// `Number('')` vaut 0 : un champ vide est illisible, pas zéro
					if (Number.isNaN(n) || (typeof brut === 'string' && brut.trim() === '')) {
						throw new ProgrammeIllisible();
					}
					return fini(n, bloc);
				}
				case 'text':
					return texteBorne(bloc, typeof bloc.champs.TEXT === 'string' ? bloc.champs.TEXT : '');
				case 'logic_boolean':
					return bloc.champs.BOOL === 'TRUE';
				case 'variables_get':
					return lireVariable(bloc);
				case 'math_arithmetic': {
					const op = OPERATIONS.find((o) => o === bloc.champs.OP);
					if (!op) throw new ProgrammeIllisible();
					const a = nombreDe(bloc, 'A');
					const b = nombreDe(bloc, 'B');
					if (op === 'ADD') return fini(a + b, bloc);
					if (op === 'MINUS') return fini(a - b, bloc);
					if (op === 'MULTIPLY') return fini(a * b, bloc);
					// 0 puissance −1 = 1 ÷ 0
					if (op === 'POWER' && !(a === 0 && b < 0)) return fini(a ** b, bloc);
					if (b === 0 || op === 'POWER') {
						throw new Arret({ type: 'division-par-zero', blocId: bloc.id });
					}
					return fini(a / b, bloc);
				}
				case 'math_modulo': {
					const a = nombreDe(bloc, 'DIVIDEND');
					const b = Math.abs(nombreDe(bloc, 'DIVISOR'));
					if (b === 0) throw new Arret({ type: 'division-par-zero', blocId: bloc.id });
					// Reste euclidien : jamais négatif (le reste de −7 par 3 est 2)
					return fini(Math.max(0, a - b * Math.floor(a / b)), bloc);
				}
				case 'math_random_int': {
					let a = entierDe(bloc, 'FROM');
					let b = entierDe(bloc, 'TO');
					if (a > b) [a, b] = [b, a];
					return a + Math.min(b - a, Math.floor(alea() * (b - a + 1)));
				}
				case 'logic_compare': {
					const op = bloc.champs.OP;
					const a = valeurDe(bloc, 'A');
					const b = valeurDe(bloc, 'B');
					if (op === 'EQ') return egales(a, b, compterUnPas);
					if (op === 'NEQ') return !egales(a, b, compterUnPas);
					if (typeof a !== 'number') throw erreurDeType(bloc, 'nombre', a);
					if (typeof b !== 'number') throw erreurDeType(bloc, 'nombre', b);
					const egal = egauxCalcul(a, b);
					if (op === 'LT') return a < b && !egal;
					if (op === 'LTE') return a < b || egal;
					if (op === 'GT') return a > b && !egal;
					if (op === 'GTE') return a > b || egal;
					throw new ProgrammeIllisible();
				}
				case 'logic_operation': {
					const op = bloc.champs.OP;
					if (op !== 'AND' && op !== 'OR') throw new ProgrammeIllisible();
					// Évaluation courte : `x ≠ 0 et 1 ÷ x > 2` ne divise pas par 0
					if (op === 'AND') return conditionDe(bloc, 'A') && conditionDe(bloc, 'B');
					return conditionDe(bloc, 'A') || conditionDe(bloc, 'B');
				}
				case 'logic_negate':
					return !conditionDe(bloc, 'BOOL');
				case 'text_join': {
					let texte = '';
					for (const morceau of morceaux(bloc)) {
						texte = texteBorne(bloc, texte + ecrireValeur(morceau, compterUnPas));
					}
					return texte;
				}
				case 'text_length':
				case 'lists_length': {
					const valeur = valeurDe(bloc, 'VALUE');
					if (typeof valeur === 'string' || Array.isArray(valeur)) return valeur.length;
					throw erreurDeType(bloc, bloc.type === 'text_length' ? 'texte' : 'liste', valeur);
				}
				case 'lists_create_with': {
					return morceaux(bloc);
				}
				case 'liste_element': {
					const rang = entierDe(bloc, 'RANG');
					const liste = listeDe(bloc, 'LISTE');
					if (rang < 1 || rang > liste.length) {
						throw new Arret({ type: 'hors-liste', rang, longueur: liste.length, blocId: bloc.id });
					}
					return liste[rang - 1];
				}
				case DEMANDER:
					return demanderNombre(bloc);
				case 'procedures_callreturn': {
					const resultat = appeler(bloc);
					if (resultat === undefined) {
						throw new Arret({
							type: 'fonction-sans-resultat',
							nom: nomAppele(bloc),
							blocId: bloc.id
						});
					}
					return resultat;
				}
			}
			throw new ProgrammeIllisible();
		} finally {
			imbrication--;
		}
	}

	function afficher(valeur: Valeur): void {
		if (sortiesTronquees || sorties.length >= SORTIES_MAX) {
			sortiesTronquees = true;
			return;
		}
		const ligne = ecrireValeur(valeur, compterUnPas);
		if (caracteresAffiches + ligne.length > CARACTERES_SORTIES_MAX) {
			sortiesTronquees = true;
			return;
		}
		caracteresAffiches += ligne.length;
		sorties.push(ligne);
	}

	function deplacer(distance: number): void {
		const radians = (tortue.cap * Math.PI) / 180;
		const de = { x: tortue.x, y: tortue.y };
		const x = arrondir(tortue.x + distance * Math.cos(radians));
		const y = arrondir(tortue.y + distance * Math.sin(radians));
		// Au-delà, Infinity puis NaN fausseraient le tracé ; la tortue reste où elle était
		if (!(Math.hypot(x, y) <= DISTANCE_MAX)) throw new Arret({ type: 'trop-loin' });
		tortue.x = x;
		tortue.y = y;
		if (tortue.styloBaisse && (x !== de.x || y !== de.y)) segments.push({ de, a: { x, y } });
	}

	function tourner(angle: number): void {
		tortue.cap = arrondir((((tortue.cap + angle) % 360) + 360) % 360) % 360;
	}

	function instructionTortue(bloc: BlocLu): void {
		switch (bloc.type) {
			case 'tortue_avancer':
				deplacer(nombreDe(bloc, 'VALEUR'));
				break;
			case 'tortue_reculer':
				deplacer(-nombreDe(bloc, 'VALEUR'));
				break;
			case 'tortue_gauche':
				tourner(nombreDe(bloc, 'ANGLE'));
				break;
			case 'tortue_droite':
				tourner(-nombreDe(bloc, 'ANGLE'));
				break;
			case 'tortue_lever_stylo':
				tortue.styloBaisse = false;
				break;
			case 'tortue_baisser_stylo':
				tortue.styloBaisse = true;
				break;
		}
		etapes.push({ tortue: { ...tortue }, segments: segments.length });
	}

	function repeter(tours: number, corps: BlocLu | undefined): void {
		for (let i = 0; i < tours; i++) {
			// Un tour compte même vide : « répéter 10¹² fois (rien) » s'arrête
			compterUnPas();
			executerPile(corps);
		}
	}

	function toursDe(bloc: BlocLu, valeur: number): number {
		const tours = toursEntiers(valeur);
		if (tours === null) throw new Arret({ type: 'entier-attendu', valeur, blocId: bloc.id });
		return tours;
	}

	function si(bloc: BlocLu): void {
		const sinonSi = Math.max(
			compteDe(bloc.extra, 'elseIfCount'),
			...Object.keys(bloc.entrees).map((nom) => {
				const k = /^(?:IF|DO)(\d+)$/.exec(nom);
				return k ? Number(k[1]) : 0;
			})
		);
		for (let k = 0; k <= sinonSi; k++) {
			if (conditionDe(bloc, `IF${k}`)) {
				executerPile(bloc.entrees[`DO${k}`]);
				return;
			}
		}
		executerPile(bloc.entrees.ELSE);
	}

	function pour(bloc: BlocLu): void {
		const id = idDeVariable(bloc);
		const de = nombreDe(bloc, 'FROM');
		const a = nombreDe(bloc, 'TO');
		const pasDeBoucle = Math.abs(nombreDe(bloc, 'BY'));
		if (pasDeBoucle === 0) throw new Arret({ type: 'pas-nul', blocId: bloc.id });
		const sens = de <= a ? 1 : -1;
		// Marge : de 0 à 1 par 0,1 va jusqu'à 1 malgré les arrondis
		const marge = 1e-9 * Math.max(1, Math.abs(a));
		for (let k = 0; ; k++) {
			// Valeur recalculée à chaque tour, sans cumuler les erreurs d'arrondi
			const i = fini(de + sens * k * pasDeBoucle, bloc);
			if (sens === 1 ? i > a + marge : i < a - marge) break;
			compterUnPas();
			variables.set(id, Number(i.toPrecision(15)));
			executerPile(bloc.entrees.DO);
		}
	}

	function executerPile(bloc: BlocLu | undefined): void {
		entrer();
		try {
			for (let courant = bloc; courant; courant = courant.suivant) {
				if (!courant.actif) continue;
				compterUnPas();
				switch (courant.type) {
					case 'text_print':
						afficher(valeurDe(courant, 'TEXT'));
						break;
					case 'variables_set':
						variables.set(idDeVariable(courant), valeurDe(courant, 'VALUE'));
						break;
					case 'math_change': {
						const avant = lireVariable(courant);
						if (typeof avant !== 'number') throw erreurDeType(courant, 'nombre', avant);
						variables.set(idDeVariable(courant), fini(avant + nombreDe(courant, 'DELTA'), courant));
						break;
					}
					case 'controls_if':
						si(courant);
						break;
					case 'controls_repeat':
						repeter(toursDe(courant, Number(courant.champs.TIMES)), courant.entrees.DO);
						break;
					case 'controls_repeat_ext':
						repeter(toursDe(courant, nombreDe(courant, 'TIMES')), courant.entrees.DO);
						break;
					case 'controls_whileUntil': {
						const jusqua = courant.champs.MODE === 'UNTIL';
						for (;;) {
							// Un tour compte même vide : une boucle sans fin s'arrête
							compterUnPas();
							if (conditionDe(courant, 'BOOL') === jusqua) break;
							executerPile(courant.entrees.DO);
						}
						break;
					}
					case 'controls_for':
						pour(courant);
						break;
					case 'liste_ajouter': {
						const element = valeurDe(courant, 'ELEMENT');
						const liste = listeDe(courant, 'LISTE');
						if (liste.length >= TAILLE_LISTE_MAX) {
							throw new Arret({ type: 'liste-trop-grande', blocId: courant.id });
						}
						liste.push(element);
						break;
					}
					case 'procedures_callnoreturn':
						appeler(courant);
						break;
					case 'procedures_ifreturn':
						siRendre(courant);
						break;
					default:
						if (!INSTRUCTIONS_TORTUE.has(courant.type)) throw new ProgrammeIllisible();
						instructionTortue(courant);
				}
			}
		} finally {
			imbrication--;
		}
	}

	try {
		for (const pile of piles) if (!DEFINITIONS.has(pile.type)) executerPile(pile);
	} catch (erreur) {
		if (erreur instanceof Arret) return rendu(erreur.erreur);
		// ProgrammeIllisible, ou une pile d'appels épuisée par une imbrication extrême
		return rendu({ type: 'programme-illisible' });
	}
	return rendu();
}
