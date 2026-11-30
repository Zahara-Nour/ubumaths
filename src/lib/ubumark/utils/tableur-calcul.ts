/**
 * Bloc ```tableur — le calculateur de formules
 * =============================================
 *
 * Un petit tableur PROPRE AU BLOC (décision C de David, 2026-11-30, journal
 * `docs/wip/outil-formule-tableur-progress.md` § Décision) : le tableur de l'Atelier pesait
 * 120 Ko (gzip) dans le code de correction chargé par toutes les pages de questions. Aucun
 * import de `src/lib/atelier/`.
 *
 * Ce qu'il lit, après `=` : nombres (virgule ou point décimal), cellules `A2`, `$A$2`, `A$2`,
 * plages `B2:B8` et colonnes `A:A` (dans une fonction), textes entre guillemets, `+ - * / ^`
 * (`^` à droite : `2^3^2` = 2^9 ; moins unaire moins fort que `^` : `-A2^2` = −(A2²), comme en
 * mathématiques), parenthèses, fonctions SOMME, MOYENNE, MEDIANE, MIN, MAX, SI (comparaison
 * `= <> < <= > >=`, résultats nombres ou textes), ARRONDI(x;n) ; arguments séparés par `;`.
 *
 * Valeurs EXACTES : fractions d'entiers (`BigInt`), `=A2/3` ≠ `=A2*0,33`. Seule une puissance
 * d'exposant non entier (ou d'exposant trop grand) rend une valeur approchée.
 *
 * Borné : 200 caractères au plus (`CALCUL_LONGUEUR_MAX`), profondeur de lecture limitée ;
 * `calculerCellules` ne lève jamais, chaque cellule porte sa valeur ou son erreur.
 *
 * @module ubumark/utils/tableur-calcul
 */

// ============================================================================
// TYPES
// ============================================================================

/** Une fraction irréductible, dénominateur positif */
export interface Rationnel {
	readonly n: bigint;
	readonly d: bigint;
}

/** Ce que vaut une cellule : rien, un nombre, un mot, ou une erreur (avec sa phrase) */
export type CellValue =
	| { readonly kind: 'empty'; readonly message?: string }
	| {
			readonly kind: 'number';
			/** La valeur approchée (tris, écarts) */
			readonly value: number;
			/** La valeur exacte ; null : approchée seulement */
			readonly exact: Rationnel | null;
			/** Ce que montre la cellule : `14`, `2,5`, `7/3`, `≈ 1,4142` */
			readonly shown: string;
	  }
	| { readonly kind: 'word'; readonly text: string }
	| {
			readonly kind: 'error';
			readonly label: 'erreur' | 'cycle';
			readonly message: string;
	  };

type Nombre = { readonly exact: Rationnel } | { readonly approche: number };

type Valeur =
	{ readonly k: 'nombre'; readonly v: Nombre } | { readonly k: 'texte'; readonly s: string };

type Comparaison = '=' | '<>' | '<' | '<=' | '>' | '>=';

type Noeud =
	| { readonly t: 'nombre'; readonly v: Rationnel }
	| { readonly t: 'texte'; readonly s: string }
	| { readonly t: 'cellule'; readonly a: string }
	| {
			readonly t: 'plage';
			readonly c1: string;
			readonly c2: string;
			/** null : colonnes entières (`A:A`) */
			readonly l1: number | null;
			readonly l2: number | null;
	  }
	| { readonly t: 'oppose'; readonly e: Noeud }
	| {
			readonly t: 'op';
			readonly op: '+' | '-' | '*' | '/' | '^';
			readonly g: Noeud;
			readonly d: Noeud;
	  }
	| { readonly t: 'compare'; readonly op: Comparaison; readonly g: Noeud; readonly d: Noeud }
	| { readonly t: 'fonction'; readonly nom: Fonction; readonly args: readonly Noeud[] };

type Fonction = 'SOMME' | 'MOYENNE' | 'MEDIANE' | 'MIN' | 'MAX' | 'SI' | 'ARRONDI';

