/**
 * Vérification d'un exercice Blocs (journal `blockly-playground`, § 6) : le programme de l'élève
 * est rejoué par l'interpréteur de la page « Blocs » (ADR 0039), jamais évalué.
 *
 * Ordre, comme les exercices Python : (1) le programme se lit ; (2) les blocs figés du programme
 * de départ sont intacts ; (3) les exigences de structure ; (4) chaque cas. Un cas caché ne rend
 * que son verdict et le message d'une erreur, jamais ses valeurs ni ses attendus.
 *
 * Sans dépendance à Blockly : s'exécute sous Node (le serveur vérifie, Q3).
 */

import { createRandomSource } from '#lib/utils/random';

import { estObjet } from '../lecture';
import { egauxCalcul } from '../calcul/interpreteur';
import {
	executerProgramme,
	messageErreurProgramme,
	type ResultatProgramme
} from '../programme/interpreteur';
import { memesTraces } from '../tortue/segments';
import {
	nomDuBloc,
	type CasExercice,
	type ConfigurationExercice,
	type ExigencesExercice
} from './configuration';

// =============================================================================
// Types
// =============================================================================

export interface VerdictCas {
	reussi: boolean;
	cache: boolean;
	/** Cas visible : les valeurs de départ. */
	valeurs?: CasExercice['valeurs'];
	/** Cas visible : ce que la console doit afficher (solution ou lignes du prof). */
	attendu?: string[];
	/** Cas visible : ce que le programme de l'élève a affiché. */
	obtenu?: string[];
	/** Le dessin de l'élève n'est pas celui de la solution. */
	dessinDifferent?: boolean;
	/** Erreur du programme de l'élève pendant ce cas. */
	message?: string;
	/** Cas visible : bloc fautif, à surligner. */
	blocId?: string;
}

export type VerdictExercice =
	| { reussi: false; etape: 'programme'; message: string }
	| { reussi: false; etape: 'figes'; message: string }
	| { reussi: false; etape: 'exigences'; messages: string[] }
	| { reussi: boolean; etape: 'cas'; cas: VerdictCas[] };

export interface ExerciceAVerifier {
	configuration: ConfigurationExercice;
	/** État sérialisé du programme de départ (blocs figés compris). */
	depart: unknown;
	/** État sérialisé de la solution du prof. */
	solution: unknown;
}

