/**
 * Formulaire d'un exercice Blocs (journal `blockly-playground`, PR 2c) : l'état que le prof
 * remplit ↔ le corps envoyé à `/api/blockly-exercises` (schéma `exerciceBlocsSchema` du serveur,
 * qui revérifie tout).
 *
 * Le formulaire garde ce que le prof tape (textes) ; `corpsDepuisFormulaire` le lit et nomme
 * chaque erreur en français, avec le numéro du cas. Sans dépendance à Blockly : les programmes
 * (départ, solution) sont des états sérialisés que les éditeurs tiennent à jour.
 */

import {
	BLOCS_MAX_EXIGENCE,
	configurationSchema,
	NOMS_DES_BLOCS,
	type CasExercice,
	type ConfigurationExercice,
	type ValeurDeDepart
} from './configuration';
import { BLOCS_PAGE_SEULEMENT } from '../programme/interpreteur';
import { ecrireAffichages, ecrireValeur, lireAffichages, lireValeur } from './saisie';

// =============================================================================
// Constantes
// =============================================================================

/** Longueur maximale d'un titre (comme le schéma du serveur). */
export const TITRE_MAX = 200;

const SUFFIXE_COPIE = ' (copie)';

export const NIVEAUX_EXERCICE = ['ecole', 'college', 'lycee'] as const;

export const LIBELLES_NIVEAUX: Readonly<Record<NiveauExercice, string>> = {
	ecole: 'École',
	college: 'Collège',
	lycee: 'Lycée'
};

/**
 * Blocs à interdire, un choix par nom : « répéter … fois » couvre deux types de blocs. `value` :
 * le premier type (clé du menu) ; `types` : tous ceux que le choix interdit.
 */
export const BLOCS_PAR_NOM: readonly { value: string; label: string; types: string[] }[] = (() => {
	const parNom: Record<string, string[]> = {};
	for (const [type, nom] of Object.entries(NOMS_DES_BLOCS)) {
		// Jamais permis dans un exercice : rien à interdire
		if (BLOCS_PAGE_SEULEMENT.has(type)) continue;
		parNom[nom] = [...(parNom[nom] ?? []), type];
	}
	return Object.entries(parNom).map(([label, types]) => ({ value: types[0], label, types }));
})();

// =============================================================================
// Types
// =============================================================================

export type NiveauExercice = (typeof NIVEAUX_EXERCICE)[number];

export interface ValeurSaisie {
	nom: string;
	texte: string;
}

export interface CasSaisi {
	/** Clé stable pour la liste du formulaire (`#each`). */
	cle: number;
	valeurs: ValeurSaisie[];
	cache: boolean;
	/** Mode `affichages` : une ligne attendue par ligne. */
	affichages: string;
}

export interface FormulaireExercice {
	title: string;
	instructions: string;
	level: NiveauExercice;
	is_public: boolean;
	mode: ConfigurationExercice['mode'];
	/** États sérialisés Blockly, tenus à jour par les éditeurs. */
	starter: Record<string, unknown>;
	solution: Record<string, unknown>;
	cas: CasSaisi[];
	boucle: boolean;
	condition: boolean;
	fonction: boolean;
	/** Vide : pas de limite. */
	blocsMax: string;
	blocsInterdits: string[];
}

/** Corps de création ou de modification (miroir de `exerciceBlocsSchema`). */
export interface CorpsExercice {
	title: string;
	instructions: string;
	level: NiveauExercice;
	is_public: boolean;
	starter: Record<string, unknown>;
	solution: Record<string, unknown>;
	configuration: ConfigurationExercice;
}

export type LectureFormulaire =
	{ ok: true; corps: CorpsExercice } | { ok: false; erreurs: string[] };

// =============================================================================
// Fonctions
// =============================================================================

export function casVide(cle: number): CasSaisi {
	return { cle, valeurs: [{ nom: '', texte: '' }], cache: false, affichages: '' };
}

export function formulaireVide(): FormulaireExercice {
	return {
		title: '',
		instructions: '',
		level: 'college',
		is_public: false,
		mode: 'solution',
		starter: {},
		solution: {},
		cas: [casVide(1)],
		boucle: false,
		condition: false,
		fonction: false,
		blocsMax: '',
		blocsInterdits: []
	};
}