type Jeton =
	| { readonly t: 'nombre'; readonly v: Rationnel }
	| { readonly t: 'texte'; readonly s: string }
	| { readonly t: 'cellule'; readonly c: string; readonly l: number }
	| { readonly t: 'colonnes'; readonly c1: string; readonly c2: string }
	| { readonly t: 'nom'; readonly s: string }
	| { readonly t: 'op'; readonly s: '+' | '-' | '*' | '/' | '^' }
	| { readonly t: 'compare'; readonly s: Comparaison }
	| { readonly t: '(' | ')' | ';' | ':' };

// ============================================================================
// CONSTANTES ET MESSAGES
// ============================================================================

/** Au-delà, une formule n'est pas lue */
export const CALCUL_LONGUEUR_MAX = 200;

/** Profondeur de lecture : parenthèses, fonctions, moins unaires imbriqués */
const PROFONDEUR_MAX = 40;

/** Au-delà de cet exposant, la puissance est approchée (les entiers grossiraient sans fin) */
const EXPOSANT_EXACT_MAX = 64;

/** Au-delà de ce nombre de caractères, l'écriture exacte cède la place à `≈` */
const ECRITURE_EXACTE_MAX = 12;

export const CALCUL_ILLISIBLE = 'Je n’ai pas su lire cette formule.';
const TROP_LONGUE = `La formule est trop longue : ${CALCUL_LONGUEUR_MAX} caractères au plus.`;
const PLAGE_SEULE = 'Une plage s’utilise dans une fonction, par exemple =SOMME(A1:A3).';
const COMPARAISON_SEULE = 'Une comparaison s’utilise dans SI, par exemple =SI(A2>=10;"oui";"non").';
const DIVISION_PAR_ZERO = 'Division par zéro.';
const PAS_REEL = 'Le résultat n’est pas un nombre réel.';
const TROP_GRAND = 'Le résultat est trop grand.';

const FONCTIONS: readonly Fonction[] = [
	'SOMME',
	'MOYENNE',
	'MEDIANE',
	'MIN',
	'MAX',
	'SI',
	'ARRONDI'
];

/** Ce que les fonctions de statistique font d'une liste vide */
const LISTE_VIDE: Partial<Record<Fonction, string>> = {
	MOYENNE: 'MOYENNE ne trouve aucun nombre dans ses cellules.',
	MEDIANE: 'MEDIANE ne trouve aucun nombre dans ses cellules.',
	MIN: 'MIN ne trouve aucun nombre dans ses cellules.',
	MAX: 'MAX ne trouve aucun nombre dans ses cellules.'
};

/** Une erreur de lecture ou de calcul, rattrapée cellule par cellule */
class Refus extends Error {
	constructor(
		message: string,
		readonly genre: 'erreur' | 'cycle' | 'vide' = 'erreur'
	) {
		super(message);
	}
}

// ============================================================================
// FRACTIONS
// ============================================================================

const ZERO: Rationnel = { n: 0n, d: 1n };

function pgcd(a: bigint, b: bigint): bigint {
	let x = a < 0n ? -a : a;
	let y = b < 0n ? -b : b;
	while (y !== 0n) [x, y] = [y, x % y];
	return x;
}

function fraction(n: bigint, d: bigint): Rationnel {
	if (d === 0n) throw new Refus(DIVISION_PAR_ZERO);
	const signe = d < 0n ? -1n : 1n;
	const g = pgcd(n, d) || 1n;
	return { n: (signe * n) / g, d: (signe * d) / g };
}

const plus = (a: Rationnel, b: Rationnel) => fraction(a.n * b.d + b.n * a.d, a.d * b.d);
const moins = (a: Rationnel, b: Rationnel) => fraction(a.n * b.d - b.n * a.d, a.d * b.d);
const fois = (a: Rationnel, b: Rationnel) => fraction(a.n * b.n, a.d * b.d);
const divise = (a: Rationnel, b: Rationnel) => fraction(a.n * b.d, a.d * b.n);
const compare = (a: Rationnel, b: Rationnel) => {
	const x = a.n * b.d - b.n * a.d;
	return x < 0n ? -1 : x > 0n ? 1 : 0;
};
const versNombre = (r: Rationnel) => Number(r.n) / Number(r.d);

