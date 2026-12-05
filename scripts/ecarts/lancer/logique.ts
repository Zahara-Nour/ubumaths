/**
 * `pnpm ecarts lancer` : ce qui se décide sans git ni tmux
 * ========================================================
 *
 * Lecture des tableaux de lots (`docs/wip/ecarts-lots.md`), écarts à ranger
 * (ouverts au registre, absents de la liste des lots), choix des lots à
 * prendre, écriture de la réservation, commandes de lancement. Les règles de
 * choix sont celles de la skill `prendre-lot` (étape 3). Les effets sont dans
 * `index.ts`. Tests : `scripts/__tests__/ecarts-lancer.test.ts`.
 */

// Types

export type Etat = 'libre' | 'en-cours' | 'fait';

export interface Lot {
	nom: string;
	ecarts: string;
	prisPar: string;
	notes: string;
	etat: Etat;
	/** Dans le tableau mathAST, ou dont les « Notes » parlent de mathAST */
	mathast: boolean;
	/** Les « Notes » disent que le lot attend quelque chose */
	attend: boolean;
	/** Index de la ligne dans le fichier */
	ligne: number;
}

export type Commande = { action: 'lancer'; lots: string[]; essai: boolean };

export interface Choix {
	pris: Lot[];
	/** Lots nommés ou passés, avec la raison */
	refus: { nom: string; raison: string }[];
}

export class LancerError extends Error {}

// Constantes

/** Règle 1 de `ecarts-lots.md` : six lots en cours au plus (David, 2026-12-05), dont un seul lot mathAST */
export const MAX_EN_COURS = 6;
/** Le lot qui touche tous les fichiers : seul, en dernier (décision de David, 2026-12-05) */
export const LOT_SEUL = 'formatdate';
export const PREFIXE_SUJET = 'ecarts-';
export const SUJET_RANGEMENT = 'ecarts-rangement';
const NOM_DE_LOT = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const PRIS_PAR = /^ecarts-[a-z0-9-]+ \(\d{4}-\d{2}-\d{2}\)$/;
const TITRE_MATHAST = /^#{2,3}\s.*mathast/i;
const TITRE = /^#{2,3}\s/;

export const USAGE = [
	'Usage :',
	'  pnpm ecarts lancer [<lot>…] [--essai]',
	'      range d’abord les écarts neufs (une session Claude, attendue),',
	'      puis réserve les lots nommés, ou les premiers lots libres jusqu’à',
	`      ${MAX_EN_COURS} en cours, et ouvre une session par lot (worktree, tmux, Remote Control)`
].join('\n');

// Functions

function cellules(ligne: string): string[] | null {
	const t = ligne.trim();
	if (!t.startsWith('|') || !t.endsWith('|')) return null;
	// `\|` dans une cellule est une barre écrite, pas un séparateur (`\|x − 2\|`)
	return t
		.slice(1, -1)
		.split(/(?<!\\)\|/)
		.map((c) => c.trim());
}

function etatDe(nom: string, prisPar: string): Etat {
	if (prisPar === '') return 'libre';
	if (/^fait\b/i.test(prisPar)) return 'fait';
	if (PRIS_PAR.test(prisPar)) return 'en-cours';
	throw new LancerError(
		`Lot ${nom} : « Pris par » illisible (${prisPar}) ; attendu vide, « ecarts-<lot> (AAAA-MM-JJ) » ou « fait (#PR, date) ».`
	);
}

/**
 * Les lignes des tableaux de lots : première cellule = nom de lot entre accents
 * graves, quatre cellules (Lot, Écarts, Pris par, Notes). Les tableaux des
 * autres sections (« Portés par un chantier »…) n'ont pas de nom de lot.
 */
