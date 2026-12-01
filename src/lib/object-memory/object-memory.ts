/**
 * La mémoire des objets (ADR 0048 et 0049) : les objets d'un outil, ce qui les
 * relie (qui cite qui) et leur état — prêt, en attente, en erreur.
 *
 * TypeScript pur, sans écran : ni Svelte, ni carte, ni tracé. Chaque outil
 * (l'Atelier aujourd'hui ; `pnpm math` et la calculatrice ensuite) crée SA mémoire
 * et lui donne son rangement (`ObjectStore`) — l'Atelier y met son tableau
 * réactif, la mémoire y écrit sans savoir qu'il l'est.
 *
 * ⚠️ En chantier (`registre-reference`, étape A) : sorti de la classe `Atelier`
 * à comportement identique. Ici depuis A1 : les liens, la construction d'un objet
 * (`build`) et le recalcul des états (`recomputeAll`). Depuis A2 : créer, modifier,
 * renommer, supprimer, régler une suite. La grille (A3), photo et restauration (A4),
 * l'affichage (A5) sont encore dans `atelier.svelte.ts`. Les calculateurs voisins (`engine.ts`,
 * `construction.ts`, `measures.ts`, `reciprocal.ts`) reçoivent encore l'`Atelier`
 * (`#host`) : ils recevront la mémoire en A6.
 */