/** `2,5` → 5/2 ; `-3` → −3 */
function lireDecimal(texte: string): Rationnel {
	const [entier, decimales = ''] = texte.replace(',', '.').split('.');
	const negatif = entier.startsWith('-');
	const chiffres = BigInt(`${entier.replace('-', '')}${decimales}` || '0');
	return fraction(negatif ? -chiffres : chiffres, 10n ** BigInt(decimales.length));
}

/** Le nombre écrit dans une cellule (`7`, `2,5`, `−3`, `1/4`) ; null : pas un nombre */
export function nombreEcrit(texte: string): Rationnel | null {
	const t = texte.trim().replaceAll('−', '-').replaceAll('{,}', ',');
	if (/^-?\d+(?:[.,]\d+)?$/.test(t)) return lireDecimal(t);
	const m = /^(-?\d+)\s*\/\s*(\d+)$/.exec(t);
	if (m && BigInt(m[2]) !== 0n) return fraction(BigInt(m[1]), BigInt(m[2]));
	return null;
}

/** Une fraction écrite : décimal à la française quand il est fini (`2,5`), sinon `7/3` */
function ecrireExact(r: Rationnel): string {
	let d = r.d;
	while (d % 2n === 0n) d /= 2n;
	while (d % 5n === 0n) d /= 5n;
	if (d !== 1n) {
		const ecrit = `${r.n}/${r.d}`;
		return ecrit.length <= ECRITURE_EXACTE_MAX ? ecrit : ecrireApproche(versNombre(r));
	}
	if (r.d === 1n) return `${r.n}`;
	// Décimal fini : autant de chiffres que la plus grande puissance de 2 ou 5 du dénominateur
	let chiffres = 0;
	let p = 1n;
	while ((r.n * p) % r.d !== 0n) {
		p *= 10n;
		chiffres++;
	}
	const entier = (r.n * p) / r.d;
	const signe = entier < 0n ? '-' : '';
	const abs = (entier < 0n ? -entier : entier).toString().padStart(chiffres + 1, '0');
	return `${signe}${abs.slice(0, -chiffres)},${abs.slice(-chiffres)}`;
}

function ecrireApproche(x: number): string {
	const arrondi = Number(x.toFixed(4));
	return `≈ ${String(arrondi).replace('.', ',')}`;
}

// ============================================================================
// NOMBRES (EXACTS OU APPROCHÉS)
// ============================================================================

const approche = (x: Nombre): number => ('exact' in x ? versNombre(x.exact) : x.approche);

function fini(x: number): Nombre {
	if (Number.isNaN(x)) throw new Refus(PAS_REEL);
	if (!Number.isFinite(x)) throw new Refus(TROP_GRAND);
	return { approche: x };
}

function operer(op: '+' | '-' | '*' | '/', a: Nombre, b: Nombre): Nombre {
	if ('exact' in a && 'exact' in b) {
		const f = { '+': plus, '-': moins, '*': fois, '/': divise }[op];
		return { exact: f(a.exact, b.exact) };
	}
	const x = approche(a);
	const y = approche(b);
	if (op === '/' && y === 0) throw new Refus(DIVISION_PAR_ZERO);
	return fini(op === '+' ? x + y : op === '-' ? x - y : op === '*' ? x * y : x / y);
}

function puissance(a: Nombre, b: Nombre): Nombre {
	if ('exact' in a && 'exact' in b && b.exact.d === 1n) {
		const e = b.exact.n;
		const abs = e < 0n ? -e : e;
		if (abs <= BigInt(EXPOSANT_EXACT_MAX)) {
			if (a.exact.n === 0n && e < 0n) throw new Refus(DIVISION_PAR_ZERO);
			const p = fraction(a.exact.n ** abs, a.exact.d ** abs);
			return { exact: e < 0n ? divise({ n: 1n, d: 1n }, p) : p };
		}
	}
	const x = approche(a);
	const y = approche(b);
	if (x === 0 && y < 0) throw new Refus(DIVISION_PAR_ZERO);
	return fini(x ** y);
}

