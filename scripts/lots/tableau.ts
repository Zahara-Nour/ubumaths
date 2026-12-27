/**
 * Tableau de lots tenu dans un fichier Markdown : ce qui se décide sans git ni tmux
 * =================================================================================
 *
 * Commun à `pnpm outils` (docs/wip/outils-lots.md), `pnpm classiques`
 * (docs/wip/classiques-lots.md) et `pnpm objectifs` (docs/wip/objectifs-lots.md). Un tableau à cinq colonnes : le nom du lot entre accents
 * graves, deux colonnes propres au tableau, « Pris par », « Notes ». « Pris par » est vide,
 * `<sujet du chantier> (AAAA-MM-JJ)` ou `fait (…)` ; des notes qui commencent par « attend »
 * retiennent le lot. Tests : `scripts/__tests__/outils.test.ts` et `classiques-lots.test.ts`.
 */

// Types

export type Etat = 'libre' | 'en-cours' | 'fait';

export interface LigneDeLot {
	nom: string;
	/** Les cinq cellules, dans l'ordre du tableau */
	cellules: string[];
	prisPar: string;
	notes: string;
	etat: Etat;
	/** « Notes » commence par « attend » : le lot attend quelque chose */
	attend: boolean;
	/** Index de la ligne dans le fichier */
	ligne: number;
}

export type Commande =
	| { action: 'liste' }
	| { action: 'reserver'; lot: string; essai: boolean }
	| { action: 'lancer'; lots: string[]; essai: boolean };

export interface Choix<L> {
	pris: L[];
	/** Lots nommés ou passés, avec la raison */
	refus: { nom: string; raison: string }[];
}

export interface ReglesDeChoix<L> {
	maxEnCours: number;
	/** Un seul lot de cette sorte à la fois */
	exclusif?: { concerne: (lot: L) => boolean; raison: string };
}

export class TableauError extends Error {}

// Constantes

const NOM_DE_LOT = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const COLONNES = 5;
const PRIS_PAR = 3;
const NOTES = 4;

// Functions

export function cellules(ligne: string): string[] | null {
	const t = ligne.trim();
	if (!t.startsWith('|') || !t.endsWith('|')) return null;
	return t
		.slice(1, -1)
		.split('|')
		.map((c) => c.trim());
}

function etatDe(nom: string, prisPar: string, prefixe: string): Etat {
	if (prisPar === '') return 'libre';
	if (/^fait\b/i.test(prisPar)) return 'fait';
	if (new RegExp(`^${prefixe}[a-z0-9-]+ \\(\\d{4}-\\d{2}-\\d{2}\\)$`).test(prisPar)) {
		return 'en-cours';
	}
	throw new TableauError(
		`Lot ${nom} : « Pris par » illisible (${prisPar}) ; attendu vide, « ${prefixe}<lot> (AAAA-MM-JJ) » ou « fait (#PR, date) ».`
	);
}

