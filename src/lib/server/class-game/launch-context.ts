/**
 * Jeux de classe lancés du dashboard prof (Grand Prix, bataille contre le Czar)
 * ============================================================================
 *
 * Bouton « Grand Prix » ou « Czar » de la carte « Ma classe » (chantier
 * grand-prix-dashboard, phase 0 du 2026-12-18) : la partie déjà ouverte dans la
 * classe, sinon les séries du prof à proposer, les plus récentes en premier.
 *
 * Tout passe par le client de l'utilisateur, donc sous RLS : le prof ne voit que
 * SES classes, SES courses et batailles (`*_select_teacher`) et SES séries.
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { OpenClassGame } from '#lib/czar/display.ts';
import type { ClassGameKind, ClassGameLaunchContext } from '#lib/class-game/launcher.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes
const logger = createServerLogger('class-game/launch-context');
const UNAVAILABLE = 'Lecture impossible, réessayer dans un instant';
/** Garde-fou : un prof a vite des centaines de séries, jamais des milliers */
const MAX_SERIES = 1000;
/**
 * Bataille au sablier vide depuis plus de 2 s : le trigger la terminera au prochain
 * lancement, elle ne bloque pas un Grand Prix (même règle que `launchRace`)
 */
const EMPTY_HOURGLASS_GRACE_MS = 2_000;

export class ClassGameLaunchError extends Error {
	constructor(
		public readonly status: number,
		message: string
	) {
		super(message);
		this.name = 'ClassGameLaunchError';
	}
}

// Functions
function unavailable(what: string, error: unknown): never {
	logger.error(`[class-game] ${what} illisibles :`, error);
	throw new ClassGameLaunchError(500, UNAVAILABLE);
}

/** La bataille ouverte bloque-t-elle encore ce jeu ? */
function battleStillOpen(
	battle: { status: string; ends_at: string | null },
	game: ClassGameKind,
	now: number
): boolean {
	if (game === 'czar') return true;
	if (battle.status !== 'running' || !battle.ends_at) return true;
	return Date.parse(battle.ends_at) + EMPTY_HOURGLASS_GRACE_MS >= now;
}

/**
 * Partie ouverte de la classe et séries du prof ; 404 si la classe n'est pas à lui.
 * `now` : injecté par les tests.
 */
export async function readClassGameLaunch(
	supabase: SupabaseClient<Database>,
	teacherId: string,
	classId: string,
	game: ClassGameKind,
	now: number = Date.now()
): Promise<ClassGameLaunchContext> {
	// La classe, sous RLS : mono-professeur, ce sont les siennes
	const { data: klass, error: classError } = await supabase
		.from('classes')
		.select('id')
		.eq('id', classId)
		.maybeSingle();
	if (classError) unavailable('Classes', classError);
	if (!klass) throw new ClassGameLaunchError(404, 'Classe introuvable');

	const [races, battles, series] = await Promise.all([
		supabase
			.from('grand_prix_races')
			.select('id')
			.eq('class_id', classId)
			.neq('status', 'finished')
			.limit(1),
		supabase
			.from('czar_battles')
			.select('id, status, ends_at')
			.eq('class_id', classId)
			.neq('status', 'finished')
			.limit(1),
		supabase
			.from('series')
			.select('id, title')
			.eq('created_by', teacherId)
			.order('updated_at', { ascending: false })
			.limit(MAX_SERIES)
	]);
	if (races.error) unavailable('Courses', races.error);
	if (battles.error) unavailable('Batailles', battles.error);
	if (series.error) unavailable('Séries', series.error);

	const race = races.data?.[0];
	const battle = battles.data?.[0];
	let openGame: OpenClassGame | null = null;
	if (race) openGame = { kind: 'grand_prix', id: race.id };
	else if (battle && battleStillOpen(battle, game, now)) openGame = { kind: 'czar', id: battle.id };

	return {
		openGame,
		series: (series.data ?? []).map((s) => ({ id: s.id, title: s.title }))
	};
}