function comparer(a: Nombre, b: Nombre): number {
	if ('exact' in a && 'exact' in b) return compare(a.exact, b.exact);
	const x = approche(a);
	const y = approche(b);
	return x < y ? -1 : x > y ? 1 : 0;
}

/** ARRONDI(x;n) : au plus proche, la moitié loin de zéro (comme un tableur) */
function arrondi(a: Nombre, chiffres: number): Nombre {
	if ('approche' in a) {
		const p = 10 ** chiffres;
		return fini((Math.sign(a.approche) * Math.round(Math.abs(a.approche) * p)) / p);
	}
	const p = 10n ** BigInt(Math.abs(chiffres));
	const echelle = chiffres >= 0 ? fraction(p, 1n) : fraction(1n, p);
	const x = fois(a.exact, echelle);
	const abs = x.n < 0n ? -x.n : x.n;
	const entier = (2n * abs + x.d) / (2n * x.d);
	return { exact: divise(fraction(x.n < 0n ? -entier : entier, 1n), echelle) };
}

function enValeur(x: Nombre): CellValue {
	if ('exact' in x) {
		return {
			kind: 'number',
			value: versNombre(x.exact),
			exact: x.exact,
			shown: ecrireExact(x.exact)
		};
	}
	return { kind: 'number', value: x.approche, exact: null, shown: ecrireApproche(x.approche) };
}

// ============================================================================
// LECTURE
// ============================================================================

/** Les jetons d'une formule (sans son `=`), déjà mise en capitales hors des guillemets */
function jetons(texte: string): Jeton[] {
	const sortie: Jeton[] = [];
	let i = 0;
	while (i < texte.length) {
		const reste = texte.slice(i);
		const espace = /^\s+/.exec(reste);
		if (espace) {
			i += espace[0].length;
			continue;
		}
		const nombre = /^\d+(?:[.,]\d+)?/.exec(reste);
		if (nombre) {
			sortie.push({ t: 'nombre', v: lireDecimal(nombre[0]) });
			i += nombre[0].length;
			continue;
		}
		const texteLu = /^"([^"]*)"/.exec(reste);
		if (texteLu) {
			sortie.push({ t: 'texte', s: texteLu[1] });
			i += texteLu[0].length;
			continue;
		}
		const cellule = /^\$?([A-Z])\$?([1-9]\d*)(?![A-Z0-9_.(])/.exec(reste);
		if (cellule) {
			sortie.push({ t: 'cellule', c: cellule[1], l: Number(cellule[2]) });
			i += cellule[0].length;
			continue;
		}
		const colonnes = /^\$?([A-Z])\s*:\s*\$?([A-Z])(?![A-Z0-9_.($])/.exec(reste);
		if (colonnes) {
			sortie.push({ t: 'colonnes', c1: colonnes[1], c2: colonnes[2] });
			i += colonnes[0].length;
			continue;
		}
		const nom = /^[A-ZÀ-Ý][A-ZÀ-Ý0-9_.]*/.exec(reste);
		if (nom) {
			sortie.push({ t: 'nom', s: nom[0] });
			i += nom[0].length;
			continue;
		}
		const compare = /^(<>|<=|>=|=|<|>)/.exec(reste);
		if (compare) {
			sortie.push({ t: 'compare', s: compare[1] as Comparaison });
			i += compare[1].length;
			continue;
		}
		const c = reste[0];
		if (c === '+' || c === '-' || c === '*' || c === '/' || c === '^')
			sortie.push({ t: 'op', s: c });
		else if (c === '(' || c === ')' || c === ';' || c === ':') sortie.push({ t: c });
		else throw new Refus(CALCUL_ILLISIBLE);
		i++;
	}
	return sortie;
}