import {
	MAX_FIGURE_OBJECTS,
	MAX_LISTS,
	isFigureObject,
	isFunction,
	isList,
	isSequence,
	isValue
} from '#lib/atelier/types.ts';
import type {
	AtelierObject,
	ListObject,
	MissingReference,
	ObjectKind,
	ObjectStatus,
	SequenceObject,
	Slider,
	ValueObject
} from '#lib/atelier/types.ts';
import { COORDINATE_LIMIT } from '#lib/grapheur/types.ts';
import type { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { constantOf } from '#lib/atelier/constant.ts';
import {
	derivativeOf,
	displayName,
	hasObjectNameShape,
	indexedNameClash,
	nameRejectionMessage,
	nextClashFreeName,
	reciprocalName,
	reciprocalOf,
	validateName
} from '#lib/atelier/names.ts';
import { z } from 'zod';
import { renameInObject } from '#lib/atelier/rename.ts';
import { entriesOf } from '#lib/atelier/grid.ts';
import { isFormula } from '#lib/atelier/formula.ts';
import {
	citedReciprocalInterval,
	citesReciprocal,
	reciprocalOfFunction
} from '#lib/atelier/reciprocal.ts';
import type { Provenance } from '#lib/atelier/parse.ts';
import {
	astOf as astOfDefinition,
	bareNamesOf,
	parseDefinition,
	pointCoordinatesOf,
	readingMode,
	readNumber,
	referencesOf
} from '#lib/atelier/parse.ts';
import { expressionOf, graphLatexOf, substitutedAstOf, termsOf } from '#lib/atelier/engine.ts';
import { isUnit } from '#lib/mathAST/guards.ts';
import { findNodes } from '#lib/mathAST/transforms.ts';
import { INTERNAL_LETTER, letterRejection } from '#lib/atelier/letter.ts';
import { perfSwitches } from '#lib/atelier/perf-switches.ts';
import {
	checkInterval,
	checkPieces,
	piecesNamesOf,
	citedIntervals,
	intervalNamesOf,
	outsideIntervalRefusal,
	ONLY_FUNCTIONS,
	readInterval,
	renamedInInterval,
	type CheckedInterval,
	type IntervalValues
} from '#lib/atelier/interval.ts';
import { piecesOf, PIECEWISE_ONLY_FUNCTIONS, SEQUENCE_PIECES } from '#lib/atelier/piecewise.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';
import { getVariables } from '#lib/mathAST/eval/substitute.ts';
import { listCitedMessage } from '#lib/atelier/list-cited.ts';
import { figureCitedMessage, figureFullMessage } from '#lib/atelier/geometry.ts';
import { partsOf, specOf, type ConstructionSpec } from '#lib/atelier/construction-spec.ts';
import type { MathNode } from '#lib/mathAST/types.ts';
import { quantityProblem } from '#lib/mathAST/cli/quantities.ts';
import {
	citesMeasure,
	hasBareAngle,
	hasMeasureCall,
	measureCallNames,
	measuredAst,
	measuredText,
	withoutMeasureCalls,
	withoutMeasures,
	type MeasuredText
} from '#lib/atelier/measures.ts';
import { bareLineShortcut, readConstruction } from '#lib/atelier/construction-read.ts';
import {
	constructionOf,
	isConstruction,
	kindsOf,
	type ConstructionMemo
} from '#lib/atelier/construction.ts';

/** Bornes d'un curseur neuf — décision D3, reprises du grapheur. */
export const DEFAULT_SLIDER = { min: -10, max: 10, step: 0.1 } as const;

/**
 * Le curseur élargi pour contenir la valeur tapée (§4 L1) : `a = 25` sur un
 * curseur [−10 ; 10] le porte à [−10 ; 25] plutôt que de coller le pouce au bord.
 */
export function widenedSlider(slider: Slider, value: number | null): Slider {
	if (value === null) return { ...slider };
	// ⚠️ Jamais au-delà de ±1e9 (revue du lot 4) : `a = 1e300` donnait un curseur
	// dont le cran valait l'infini, et le pouce écrivait « NaN » dans `a`
	const limited = Math.max(-COORDINATE_LIMIT, Math.min(COORDINATE_LIMIT, value));
	return { ...slider, min: Math.min(slider.min, limited), max: Math.max(slider.max, limited) };
}

const CIRCULAR = 'Définition circulaire : cet objet finit par se définir lui-même.';

/** Une unité d'angle écrite dans une définition : `[°]`, `[rad]`, `°`, `\degree`, `^{\circ}`. */
const WRITTEN_ANGLE =
	/\[(?:°|rad)\]|\\unit\s*\{(?:°|rad)\}|°(?![CF])|\\degree(?![A-Za-z])|\^\s*\{?\s*\\circ/;

/** Un angle est une grandeur (° ou rad) : une fonction ne s'en sert pas encore. */
const ANGLE_IN_FUNCTION =
	'Une mesure d’angle est une grandeur (en ° ou en rad) : une fonction ne s’en sert pas. Utilise son cosinus ou son sinus, ou une valeur sans unité.';

/**
 * Une FONCTION ou une SUITE citée comme un nombre (`f(x) = a x` avec
 * `a(x) = x^2`, V58) : le moteur ne sait pas ce que vaut `a` seul, et
 * `.dériver f` répondait `a`. La suggestion suit la variable de l'objet qui
 * cite (`a(t)`, `a(n)`) ; une valeur n'en a pas.
 */
function functionAsNumberMessage(cited: AtelierObject, user: AtelierObject): string {
	const what = cited.kind === 'sequence' ? 'suite' : 'fonction';
	const variable = isFunction(user) ? (user.letter ?? 'x') : isSequence(user) ? 'n' : null;
	// Une suite dans une fonction ou une valeur : ses termes, pas u(x)
	const asTerm = cited.kind === 'sequence' && !isSequence(user);
	const hint = asTerm
		? `Écris un de ses termes, comme ${cited.name}(2)`
		: variable === null
			? `Écris une de ses valeurs, comme ${cited.name}(2)`
			: `Écris ${cited.name}(${variable})`;
	return `« ${cited.name} » est une ${what} : « ${user.name} » ne peut pas s'en servir comme d'un nombre. ${hint}, ou donne un autre nom à la lettre.`;
}

/** Une unité écrite dans une définition : `5[km]`, `\unit{km}`, celle que montre le champ. */
const UNIT_WRITTEN = /\[|\\unit\{|\\operatorname\{\\mathrm\{/;

const brokenMessage = (culprits: readonly string[]) =>
	culprits.length === 1
		? `Dépend de « ${culprits[0]} », qui est en erreur.`
		: `Dépend de ${culprits.map((n) => `« ${n} »`).join(', ')}, en erreur.`;

/**
 * Au-delà de ce nombre de manquants, le message compte au lieu d'énumérer.
 *
 * « En attente de b, o, j, u, r, t, l, m, d » est illisible — et c'est ce que
 * produit un collage raté (§2.5 N7). Le détail reste porté par `missing`, que
 * l'interface montre au survol.
 */
const MAX_LISTED_MISSING = 3;

/**
 * « En attente de … » — une aide, jamais un reproche (décision D9).
 *
 * ⚠️ Le mot « inconnu » est écarté à dessein : en maths, une inconnue est ce
 * qu'on cherche dans une équation. L'employer ici pour un nom non défini serait
 * un faux ami, dans un outil qui s'adresse justement à des élèves.
 */
const pendingMessage = (missing: readonly MissingReference[]) => {
	if (missing.length === 1) {
		return `En attente de « ${missing[0].name} », qui n'est pas encore défini.`;
	}
	if (missing.length <= MAX_LISTED_MISSING) {
		const names = missing.map((m) => `« ${m.name} »`).join(', ');
		return `En attente de ${names}, qui ne sont pas encore définis.`;
	}
	return `En attente de ${missing.length} noms qui ne sont pas encore définis.`;
};

/**
 * La définition lue par `outsideIntervalRefusal` (des appels `f(3)` en texte) :
 * venue d'un champ MathLive, ses `\left(` `\right)` redeviennent des parenthèses.
 */
function callsAsText(object: AtelierObject): string {
	if (readingMode(object.provenance ?? 'url') !== 'latex') return object.definition;
	return object.definition.replace(/\\left\(/g, '(').replace(/\\right\)/g, ')');
}

// =============================================================================
// Ce que rend un geste
// =============================================================================

/** Un refus, avec son message déjà en français — l'UI l'affiche tel quel. */
export interface Refused {
	readonly ok: false;
	readonly message: string;
}

export interface Created {
	readonly ok: true;
	readonly object: AtelierObject;
	/** La dérivée existait déjà : rien n'a été créé (phase 0 `/grapheur` §2 L1). */
	readonly existed?: boolean;
}

export interface Renamed {
	readonly ok: true;
	/** Les autres objets dont la définition a été réécrite (§2.2 N1). */
	readonly updated: readonly string[];
}

export interface Removed {
	readonly ok: true;
	/** Les objets qui dépendaient du supprimé et passent en erreur (§2.4 L1). */
	readonly broken: readonly string[];
}

/**
 * Le reçu d'une suppression en cascade : ce qui est parti, et de quoi
 * l'annuler (`undoRemoval`). Opaque pour l'appelant, qui le rend tel quel.
 */
export interface RemovedWithDependents {
	readonly ok: true;
	/** L'objet puis ses dépendants, dans l'ordre des cartes. */
	readonly removed: readonly string[];
}

export interface Updated {
	readonly ok: true;
	readonly object: AtelierObject;
	/** Les objets recalculés en cascade (§2.3 N1). */
	readonly recomputed: readonly string[];
}

/** Ce qu'il faut pour créer un objet. Sans `name`, la mémoire en propose un. */
export interface CreateInput {
	readonly kind: ObjectKind;
	readonly definition?: string;
	readonly name?: string;
	/**
	 * Pour une fonction : la lettre de l'élève (`f(t) = …`), affichage seulement.
	 * ⚠️ `definition` est déjà en x (voir `letter.ts`).
	 */
	readonly letter?: string;
	/**
	 * Pour une fonction : l'ensemble écrit après « sur » (`interval.ts`), jugé à
	 * la création — illisible, vide ou hors du domaine, la création est refusée.
	 */
	readonly interval?: string;
	/** Pour une carte `f⁻¹` : l'intervalle tapé dans `.réciproque f sur I` (relecture). */
	readonly reciprocalOn?: string;
	/** Pour une suite : mode, rang et premier terme déjà connus (relecture, Calcul). */
	readonly sequence?: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>;
	/**
	 * Pour une liste : la colonne voulue (relecture, fusion, colonne nommée). Prise,
	 * ou absente : la première colonne libre.
	 */
	readonly column?: number;
}

/** Plus grand rang de départ accepté : au-delà, rien ne s'afficherait. */
const MAX_FIRST_INDEX = 1000;

/** Ce qu'un réglage de suite peut changer (S1, U1). */
const sequencePatchSchema = z
	.object({
		mode: z.enum(['explicit', 'recurrence']),
		firstIndex: z.number().int().min(0).max(MAX_FIRST_INDEX),
		firstTerm: z
			.string()
			.trim()
			.max(20)
			.refine((t) => readNumber(t) !== null || hasObjectNameShape(t))
	})
	.partial()
	.strict();

/** Les réglages d'une suite relus, validés ; un champ illisible garde sa valeur. */
function sequenceSettings(
	input: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>,
	built: SequenceObject
): Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'> {
	const read = sequencePatchSchema.safeParse(input);
	const data = read.success ? read.data : {};
	return {
		mode: data.mode ?? built.mode,
		firstIndex: data.firstIndex ?? built.firstIndex,
		firstTerm: data.firstTerm ?? built.firstTerm
	};
}

const GRID_FULL = 'La grille est pleine : vide une colonne pour créer une liste.';

/**
 * Le rangement que l'outil prête à sa mémoire : la liste des objets, dans leur
 * ordre de création, et le compteur de modifications. La mémoire lit et écrit
 * par là, et seulement par là.
 */
export interface ObjectStore {
	items: AtelierObject[];
	revision: number;
}

/**
 * Ce que la mémoire demande à l'outil qui la porte, ou lui dit.
 *
 * `renamed` et `removed` restent : l'outil range des choses par nom (les
 * diagrammes de l'Atelier) que la mémoire ne connaît pas. Le reste est
 * transitoire, le temps que la grille (A3) et l'affichage (A5) soient rangés.
 */
export interface ObjectMemoryOwner {
	/** Un objet a changé de nom — dit AVANT le recalcul des états. */
	renamed(from: string, to: string): void;
	/** Ces objets sont partis — dit AVANT le recalcul des états. */
	removed(names: readonly string[]): void;
	/** Les états sont posés : ce que l'outil recalcule ensuite (la grille de l'Atelier, jusqu'à A3). */
	afterStatuses(): void;
	/** La colonne d'une liste neuve : la voulue si elle est libre, sinon la première libre (jusqu'à A3). */
	columnFor(wanted: number | undefined): number | undefined;
	/** La définition ou les réglages de l'objet rangé là ont changé : l'outil y accorde son affichage (jusqu'à A5). */
	definitionChanged(index: number): void;
}

export class ObjectMemory {
	readonly #store: ObjectStore;
	/** L'outil qui porte cette mémoire, pour les calculateurs qui le lisent encore (jusqu'à A6). */
	readonly #host: Atelier;
	readonly #owner: ObjectMemoryOwner;

	/**
	 * Une relecture est en cours (Annuler, chargement) : un ensemble à paramètre
	 * déjà accepté passe tel quel. Posé par l'outil, jusqu'à ce que la restauration
	 * soit ici (A4).
	 */
	restoring = false;

	constructor(store: ObjectStore, host: Atelier, owner: ObjectMemoryOwner) {
		this.#store = store;
		this.#host = host;
		this.#owner = owner;
	}

	/** Les objets, dans leur ordre de création. */
	private get items(): AtelierObject[] {
		return this.#store.items;
	}

	private set items(value: AtelierObject[]) {
		this.#store.items = value;
	}

	/** Le compteur de modifications de l'outil : un recalcul = une modification. */
	private get revision(): number {
		return this.#store.revision;
	}

	private set revision(value: number) {
		this.#store.revision = value;
	}

	get objects(): readonly AtelierObject[] {
		return this.items;
	}

	/**
	 * Les noms portés par une FONCTION ou une SUITE.
	 *
	 * ⚠️ Le parseur en a besoin pour lire `k'` : sans déclaration, `mathAST`
	 * n'accepte l'apostrophe que sur `f g h u v w`. Et on ne lui donne que les
	 * noms réels — tout déclarer casserait la lecture de `zzz(x)`.
	 */
	get functionNames(): readonly string[] {
		// `f^-1` n'est pas un nom que le parseur sait lire : la carte `f⁻¹` ne se
		// cite pas (lot 3 de la réciproque)
		return this.items
			.filter((o) => (o.kind === 'function' || o.kind === 'sequence') && !reciprocalOf(o.name))
			.map((o) => o.name);
	}

	/** Les noms pris, tous types confondus (décision D1). */
	get names(): readonly string[] {
		return this.items.map((o) => o.name);
	}

	get(name: string): AtelierObject | undefined {
		return this.items.find((o) => o.name === name);
	}

	/** Les objets dont la ligne est fautive, posés par `recomputeAll` (V58). */
	#miswritten: ReadonlySet<string> = new Set();

	/**
	 * L'objet est-il en erreur à cause de SA ligne — illisible, circulaire, ou
	 * une fonction citée comme un nombre (V58) ? Faux pour un objet qui suit
	 * un autre objet en erreur, ou que l'atelier ne sait pas encore traiter :
	 * ce n'est pas sa définition qu'il faut corriger.
	 */
	isMiswritten(name: string): boolean {
		return this.#miswritten.has(name);
	}

	/**
	 * Les valeurs des noms cités par les bornes d'un ensemble (`[k;5]`, chantier
	 * fonctions-morceaux) : `undefined` sans nom ; `'waiting'` quand une valeur
	 * manque ou ne se calcule pas encore (la fonction l'attend, `#readRefsOf`).
	 * Un nom qui n'est pas une valeur (une fonction, un point) ne vaut rien : la
	 * table rendue est vide, et l'ensemble reste illisible.
	 */
	intervalValues(written: string, letter: string): IntervalValues | 'waiting' | undefined {
		return this.valuesOf(intervalNamesOf(written, letter));
	}

	/** Les valeurs de `names` (`intervalValues`), `undefined` sans nom. */
	valuesOf(names: readonly string[]): IntervalValues | 'waiting' | undefined {
		if (names.length === 0) return undefined;
		const values = new Map<string, MathNode>();
		for (const name of names) {
			const object = this.get(name);
			if (object === undefined) return 'waiting';
			if (object.kind !== 'value') return new Map();
			const substituted = substitutedAstOf(this.#host, name);
			if (!substituted.ok) return object.status === 'ok' ? new Map() : 'waiting';
			values.set(name, substituted.ast);
		}
		return values;
	}

	/**
	 * L'ensemble de chaque fonction à paramètre (`[k;5]`), lu avec les valeurs
	 * du moment : l'ensemble, ou le refus (« L'intervalle est vide (k = 6). »).
	 * Absente de la table : pas de paramètre, ou une valeur qui manque.
	 */
	#parameterIntervalsNow(): Map<string, { domain: Domain | null } | { message: string }> {
		const result = new Map<string, { domain: Domain | null } | { message: string }>();
		for (const o of this.items) {
			if (!isFunction(o)) continue;
			// Par morceaux : la réunion des conditions, lue avec les valeurs du moment
			const provenance = o.provenance ?? 'url';
			if (piecesOf(o.definition, readingMode(provenance)) !== null) {
				const values = this.valuesOf(piecesNamesOf(o.definition, provenance));
				if (values === 'waiting') continue;
				const checked = checkPieces(
					o.definition,
					provenance,
					this.functionNames,
					o.letter ?? INTERNAL_LETTER,
					values
				);
				result.set(o.name, checked.ok ? { domain: checked.domain } : { message: checked.message });
				continue;
			}
			if (o.interval === undefined) continue;
			const letter = o.letter ?? INTERNAL_LETTER;
			const values = this.intervalValues(o.interval, letter);
			if (values === undefined || values === 'waiting') continue;
			const checked = checkInterval(
				o.interval,
				o.definition,
				o.provenance ?? 'url',
				this.functionNames,
				letter,
				values
			);
			if (!checked.ok) {
				result.set(o.name, { message: checked.message });
				continue;
			}
			const read = readInterval(o.interval, letter, values);
			result.set(o.name, { domain: read.ok ? read.domain : null });
		}
		return result;
	}

	/** Ranger sur chaque fonction l'ensemble lu avec les valeurs (`parameterInterval`). */
	#applyParameterIntervals(
		read: ReadonlyMap<string, { domain: Domain | null } | { message: string }>
	): void {
		this.items.forEach((o, i) => {
			if (!isFunction(o)) return;
			const entry = read.get(o.name);
			const domain = entry !== undefined && 'domain' in entry ? entry.domain : null;
			// Comparé par contenu : un objet neuf relancerait la carte et le tracé pour rien
			if (JSON.stringify(o.parameterInterval ?? null) === JSON.stringify(domain)) return;
			const { parameterInterval: _stale, ...rest } = o;
			this.items[i] = domain === null ? rest : { ...rest, parameterInterval: domain };
		});
	}

	/**
	 * Les objets que cite une définition. ⚠️ Une LISTE n'en cite aucun : c'est
	 * du texte brut. Lue comme une expression, `fille ; garçon` citait `fille`
	 * et `garçon`, et la liste restait « en attente » d'objets inexistants (Q84).
	 */
	cited(
		kind: AtelierObject['kind'],
		definition: string,
		provenance?: Provenance
	): MissingReference[] {
		if (kind === 'list') return [];
		// Une construction (lot 2) : les objets qu'elle nomme, et ce que citent ses nombres
		const construction = this.#constructionSpec(kind, definition, provenance);
		if (construction !== null) {
			const { names, scalars } = partsOf(construction);
			const found = new Map<string, MissingReference>(
				names.map((name) => [name, { name, as: 'value' }])
			);
			// Un nombre d'une construction peut être une mesure (`cercle(A ; AM)`, revue PR 2)
			for (const scalar of scalars) {
				for (const ref of this.cited('value', scalar, 'text')) {
					if (!found.has(ref.name)) found.set(ref.name, ref);
				}
			}
			return [...found.values()];
		}
		// Un point cite ce que citent ses deux coordonnées : le couple, lui, ne se
		// lit pas comme une expression
		if (kind === 'point')
			return this.#inCoordinates(definition, (c) => this.cited('value', c, provenance));
		// Une mesure (lot 2, L4) : les noms de ses appels, et le reste lu comme un calcul
		if (hasMeasureCall(definition, provenance ?? 'url')) {
			const found = new Map<string, MissingReference>(
				referencesOf(
					withoutMeasureCalls(definition, provenance ?? 'url'),
					provenance,
					this.functionNames
				).map((r) => [r.name, r])
			);
			for (const name of measureCallNames(definition, provenance ?? 'url')) {
				if (!found.has(name)) found.set(name, { name, as: 'value' });
			}
			return [...found.values()];
		}
		return referencesOf(definition, provenance, this.functionNames);
	}

	/** La construction que décrit cette définition (sans contrôle de type), ou `null`. */
	#constructionSpec(
		kind: AtelierObject['kind'],
		definition: string,
		provenance: Provenance | undefined
	): ConstructionSpec | null {
		if (kind !== 'point' && kind !== 'curve') return null;
		const read = specOf(definition, provenance ?? 'url');
		return read !== null && read.ok ? read.spec : null;
	}

	/** Ce que rend `read` sur chaque coordonnée d'un point, sans doublon de nom. */
	#inCoordinates<T extends string | MissingReference>(
		definition: string,
		read: (coordinate: string) => readonly T[]
	): T[] {
		const found = new Map<string, T>();
		for (const coordinate of pointCoordinatesOf(definition) ?? []) {
			for (const item of read(coordinate)) {
				const key = typeof item === 'string' ? item : item.name;
				// Un appel l'emporte sur la lecture « valeur », comme dans `referencesOf`
				if (!found.has(key) || (typeof item !== 'string' && item.as === 'function')) {
					found.set(key, item);
				}
			}
		}
		return [...found.values()];
	}

	/** Les noms qu'une définition emploie comme un nombre (V58), coordonnées d'un point comprises. */
	#bareNamesOf(o: AtelierObject): string[] {
		// Une construction : seuls ses NOMBRES emploient un nom comme un nombre
		const construction = this.#constructionSpec(o.kind, o.definition, o.provenance);
		if (construction !== null) {
			return partsOf(construction).scalars.flatMap((scalar) =>
				bareNamesOf(scalar, 'text', this.functionNames)
			);
		}
		return o.kind === 'point'
			? this.#inCoordinates(o.definition, (c) => bareNamesOf(c, o.provenance, this.functionNames))
			: bareNamesOf(
					withoutMeasureCalls(o.definition, o.provenance ?? 'url'),
					o.provenance,
					this.functionNames
				);
	}

	/** Les objets dont la définition cite `name`, directement. */
	dependents(name: string): readonly string[] {
		return this.items
			.filter((o) => o.name !== name && this.#refsOf(o).some((ref) => ref.name === name))
			.map((o) => o.name);
	}

	/**
	 * Tout ce qu'un objet cite : sa définition, ET le premier terme d'une
	 * récurrence quand c'est le nom d'une valeur (`u₀ = a`, décision S1) — sans
	 * quoi supprimer `a` laisserait la suite « ok » et muette.
	 */
	#refsOf(o: AtelierObject): readonly MissingReference[] {
		// Mémo par objet (chantier perf du 2026-10-19) : un objet rangé n'est jamais
		// modifié sur place, et sa lecture ne dépend que de lui et des noms de
		// fonctions (`cited`). `dependents`, appelé par chaque carte, relisait
		// toutes les définitions à chaque fois.
		if (!perfSwitches.refsMemo) return this.#readRefsOf(o);
		const functionNames = this.functionNames.join(',');
		const known = this.#refsMemo.get(o);
		if (known !== undefined && known.functionNames === functionNames) return known.refs;
		const refs = this.#readRefsOf(o);
		this.#refsMemo.set(o, { functionNames, refs });
		return refs;
	}

	/** Les lectures de `#refsOf`, par objet rangé. */
	#refsMemo = new WeakMap<
		AtelierObject,
		{ readonly functionNames: string; readonly refs: readonly MissingReference[] }
	>();

	/** Les noms que cite l'objet `name` (sa définition, le premier terme d'une récurrence). */
	citedNames(name: string): readonly string[] {
		const object = this.get(name);
		return object === undefined ? [] : this.#refsOf(object).map((ref) => ref.name);
	}

	#readRefsOf(o: AtelierObject): MissingReference[] {
		// La carte `f⁻¹` dépend de f, et de rien d'autre : ses lettres (`(x − b)/a`)
		// sont celles que f cite déjà. Supprimer f l'emporte (#828)
		const base = reciprocalOf(o.name);
		if (base !== null) return [{ name: base, as: 'function' }];
		const refs = [...this.cited(o.kind, o.definition, o.provenance)];
		if (isSequence(o) && o.mode === 'recurrence' && hasObjectNameShape(o.firstTerm)) {
			if (!refs.some((r) => r.name === o.firstTerm)) refs.push({ name: o.firstTerm, as: 'value' });
		}
		// Les valeurs des bornes (`f(x) = x sur [k;5]`) : f attend k, et suit son curseur
		if (isFunction(o) && o.interval !== undefined) {
			for (const name of intervalNamesOf(o.interval, o.letter ?? INTERNAL_LETTER)) {
				if (!refs.some((r) => r.name === name)) refs.push({ name, as: 'value' });
			}
		}
		return refs;
	}

	/** La définition cite-t-elle la suite elle-même (`u_n`, `u(n)`) ? */
	citesItself(name: string, definition: string, provenance: Provenance): boolean {
		return this.cited('sequence', definition, provenance).some((r) => r.name === name);
	}

	/**
	 * Construire un objet à partir de sa définition.
	 *
	 * Le statut posé ici est provisoire : `recomputeAll`, toujours appelé
	 * ensuite, tranche entre les quatre états en tenant compte de tout
	 * l'atelier — erreurs, cycles, attentes propagées.
	 */
	build(
		name: string,
		kind: ObjectKind,
		definition: string,
		provenance: Provenance = 'url',
		letter?: string,
		interval?: string,
		/** Pour une liste : sa colonne, déjà choisie par l'appelant (`create`, `update`). */
		column?: number
	): AtelierObject {
		const parsed = parseDefinition(kind, definition, provenance, this.functionNames);
		const base = {
			name,
			definition,
			provenance,
			status: (definition.trim() === '' ? 'incomplete' : 'ok') as ObjectStatus
		};

		switch (kind) {
			case 'list':
				return {
					...base,
					kind: 'list',
					column: column ?? 0,
					values: parsed.values ?? [],
					skipped: parsed.skipped ?? 0,
					rows: parsed.rows ?? [],
					...(parsed.categories && { categories: parsed.categories }),
					...(parsed.qualitativeBecause !== undefined && {
						qualitativeBecause: parsed.qualitativeBecause
					})
				} satisfies ListObject;
			case 'value': {
				// Décision D4 : une grandeur n'est pas pilotable par un curseur.
				const value: ValueObject = {
					...base,
					kind: 'value',
					// Une MESURE (`aire(A, B, C)`, `AM`, lot 2) n'a pas de curseur non plus : elle
					// suit ses points (critère convenu avec la refonte : `slider` absent)
					...(parsed.unit
						? { unit: parsed.unit }
						: this.#citesMeasure(definition, provenance)
							? {}
							: {
									slider: widenedSlider(
										DEFAULT_SLIDER,
										constantOf(definition, provenance, this.functionNames)
									)
								})
				};
				return value;
			}
			case 'function':
				return {
					...base,
					kind: 'function',
					variable: 'x',
					...(letter !== undefined && letter !== INTERNAL_LETTER && { letter }),
					...(interval !== undefined && { interval })
				};
			case 'sequence':
				// S4 : une définition qui se cite elle-même est une récurrence
				return {
					...base,
					kind: 'sequence',
					variable: 'n',
					mode: this.citesItself(name, definition, provenance) ? 'recurrence' : 'explicit',
					firstIndex: 0,
					firstTerm: '0'
				} satisfies SequenceObject;
			// Géométrie (v2) : rien de plus que la définition, lue par `parseDefinition`
			case 'point':
				return { ...base, kind: 'point' };
			case 'curve':
				return { ...base, kind: 'curve' };
		}
	}

	/**
	 * Tous les objets qui dépendent de `name`, directement ou non.
	 *
	 * Le parcours marque ce qu'il a vu : une définition circulaire ne le fait
	 * pas boucler.
	 */
	allDependents(name: string): string[] {
		const seen = new Set<string>();
		const queue = [name];
		while (queue.length > 0) {
			const current = queue.shift()!;
			for (const dependent of this.dependents(current)) {
				if (seen.has(dependent)) continue;
				seen.add(dependent);
				queue.push(dependent);
			}
		}
		return [...seen];
	}

	// ---------------------------------------------------------------------------
	// Créer, modifier, renommer, supprimer (A2) — les règles de nom de l'ADR 0048
	// ---------------------------------------------------------------------------

	/**
	 * Créer un objet, ou dire pourquoi non. Sans `name`, la mémoire en propose un.
	 */
	create(input: CreateInput, provenance: Provenance = 'url'): Created | Refused {
		const definition = input.definition ?? '';

		// Plafonds du v1 (décision D8) : ils existent pour qu'un atelier tienne
		// dans une URL, qui est le seul moyen de partager sans compte.
		if (input.kind === 'list' && this.items.filter((o) => o.kind === 'list').length >= MAX_LISTS) {
			return {
				ok: false,
				message: `Un atelier ne peut pas contenir plus de ${MAX_LISTS} listes.`
			};
		}
		// M2 (Q3) : points et courbes réunis, même esprit que D8
		if (
			(input.kind === 'point' || input.kind === 'curve') &&
			this.items.filter(isFigureObject).length >= MAX_FIGURE_OBJECTS
		) {
			return { ok: false, message: figureFullMessage(MAX_FIGURE_OBJECTS) };
		}
		// Une liste EST une colonne de la grille (T1) : la voulue si elle est libre,
		// sinon la première libre
		let column: number | undefined;
		if (input.kind === 'list') {
			// Une colonne DEMANDÉE (relecture, fusion, colonne nommée) peut porter un
			// titre : il est le sien ; la recherche d'une colonne libre les évite
			column = this.#owner.columnFor(input.column);
			if (column === undefined) return { ok: false, message: GRID_FULL };
		}

		let name: string;
		if (input.name === undefined) {
			// #329 : ne pas se nommer comme un objet que la définition cite déjà,
			// sinon l'atelier fabrique lui-même la circularité qu'il dénonce.
			const cited = this.cited(input.kind, definition, provenance).map((r) => r.name);
			// Jamais `u_1` d'office à côté d'une suite u : il désignerait son terme
			name = nextClashFreeName(input.kind, this.names, this.items, cited);
		} else if (derivativeOf(input.name) !== null) {
			// La carte `f′` n'a qu'une définition possible : elle-même, que le
			// parseur lit comme la dérivée de `f`. Toute autre est refusée — une
			// dérivée se calcule, elle ne se définit pas (§2 E1).
			if (input.kind !== 'function' || definition !== `${input.name}(x)`) {
				return {
					ok: false,
					message: `${displayName(input.name)} est la dérivée de ${derivativeOf(input.name)!.base} : elle se calcule, elle ne se définit pas.`
				};
			}
			if (this.names.includes(input.name)) {
				return { ok: false, message: nameRejectionMessage('taken', input.name) };
			}
			name = input.name;
		} else if (reciprocalOf(input.name) !== null) {
			// La carte `f⁻¹` se CALCULE depuis f (`ObjectMemory.#reciprocals`) : une définition
			// rangée (lien, sauvegarde) est ignorée, l'intervalle tapé est gardé
			if (input.kind !== 'function') {
				return {
					ok: false,
					message: `${displayName(input.name)} est la réciproque de ${reciprocalOf(input.name)} : elle se calcule, elle ne se définit pas.`
				};
			}
			if (this.names.includes(input.name)) {
				return { ok: false, message: nameRejectionMessage('taken', input.name) };
			}
			this.items.push({
				...this.build(input.name, 'function', '', 'text'),
				...(input.reciprocalOn !== undefined && { reciprocalOn: input.reciprocalOn })
			} as AtelierObject);
			this.recomputeAll();
			return { ok: true, object: this.get(input.name)! };
		} else {
			const rejection = validateName(input.name, this.names);
			if (rejection) return { ok: false, message: nameRejectionMessage(rejection, input.name) };
			const asLetter = this.#letterUse(input.name);
			if (asLetter !== null) return { ok: false, message: asLetter };
			// `u_3` et une suite `u` : deux sens pour un nom (décision de David, 2026-10-19)
			const clash = indexedNameClash(input.name, input.kind, this.items);
			if (clash !== null) return { ok: false, message: clash };
			name = input.name;
		}

		const letter = input.kind === 'function' ? input.letter : undefined;
		if (letter !== undefined) {
			const refused = letterRejection(letter, name, this.names);
			if (refused !== null) return { ok: false, message: refused };
		}

		// `f(x) = x pour x < k, x^2 pour x ≥ k` : les morceaux font l'ensemble (`checkPieces`)
		const pieces = this.#checkedPieces(input.kind, definition, provenance, letter);
		if (!pieces.ok) return pieces;

		let interval: string | undefined;
		if (input.interval !== undefined) {
			const checked = this.#checkedInterval(
				input.kind,
				input.interval,
				definition,
				provenance,
				letter
			);
			if (!checked.ok) return { ok: false, message: checked.message };
			interval = checked.interval;
		}

		const built = this.build(name, input.kind, definition, provenance, letter, interval, column);
		this.items.push(
			isSequence(built) && input.sequence
				? { ...built, ...sequenceSettings(input.sequence, built) }
				: built
		);
		this.recomputeAll();
		return { ok: true, object: this.get(name)! };
	}

	/**
	 * L'ensemble à ranger pour une fonction (I3 : dans son domaine), ou le refus.
	 * `sur ℝ` ne range rien. Une valeur, une suite, une liste n'en ont pas.
	 */
	#checkedInterval(
		kind: ObjectKind,
		written: string,
		definition: string,
		provenance: Provenance,
		letter: string | undefined,
		kept = false
	): CheckedInterval {
		if (kind !== 'function') return { ok: false, message: ONLY_FUNCTIONS };
		const values = this.intervalValues(written, letter ?? INTERNAL_LETTER);
		// Une valeur citée pas encore là (`[k;5]` avant `k = 2`) : la fonction l'attendra
		if (values === 'waiting') return { ok: true, interval: written.trim() };
		// Un ensemble à paramètre déjà accepté (relu par Annuler ou un chargement,
		// gardé par une formule modifiée) : son écriture fait foi. Les valeurs du
		// moment (k = 6 → vide) mettent la fonction en erreur au recalcul, comme un
		// curseur glissé — jamais l'ensemble effacé ni la formule refusée (revue)
		if (values !== undefined && (kept || this.restoring)) {
			return { ok: true, interval: written.trim() };
		}
		return checkInterval(written, definition, provenance, this.functionNames, letter, values);
	}

	/**
	 * Une définition par morceaux (`x pour x < k, x^2 pour x ≥ k`) : acceptée,
	 * ou le refus de `checkPieces`. Une autre définition passe. Mêmes règles que
	 * `#checkedInterval` pour les valeurs des conditions : `k` absent, la fonction
	 * l'attend ; déjà acceptée (`kept`, Annuler, chargement), elle passe et le
	 * recalcul dit l'erreur du moment.
	 */
	#checkedPieces(
		kind: ObjectKind,
		definition: string,
		provenance: Provenance,
		letter: string | undefined,
		kept = false
	): { readonly ok: true } | { readonly ok: false; readonly message: string } {
		if (piecesOf(definition, readingMode(provenance)) === null) return { ok: true };
		if (kind === 'sequence') return { ok: false, message: SEQUENCE_PIECES };
		if (kind !== 'function') return { ok: false, message: PIECEWISE_ONLY_FUNCTIONS };
		const values = this.valuesOf(piecesNamesOf(definition, provenance));
		if (values === 'waiting') return { ok: true };
		if (values !== undefined && (kept || this.restoring)) return { ok: true };
		const checked = checkPieces(definition, provenance, this.functionNames, letter, values);
		return checked.ok ? { ok: true } : checked;
	}

	/**
	 * Le refus d'un nom qui est la LETTRE d'une fonction (`t` après `f(t)`), ou
	 * `null`. Sinon la carte de `f` montrerait `t` pour deux choses à la fois.
	 */
	#letterUse(name: string): string | null {
		const owner = this.items.find((o) => isFunction(o) && o.letter === name);
		return owner === undefined
			? null
			: `« ${name} » est la variable de ${owner.name}(${name}) : choisis un autre nom.`;
	}

	/** La définition après renommage (`rename.ts` : la même règle que la fusion). */
	#renamedIn(object: AtelierObject, from: string, to: string): string {
		const isPoint = (name: string) => this.get(name === from ? to : name)?.kind === 'point';
		// Une suite (ou une fonction) renommée emmène ses termes : `u_3` → `v_3`
		const owner = this.get(to) ?? this.get(from);
		const hasTerms = owner?.kind === 'sequence' || owner?.kind === 'function';
		const isTerm = hasTerms ? (name: string) => this.get(name) === undefined : undefined;
		return renameInObject(object, from, to, isPoint, isTerm);
	}

	rename(from: string, to: string): Renamed | Refused {
		const index = this.items.findIndex((o) => o.name === from);
		if (index === -1) return { ok: false, message: `« ${from} » n'existe pas.` };

		// Revue du lot 3a, C3 : `f′` suit `f`, elle n'a pas de nom à elle
		const ownDerivative = derivativeOf(from);
		if (ownDerivative !== null) {
			return {
				ok: false,
				message: `${displayName(from)} suit ${ownDerivative.base} : c'est ${ownDerivative.base} qu'on renomme, et sa dérivée suit.`
			};
		}
		const ownReciprocal = reciprocalOf(from);
		if (ownReciprocal !== null) {
			return {
				ok: false,
				message: `${displayName(from)} suit ${ownReciprocal} : c'est ${ownReciprocal} qu'on renomme, et sa réciproque suit.`
			};
		}
		if (this.names.includes(reciprocalName(from)) && this.names.includes(reciprocalName(to))) {
			return {
				ok: false,
				message: `${displayName(reciprocalName(to))} existe déjà : renommer « ${from} » en « ${to} » en ferait deux.`
			};
		}
		// Revue du lot 3a, B2 : les dérivées de `from` prennent le nom de `to` —
		// jamais celui d'un objet qui existe déjà (une `f′` restée orpheline)
		for (const o of this.items) {
			const derivative = derivativeOf(o.name);
			if (derivative?.base !== from) continue;
			const target = `${to}${"'".repeat(derivative.order)}`;
			if (this.names.includes(target)) {
				return {
					ok: false,
					message: `${displayName(target)} existe déjà : renommer « ${from} » en « ${to} » en ferait deux.`
				};
			}
		}

		const others = this.names.filter((n) => n !== from);
		const rejection = validateName(to, others);
		if (rejection) return { ok: false, message: nameRejectionMessage(rejection, to) };
		const asLetter = this.#letterUse(to);
		if (asLetter !== null) return { ok: false, message: asLetter };
		const clash = indexedNameClash(
			to,
			this.items[index].kind,
			this.items.filter((o) => o.name !== from)
		);
		if (clash !== null) return { ok: false, message: clash };

		// L'objet renommé voit sa PROPRE définition réécrite lui aussi : une suite
		// récurrente se cite elle-même (`u(n+1) = 2·u(n)`), et l'oublier la
		// laisserait en attente de son ancien nom.
		this.items[index] = {
			...this.items[index],
			name: to,
			definition: this.#renamedIn(this.items[index], from, to)
		} as AtelierObject;

		// Les dérivées suivent leur fonction : `f′` devient `h′` (sinon la carte
		// `f′` resterait en attente d'une fonction `f` qui n'existe plus)
		this.items.forEach((o, i) => {
			const derivative = derivativeOf(o.name);
			if (derivative?.base !== from) return;
			const renamed = `${to}${"'".repeat(derivative.order)}`;
			this.items[i] = { ...o, name: renamed, definition: `${renamed}(x)` } as AtelierObject;
		});
		// La réciproque aussi : `f⁻¹` devient `h⁻¹` (sa formule se recalcule)
		this.items.forEach((o, i) => {
			if (reciprocalOf(o.name) === from) this.items[i] = { ...o, name: reciprocalName(to) };
		});

		// Les définitions qui citaient l'ancien nom suivent : c'est ce qu'attend
		// un élève, et on le lui dit en rendant la liste. L'objet renommé n'y
		// figure pas — il n'a pas été « mis à jour », il a été renommé.
		const updated: string[] = [];
		this.items.forEach((o, i) => {
			if (o.name === to || derivativeOf(o.name)?.base === to || reciprocalOf(o.name) !== null) {
				return;
			}
			const rewritten = this.#renamedIn(o, from, to);
			// Le premier terme d'une suite peut citer la valeur renommée (S1)
			const firstTerm = isSequence(o) && o.firstTerm === from ? to : undefined;
			// Les bornes d'un ensemble aussi (`[k;5]` → `[m;5]`)
			const interval =
				isFunction(o) && o.interval !== undefined
					? renamedInInterval(o.interval, from, to, o.letter ?? INTERNAL_LETTER)
					: undefined;
			const intervalChanged = isFunction(o) && interval !== o.interval;
			if (rewritten !== o.definition || firstTerm !== undefined || intervalChanged) {
				this.items[i] = {
					...o,
					definition: rewritten,
					...(firstTerm !== undefined && { firstTerm }),
					...(intervalChanged && { interval })
				} as AtelierObject;
				updated.push(o.name);
			}
		});

		// Ce que l'outil range par nom (ses diagrammes) suit, avant le recalcul
		this.#owner.renamed(from, to);

		this.recomputeAll();
		return { ok: true, updated };
	}

	/**
	 * @param letter - Pour une fonction : la lettre de l'élève, ou `undefined`
	 *   pour garder la sienne. ⚠️ `definition` est déjà en x (`letter.ts`).
	 * @param interval - Pour une fonction : l'ensemble écrit après « sur », `null`
	 *   pour le retirer (I6), `undefined` pour garder le sien.
	 * @param fromGrid - L'écriture vient de la grille : seule elle modifie une colonne
	 *   à formules (T2).
	 */
	update(
		name: string,
		definition: string,
		provenance: Provenance = 'url',
		letter?: string,
		interval?: string | null,
		fromGrid = false
	): Updated | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return { ok: false, message: `« ${name} » n'existe pas.` };
		// T2 (tableur) : une colonne qui contient des formules se modifie dans la
		// grille, jamais par sa carte ni par `L = …`
		const current = this.items[index];
		if (isList(current) && !fromGrid && entriesOf(current.definition).some(isFormula)) {
			return {
				ok: false,
				message: `${name} est calculée dans la grille : modifie ses cellules dans l’onglet Données.`
			};
		}
		if (letter !== undefined) {
			const refused = letterRejection(
				letter,
				name,
				this.names.filter((n) => n !== name)
			);
			if (refused !== null) return { ok: false, message: refused };
		}

		const dependents = this.allDependents(name);
		// ⚠️ `build()` fabrique un objet NEUF : ce qui relève de l'affichage doit
		// être reporté à la main, sinon modifier une fonction fait disparaître sa
		// courbe. Même famille que le curseur écrasé (revue #334, point 7) : tout
		// état d'affichage ajouté ici devra être reporté là.
		const previous = this.items[index];
		const keptLetter = letter ?? (isFunction(previous) ? previous.letter : undefined);
		const wanted =
			interval === undefined ? (isFunction(previous) ? previous.interval : undefined) : interval;
		const pieces = this.#checkedPieces(
			previous.kind,
			definition,
			provenance,
			keptLetter,
			definition === previous.definition
		);
		if (!pieces.ok) return pieces;
		// Par morceaux, chaque condition fait l'ensemble : un « sur » d'avant ne reste pas
		const piecewise = piecesOf(definition, readingMode(provenance)) !== null;
		let keptInterval: string | undefined;
		if (wanted !== null && wanted !== undefined && !piecewise) {
			const checked = this.#checkedInterval(
				previous.kind,
				wanted,
				definition,
				provenance,
				keptLetter,
				interval === undefined
			);
			if (!checked.ok) return { ok: false, message: checked.message };
			keptInterval = checked.interval;
		}
		const rebuilt = this.build(
			name,
			previous.kind,
			definition,
			provenance,
			keptLetter,
			keptInterval,
			// Une liste redéfinie (carte, `L = …`) garde sa colonne : T2
			isList(previous) ? previous.column : undefined
		);
		// K3 (dette n° 2) : le curseur réglé survit à la définition — `build()`
		// en fabrique un neuf, qu'on remplace par l'ancien, élargi si besoin (L1)
		const keptSlider =
			isValue(previous) && previous.slider && isValue(rebuilt) && rebuilt.slider
				? widenedSlider(previous.slider, constantOf(definition, provenance, this.functionNames))
				: undefined;
		// Le rang et le premier terme d'une suite survivent à la définition. Son
		// mode, lui, est REDÉDUIT (revue du lot 5a, B1) : garder « récurrence »
		// sur `u(n) = 2n + 1` faisait valoir u(3) = 5 au lieu de 7, sans un mot.
		// Une récurrence constante (`u(n+1) = 3`) se demande explicitement.
		const keptSequence =
			isSequence(previous) && isSequence(rebuilt)
				? {
						// Tranché par David (revue du lot 5b) : le mode CHOISI est gardé,
						// sauf si la définition se met à se citer (→ récurrence). Calcul dit
						// le mode par la forme tapée (`u(n) =` / `u(n+1) =`) : c'est là que
						// le cas B1 du lot 5a (u(3) = 5 au lieu de 7) est réglé.
						mode: rebuilt.mode === 'recurrence' ? rebuilt.mode : previous.mode,
						firstIndex: previous.firstIndex,
						firstTerm: previous.firstTerm
					}
				: undefined;
		this.items[index] = {
			...rebuilt,
			...keptSequence,
			...(previous.plotted && { plotted: true }),
			...(isFunction(previous) && isFunction(rebuilt) && previous.inFigure && { inFigure: true }),
			// Un point ou une courbe garde son dessin (lot 4b) : la définition change, pas la couleur
			...((isFunction(previous) || isSequence(previous) || isFigureObject(previous)) &&
				previous.display && { display: previous.display }),
			...(keptSlider && { slider: keptSlider }),
			// Le curseur affiché à la main reste affiché, tant que la valeur en a un
			...(isValue(previous) && previous.sliderShown && keptSlider && { sliderShown: true })
		} as AtelierObject;
		this.#owner.definitionChanged(index);
		this.recomputeAll();

		return { ok: true, object: this.get(name)!, recomputed: dependents };
	}

	remove(name: string): Removed | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return { ok: false, message: `« ${name} » n'existe pas.` };

		const broken = this.allDependents(name);
		this.items.splice(index, 1);
		this.#owner.removed([name]);
		this.recomputeAll();

		return { ok: true, broken };
	}

	/**
	 * Ce qu'emporterait la suppression de `name` : ses dépendants, directs ou en
	 * chaîne, dans l'ordre des cartes (lot B, N2 et L1).
	 */
	removalOf(name: string): readonly string[] {
		const dependents = new Set(this.allDependents(name));
		// Un cycle (`f` cite `g` qui cite `f`) ramène `name` parmi ses propres
		// dépendants : il serait annoncé et compté deux fois (revue du lot B)
		dependents.delete(name);
		return this.items.filter((o) => dependents.has(o.name)).map((o) => o.name);
	}

	/**
	 * Supprimer `name` ET ses dépendants (décision de David, 2026-10-05 : ils ne
	 * restent plus « en attente »). Rend ce qui est parti, l'objet d'abord.
	 */
	removeWithDependents(name: string): RemovedWithDependents | Refused {
		if (this.get(name) === undefined) {
			return { ok: false, message: `« ${displayName(name)} » n'existe pas.` };
		}
		const removed = [name, ...this.removalOf(name)];
		const gone = new Set(removed);

		this.items = this.items.filter((o) => !gone.has(o.name));
		this.#owner.removed(removed);
		this.recomputeAll();

		return { ok: true, removed };
	}

	/**
	 * Régler le mode, le rang du premier terme et le premier terme d'une suite
	 * (S1 à S4). Le premier terme est un nombre ou le nom d'une valeur.
	 */
	setSequence(
		name: string,
		patch: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>
	): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isSequence(current)) {
			return { ok: false, message: `« ${name} » n'est pas une suite.` };
		}
		const read = sequencePatchSchema.safeParse(patch);
		if (!read.success) {
			return {
				ok: false,
				message:
					'Le rang doit être un entier positif, le premier terme un nombre ou le nom d’une valeur.'
			};
		}
		const next = { ...current, ...read.data };
		if (next.firstTerm === name) {
			return {
				ok: false,
				message: `Le premier terme de « ${name} » ne peut pas être la suite elle-même.`
			};
		}
		if (
			next.mode === 'explicit' &&
			this.citesItself(name, next.definition, next.provenance ?? 'url')
		) {
			return {
				ok: false,
				message: `« ${name} » se cite elle-même : c'est une récurrence, pas une suite explicite.`
			};
		}
		this.items[index] = next;
		this.#owner.definitionChanged(index);
		this.recomputeAll();
		return { ok: true };
	}

	/**
	 * Recalculer l'état de tout l'atelier.
	 *
	 * Quatre états, dans leur ordre de priorité (décision D9) :
	 * `error` > `pending` > `incomplete` > `ok`. Une définition qu'on ne sait
	 * pas lire ne peut rien promettre, donc l'erreur prime sur l'attente.
	 */
	recomputeAll(): void {
		// Les ensembles à paramètre se lisent avec les valeurs du passage d'avant ;
		// si ce passage les change (une valeur qui vient d'apparaître), on repasse
		// une fois (`#parameterIntervalsNow` en fin de passage)
		const parameterIntervals = this.#parameterIntervalsNow();
		this.#applyParameterIntervals(parameterIntervals);
		this.#recomputeOnce(parameterIntervals);
		if (this.#recomputingAgain) return;
		const after = this.#parameterIntervalsNow();
		if (JSON.stringify([...after]) === JSON.stringify([...parameterIntervals])) return;
		this.#recomputingAgain = true;
		try {
			this.recomputeAll();
		} finally {
			this.#recomputingAgain = false;
		}
	}

	/** Un second passage de `recomputeAll` en cours : il ne s'en relance pas un troisième. */
	#recomputingAgain = false;

	#recomputeOnce(
		parameterIntervals: ReadonlyMap<string, { domain: Domain | null } | { message: string }>
	): void {
		this.#overFigureCap.clear();
		this.#shortcutKinds();
		const living = new Set(this.names);
		// Un objet encore vide ne peut rien fournir à ceux qui le citent : ils
		// l'attendent, exactement comme un nom absent. Sans ça, « g = f(x)+1 »
		// s'affichait « ok » pendant que `f` était vide — rien ne se traçait, et
		// rien ne l'expliquait : le silence même que D9 supprime.
		const empty = new Set(this.items.filter((o) => o.definition.trim() === '').map((o) => o.name));
		const usable = (name: string) => living.has(name) && !empty.has(name);

		const ownError = new Map<string, string | undefined>();
		const deps = new Map<string, string[]>();
		// Décision d : l'ensemble hérité des fonctions citées (`g(x) = f(x) + 1`)
		const intervals = citedIntervals(this.items, this.functionNames, (text, others) =>
			citedReciprocalInterval(this.#host, text, INTERNAL_LETTER, others)
		);
		// L'objet cité avec l'ensemble hérité de CE passage : `#inheritIntervals` ne
		// le range qu'à la fin, et `j = g(3)` (g(x) = f(x) + 1) le lirait en retard
		const withCurrentInheritance = (name: string): AtelierObject | undefined => {
			const cited = this.get(name);
			if (cited === undefined || !isFunction(cited)) return cited;
			const domain = intervals.inherited.get(name);
			const { inheritedInterval: _stale, ...rest } = cited;
			return domain === undefined ? rest : { ...rest, inheritedInterval: domain };
		};
		const missing = new Map<string, MissingReference[]>();
		// V58 : les objets dont la LIGNE est fautive (illisible, circulaire, une
		// fonction citée comme un nombre) — pas ceux qui suivent un autre objet
		const miswritten = new Set<string>();

		for (const o of this.items) {
			// La provenance de l'objet, pas un défaut : sinon une définition LaTeX
			// serait relue en texte à chaque recalcul.
			const unreadable = parseDefinition(
				o.kind,
				o.definition,
				o.provenance,
				this.functionNames
			).error;
			ownError.set(o.name, unreadable);
			if (!unreadable && this.#overFigureCap.has(o.name)) {
				ownError.set(o.name, figureFullMessage(MAX_FIGURE_OBJECTS));
				miswritten.add(o.name);
			}
			if (unreadable) miswritten.add(o.name);

			// Une suite qui se cite elle-même est une récurrence, pas un cycle :
			// `u(n+1) = 0,5·u(n) + 3` est une définition parfaitement saine.
			const refs = this.#refsOf(o).filter((r) => !(r.name === o.name && o.kind === 'sequence'));
			// Une construction NOMME des points et des droites : seuls ses nombres
			// se contrôlent comme un calcul (P9, #985) ; ses noms, par leur type (L8)
			const construction = this.#constructionSpec(o.kind, o.definition, o.provenance);
			const asNumbers =
				construction === null
					? this.#numberRefs(o, refs)
					: partsOf(construction).scalars.flatMap((scalar) =>
							referencesOf(
								withoutMeasures(scalar, 'text', this.#isPoint),
								'text',
								this.functionNames
							)
						);
			if (!ownError.get(o.name) && construction !== null) {
				const typed = specOf(o.definition, o.provenance ?? 'url', kindsOf(this.#host));
				if (typed !== null && !typed.ok) {
					ownError.set(o.name, typed.message);
					miswritten.add(o.name);
				}
			}
			// Une liste citée comme un nombre (`a = L + 1`) : le refus de Calcul
			// (#985), jamais L lu comme une lettre libre
			if (!ownError.get(o.name)) {
				const cited = listCitedMessage(
					this.items,
					asNumbers.map((r) => r.name)
				);
				if (cited !== null) ownError.set(o.name, cited);
			}
			// Un point ou une courbe cité dans un calcul (`a = A + 1`) : le refus de
			// Calcul (P9), jamais A lu comme une lettre libre
			if (!ownError.get(o.name)) {
				const figure = figureCitedMessage(
					this.items,
					asNumbers.map((r) => r.name)
				);
				if (figure !== null) {
					ownError.set(o.name, figure);
					miswritten.add(o.name);
				}
			}
			// V58 : `a` lettre de f, puis `a(x) = x^2` — quel que soit l'ordre de
			// saisie, f ne vaut rien. Les cartes `f′`, `f⁻¹` suivent f, elles ne
			// citent rien de leur propre chef
			if (
				!ownError.get(o.name) &&
				o.kind !== 'list' &&
				derivativeOf(o.name) === null &&
				reciprocalOf(o.name) === null
			) {
				const asNumber = this.#bareNamesOf(o)
					.filter((n) => n !== o.name)
					.map((n) => this.get(n))
					.find((c) => c !== undefined && (c.kind === 'function' || c.kind === 'sequence'));
				if (asNumber !== undefined) {
					ownError.set(o.name, functionAsNumberMessage(asNumber, o));
					miswritten.add(o.name);
				}
			}
			// `g(x) = f(2x)` avec f sur un intervalle : pas encore su (décision c)
			if (!ownError.get(o.name) && intervals.refused.has(o.name)) {
				ownError.set(o.name, intervals.refused.get(o.name));
			}
			// `f(x) = x sur [k;5]` avec k = 6 : l'ensemble est vide (chantier fonctions-morceaux)
			const parameterInterval = parameterIntervals.get(o.name);
			if (
				!ownError.get(o.name) &&
				parameterInterval !== undefined &&
				'message' in parameterInterval
			) {
				ownError.set(o.name, parameterInterval.message);
			}
			// `j = f(3)` puis l'ensemble de f qui ne contient plus 3 (curseur de k,
			// f réécrite) : le refus de Calcul (I4), en erreur jusqu'au retour de 3
			if (!ownError.get(o.name) && construction === null) {
				const outside = outsideIntervalRefusal(withCurrentInheritance, callsAsText(o));
				if (outside !== null) ownError.set(o.name, outside);
			}
			deps.set(
				o.name,
				refs.filter((r) => usable(r.name)).map((r) => r.name)
			);
			missing.set(
				o.name,
				refs.filter((r) => !usable(r.name))
			);
		}

		// Cycles : un parcours qui marque ce qu'il a vu ne boucle jamais.
		const visitState = new Map<string, 'visiting' | 'done'>();
		const inCycle = new Set<string>();
		const visit = (node: string, path: string[]): void => {
			if (visitState.get(node) === 'done') return;
			if (visitState.get(node) === 'visiting') {
				for (const n of path.slice(path.indexOf(node))) inCycle.add(n);
				return;
			}
			visitState.set(node, 'visiting');
			for (const next of deps.get(node) ?? []) visit(next, [...path, next]);
			visitState.set(node, 'done');
		};
		for (const name of this.names) visit(name, [name]);
		for (const name of inCycle) miswritten.add(name);
		this.#miswritten = miswritten;

		// Propagation, par points fixes. L'erreur se propage la première : elle
		// prime, donc un objet contaminé par une erreur n'est jamais « en attente ».
		const failing = new Set<string>();
		for (const [name, error] of ownError) if (error) failing.add(name);
		for (const name of inCycle) failing.add(name);
		this.spread((name) => (deps.get(name) ?? []).some((d) => failing.has(d)), failing);

		const waiting = new Map<string, MissingReference[]>();
		for (const o of this.items) {
			if (failing.has(o.name)) continue;
			const own = missing.get(o.name) ?? [];
			if (own.length > 0) waiting.set(o.name, [...own]);
		}
		// Dépendre d'un objet en attente, c'est attendre la même chose que lui.
		let changed = true;
		while (changed) {
			changed = false;
			for (const o of this.items) {
				if (failing.has(o.name)) continue;
				const inherited = (deps.get(o.name) ?? []).flatMap((d) => waiting.get(d) ?? []);
				if (inherited.length === 0) continue;
				const current = waiting.get(o.name) ?? [];
				const merged = [...current];
				for (const ref of inherited) {
					if (!merged.some((m) => m.name === ref.name)) merged.push(ref);
				}
				if (merged.length !== current.length) {
					waiting.set(o.name, merged);
					changed = true;
				}
			}
		}

		// Une passe de recalcul = une modification de l'atelier. C'est le passage
		// obligé de toute mutation, donc le seul endroit où compter.
		this.revision++;

		this.items = this.items.map((o) => {
			// `{ ...o }` conserve `plotted` : c'est un état d'affichage, il ne se
			// recalcule pas.
			const next = { ...o } as AtelierObject & {
				status: AtelierObject['status'];
				message?: string;
				missing?: readonly MissingReference[];
			};
			delete next.message;
			delete next.missing;

			const own = ownError.get(o.name);
			if (own) {
				next.status = 'error';
				next.message = own;
			} else if (inCycle.has(o.name)) {
				next.status = 'error';
				next.message = CIRCULAR;
			} else if (failing.has(o.name)) {
				next.status = 'error';
				next.message = brokenMessage((deps.get(o.name) ?? []).filter((d) => failing.has(d)));
			} else if (waiting.has(o.name)) {
				const refs = waiting.get(o.name)!;
				next.status = 'pending';
				next.message = pendingMessage(refs);
				next.missing = refs;
			} else if (o.definition.trim() === '') {
				next.status = 'incomplete';
			} else {
				next.status = 'ok';
			}
			return next;
		});

		this.#inheritIntervals(intervals.inherited, intervals.conditions);
		this.#constructions();
		this.#measures();
		this.#geometryWaits(deps);
		this.#quantityChecks(deps);
		this.#underivable();
		this.#sequenceChecks();
		this.#reciprocals();
		this.#owner.afterStatuses();
	}

	/**
	 * `(AB)` seul : une droite entre deux points, un produit entre deux valeurs —
	 * le TYPE de A et B tranche (décision de David, 2026-10-18, option a), et il
	 * peut changer après coup (`(AB)` tapé avant A et B, A supprimé puis recréé en
	 * valeur). L'objet suit : courbe pour deux points, ou un point et une valeur
	 * (la construction dit alors pourquoi elle refuse) ; valeur pour deux valeurs.
	 * Un nom encore absent ne tranche rien : l'objet garde son type et attend.
	 */
	#shortcutKinds(): void {
		this.items.forEach((o, i) => {
			if (o.kind !== 'curve' && o.kind !== 'value') return;
			const read = readConstruction(o.definition, o.provenance ?? 'url');
			if (read === null || !read.ok) return;
			const pair = bareLineShortcut(read.call);
			if (pair === null) return;
			const kinds = pair.map((name) => this.get(name)?.kind);
			if (kinds.some((kind) => kind === undefined)) return;
			const wanted = kinds.every((kind) => kind === 'value')
				? 'value'
				: kinds.every((kind) => kind === 'point' || kind === 'value')
					? 'curve'
					: o.kind;
			if (wanted === o.kind) return;
			// M2 : devenue droite, elle compte parmi les 50 objets de la figure (revue
			// de la PR 1). Au-delà, elle reste une valeur, en erreur avec le plafond
			if (wanted === 'curve' && this.items.filter(isFigureObject).length >= MAX_FIGURE_OBJECTS) {
				this.#overFigureCap.add(o.name);
				return;
			}
			this.items[i] = this.build(o.name, wanted, o.definition, o.provenance);
		});
	}

	/** Les valeurs qui SONT une grandeur d'angle, pour la révision courante. */
	#angles: { readonly revision: number; readonly names: ReadonlySet<string> } | null = null;

	/**
	 * Les valeurs qui SONT une grandeur d'angle (`T = angle(…)`, `2T`) — pas celles
	 * qui la prennent dans un cos, un sin, une tan (revue de la PR 2).
	 */
	angleQuantities(): ReadonlySet<string> {
		if (this.#angles !== null && this.#angles.revision === this.revision) return this.#angles.names;
		const names = new Set<string>();
		for (const o of this.items) {
			if (!isValue(o) || o.status !== 'ok') continue;
			const read = substitutedAstOf(this.#host, o.name);
			if (read.ok && hasBareAngle(read.ast)) names.add(o.name);
		}
		this.#angles = { revision: this.revision, names };
		return names;
	}

	/** Les valeurs `(AB)` restées valeurs faute de place dans la figure (M2). */
	#overFigureCap = new Set<string>();

	/** Les mesures relues pour la révision courante (`readableDefinition`). */
	#measureMemo: { readonly revision: number; readonly byName: Map<string, MeasuredText> } | null =
		null;
	/** Les objets dont on calcule les mesures : un objet qui s'y cite lui-même n'y entre pas. */
	#measuring = new Set<string>();

	/** Le nom est-il celui d'un point de l'atelier ? */
	#isPoint = (name: string): boolean => this.get(name)?.kind === 'point';

	/** La définition cite-t-elle une mesure (appel, ou `AM` de deux points) ? */
	#citesMeasure(definition: string, provenance: Provenance | undefined): boolean {
		return citesMeasure(definition, provenance ?? 'url', this.#isPoint);
	}

	/**
	 * Les noms qu'un objet cite comme des NOMBRES (le refus P9 d'un point) : ceux
	 * d'une mesure n'en sont pas — `S = AM`, `aire(A, M, N)` citent des points.
	 */
	#numberRefs(o: AtelierObject, refs: MissingReference[]): MissingReference[] {
		const provenance = o.provenance ?? 'url';
		// Un point par ses coordonnées (`G = (aire(B, C, D) ; 0)`, revue de la PR 2)
		if (o.kind === 'point') {
			const left = new Set(
				(pointCoordinatesOf(o.definition) ?? []).flatMap((c) =>
					referencesOf(
						withoutMeasures(c, provenance, this.#isPoint),
						provenance,
						this.functionNames
					).map((r) => r.name)
				)
			);
			return refs.filter((r) => left.has(r.name));
		}
		if (o.kind !== 'value' && o.kind !== 'function' && o.kind !== 'sequence') return refs;
		if (!citesMeasure(o.definition, provenance, this.#isPoint)) return refs;
		const left = new Set(
			referencesOf(
				withoutMeasures(o.definition, provenance, this.#isPoint),
				provenance,
				this.functionNames
			).map((r) => r.name)
		);
		return refs.filter((r) => left.has(r.name));
	}

	/**
	 * Une mesure relue (lot 2, L4) : sa définition, chaque mesure remplacée par sa
	 * valeur exacte — `null` pour un objet qui n'en cite pas. Une fois par
	 * révision ; un objet qui se cite lui-même en cours de calcul n'en a pas.
	 */
	measuredOf(object: AtelierObject): MeasuredText | null {
		if (object.kind !== 'value' && object.kind !== 'function' && object.kind !== 'sequence') {
			return null;
		}
		const provenance = object.provenance ?? 'url';
		if (!citesMeasure(object.definition, provenance, this.#isPoint)) return null;
		if (this.#measureMemo === null || this.#measureMemo.revision !== this.revision) {
			this.#measureMemo = { revision: this.revision, byName: new Map() };
		}
		const memo = this.#measureMemo.byName;
		const known = memo.get(object.name);
		if (known !== undefined) return known;
		if (this.#measuring.has(object.name)) return null;
		this.#measuring.add(object.name);
		try {
			const read = measuredText(this.#host, object.definition, provenance);
			memo.set(object.name, read);
			return read;
		} finally {
			this.#measuring.delete(object.name);
		}
	}

	/** Les textes dont on calcule les mesures : `A = (AM ; 0)` ne boucle pas. */
	#measuringTexts = new Set<string>();

	/**
	 * Un TEXTE (une coordonnée, le rayon d'un cercle), mesures remplacées par leur
	 * valeur — `engine.substitutedTextOf`. Un texte qui se mesure à partir de
	 * lui-même (une coordonnée de A qui cite AM) est refusé.
	 */
	measuredTextOf(text: string, provenance: Provenance): MeasuredText {
		const key = `${provenance}\u0000${text}`;
		if (!citesMeasure(text, provenance, this.#isPoint)) {
			return { ok: true, text, changed: false, approximate: false };
		}
		if (this.#measuringTexts.has(key)) {
			return { ok: false, message: CIRCULAR };
		}
		this.#measuringTexts.add(key);
		try {
			return measuredText(this.#host, text, provenance);
		} finally {
			this.#measuringTexts.delete(key);
		}
	}

	/** Les objets dont la valeur n'est qu'approchée (revue de la PR 2), pour la révision courante. */
	#approximate: { readonly revision: number; readonly names: ReadonlySet<string> } | null = null;

	/**
	 * Les objets qui citent — eux-mêmes ou par un autre objet — une mesure
	 * APPROCHÉE (un angle non remarquable) : leur valeur se dit « ≈ », jamais en
	 * fraction exacte (`368699/10000`).
	 */
	approximateNames(): ReadonlySet<string> {
		if (this.#approximate !== null && this.#approximate.revision === this.revision) {
			return this.#approximate.names;
		}
		const names = new Set<string>();
		for (const o of this.items) {
			const read = this.measuredOf(o);
			if (read !== null && read.ok && read.approximate) names.add(o.name);
		}
		this.spread((name) => {
			const o = this.get(name);
			return o !== undefined && this.#refsOf(o).some((r) => names.has(r.name));
		}, names);
		this.#approximate = { revision: this.revision, names };
		return names;
	}

	/** Ce que lit le moteur : la définition, mesures remplacées par leur valeur (`engine.ts`). */
	readableDefinition(object: AtelierObject): string {
		const read = this.measuredOf(object);
		return read !== null && read.ok && read.changed ? read.text : object.definition;
	}

	/** Les arbres relus pour la révision courante (`definitionAst`). */
	#astMemo: { readonly revision: number; readonly byName: Map<string, MathNode | null> } | null =
		null;

	/**
	 * L'ARBRE d'une définition, chaque mesure remplacée par son nœud exact — angles
	 * en grandeur (revue de la PR 2 : relu par le texte, `(({1/2}\pi)[rad])` ne se
	 * lisait plus). C'est ce que lit le moteur (`engine.ts`).
	 */
	definitionAst(object: AtelierObject): MathNode | null {
		const provenance = object.provenance ?? 'url';
		const read = this.measuredOf(object);
		if (read === null || !read.ok || !read.changed) {
			return astOfDefinition(object.definition, provenance, this.functionNames);
		}
		if (this.#astMemo === null || this.#astMemo.revision !== this.revision) {
			this.#astMemo = { revision: this.revision, byName: new Map() };
		}
		const known = this.#astMemo.byName.get(object.name);
		if (known !== undefined) return known;
		if (this.#measuring.has(object.name)) return null;
		this.#measuring.add(object.name);
		try {
			const tree = measuredAst(this.#host, object.definition, provenance, this.functionNames);
			const ast = tree.ok ? tree.ast : null;
			this.#astMemo.byName.set(object.name, ast);
			return ast;
		} finally {
			this.#measuring.delete(object.name);
		}
	}

	/** L'arbre d'un TEXTE (coordonnée, rayon), mesures remplacées — `engine.substitutedTextOf`. */
	textAst(
		text: string,
		provenance: Provenance
	):
		| { readonly ok: true; readonly ast: MathNode | null }
		| { readonly ok: false; readonly message: string } {
		if (!citesMeasure(text, provenance, this.#isPoint)) {
			return { ok: true, ast: astOfDefinition(text, provenance, this.functionNames) };
		}
		const key = `${provenance}\u0000${text}`;
		if (this.#measuringTexts.has(key)) return { ok: false, message: CIRCULAR };
		this.#measuringTexts.add(key);
		try {
			return measuredAst(this.#host, text, provenance, this.functionNames);
		} finally {
			this.#measuringTexts.delete(key);
		}
	}

	/**
	 * Les mesures (lot 2, L4) : une mesure qui ne se calcule pas avec les valeurs
	 * du moment (polygone croisé, sommet confondu) met l'objet en erreur, avec la
	 * raison. Le curseur suit : une valeur devenue mesure le perd, une valeur qui
	 * cesse de l'être (ses points supprimés) le retrouve.
	 */
	#measures(): void {
		this.#measureMemo = null;
		this.#astMemo = null;
		this.items.forEach((o, i) => {
			if (isValue(o) && o.unit === undefined) {
				const measured = this.#citesMeasure(o.definition, o.provenance);
				if (measured && o.slider !== undefined) {
					const { slider: _dropped, ...rest } = o;
					void _dropped;
					this.items[i] = rest;
				} else if (!measured && o.slider === undefined) {
					this.items[i] = {
						...o,
						slider: widenedSlider(
							DEFAULT_SLIDER,
							constantOf(o.definition, o.provenance, this.functionNames)
						)
					};
				}
			}
			const current = this.items[i];
			if (current.status !== 'ok') return;
			const read = this.measuredOf(current);
			if (read !== null && !read.ok) {
				// Un point cité qui attend (PR 3) : la mesure attend avec lui
				const status = read.pending === true ? 'pending' : 'error';
				this.items[i] = { ...current, status, message: read.message } as AtelierObject;
			}
		});
		// Avec les statuts de ce passage : une grandeur d'angle, ce que Calcul refuserait
		this.#angles = null;
		this.items.forEach((o, i) => {
			if (
				o.status !== 'ok' ||
				(o.kind !== 'value' && o.kind !== 'function' && o.kind !== 'sequence')
			) {
				return;
			}
			// Un angle ÉCRIT dans une fonction ou une suite (`f(x) = 2x°`, `x[°]`) aussi :
			// `cos(x°)` passe, pris par le cosinus (`angle-radians.ts`)
			const cites =
				this.measuredOf(o) !== null ||
				(o.kind !== 'value' && WRITTEN_ANGLE.test(o.definition)) ||
				this.#refsOf(o).some((r) => this.angleQuantities().has(r.name));
			if (!cites) return;
			const tree = substitutedAstOf(this.#host, o.name);
			if (!tree.ok) return;
			// Choix prudent (David, 2026-10-18 : un angle est une grandeur) : une fonction,
			// une suite ne prennent pas un angle BRUT — son cosinus, si
			const problem =
				o.kind !== 'value'
					? hasBareAngle(tree.ast)
						? ANGLE_IN_FUNCTION
						: null
					: quantityProblem(tree.ast);
			if (problem !== null) {
				this.items[i] = { ...o, status: 'error', message: problem } as AtelierObject;
				this.#angles = null;
			}
		});
	}

	/** Les constructions calculées pour la révision courante (`construction.ts`). */
	#constructionMemo: { readonly revision: number; readonly memo: ConstructionMemo } | null = null;

	/**
	 * Le mémo des constructions de CETTE révision : chaque construction se calcule
	 * une fois par passe, quel que soit le nombre d'objets qui la citent (revue de
	 * la PR 1 du lot 2) — recalcul, cartes, ligne de Calcul le partagent.
	 */
	constructionMemo(): ConstructionMemo {
		if (this.#constructionMemo === null || this.#constructionMemo.revision !== this.revision) {
			this.#constructionMemo = { revision: this.revision, memo: new Map() };
		}
		return this.#constructionMemo.memo;
	}

	/**
	 * La carte `f⁻¹` SUIT f (lot 3 de la réciproque) : recalculée à chaque
	 * passage, formule et ensemble de départ (son `interval`, pour le tracé et
	 * les calculs). f devenue non bijective, constante (a = 0)… : la carte passe
	 * en erreur avec le refus, sans formule — jamais une formule fausse.
	 *
	 * ⚠️ EN DERNIER : f doit avoir son statut définitif (`#sequenceChecks` peut
	 * encore la passer en erreur). Une f en attente ou en erreur a déjà propagé
	 * son statut à `f⁻¹` (elle en dépend, `#refsOf`).
	 */
	#reciprocals(): void {
		this.items.forEach((o, i) => {
			const base = reciprocalOf(o.name);
			if (base === null || !isFunction(o) || this.get(base)?.status !== 'ok') return;
			const computed = reciprocalOfFunction(this.#host, base, o.reciprocalOn);
			const { interval: _interval, message: _message, ...rest } = o;
			const next: AtelierObject = computed.ok
				? {
						...rest,
						definition: computed.definition,
						provenance: 'text',
						status: 'ok',
						...(computed.interval !== undefined && { interval: computed.interval })
					}
				: { ...rest, definition: '', status: 'error', message: computed.message };
			const same =
				next.definition === o.definition &&
				next.status === o.status &&
				next.message === o.message &&
				(next as typeof o).interval === o.interval;
			if (!same) this.items[i] = next;
		});
	}

	/**
	 * La carte `f′` porte l'ensemble de f (lot 2 de
	 * `docs/archive/wip/atelier-intervalle-phase0.md`) : recopié à chaque recalcul, il
	 * suit f quand son ensemble change ou disparaît (I6). Jamais sauvegardé.
	 *
	 * Décision d : toute fonction porte aussi l'ensemble hérité des fonctions
	 * qu'elle cite (`inheritedInterval`, calculé par `citedIntervals`), et les
	 * conditions des composées qui l'ont donné (`inheritedConditions`, chantier
	 * composees).
	 */
	#inheritIntervals(
		inheritedDomains: ReadonlyMap<string, Domain>,
		inheritedConditions: ReadonlyMap<string, readonly string[]>
	): void {
		this.items.forEach((o, i) => {
			if (!isFunction(o)) return;
			const domain = inheritedDomains.get(o.name);
			const conditions = domain === undefined ? undefined : inheritedConditions.get(o.name);
			// Comparé par contenu : un objet neuf à chaque passage relancerait le
			// rendu de la carte et la synchronisation du tracé pour rien
			if (
				JSON.stringify(o.inheritedInterval) === JSON.stringify(domain) &&
				JSON.stringify(o.inheritedConditions) === JSON.stringify(conditions)
			) {
				return;
			}
			const { inheritedInterval: _stale, inheritedConditions: _staleConditions, ...rest } = o;
			this.items[i] =
				domain === undefined
					? rest
					: {
							...rest,
							inheritedInterval: domain,
							...(conditions !== undefined && { inheritedConditions: conditions })
						};
		});
		this.items.forEach((o, i) => {
			const derivative = derivativeOf(o.name);
			if (derivative === null || !isFunction(o)) return;
			const base = this.get(derivative.base);
			const inherited = base !== undefined && isFunction(base) ? base.interval : undefined;
			if (o.interval === inherited) return;
			const { interval: _dropped, ...rest } = o;
			this.items[i] = inherited === undefined ? rest : { ...rest, interval: inherited };
		});
	}

	/**
	 * Ce qu'une suite ne sait pas faire se DIT dès la définition (revue du lot 5a) :
	 *
	 * - un objet qui cite une récurrence comme une fonction (`f(x) = u(x) + 1`)
	 *   ne calcule rien — le moteur répondait en anglais ;
	 * - une récurrence qui n'est pas d'ordre 1 (`u(n-1)`), ou dont le premier
	 *   terme n'a pas de valeur, n'attend pas le premier calcul pour échouer.
	 *
	 * ⚠️ APRÈS les statuts, comme `#underivable` : `termsOf` lit des objets « ok ».
	 */
	#sequenceChecks(): void {
		const recurrences = new Set(
			this.items.filter((o) => isSequence(o) && o.mode === 'recurrence').map((o) => o.name)
		);
		this.items.forEach((o, i) => {
			if (o.status !== 'ok') return;
			const cited = this.cited(o.kind, o.definition, o.provenance)
				.map((r) => r.name)
				.find((r) => r !== o.name && recurrences.has(r));
			if (cited !== undefined) {
				this.items[i] = {
					...o,
					status: 'error',
					message: `« ${cited} » est une suite récurrente : « ${o.name} » ne peut pas s'en servir comme d'une fonction — ses termes se calculent un par un, comme ${cited}(5).`
				} as AtelierObject;
				return;
			}
			// Toute suite, explicite ou non : « ok » doit vouloir dire qu'elle se
			// calcule ET se trace — sinon la carte disait « ok » sur un graphique
			// vide (revue du lot 5b)
			if (isSequence(o)) {
				const terms = termsOf(this.#host, o.name, o.firstIndex);
				const message = !terms.ok
					? terms.message
					: graphLatexOf(this.#host, o.name) === null
						? `« ${o.name} » ne se calcule pas pour n = ${o.firstIndex}.`
						: null;
				if (message !== null) {
					this.items[i] = { ...o, status: 'error', message } as AtelierObject;
				}
			}
		});
	}

	/**
	 * Les constructions (lot 2, L1) : calculées par l'atelier, exactes. Ce qui ne
	 * se construit pas avec les valeurs du moment (deux points confondus, trois
	 * points alignés, une parallèle à un cercle) est en erreur et dit pourquoi ;
	 * ce qui en dépend aussi, jusqu'au point fixe (la propagation de
	 * `recomputeAll` est déjà passée).
	 */
	#constructions(): void {
		// Les objets cités AVANT ceux qui les citent (ordre de dépendance, pas celui
		// des cartes) : un objet qui cite une construction en échec dit toujours
		// « Dépend de « t », qui est en erreur. » (ou « En attente de « t » »), que sa
		// carte vienne avant ou après celle de t (revue du chantier perf, 2026-10-19)
		const order = this.#dependencyOrder();
		let changed = true;
		while (changed) {
			changed = false;
			// Un statut vient de changer : ce qui a été calculé avec l'ancien ne vaut plus
			this.#constructionMemo = null;
			this.#measureMemo = null;
			this.#astMemo = null;
			for (const i of order) {
				const o = this.items[i];
				if (o.status !== 'ok' || !isConstruction(o)) continue;
				const built = constructionOf(this.#host, o.name);
				if (built.ok) continue;
				// PR 3 : deux lignes qui ne se coupent pas (avec les valeurs du moment)
				// ATTENDENT — un curseur peut les faire se couper ; le reste est une erreur
				// Une infinité de points communs (deux cercles devenus égaux au glisser) aussi :
				// refusée à la saisie, elle ATTEND pendant le recalcul (revue de la PR 3)
				const status =
					built.reason === 'pending' || built.reason === 'infinite' ? 'pending' : 'error';
				this.items[i] = { ...o, status, message: built.message } as AtelierObject;
				changed = true;
				// Ce qui a été calculé avec l'ancien statut ne vaut plus, DÈS MAINTENANT :
				// un objet qui cite celui-ci le lira en échec (`usableObject`) au lieu de
				// reprendre son motif d'un mémo rempli plus tôt (par une mesure, en passant)
				this.#constructionMemo = null;
				this.#measureMemo = null;
				this.#astMemo = null;
			}
		}
	}

	/**
	 * Les indices des objets, chacun après ceux qu'il cite (parcours en
	 * profondeur ; à égalité, l'ordre des cartes). Un cycle ne boucle pas : ses
	 * objets sont déjà en erreur, l'ordre entre eux ne compte pas.
	 */
	#dependencyOrder(): number[] {
		const index = new Map(this.items.map((o, i) => [o.name, i]));
		const placed = new Set<number>();
		const visiting = new Set<number>();
		const order: number[] = [];
		const visit = (i: number): void => {
			if (placed.has(i) || visiting.has(i)) return;
			visiting.add(i);
			for (const ref of this.#refsOf(this.items[i])) {
				const cited = index.get(ref.name);
				if (cited !== undefined && cited !== i) visit(cited);
			}
			visiting.delete(i);
			placed.add(i);
			order.push(i);
		};
		this.items.forEach((_, i) => visit(i));
		return order;
	}

	/**
	 * Ce qui cite un objet mis en attente APRÈS la propagation de `recomputeAll`
	 * (PR 3 : une intersection vide, un point hors de son segment) attend avec
	 * lui, jusqu'au point fixe — une mesure `L = AE`, une fonction qui cite L.
	 * Sans `missing` : rien ne manque, il n'y a pas de curseur à offrir.
	 */
	#geometryWaits(deps: ReadonlyMap<string, readonly string[]>): void {
		const waiting = new Set(
			this.items.filter((o) => o.status === 'pending' && o.missing === undefined).map((o) => o.name)
		);
		if (waiting.size === 0) return;
		const before = new Set(waiting);
		this.spread(
			(name) =>
				this.get(name)?.status === 'ok' && (deps.get(name) ?? []).some((d) => waiting.has(d)),
			waiting
		);
		this.items.forEach((o, i) => {
			if (!waiting.has(o.name) || before.has(o.name)) return;
			const cause = (deps.get(o.name) ?? []).find((d) => waiting.has(d)) ?? '';
			this.items[i] = {
				...o,
				status: 'pending',
				message: `En attente de « ${cause} ».`
			} as AtelierObject;
		});
	}

	/**
	 * Une valeur dont les grandeurs ne se combinent pas (`3[min] + 2[km]`, ou
	 * `r + 2[m]` avec r = 3 s) est en erreur dès sa définition, avec le refus de
	 * Calcul ; ce qui la cite aussi, jusqu'au point fixe (demande de David du
	 * 2026-10-18 : avant, elle était « ok » et le refus attendait qu'on la cite).
	 */
	#quantityChecks(deps: ReadonlyMap<string, readonly string[]>): void {
		const cites = (name: string, names: ReadonlySet<string>) =>
			(deps.get(name) ?? []).some((d) => names.has(d));
		// Seules les valeurs qui portent une unité, écrite ou citée, sont relues :
		// relire toutes les valeurs à chaque recalcul coûtait ~65 ms pour 50 valeurs
		// (revue), à chaque cran d'un curseur
		const carrying = new Set(
			this.items
				.filter((o) => o.kind === 'value' && UNIT_WRITTEN.test(o.definition))
				.map((o) => o.name)
		);
		this.spread((n) => this.get(n)?.kind === 'value' && cites(n, carrying), carrying);

		const own = new Map<string, string>();
		for (const o of this.items) {
			if (o.status !== 'ok' || !carrying.has(o.name)) continue;
			const message = this.#quantityMessage(o.name);
			if (message !== null) own.set(o.name, message);
		}
		if (own.size === 0) return;

		// Ce qui cite une valeur en erreur, quel qu'en soit le type ; une valeur
		// fautive qui en cite une autre la désigne, quel que soit l'ordre de création
		const failing = new Set(own.keys());
		this.spread((n) => this.get(n)?.status === 'ok' && cites(n, failing), failing);
		this.items.forEach((o, i) => {
			if (!failing.has(o.name)) return;
			const culprits = (deps.get(o.name) ?? []).filter((d) => failing.has(d));
			const message = culprits.length > 0 ? brokenMessage(culprits) : own.get(o.name)!;
			this.items[i] = { ...o, status: 'error', message } as AtelierObject;
		});
	}

	/** Le refus de dimension d'une valeur, en français, ou `null`. */
	#quantityMessage(name: string): string | null {
		const substituted = substitutedAstOf(this.#host, name);
		if (!substituted.ok) return null;
		// Jugée sur l'arbre, pas sur son texte : `toCustom` écrit `3[m]*π/2` en `\pi:/2`, illisible
		const ast = substituted.ast;
		// Une lettre libre (un curseur, une inconnue) : rien à juger ici
		if (findNodes(ast, isUnit).length === 0) return null;
		if (getVariables(ast).size > 0) return null;
		return quantityProblem(ast);
	}

	/**
	 * Une carte `f′` dont la dérivée ne se calcule pas (`f` = |x|) passe en
	 * erreur, avec le message de `expressionOf` (revue du lot 3a, B1).
	 *
	 * ⚠️ APRÈS les statuts : `expressionOf` refuse un objet qui n'est pas « ok »,
	 * il faut donc que le statut de lecture soit posé. On ne remplace que les
	 * objets qui changent, pour ne pas re-rendre toute la liste.
	 */
	#underivable(): void {
		this.items.forEach((o, i) => {
			// `g(x) = f⁻¹(x)` aussi : f devenue non bijective, g dit pourquoi
			const follows = derivativeOf(o.name) !== null || citesReciprocal(this.#host, o.definition);
			if (o.status !== 'ok' || !follows) return;
			const read = expressionOf(this.#host, o.name);
			if (!read.ok) {
				this.items[i] = { ...o, status: 'error', message: read.message } as AtelierObject;
			}
		});
	}

	/** Étendre un ensemble jusqu'au point fixe, selon un critère de contagion. */
	private spread(caught: (name: string) => boolean, into: Set<string>): void {
		let changed = true;
		while (changed) {
			changed = false;
			for (const o of this.items) {
				if (into.has(o.name)) continue;
				if (caught(o.name)) {
					into.add(o.name);
					changed = true;
				}
			}
		}
	}
}
