/**
 * `pnpm outils` : ce qui se décide sans git ni tmux
 * =================================================
 *
 * Lecture du tableau des lots (`docs/wip/outils-lots.md`), rangement des
 * outils « à faire » d'`outils-manquants.md` § 1 qu'aucun lot ne cite (un lot
 * neuf chacun, en bas du tableau, nommé par son numéro), choix des lots à
 * prendre, écriture de la réservation, commandes de lancement. Les effets
 * (git, worktree, tmux) sont dans `index.ts`. Tests :
 * `scripts/__tests__/outils.test.ts`.
 */

import { commandeDeSessionClaude } from '../lots/commandes.ts';

// Types

export type Etat = 'libre' | 'en-cours' | 'fait';

export interface Lot {
	nom: string;
	outils: string;
	module: string;
	prisPar: string;
	notes: string;
	etat: Etat;
	mathast: boolean;
	/** « Notes » commence par « attend » : le lot attend quelque chose */
	attend: boolean;
	/** Index de la ligne dans le fichier */
	ligne: number;
}

/** Un outil du § 1 « À faire » d'`outils-manquants.md` */
export interface OutilAFaire {
	numero: string;
	/** La cellule « Outil / geste » */
	description: string;
}

export type Commande =
	| { action: 'liste' }
	| { action: 'reserver'; lot: string; essai: boolean }
	| { action: 'lancer'; lots: string[]; essai: boolean };

export interface Choix {
	pris: Lot[];
	/** Lots nommés ou passés, avec la raison */
	refus: { nom: string; raison: string }[];
}

export class OutilsError extends Error {}

// Constantes

export const MAX_EN_COURS = 10;
export const PREFIXE_SUJET = 'outil-';
const NOM_DE_LOT = /^[a-z0-9]+(-[a-z0-9]+)*$/;

export const USAGE = [
	'Usage :',
	'  pnpm outils                         état des lots (docs/wip/outils-lots.md)',
	'      et outils « à faire » sans lot (docs/wip/outils-manquants.md § 1)',
	'  pnpm outils lancer [<lot>…] [--essai]',
	'      réserve les lots nommés, ou les premiers lots libres jusqu’à',
	`      ${MAX_EN_COURS} en cours, puis ouvre une session par lot (worktree, tmux, Remote Control)`,
	'  pnpm outils reserver <lot> [--essai]   réserve un seul lot, sans rien lancer',
	'lancer et reserver rangent d’abord chaque outil sans lot dans un lot neuf, nommé par son numéro.'
].join('\n');

const LONGUEUR_DESCRIPTION = 120;

// Functions

function cellules(ligne: string): string[] | null {
	const t = ligne.trim();
	if (!t.startsWith('|') || !t.endsWith('|')) return null;
	return t
		.slice(1, -1)
		.split('|')
		.map((c) => c.trim());
}

const PRIS_PAR = /^outil-[a-z0-9-]+ \(\d{4}-\d{2}-\d{2}\)$/;

function etatDe(nom: string, prisPar: string): Etat {
	if (prisPar === '') return 'libre';
	if (/^fait\b/i.test(prisPar)) return 'fait';
	if (PRIS_PAR.test(prisPar)) return 'en-cours';
	throw new OutilsError(
		`Lot ${nom} : « Pris par » illisible (${prisPar}) ; attendu vide, « outil-<lot> (AAAA-MM-JJ) » ou « fait (#PR, date) ».`
	);
}