/** Lecture descendante, bornée en profondeur */
class Lecteur {
	private i = 0;
	private profondeur = 0;

	constructor(private readonly j: readonly Jeton[]) {}

	lire(): Noeud {
		const noeud = this.somme();
		const suivant = this.j[this.i];
		if (suivant?.t === 'compare') throw new Refus(COMPARAISON_SEULE);
		if (suivant !== undefined) throw new Refus(CALCUL_ILLISIBLE);
		return noeud;
	}

	private voir(): Jeton | undefined {
		return this.j[this.i];
	}

	private prendre(): Jeton {
		const jeton = this.j[this.i++];
		if (jeton === undefined) throw new Refus(CALCUL_ILLISIBLE);
		return jeton;
	}

	private attendre(t: '(' | ')' | ';'): void {
		if (this.prendre().t !== t) throw new Refus(CALCUL_ILLISIBLE);
	}

	private plusProfond<T>(lire: () => T): T {
		if (++this.profondeur > PROFONDEUR_MAX) throw new Refus(CALCUL_ILLISIBLE);
		try {
			return lire();
		} finally {
			this.profondeur--;
		}
	}

	private somme(): Noeud {
		let g = this.produit();
		for (let j = this.voir(); j?.t === 'op' && (j.s === '+' || j.s === '-'); j = this.voir()) {
			this.i++;
			g = { t: 'op', op: j.s, g, d: this.produit() };
		}
		return g;
	}

	private produit(): Noeud {
		let g = this.unaire();
		for (let j = this.voir(); j?.t === 'op' && (j.s === '*' || j.s === '/'); j = this.voir()) {
			this.i++;
			g = { t: 'op', op: j.s, g, d: this.unaire() };
		}
		return g;
	}

	/** Moins unaire, moins fort que `^` : `-A2^2` = −(A2²) */
	private unaire(): Noeud {
		const j = this.voir();
		if (j?.t === 'op' && (j.s === '-' || j.s === '+')) {
			this.i++;
			const e = this.plusProfond(() => this.unaire());
			return j.s === '-' ? { t: 'oppose', e } : e;
		}
		return this.puissance();
	}

	/** `^` à droite : `2^3^2` = 2^(3^2) ; exposant signé permis (`2^-1`) */
	private puissance(): Noeud {
		const base = this.primaire();
		const j = this.voir();
		if (j?.t === 'op' && j.s === '^') {
			this.i++;
			return { t: 'op', op: '^', g: base, d: this.plusProfond(() => this.unaire()) };
		}
		return base;
	}

	private primaire(): Noeud {
		const j = this.prendre();
		switch (j.t) {
			case 'nombre':
				return { t: 'nombre', v: j.v };
			case 'texte':
				return { t: 'texte', s: j.s };
			case 'colonnes':
				return { t: 'plage', c1: j.c1, c2: j.c2, l1: null, l2: null };
			case 'cellule': {
				if (this.voir()?.t !== ':') return { t: 'cellule', a: `${j.c}${j.l}` };
				this.i++;
				const fin = this.prendre();
				if (fin.t !== 'cellule') throw new Refus(CALCUL_ILLISIBLE);
				return { t: 'plage', c1: j.c, c2: fin.c, l1: j.l, l2: fin.l };
			}
			case '(': {
				const e = this.plusProfond(() => this.somme());
				this.attendre(')');
				return e;
			}
			case 'nom':
				return this.fonction(j.s);
			default:
				throw new Refus(CALCUL_ILLISIBLE);
		}
	}

	private fonction(nom: string): Noeud {
		const lu = nom === 'MÉDIANE' ? 'MEDIANE' : nom;
		const fonction = FONCTIONS.find((f) => f === lu);
		if (this.voir()?.t !== '(') {
			throw new Refus(fonction ? CALCUL_ILLISIBLE : `Je ne connais pas « ${nom} ».`);
		}
		if (fonction === undefined) throw new Refus(`Je ne connais pas la fonction ${nom}.`);
		this.i++;
		return this.plusProfond(() => {
			const args: Noeud[] = [];
			if (this.voir()?.t !== ')') {
				args.push(fonction === 'SI' ? this.condition() : this.somme());
				while (this.voir()?.t === ';') {
					this.i++;
					args.push(this.somme());
				}
			}
			this.attendre(')');
			return { t: 'fonction', nom: fonction, args };
		});
	}