/** Bloc brut d'un état sérialisé, avec sa place : sous quel bloc, dans quelle entrée. */
interface BlocPlace {
	brut: Record<string, unknown>;
	/** Identifiant du bloc parent ('' en haut de l'espace de travail). */
	parent: string;
	/** Entrée du parent (`DO`, `VALUE`…), `next` pour le bloc suivant, '' en haut. */
	place: string;
	/** Ni lui ni un bloc qui le contient n'est désactivé (Blockly grise aussi ce qu'il contient). */
	actif: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

const BOUCLES: ReadonlySet<string> = new Set([
	'controls_repeat',
	'controls_repeat_ext',
	'controls_whileUntil',
	'controls_for'
]);

const CONDITIONS: ReadonlySet<string> = new Set(['controls_if']);

/** Erreurs qui disent que le programme ne peut pas être lancé du tout, quel que soit le cas. */
const ERREURS_DE_PROGRAMME: ReadonlySet<string> = new Set([
	'vide',
	'programme-illisible',
	'bloc-inconnu',
	'trop-de-variables'
]);

export const MESSAGE_FIGES =
	'Tu as modifié des blocs donnés par l’exercice (ils sont fixes) : utilise « Recommencer » pour les retrouver.';

// =============================================================================
// Fonctions — parcours de l'état
// =============================================================================

/**
 * Tous les blocs posés (pas les ombres : valeurs par défaut des entrées), avec leur place. Les
 * suivants sont lus en boucle ; à n'appeler que sur un état que l'interpréteur a pu lire
 * (imbrication bornée par la lecture).
 */
function blocsPlaces(etat: unknown): BlocPlace[] {
	const rendus: BlocPlace[] = [];
	if (!estObjet(etat) || !estObjet(etat.blocks) || !Array.isArray(etat.blocks.blocks)) {
		return rendus;
	}

	const parcourir = (
		premier: unknown,
		parent: string,
		place: string,
		conteneurActif: boolean
	): void => {
		let courant = premier;
		let parentCourant = parent;
		let placeCourante = place;
		while (estObjet(courant)) {
			const id = typeof courant.id === 'string' ? courant.id : '';
			const actif = conteneurActif && estActif(courant);
			rendus.push({ brut: courant, parent: parentCourant, place: placeCourante, actif });
			if (estObjet(courant.inputs)) {
				for (const [nom, entree] of Object.entries(courant.inputs)) {
					if (estObjet(entree)) parcourir(entree.block, id, nom, actif);
				}
			}
			courant = estObjet(courant.next) ? courant.next.block : undefined;
			parentCourant = id;
			placeCourante = 'next';
		}
	};

	for (const pile of etat.blocks.blocks) parcourir(pile, '', '', true);
	return rendus;
}

function estActif(brut: Record<string, unknown>): boolean {
	return !(
		brut.enabled === false ||
		(Array.isArray(brut.disabledReasons) && brut.disabledReasons.length > 0)
	);
}

/** Bloc figé par le prof : l'élève ne peut pas le supprimer (le formulaire fige les trois drapeaux). */
function estFige(brut: Record<string, unknown>): boolean {
	return brut.deletable === false;
}

/** Égalité profonde de deux valeurs JSON (champs d'un bloc). */
function memesJson(a: unknown, b: unknown): boolean {
	if (a === b) return true;
	if (Array.isArray(a) && Array.isArray(b)) {
		return a.length === b.length && a.every((x, i) => memesJson(x, b[i]));
	}
	if (estObjet(a) && estObjet(b)) {
		const cles = Object.keys(a);
		return (
			cles.length === Object.keys(b).length &&
			cles.every((cle) => Object.hasOwn(b, cle) && memesJson(a[cle], b[cle]))
		);
	}
	return false;
}

// =============================================================================
// Fonctions — étapes
// =============================================================================

/**
 * Les blocs figés du départ sont-ils intacts dans le programme ? Même identifiant, même type,
 * mêmes champs, même place (sous le même bloc, dans la même entrée). Ce qui est posé dans leurs
 * entrées libres reste à l'élève.
 */
export function figesIntacts(depart: unknown, programme: unknown): boolean {
	const figes = blocsPlaces(depart).filter((b) => estFige(b.brut));
	if (figes.length === 0) return true;
	const parId = new Map<string, BlocPlace>();
	for (const bloc of blocsPlaces(programme)) {
		if (typeof bloc.brut.id === 'string') parId.set(bloc.brut.id, bloc);
	}
	return figes.every(({ brut, parent, place }) => {
		const trouve = typeof brut.id === 'string' ? parId.get(brut.id) : undefined;
		return (
			trouve !== undefined &&
			trouve.brut.type === brut.type &&
			trouve.parent === parent &&
			trouve.place === place &&
			memesJson(trouve.brut.fields ?? {}, brut.fields ?? {}) &&
			trouve.actif
		);
	});
}

/** Nombre de blocs posés et actifs (les ombres ne comptent pas). */
export function nombreDeBlocs(programme: unknown): number {
	return blocsPlaces(programme).filter((b) => b.actif).length;
}

/** Messages des exigences non tenues, dans l'ordre du formulaire ; vide si tout est tenu. */
export function exigencesManquantes(exigences: ExigencesExercice, programme: unknown): string[] {
	const actifs = blocsPlaces(programme)
		.filter((b) => b.actif)
		.map((b) => String(b.brut.type));
	const messages: string[] = [];
	if (exigences.boucle && !actifs.some((type) => BOUCLES.has(type))) {
		messages.push('Ton programme doit utiliser une boucle (« répéter » ou « pour »).');
	}
	if (exigences.condition && !actifs.some((type) => CONDITIONS.has(type))) {
		messages.push('Ton programme doit utiliser une condition (« si »).');
	}
	if (exigences.blocsMax !== null && actifs.length > exigences.blocsMax) {
		messages.push(
			`Ton programme utilise ${actifs.length} blocs ; il en faut au plus ${exigences.blocsMax}.`
		);
	}
	for (const interdit of exigences.blocsInterdits) {
		if (actifs.includes(interdit)) {
			messages.push(`Le bloc « ${nomDuBloc(interdit)} » est interdit dans cet exercice.`);
		}
	}
	return messages;
}

/** Ligne de console prête à comparer : espaces de fin retirés. */
function ligne(texte: string): string {
	return texte.trimEnd();
}

/** Nombre écrit à la française ou à l'anglaise (`4`, `4,0`, `4.0`, `-2`), sinon null. */
function nombreDe(texte: string): number | null {
	const brut = texte.trim().replace('−', '-').replace(',', '.');
	if (!/^-?\d+(?:\.\d+)?$/.test(brut)) return null;
	return Number(brut);
}

/** Lignes sans les lignes vides de la fin (le prof finit souvent par un retour à la ligne). */
function lignesUtiles(lignes: readonly string[]): string[] {
	const rendues = lignes.map(ligne);
	while (rendues.length > 0 && rendues[rendues.length - 1] === '') rendues.pop();
	return rendues;
}

/**
 * Deux consoles disent-elles la même chose ? Ligne à ligne : espaces de fin ignorés, deux nombres
 * égaux (`4` et `4,0`) égaux, le reste exact (majuscules comprises).
 */
export function memesAffichages(attendu: readonly string[], obtenu: readonly string[]): boolean {
	const a = lignesUtiles(attendu);
	const b = lignesUtiles(obtenu);
	if (a.length !== b.length) return false;
	return a.every((x, i) => {
		if (x === b[i]) return true;
		const nx = nombreDe(x);
		const ny = nombreDe(b[i]);
		return nx !== null && ny !== null && egauxCalcul(nx, ny);
	});
}

/**
 * Lance un programme pour un cas : valeurs de départ et hasard du cas. Le hasard est le même pour
 * la solution et pour l'élève (même graine par cas) : un programme qui tire au hasard se compare.
 */
function lancer(programme: unknown, cas: CasExercice, rang: number): ResultatProgramme {
	// Une graine par cas (son rang) : les cas sont indépendants, chaque programme repart du début
	// de la suite de son cas
	return executerProgramme(programme, {
		valeursDeDepart: cas.valeurs,
		alea: createRandomSource(rang)
	});
}

/** Verdict d'un cas, sans rien de caché. */
function verdictDuCas(
	configuration: ConfigurationExercice,
	solution: unknown,
	cas: CasExercice,
	rang: number,
	eleve: ResultatProgramme
): VerdictCas {
	const visible: Omit<VerdictCas, 'reussi' | 'cache'> = cas.cache
		? {}
		: { valeurs: cas.valeurs, obtenu: eleve.sorties };

	if (!eleve.ok) {
		const blocId = 'blocId' in eleve.erreur ? eleve.erreur.blocId : undefined;
		return {
			reussi: false,
			cache: cas.cache,
			...visible,
			message: messageErreurProgramme(eleve.erreur),
			...(cas.cache || blocId === undefined ? {} : { blocId })
		};
	}

	if (configuration.mode === 'affichages') {
		const attendu = cas.affichages ?? [];
		return {
			reussi: memesAffichages(attendu, eleve.sorties),
			cache: cas.cache,
			...visible,
			...(cas.cache ? {} : { attendu })
		};
	}

	const reference = lancer(solution, cas, rang);
	// Une solution en erreur est refusée à l'enregistrement (`problemesDeLaSolution`) : jamais réussi
	if (!reference.ok) return { reussi: false, cache: cas.cache, ...visible };
	const memesSorties = memesAffichages(reference.sorties, eleve.sorties);
	const memeDessin =
		!(reference.utiliseTortue || eleve.utiliseTortue) ||
		memesTraces(reference.segments, eleve.segments);
	return {
		reussi: memesSorties && memeDessin,
		cache: cas.cache,
		...visible,
		...(cas.cache ? {} : { attendu: reference.sorties }),
		...(memeDessin ? {} : { dessinDifferent: true })
	};
}

/**
 * Vérifie le programme de l'élève. Ne lève jamais : un programme illisible ou en erreur rend un
 * verdict qui le dit.
 */
export function verifierExercice(exercice: ExerciceAVerifier, programme: unknown): VerdictExercice {
	const { configuration, depart, solution } = exercice;

	// (1) Le programme se lit et se lance (premier cas)
	const premier = lancer(programme, configuration.cas[0], 0);
	if (!premier.ok && ERREURS_DE_PROGRAMME.has(premier.erreur.type)) {
		return { reussi: false, etape: 'programme', message: messageErreurProgramme(premier.erreur) };
	}

	// (2) Les blocs figés sont intacts
	if (!figesIntacts(depart, programme)) {
		return { reussi: false, etape: 'figes', message: MESSAGE_FIGES };
	}

	// (3) Les exigences
	const manquantes = exigencesManquantes(configuration.exigences, programme);
	if (manquantes.length > 0) return { reussi: false, etape: 'exigences', messages: manquantes };

	// (4) Les cas
	const cas = configuration.cas.map((c, rang) =>
		verdictDuCas(
			configuration,
			solution,
			c,
			rang,
			rang === 0 ? premier : lancer(programme, c, rang)
		)
	);
	return { reussi: cas.every((c) => c.reussi), etape: 'cas', cas };
}

/**
 * Ce qui empêche d'enregistrer l'exercice : la solution doit garder les blocs figés, tenir les
 * exigences et réussir chaque cas ; en mode `solution`, elle doit afficher ou dessiner quelque
 * chose (sinon tout programme qui ne fait rien réussirait). Vide si tout va bien.
 */
export function problemesDeLaSolution(exercice: ExerciceAVerifier): string[] {
	const { configuration, depart, solution } = exercice;
	const problemes: string[] = [];
	if (!figesIntacts(depart, solution)) {
		problemes.push('La solution doit garder les blocs figés du programme de départ.');
	}
	for (const manquante of exigencesManquantes(configuration.exigences, solution)) {
		problemes.push(`Solution : ${manquante}`);
	}
	configuration.cas.forEach((cas, rang) => {
		const numero = `Cas ${rang + 1}`;
		const resultat = lancer(solution, cas, rang);
		if (!resultat.ok) {
			problemes.push(
				`${numero} : la solution s’arrête sur une erreur (${messageErreurProgramme(resultat.erreur)})`
			);
			return;
		}
		if (configuration.mode === 'affichages') {
			if (!memesAffichages(cas.affichages ?? [], resultat.sorties)) {
				problemes.push(`${numero} : la solution n’affiche pas les lignes attendues.`);
			}
		} else if (resultat.sorties.length === 0 && resultat.segments.length === 0) {
			problemes.push(`${numero} : la solution n’affiche rien et ne dessine rien.`);
		}
	});
	return problemes;
}