/** Remplit le formulaire depuis un exercice lu par son auteur (modifier, copier). */
export function formulaireDepuisExercice(
	exercice: CorpsExercice,
	options: { copie?: boolean } = {}
): FormulaireExercice {
	const { configuration } = exercice;
	return {
		title: options.copie
			? `${exercice.title.slice(0, TITRE_MAX - SUFFIXE_COPIE.length)}${SUFFIXE_COPIE}`
			: exercice.title,
		instructions: exercice.instructions,
		level: exercice.level,
		is_public: options.copie ? false : exercice.is_public,
		mode: configuration.mode,
		starter: exercice.starter,
		solution: exercice.solution,
		cas: configuration.cas.map((cas, i) => ({
			cle: i + 1,
			valeurs: Object.entries(cas.valeurs).map(([nom, valeur]) => ({
				nom,
				texte: ecrireValeur(valeur)
			})),
			cache: cas.cache,
			affichages: ecrireAffichages(cas.affichages ?? [])
		})),
		boucle: configuration.exigences.boucle,
		condition: configuration.exigences.condition,
		fonction: configuration.exigences.fonction === true,
		blocsMax:
			configuration.exigences.blocsMax === null ? '' : String(configuration.exigences.blocsMax),
		blocsInterdits: [...configuration.exigences.blocsInterdits]
	};
}

function lireCas(
	cas: CasSaisi,
	rang: number,
	mode: FormulaireExercice['mode'],
	erreurs: string[]
): CasExercice {
	const valeurs: Record<string, ValeurDeDepart> = {};
	const vus = new Set<string>();
	for (const { nom: nomBrut, texte } of cas.valeurs) {
		const nom = nomBrut.trim();
		if (nom === '' && texte.trim() === '') continue;
		if (nom === '') {
			erreurs.push(`Cas ${rang} : donne un nom à la variable qui vaut « ${texte.trim()} ».`);
			continue;
		}
		if (vus.has(nom)) {
			erreurs.push(`Cas ${rang} : la variable ${nom} est donnée deux fois.`);
			continue;
		}
		vus.add(nom);
		const lu = lireValeur(texte);
		if (!lu.ok) {
			erreurs.push(`Cas ${rang}, ${nom} : ${lu.message}`);
			continue;
		}
		valeurs[nom] = lu.valeur;
	}
	const lu: CasExercice = { valeurs, cache: cas.cache };
	if (mode === 'affichages') lu.affichages = lireAffichages(cas.affichages);
	return lu;
}

/** Lit le formulaire : le corps à envoyer, ou les erreurs à montrer au prof. */
export function corpsDepuisFormulaire(f: FormulaireExercice): LectureFormulaire {
	const erreurs: string[] = [];
	const title = f.title.trim();
	if (title === '') erreurs.push('Donne un titre.');

	const cas = f.cas.map((c, i) => lireCas(c, i + 1, f.mode, erreurs));

	let blocsMax: number | null = null;
	const max = f.blocsMax.trim();
	if (max !== '') {
		const nombre = /^\d+$/.test(max) ? Number(max) : NaN;
		if (nombre >= 1 && nombre <= BLOCS_MAX_EXIGENCE) blocsMax = nombre;
		else {
			erreurs.push(
				`Nombre de blocs au plus : écris un nombre entier entre 1 et ${BLOCS_MAX_EXIGENCE} (ou laisse vide).`
			);
		}
	}

	if (erreurs.length > 0) return { ok: false, erreurs };

	const configuration = configurationSchema.safeParse({
		mode: f.mode,
		cas,
		exigences: {
			boucle: f.boucle,
			condition: f.condition,
			fonction: f.fonction,
			blocsMax,
			blocsInterdits: f.blocsInterdits
		}
	});
	if (!configuration.success) {
		// Chaque message dit où il porte (« Cas 2 : … ») : ceux de Zod seuls ne le disent pas
		const messages = configuration.error.issues.map((issue) => {
			const [champ, rang] = issue.path;
			return champ === 'cas' && typeof rang === 'number'
				? `Cas ${rang + 1} : ${issue.message}`
				: issue.message;
		});
		return { ok: false, erreurs: [...new Set(messages)] };
	}

	return {
		ok: true,
		corps: {
			title,
			instructions: f.instructions,
			level: f.level,
			is_public: f.is_public,
			starter: f.starter,
			solution: f.solution,
			configuration: configuration.data
		}
	};
}