	/** Le premier argument de SI : une comparaison, ou une expression */
	private condition(): Noeud {
		const g = this.somme();
		const j = this.voir();
		if (j?.t !== 'compare') return g;
		this.i++;
		return { t: 'compare', op: j.s, g, d: this.somme() };
	}
}

/**
 * Une formule tapée, prête à lire : `×` → `*`, `÷` → `/`, `−` → `-`, guillemets courbes et
 * `≤ ≥ ≠` ramenés au tableur, tout en capitales hors des textes entre guillemets
 * (`=moyenne(b2:b8)` → `=MOYENNE(B2:B8)`)
 */
export function normaliserFormule(texte: string): string {
	return texte
		.trim()
		.replace(/[“”„«»]/g, '"')
		.split('"')
		.map((morceau, i) =>
			i % 2 === 1
				? morceau
				: morceau
						.replaceAll('×', '*')
						.replaceAll('÷', '/')
						.replaceAll('−', '-')
						.replaceAll('–', '-')
						.replaceAll('≤', '<=')
						.replaceAll('≥', '>=')
						.replaceAll('≠', '<>')
						.toUpperCase()
		)
		.join('"');
}

/** Formule (avec son `=`) → arbre ; lève `Refus` si elle ne se lit pas */
function lireFormule(formule: string): Noeud {
	const texte = normaliserFormule(formule);
	if (texte.length > CALCUL_LONGUEUR_MAX) throw new Refus(TROP_LONGUE);
	if (!texte.startsWith('=')) throw new Refus(CALCUL_ILLISIBLE);
	return new Lecteur(jetons(texte.slice(1))).lire();
}

// ============================================================================
// CALCUL D'UNE FEUILLE
// ============================================================================

const LETTRES = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

/**
 * Les valeurs de toutes les cellules formules d'une feuille (texte de chaque cellule non
 * vide). Ne lève jamais : une cellule illisible, en cycle, qui cite une cellule vide… porte
 * son erreur.
 */