/** Les lignes du tableau dont la première cellule est un nom de lot entre accents graves. */
export function lireLots(texte: string): Lot[] {
	const lots: Lot[] = [];
	texte.split('\n').forEach((ligne, i) => {
		const c = cellules(ligne);
		if (c === null) return;
		const nom = /^`([^`]+)`$/.exec(c[0])?.[1];
		if (nom === undefined || !NOM_DE_LOT.test(nom)) return;
		if (c.length !== 5) {
			throw new OutilsError(
				`Lot ${nom} : ${c.length} cellules au lieu de 5 (un « | » dans une cellule ?).`
			);
		}
		const [, outils, module, prisPar, notes] = c;
		lots.push({
			nom,
			outils,
			module,
			prisPar,
			notes,
			etat: etatDe(nom, prisPar),
			mathast: /mathast/i.test(module),
			attend: /^attend\b/i.test(notes),
			ligne: i
		});
	});
	if (lots.length === 0) throw new OutilsError('Aucun lot lu dans le tableau des lots.');
	return lots;
}

/**
 * Les outils du § 1 « À faire » d'`outils-manquants.md` : lignes de tableau dont
 * la première cellule est un numéro et la dernière (l'état) commence par « à
 * faire », entre le titre « ## 1. » et le titre suivant ; un numéro vu deux fois
 * ne compte qu'une fois.
 */
export function lireOutilsAFaire(texte: string): OutilAFaire[] {
	const outils: OutilAFaire[] = [];
	let dans = false;
	for (const ligne of texte.split('\n')) {
		if (ligne.startsWith('## ')) {
			dans = ligne.startsWith('## 1.');
			continue;
		}
		if (!dans) continue;
		const c = cellules(ligne);
		if (c === null || !/^\d+$/.test(c[0])) continue;
		// La dernière cellule est l'état : seules les lignes « à faire » comptent
		if (!/^à faire\b/i.test(c[c.length - 1] ?? '')) continue;
		if (outils.some((o) => o.numero === c[0])) continue;
		outils.push({ numero: c[0], description: c[1] ?? '' });
	}
	return outils;
}

/** Les outils qu'aucun lot ne cite dans sa colonne « Outils ». */
export function outilsSansLot(outils: OutilAFaire[], lots: Lot[]): OutilAFaire[] {
	const cites = new Set(lots.flatMap((l) => l.outils.match(/\d+/g) ?? []));
	return outils.filter((o) => !cites.has(o.numero));
}

function resume(description: string): string {
	const plat = description.replace(/\s+/g, ' ').trim();
	if (plat.length <= LONGUEUR_DESCRIPTION) return plat;
	return `${plat.slice(0, LONGUEUR_DESCRIPTION - 1).trimEnd()}…`;
}

/**
 * Le fichier des lots avec un lot neuf par outil sans lot, après la dernière
 * ligne de lot : nommé par le numéro de l'outil, libre, module à préciser en
 * phase 0. Un nom déjà pris par un lot refuse tout (jamais deux lots du même nom).
 */
export function rangerOutils(texte: string, outils: OutilAFaire[], date: string): string {
	if (outils.length === 0) return texte;
	const lots = lireLots(texte);
	for (const outil of outils) {
		if (lots.some((l) => l.nom === outil.numero)) {
			throw new OutilsError(
				`Outil ${outil.numero} sans lot, mais un lot s'appelle déjà « ${outil.numero} » : ranger à la main.`
			);
		}
	}
	const lignes = texte.split('\n');
	const derniere = Math.max(...lots.map((l) => l.ligne));
	const neuves = outils.map(
		(o) =>
			`| \`${o.numero}\` | ${o.numero} | à préciser en phase 0 |  | ` +
			`rangé par \`pnpm outils\` le ${date} : ${resume(o.description)} |`
	);
	lignes.splice(derniere + 1, 0, ...neuves);
	return lignes.join('\n');
}

export function parseArgs(args: string[]): Commande {
	const essai = args.includes('--essai');
	const reste = args.filter((a) => a !== '--essai');
	const inconnue = reste.find((a) => a.startsWith('-'));
	if (inconnue !== undefined) throw new OutilsError(`Option inconnue : ${inconnue}\n${USAGE}`);
	const [mot, ...noms] = reste;
	for (const nom of noms) {
		if (!NOM_DE_LOT.test(nom)) throw new OutilsError(`Nom de lot invalide : ${nom}`);
	}
	if (mot === undefined) {
		if (essai) throw new OutilsError(`--essai va avec lancer ou reserver.\n${USAGE}`);
		return { action: 'liste' };
	}
	if (mot === 'lancer') {
		if (new Set(noms).size !== noms.length) throw new OutilsError('Un lot nommé deux fois.');
		return { action: 'lancer', lots: noms, essai };
	}
	if (mot === 'reserver') {
		if (noms.length !== 1) throw new OutilsError(`reserver prend un seul lot.\n${USAGE}`);
		return { action: 'reserver', lot: noms[0], essai };
	}
	throw new OutilsError(`Mot inconnu : ${mot}\n${USAGE}`);
}

