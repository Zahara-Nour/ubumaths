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
 * (`build`) et le recalcul des états (`recomputeAll`). Créer, modifier, renommer,
 * supprimer (A2), la grille (A3), photo et restauration (A4), l'affichage (A5)
 * sont encore dans `atelier.svelte.ts`. Les calculateurs voisins (`engine.ts`,
 * `construction.ts`, `measures.ts`, `reciprocal.ts`) reçoivent encore l'`Atelier`
 * (`#host`) : ils recevront la mémoire en A6.
 */

import {
	MAX_FIGURE_OBJECTS,
	isFigureObject,
	isFunction,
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
import { derivativeOf, hasObjectNameShape, reciprocalOf } from '#lib/atelier/names.ts';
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
	referencesOf
} from '#lib/atelier/parse.ts';
import { expressionOf, graphLatexOf, substitutedAstOf, termsOf } from '#lib/atelier/engine.ts';
import { isUnit } from '#lib/mathAST/guards.ts';
import { findNodes } from '#lib/mathAST/transforms.ts';
import { INTERNAL_LETTER } from '#lib/atelier/letter.ts';
import { perfSwitches } from '#lib/atelier/perf-switches.ts';
import {
	checkInterval,
	checkPieces,
	piecesNamesOf,
	citedIntervals,
	intervalNamesOf,
	outsideIntervalRefusal,
	readInterval,
	type IntervalValues
} from '#lib/atelier/interval.ts';
import { piecesOf } from '#lib/atelier/piecewise.ts';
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

/**
 * Le rangement que l'outil prête à sa mémoire : la liste des objets, dans leur
 * ordre de création, et le compteur de modifications. La mémoire lit et écrit
 * par là, et seulement par là.
 */
export interface ObjectStore {
	items: AtelierObject[];
	revision: number;
}

export class ObjectMemory {
	readonly #store: ObjectStore;
	/** L'outil qui porte cette mémoire, pour les calculateurs qui le lisent encore (jusqu'à A6). */
	readonly #host: Atelier;
	/** Ce que l'outil recalcule une fois les états posés (la grille de l'Atelier, jusqu'à A3). */
	readonly #afterStatuses: () => void;

	constructor(store: ObjectStore, host: Atelier, afterStatuses: () => void) {
		this.#store = store;
		this.#host = host;
		this.#afterStatuses = afterStatuses;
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
		this.#afterStatuses();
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
