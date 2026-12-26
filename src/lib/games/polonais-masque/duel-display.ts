/**
 * Le Polonais masqué, duel (lot 3c) : les textes que voit chaque joueur, en
 * fonctions pures. La vue vient du serveur (`DuelView`, lot 3b) ; rien ici ne
 * connaît le Polonais de l'autre avant la fin (D8).
 * Décisions : docs/archive/wip/qui-est-ce-progress.md (D3, D12, D20, D21).
 */
import type { DuelSummary, DuelView } from '#lib/server/polonais-masque/duel.ts';
import { cardReveal, PACK_WORDS, PACKS } from './packs.ts';
import { questionFact } from './questions.ts';
import type { Exchange, PlayerIndex } from './referee.ts';

// Constantes
/** D21 : le compte à rebours ne se montre que dans la dernière minute */
export const COUNTDOWN_FROM_MS = 60_000;

// Functions
function other(player: PlayerIndex): PlayerIndex {
	return player === 0 ? 1 : 0;
}

function yesNo(value: boolean): string {
	return value ? 'oui' : 'non';
}

function opponentName(view: DuelView): string {
	return view.opponentFirstName ?? 'Ton camarade';
}

/** Celui qui doit jouer : le questionneur, ou l'autre pendant la réponse */
export function playerToMove(view: DuelView): PlayerIndex {
	return view.phase === 'answering' ? other(view.turn) : view.turn;
}

/** Est-ce à moi d'agir (poser, répondre, finir mon tour) ? */
export function isMyMove(view: DuelView): boolean {
	return view.status === 'playing' && view.phase !== 'finished' && playerToMove(view) === view.me;
}

/** « 0:45 » */
function clock(ms: number): string {
	const seconds = Math.max(0, Math.ceil(ms / 1000));
	return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
}

/** D21 : le compte à rebours, chez les deux joueurs, dans la dernière minute */
export function countdownText(view: DuelView, now: Date): string | null {
	if (view.status !== 'playing' || view.deadline === null) return null;
	const left = Date.parse(view.deadline) - now.getTime();
	if (left > COUNTDOWN_FROM_MS) return null;
	return isMyMove(view)
		? `Il te reste ${clock(left)} pour jouer.`
		: `${opponentName(view)} a encore ${clock(left)} pour jouer.`;
}

/** Le titre et la phrase de fin, selon la raison */
export function endText(view: DuelView): { won: boolean; text: string } {
	if (view.end === null) return { won: false, text: '' };
	const name = opponentName(view);
	// Une carte se lit dans son pack : « 3/4 », jamais son numéro (lot 4c) ;
	// une figure se dévoile par sa lettre et son nom, « la figure K (le carré) » (D34, lot 5c).
	const hidden = cardReveal(view.pack, view.grid, view.end.opponentSecret);
	const mine = cardReveal(view.pack, view.grid, view.mySecret);
	const words = PACK_WORDS[view.pack];
	const good = words.feminine ? 'la bonne' : 'le bon';
	const won = view.end.winner === view.me;
	switch (view.end.reason) {
		case 'found':
			return {
				won,
				text: won
					? `Tu as trouvé la carte cachée de ${name} : c’était ${hidden}.`
					: `${name} a trouvé ta carte cachée, ${mine}. La sienne était ${hidden}.`
			};
		case 'wrong_guess':
			return {
				won,
				text: won
					? `${name} s’est trompé de carte : tu gagnes. La sienne était ${hidden}.`
					: `Ce n’était pas ${good} ${words.noun} : la carte cachée de ${name} était ${hidden}.`
			};
		case 'timeout':
			return {
				won,
				text: won
					? `${name} n’a pas joué à temps : tu gagnes. Sa carte cachée était ${hidden}.`
					: `Tu n’as pas joué à temps : ${name} gagne. Sa carte cachée était ${hidden}.`
			};
		case 'resigned':
			return {
				won,
				text: won
					? `${name} a abandonné : tu gagnes. Sa carte cachée était ${hidden}.`
					: `Tu as abandonné. La carte cachée de ${name} était ${hidden}.`
			};
	}
}

/** Mes réponses fausses aux questions de l'autre (bilan de fin, D4) */
export function wrongAnswersOf(view: DuelView): Exchange[] {
	return view.exchanges.filter((e) => e.asker !== view.me && e.given !== e.truth);
}

/**
 * Ma dernière réponse était fausse (D3) : corrigée par le fait sur MON Polonais,
 * affichée jusqu'à ma réponse suivante, donc encore au-dessus de la question
 * suivante de l'autre (comme en solo, choix confirmé par David au lot 3).
 */
export function answerCorrection(view: DuelView): string {
	const last = view.exchanges.at(-1);
	if (view.status !== 'playing' || !last || last.asker === view.me || last.given === last.truth) {
		return '';
	}
	return `Tu as répondu ${yesNo(last.given)}, mais ${questionFact(view.mySecret, last.question)}. ${opponentName(view)} rejoue.`;
}

/**
 * La dernière réponse de l'autre à MA question était fausse (D3) : la vraie
 * réponse est déjà montrée ; je rejouerai après ma trappe. Jamais son Polonais.
 */
export function askerCorrection(view: DuelView): string {
	const last = view.exchanges.at(-1);
	if (view.status !== 'playing' || !last || last.asker !== view.me || last.given === last.truth) {
		return '';
	}
	return `${opponentName(view)} avait répondu ${yesNo(last.given)} : réponse corrigée. Tu rejoueras.`;
}

/** Une ligne de « Tes défis en cours » (D20) */
export function summaryText(
	summary: DuelSummary,
	now: Date
): { who: string; state: string; pack: string } {
	const pack = PACKS[summary.pack].title;
	if (summary.status === 'waiting') {
		const minutes = summary.expiresAt
			? Math.max(1, Math.ceil((Date.parse(summary.expiresAt) - now.getTime()) / 60_000))
			: 0;
		return { who: 'Invitation ouverte', state: `encore ${minutes} min`, pack };
	}
	return {
		who: `Contre ${summary.opponentFirstName ?? 'un camarade'}`,
		state: summary.myTurn ? 'À toi de jouer' : 'Son tour',
		pack
	};
}