export function lireLots(texte: string): Lot[] {
	const lots: Lot[] = [];
	let sectionMathast = false;
	texte.split('\n').forEach((ligne, i) => {
		if (TITRE.test(ligne)) sectionMathast = TITRE_MATHAST.test(ligne);
		const c = cellules(ligne);
		if (c === null) return;
		const nom = /^`([^`]+)`$/.exec(c[0])?.[1];
		if (nom === undefined || !NOM_DE_LOT.test(nom)) return;
		if (c.length !== 4) {
			throw new LancerError(
				`Lot ${nom} : ${c.length} cellules au lieu de 4 (un « | » dans une cellule ?).`
			);
		}
		const [, ecarts, prisPar, notes] = c;
		lots.push({
			nom,
			ecarts,
			prisPar,
			notes,
			etat: etatDe(nom, prisPar),
			mathast: sectionMathast || /mathast/i.test(notes),
			attend: /\battend/i.test(notes),
			ligne: i
		});
	});
	if (lots.length === 0) throw new LancerError('Aucun lot lu dans ecarts-lots.md.');
	return lots;
}

/** Les écarts ouverts du registre qu'aucune ligne de la liste des lots ne cite. */
export function ecartsARanger(registre: string, listeDesLots: string): string[] {
	const ouverts = [...registre.matchAll(/^- ([A-Z]\d+(?: bis)?) · /gm)].map((m) => m[1]);
	return ouverts.filter((id) => {
		// Comme la skill (étape 1) : identifiant écrit tel quel, « V12 bis » avec un seul espace
		const cite = new RegExp(`(?<![A-Za-z0-9])${id}(?![0-9])`);
		return !cite.test(listeDesLots);
	});
}

export function parseArgs(args: string[]): Commande {
	const [mot, ...reste] = args;
	if (mot !== 'lancer') throw new LancerError(USAGE);
	const essai = reste.includes('--essai');
	const noms = reste.filter((a) => a !== '--essai');
	const inconnue = noms.find((a) => a.startsWith('-'));
	if (inconnue !== undefined) throw new LancerError(`Option inconnue : ${inconnue}\n${USAGE}`);
	for (const nom of noms) {
		if (!NOM_DE_LOT.test(nom)) throw new LancerError(`Nom de lot invalide : ${nom}`);
	}
	if (new Set(noms).size !== noms.length) throw new LancerError('Un lot nommé deux fois.');
	return { action: 'lancer', lots: noms, essai };
}

/**
 * Lots nommés : pris s'ils sont libres et que les règles le permettent, sinon
 * refusés avec la raison (jamais remplacés par un autre). Aucun nom : les
 * premiers lots libres dans l'ordre du fichier (tableau « Lots », puis
 * tableau mathAST), jusqu'à MAX_EN_COURS en cours.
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
		if (lot.nom === LOT_SEUL) {
			const autres = lots.filter((l) => l.nom !== LOT_SEUL && l.etat !== 'fait');
			if (autres.length > 0 || pris.length > 0) {
				return 'seul et en dernier : un autre lot est encore en cours ou libre';
			}
		}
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
		if (c === null) throw new LancerError(`Ligne du lot ${lot.nom} illisible.`);
		c[2] = `${sujet(lot.nom)} (${date})`;
		lignes[lot.ligne] = `| ${c.join(' | ')} |`;
	}
	const apres = lignes.join('\n');
	const enCours = lireLots(apres)
		.filter((l) => l.etat === 'en-cours')
		.map((l) => l.nom);
	const etat =
		enCours.length === 0
			? 'aucun lot en cours'
			: `${enCours.length} ${enCours.length > 1 ? 'lots' : 'lot'} en cours (${enCours.join(', ')})`;
	return apres.replace(/^status: .*$/m, `status: ${etat}`);
}

export function messageDeCommit(lots: Lot[]): string {
	const noms = lots.map((l) => l.nom).join(', ');
	return `docs(wip): ecarts-lots, ${lots.length > 1 ? 'lots' : 'lot'} ${noms} pris`;
}

/** Guillemets simples pour zsh, sans rien laisser interpréter. */
function citer(texte: string): string {
	return `'${texte.replaceAll("'", `'\\''`)}'`;
}

function claude(argument: string, nom: string): string {
	return ['claude', citer(argument), '-n', citer(nom), '--remote-control', citer(nom)].join(' ');
}

function avecRepli(etapes: string, nom: string): string {
	// Un échec avant Claude laisse la fenêtre ouverte sur un shell, l'erreur visible.
	return `${etapes}; echo ${citer(`⛔ lancement de ${nom} raté`)}; exec zsh -l`;
}

/**
 * La commande de la fenêtre tmux d'un lot : installer les dépendances dans le
 * worktree, puis Claude depuis le dépôt principal (comme les autres sessions :
 * même mémoire), avec Remote Control, nommé comme le chantier, sur
 * `/prendre-lot <lot>`.
 */
export function commandeDeSession(lot: string, principal: string, worktree: string): string {
	const nom = sujet(lot);
	const etapes = [
		`cd ${citer(worktree)}`,
		'pnpm install --prefer-offline',
		`cd ${citer(principal)}`,
		`exec ${claude(`/prendre-lot ${lot}`, nom)}`
	].join(' && ');
	return avecRepli(etapes, nom);
}

/** La commande de la fenêtre de rangement : Claude sur `/prendre-lot --ranger`. */
export function commandeDeRangement(principal: string): string {
	return avecRepli(
		`cd ${citer(principal)} && exec ${claude('/prendre-lot --ranger', SUJET_RANGEMENT)}`,
		SUJET_RANGEMENT
	);
}