export function calculerCellules(textes: ReadonlyMap<string, string>): Map<string, CellValue> {
	const valeurs = new Map<string, CellValue>();
	const enCours = new Set<string>();

	const valeurDe = (adresse: string): CellValue => {
		const connue = valeurs.get(adresse);
		if (connue !== undefined) return connue;
		const texte = textes.get(adresse) ?? '';
		if (!texte.trimStart().startsWith('=')) return valeurEcrite(texte);
		if (enCours.has(adresse)) {
			throw new Refus(`Cycle : ${adresse} dépend d’elle-même.`, 'cycle');
		}
		enCours.add(adresse);
		let valeur: CellValue;
		try {
			valeur = evaluerCellule(texte);
		} catch (e) {
			valeur = enErreur(e);
		} finally {
			enCours.delete(adresse);
		}
		valeurs.set(adresse, valeur);
		return valeur;
	};

	/** Une cellule citée dans un calcul : son nombre ou son mot, sinon une erreur */
	const citee = (adresse: string): Valeur => {
		const v = valeurDe(adresse);
		switch (v.kind) {
			case 'number':
				return { k: 'nombre', v: v.exact ? { exact: v.exact } : { approche: v.value } };
			case 'word':
				return { k: 'texte', s: v.text };
			case 'empty':
				throw new Refus(`${adresse} est vide.`, 'vide');
			case 'error':
				if (v.label === 'cycle') throw new Refus(v.message, 'cycle');
				throw new Refus(`${adresse} est en erreur : ${v.message}`);
		}
	};

	/** Les adresses d'une plage : les cellules de la feuille qu'elle couvre */
	const couvertes = (p: Extract<Noeud, { t: 'plage' }>): string[] => {
		const [c1, c2] = [p.c1, p.c2].sort();
		const [l1, l2] =
			p.l1 === null || p.l2 === null ? [1, Infinity] : [p.l1, p.l2].sort((a, b) => a - b);
		const dedans: string[] = [];
		for (let c = LETTRES.indexOf(c1); c <= LETTRES.indexOf(c2); c++) {
			const colonne = LETTRES[c];
			const lignes = [...textes.keys()]
				.map((a) => /^([A-Z])(\d+)$/.exec(a))
				.filter((m): m is RegExpExecArray => m !== null && m[1] === colonne)
				.map((m) => Number(m[2]))
				.filter((l) => l >= l1 && l <= l2)
				.sort((a, b) => a - b);
			for (const l of lignes) dedans.push(`${colonne}${l}`);
		}
		return dedans;
	};

	/** Les nombres d'un argument de SOMME, MOYENNE… : mots et cellules vides ignorés */
	const nombresDe = (nom: Fonction, arg: Noeud): Nombre[] => {
		const adresses = arg.t === 'plage' ? couvertes(arg) : arg.t === 'cellule' ? [arg.a] : null;
		if (adresses === null) {
			const v = calculer(arg);
			if (v.k !== 'nombre') throw new Refus(`${nom} calcule avec des nombres.`);
			return [v.v];
		}
		const nombres: Nombre[] = [];
		for (const adresse of adresses) {
			const v = valeurDe(adresse);
			if (v.kind === 'number') nombres.push(v.exact ? { exact: v.exact } : { approche: v.value });
			else if (v.kind === 'error') {
				if (v.label === 'cycle') throw new Refus(v.message, 'cycle');
				throw new Refus(`${adresse} est en erreur : ${v.message}`);
			}
		}
		return nombres;
	};

	const nombre = (n: Noeud): Nombre => {
		const v = calculer(n);
		if (v.k === 'texte') {
			if (n.t === 'cellule') {
				throw new Refus(`${n.a} contient un mot (${v.s}) : une formule calcule avec des nombres.`);
			}
			throw new Refus(`« ${v.s} » est un mot : une formule calcule avec des nombres.`);
		}
		return v.v;
	};

	const fonction = (nom: Fonction, args: readonly Noeud[]): Valeur => {
		if (nom === 'SI') {
			if (args.length !== 3) {
				throw new Refus('SI attend trois parties : =SI(A2>=10;"admis";"refusé").');
			}
			return vrai(args[0]) ? calculer(args[1]) : calculer(args[2]);
		}
		if (nom === 'ARRONDI') {
			if (args.length !== 2) throw new Refus('ARRONDI attend deux parties : =ARRONDI(A2;1).');
			const n = nombre(args[1]);
			const chiffres = approche(n);
			if (!Number.isInteger(chiffres) || Math.abs(chiffres) > 10) {
				throw new Refus(
					'ARRONDI(x;n) : n est un nombre entier de chiffres, par exemple =ARRONDI(A2;1).'
				);
			}
			return { k: 'nombre', v: arrondi(nombre(args[0]), chiffres) };
		}
		if (args.length === 0) throw new Refus(`${nom} attend des nombres : =${nom}(B2:B8).`);
		const liste = args.flatMap((a) => nombresDe(nom, a));
		if (liste.length === 0) {
			const vide = LISTE_VIDE[nom];
			if (vide) throw new Refus(vide);
			return { k: 'nombre', v: { exact: ZERO } };
		}
		if (nom === 'SOMME') {
			return {
				k: 'nombre',
				v: liste.reduce((s, x) => operer('+', s, x), { exact: ZERO } as Nombre)
			};
		}
		if (nom === 'MOYENNE') {
			const somme = liste.reduce((s, x) => operer('+', s, x), { exact: ZERO } as Nombre);
			return { k: 'nombre', v: operer('/', somme, { exact: fraction(BigInt(liste.length), 1n) }) };
		}
		const tries = [...liste].sort(comparer);
		if (nom === 'MIN') return { k: 'nombre', v: tries[0] };
		if (nom === 'MAX') return { k: 'nombre', v: tries[tries.length - 1] };
		const milieu = Math.floor(tries.length / 2);
		if (tries.length % 2 === 1) return { k: 'nombre', v: tries[milieu] };
		const deux = operer('+', tries[milieu - 1], tries[milieu]);
		return { k: 'nombre', v: operer('/', deux, { exact: fraction(2n, 1n) }) };
	};

	/** La condition de SI : une comparaison (nombres entre eux, mots entre eux), ou un nombre non nul */
	const vrai = (n: Noeud): boolean => {
		if (n.t !== 'compare') {
			const v = calculer(n);
			if (v.k !== 'nombre') throw new Refus('La condition de SI compare deux choses : A2>=10.');
			return comparer(v.v, { exact: ZERO }) !== 0;
		}
		const g = calculer(n.g);
		const d = calculer(n.d);
		let c: number;
		if (g.k === 'nombre' && d.k === 'nombre') c = comparer(g.v, d.v);
		else if (g.k === 'texte' && d.k === 'texte') {
			const x = g.s.toLowerCase();
			const y = d.s.toLowerCase();
			c = x < y ? -1 : x > y ? 1 : 0;
		} else if (n.op === '=' || n.op === '<>') return n.op === '<>';
		else throw new Refus('SI ne compare pas un mot et un nombre.');
		switch (n.op) {
			case '=':
				return c === 0;
			case '<>':
				return c !== 0;
			case '<':
				return c < 0;
			case '<=':
				return c <= 0;
			case '>':
				return c > 0;
			case '>=':
				return c >= 0;
		}
	};

	const calculer = (n: Noeud): Valeur => {
		switch (n.t) {
			case 'nombre':
				return { k: 'nombre', v: { exact: n.v } };
			case 'texte':
				return { k: 'texte', s: n.s };
			case 'cellule':
				return citee(n.a);
			case 'plage':
				throw new Refus(PLAGE_SEULE);
			case 'compare':
				throw new Refus(COMPARAISON_SEULE);
			case 'oppose':
				return { k: 'nombre', v: operer('-', { exact: ZERO }, nombre(n.e)) };
			case 'op':
				if (n.op === '^') return { k: 'nombre', v: puissance(nombre(n.g), nombre(n.d)) };
				return { k: 'nombre', v: operer(n.op, nombre(n.g), nombre(n.d)) };
			case 'fonction':
				return fonction(n.nom, n.args);
		}
	};

	const evaluerCellule = (texte: string): CellValue => {
		const v = calculer(lireFormule(texte));
		return v.k === 'texte' ? { kind: 'word', text: v.s } : enValeur(v.v);
	};

	for (const [adresse, texte] of textes) {
		if (!texte.trimStart().startsWith('=')) continue;
		try {
			valeurDe(adresse);
		} catch (e) {
			// Un cycle remonté jusqu'à la cellule qui l'a commencé
			valeurs.set(adresse, enErreur(e));
		}
	}
	return valeurs;
}

/** La valeur d'une cellule écrite : rien, un nombre ou un mot */
function valeurEcrite(texte: string): CellValue {
	if (texte.trim() === '') return { kind: 'empty' };
	const r = nombreEcrit(texte);
	if (r === null) return { kind: 'word', text: texte.trim() };
	return { kind: 'number', value: versNombre(r), exact: r, shown: texte.trim() };
}

/** Une erreur rattrapée : sa phrase ; toute autre exception devient « illisible » */
function enErreur(e: unknown): CellValue {
	if (e instanceof Refus) {
		if (e.genre === 'vide') return { kind: 'empty', message: e.message };
		return { kind: 'error', label: e.genre === 'cycle' ? 'cycle' : 'erreur', message: e.message };
	}
	return { kind: 'error', label: 'erreur', message: CALCUL_ILLISIBLE };
}

/** Deux nombres exacts égaux */
export function memesRationnels(a: Rationnel, b: Rationnel): boolean {
	return a.n === b.n && a.d === b.d;
}