/** Les lignes du tableau dont la première cellule est un nom de lot entre accents graves. */
export function lireTableau(texte: string, prefixe: string): LigneDeLot[] {
	const lots: LigneDeLot[] = [];
	texte.split('\n').forEach((ligne, i) => {
		const c = cellules(ligne);
		if (c === null) return;
		const nom = /^`([^`]+)`$/.exec(c[0])?.[1];
		if (nom === undefined || !NOM_DE_LOT.test(nom)) return;
		if (c.length !== COLONNES) {
			throw new TableauError(
				`Lot ${nom} : ${c.length} cellules au lieu de ${COLONNES} (un « | » dans une cellule ?).`
			);
		}
		lots.push({
			nom,
			cellules: c,
			prisPar: c[PRIS_PAR],
			notes: c[NOTES],
			etat: etatDe(nom, c[PRIS_PAR], prefixe),
			attend: /^attend\b/i.test(c[NOTES]),
			ligne: i
		});
	});
	if (lots.length === 0) throw new TableauError('Aucun lot lu dans le tableau des lots.');
	return lots;
}

export function lireArguments(args: string[], usage: string): Commande {
	const essai = args.includes('--essai');
	const reste = args.filter((a) => a !== '--essai');
	const inconnue = reste.find((a) => a.startsWith('-'));
	if (inconnue !== undefined) throw new TableauError(`Option inconnue : ${inconnue}\n${usage}`);
	const [mot, ...noms] = reste;
	for (const nom of noms) {
		if (!NOM_DE_LOT.test(nom)) throw new TableauError(`Nom de lot invalide : ${nom}`);
	}
	if (mot === undefined) {
		if (essai) throw new TableauError(`--essai va avec lancer ou reserver.\n${usage}`);
		return { action: 'liste' };
	}
	if (mot === 'lancer') {
		if (new Set(noms).size !== noms.length) throw new TableauError('Un lot nommé deux fois.');
		return { action: 'lancer', lots: noms, essai };
	}
	if (mot === 'reserver') {
		if (noms.length !== 1) throw new TableauError(`reserver prend un seul lot.\n${usage}`);
		return { action: 'reserver', lot: noms[0], essai };
	}
	throw new TableauError(`Mot inconnu : ${mot}\n${usage}`);
}

/**
 * Lots nommés : pris s'ils sont libres et que les règles le permettent, sinon
 * refusés avec la raison (jamais remplacés par un autre). Aucun nom : les
 * premiers lots libres dans l'ordre du fichier, jusqu'à `maxEnCours` en cours.
 */
export function choisirLots<L extends LigneDeLot>(
	lots: L[],
	noms: string[],
	{ maxEnCours, exclusif }: ReglesDeChoix<L>
): Choix<L> {
	const pris: L[] = [];
	const refus: Choix<L>['refus'] = [];
	const enCours = lots.filter((l) => l.etat === 'en-cours');
	let places = maxEnCours - enCours.length;
	let exclusifOccupe = exclusif !== undefined && enCours.some(exclusif.concerne);

	const raisonDeRefus = (lot: L): string | null => {
		if (lot.etat === 'en-cours') return `déjà pris (${lot.prisPar})`;
		if (lot.etat === 'fait') return `déjà fait (${lot.prisPar})`;
		if (lot.attend) return `attend : ${lot.notes}`;
		if (exclusif?.concerne(lot) && exclusifOccupe) return exclusif.raison;
		if (places <= 0) return `${maxEnCours} lots en cours au plus`;
		return null;
	};
	const prendre = (lot: L) => {
		pris.push(lot);
		places -= 1;
		if (exclusif?.concerne(lot)) exclusifOccupe = true;
	};

	if (noms.length > 0) {
		for (const nom of noms) {
			const lot = lots.find((l) => l.nom === nom);
			if (lot === undefined) {
				refus.push({ nom, raison: 'lot inconnu' });
				continue;
			}
			const raison = raisonDeRefus(lot);
			if (raison === null) prendre(lot);
			else refus.push({ nom, raison });
		}
		return { pris, refus };
	}
	for (const lot of lots) {
		if (places <= 0) break;
		if (lot.etat !== 'libre') continue;
		const raison = raisonDeRefus(lot);
		if (raison === null) prendre(lot);
		else refus.push({ nom: lot.nom, raison });
	}
	return { pris, refus };
}

/** Le fichier avec « Pris par » rempli pour ces lots, et la ligne `status:` à jour. */
export function reserverLots(
	texte: string,
	lots: LigneDeLot[],
	date: string,
	prefixe: string
): string {
	const lignes = texte.split('\n');
	for (const lot of lots) {
		const c = cellules(lignes[lot.ligne]);
		if (c === null) throw new TableauError(`Ligne du lot ${lot.nom} illisible.`);
		c[PRIS_PAR] = `${prefixe}${lot.nom} (${date})`;
		lignes[lot.ligne] = `| ${c.join(' | ')} |`;
	}
	const apres = lignes.join('\n');
	const enCours = lireTableau(apres, prefixe)
		.filter((l) => l.etat === 'en-cours')
		.map((l) => l.nom);
	const etat = enCours.length === 0 ? 'aucun en cours' : `en cours : ${enCours.join(', ')}`;
	return apres.replace(/^(status: [^;\n]*;).*$/m, `$1 ${etat}`);
}

/** « lot a pris », « lots a, b pris » */
export function lotsPris(lots: { nom: string }[]): string {
	return `${lots.length > 1 ? 'lots' : 'lot'} ${lots.map((l) => l.nom).join(', ')} pris`;
}