/**
 * Lots nommés : pris s'ils sont libres et que les règles le permettent, sinon
 * refusés avec la raison (jamais remplacés par un autre). Aucun nom : les
 * premiers lots libres dans l'ordre du fichier, jusqu'à MAX_EN_COURS en cours.
 */
export function choisir(lots: Lot[], noms: string[]): Choix {
	const pris: Lot[] = [];
	const refus: Choix['refus'] = [];
	const enCours = lots.filter((l) => l.etat === 'en-cours');
	let places = MAX_EN_COURS - enCours.length;
	let mathastOccupe = enCours.some((l) => l.mathast);

	const raisonDeRefus = (lot: Lot): string | null => {
		if (lot.etat === 'en-cours') return `déjà pris (${lot.prisPar})`;
		if (lot.etat === 'fait') return `déjà fait (${lot.prisPar})`;
		if (lot.attend) return `attend : ${lot.notes}`;
		if (lot.mathast && mathastOccupe) return 'un autre lot mathAST est en cours';
		if (places <= 0) return `${MAX_EN_COURS} lots en cours au plus`;
		return null;
	};
	const prendre = (lot: Lot) => {
		pris.push(lot);
		places -= 1;
		if (lot.mathast) mathastOccupe = true;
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

export function sujet(lot: string): string {
	return `${PREFIXE_SUJET}${lot}`;
}

/** Le fichier avec « Pris par » rempli pour ces lots, et la ligne `status:` à jour. */
export function reserver(texte: string, lots: Lot[], date: string): string {
	const lignes = texte.split('\n');
	for (const lot of lots) {
		const c = cellules(lignes[lot.ligne]);
		if (c === null) throw new OutilsError(`Ligne du lot ${lot.nom} illisible.`);
		c[3] = `${sujet(lot.nom)} (${date})`;
		lignes[lot.ligne] = `| ${c.join(' | ')} |`;
	}
	const apres = lignes.join('\n');
	const enCours = lireLots(apres)
		.filter((l) => l.etat === 'en-cours')
		.map((l) => l.nom);
	const etat = enCours.length === 0 ? 'aucun en cours' : `en cours : ${enCours.join(', ')}`;
	return apres.replace(/^(status: [^;\n]*;).*$/m, `$1 ${etat}`);
}

export function messageDeCommit(lots: Lot[], ranges: OutilAFaire[] = []): string {
	const parties: string[] = [];
	if (ranges.length > 0) {
		const n = ranges.map((o) => o.numero).join(', ');
		parties.push(
			`${ranges.length > 1 ? 'lots' : 'lot'} ${n} ajouté${ranges.length > 1 ? 's' : ''}`
		);
	}
	if (lots.length > 0) {
		const noms = lots.map((l) => l.nom).join(', ');
		parties.push(`${lots.length > 1 ? 'lots' : 'lot'} ${noms} pris`);
	}
	return `docs(wip): outils-lots, ${parties.join(', ')}`;
}

/**
 * La commande de la fenêtre tmux : installer les dépendances dans le worktree,
 * puis Claude depuis le dépôt principal (comme les autres sessions : même
 * mémoire), avec Remote Control, nommé comme le chantier, sur `/prendre-outil`.
 */
export function commandeDeSession(lot: string, principal: string, worktree: string): string {
	return commandeDeSessionClaude({
		worktree,
		principal,
		argument: `/prendre-outil ${lot}`,
		nom: sujet(lot)
	});
}
