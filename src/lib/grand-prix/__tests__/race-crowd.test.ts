import { describe, it, expect } from 'vitest';
import {
	createCrowdDirector,
	OLA_BUSY_MS,
	OLA_GAP_MS,
	OLA_UP_BUSY_MS,
	STAND_HOP_GAP_MS,
	type CrowdScene,
	type StandMood
} from '../race-crowd';

// Constantes
const T0 = 1_000_000;

// Functions
function moods(scene: CrowdScene): Array<StandMood> {
	return scene.stands.map((s) => s.mood);
}

function standOf(scene: CrowdScene, teamIndex: number) {
	const stand = scene.stands.find((s) => s.teamIndex === teamIndex);
	if (!stand) throw new Error(`pas de tribune pour ${teamIndex}`);
	return stand;
}

describe('Grand Prix : la foule des tribunes (écuries)', () => {
	it('une tribune par écurie, dans l’ordre des couloirs, au calme avant le départ', () => {
		const crowd = createCrowdDirector('teams', [2, 0, 1]);
		const scene = crowd.scene();
		expect(scene.layout).toBe('stands');
		expect(scene.stands.map((s) => s.teamIndex)).toEqual([0, 1, 2]);
		expect(moods(scene)).toEqual(['calm', 'calm', 'calm']);
		expect(scene.bubble).toBeNull();
		expect(scene.confetti).toBe(false);
		expect(scene.flashes).toBe(false);
	});

	it('départ : toute la foule se penche', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		expect(moods(crowd.start())).toEqual(['lean', 'lean', 'lean']);
	});

	it('foulée : seule la tribune de l’écurie sautille', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		crowd.start();
		const scene = crowd.stride(1, T0);
		expect(moods(scene)).toEqual(['lean', 'hop', 'lean']);
	});

	it('foulées rapprochées : une tribune ne resautille qu’après l’intervalle', () => {
		const crowd = createCrowdDirector('teams', [0, 1]);
		const first = standOf(crowd.stride(0, T0), 0).beat;
		expect(standOf(crowd.stride(0, T0 + STAND_HOP_GAP_MS - 1), 0).beat).toBe(first);
		expect(standOf(crowd.stride(0, T0 + STAND_HOP_GAP_MS), 0).beat).toBe(first + 1);
	});

	it('l’intervalle est propre à chaque tribune : une écurie bavarde ne masque pas les autres', () => {
		const crowd = createCrowdDirector('teams', [0, 1]);
		crowd.stride(0, T0);
		const scene = crowd.stride(1, T0 + 10);
		expect(moods(scene)).toEqual(['hop', 'hop']);
	});

	it('prise de tête : ola sur tout le stade, la tribune du meneur rebondit, bulle à son nom', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		const scene = crowd.lead(2, T0);
		expect(moods(scene)).toEqual(['ola', 'ola', 'olaUp']);
		expect(scene.bubble).toMatchObject({ text: 'Vas-y C !', teamIndex: 2 });
	});

	it('prises de tête rapprochées : pas de nouvelle ola, seul le nouveau meneur réagit', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		const first = crowd.lead(2, T0);
		const beats = first.stands.map((s) => s.beat);
		const scene = crowd.lead(1, T0 + OLA_GAP_MS - 1);
		expect(standOf(scene, 0).beat).toBe(beats[0]);
		expect(standOf(scene, 1)).toMatchObject({ mood: 'olaUp', beat: beats[1] + 1 });
		expect(scene.bubble).toMatchObject({ text: 'Vas-y B !', teamIndex: 1 });
		// Après l'intervalle, une nouvelle ola
		const later = crowd.lead(0, T0 + OLA_GAP_MS + 5);
		expect(moods(later)).toEqual(['olaUp', 'ola', 'ola']);
	});

	it('une foulée ne coupe pas l’ola en cours, ni le rebond du meneur', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		crowd.lead(2, T0);
		// Pendant la vague : ni l'autre tribune ni le meneur ne sautillent
		expect(moods(crowd.stride(0, T0 + 700))).toEqual(['ola', 'ola', 'olaUp']);
		expect(moods(crowd.stride(2, T0 + 700))).toEqual(['ola', 'ola', 'olaUp']);
		// La vague passée, la tribune 0 sautille ; le meneur rebondit encore
		expect(moods(crowd.stride(0, T0 + OLA_BUSY_MS))).toEqual(['hop', 'ola', 'olaUp']);
		expect(moods(crowd.stride(2, T0 + OLA_BUSY_MS))).toEqual(['hop', 'ola', 'olaUp']);
		expect(moods(crowd.stride(2, T0 + OLA_UP_BUSY_MS))).toEqual(['hop', 'ola', 'hop']);
	});

	it('dernière ligne droite : la tribune concernée debout, l’ola tourne en boucle ailleurs', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		const scene = crowd.lastStraight(1);
		expect(moods(scene)).toEqual(['olaLoop', 'stand', 'olaLoop']);
		expect(scene.bubble).toMatchObject({ text: 'Allez B, allez !', teamIndex: 1 });
	});

	it('dernière ligne droite : une foulée ni une prise de tête n’interrompent la boucle', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		crowd.lastStraight(1);
		expect(moods(crowd.stride(0, T0))).toEqual(['olaLoop', 'stand', 'olaLoop']);
		expect(moods(crowd.stride(1, T0))).toEqual(['olaLoop', 'stand', 'olaLoop']);
		// Un autre cheval prend la tête : sa tribune se lève aussi, sans relancer d'ola
		expect(moods(crowd.lead(2, T0 + 10 * OLA_GAP_MS))).toEqual(['olaLoop', 'stand', 'stand']);
	});

	it('deux écuries dans la dernière ligne droite : leurs deux tribunes debout', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		crowd.lastStraight(1);
		const scene = crowd.lastStraight(0);
		expect(moods(scene)).toEqual(['stand', 'stand', 'olaLoop']);
	});

	it('arrivée : la tribune gagnante fait la fête sous les confettis, les autres applaudissent', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		crowd.lastStraight(1);
		const scene = crowd.finish(1);
		expect(moods(scene)).toEqual(['clap', 'party', 'clap']);
		expect(scene.confetti).toBe(true);
		expect(scene.confettiTeam).toBe(1);
		expect(scene.flashes).toBe(true);
		expect(scene.bubble).toMatchObject({ text: 'On a gagné !', teamIndex: 1 });
	});

	it('course arrêtée sans gagnant : la foule se rassoit, ni fête ni bulle', () => {
		const crowd = createCrowdDirector('teams', [0, 1, 2]);
		crowd.lead(0, T0);
		const scene = crowd.finish(null);
		expect(moods(scene)).toEqual(['calm', 'calm', 'calm']);
		expect(scene.confetti).toBe(false);
		expect(scene.flashes).toBe(false);
		expect(scene.bubble).toBeNull();
	});

	it('après l’arrivée, plus aucune réaction (annonce en retard)', () => {
		const crowd = createCrowdDirector('teams', [0, 1]);
		const finished = crowd.finish(0);
		expect(crowd.stride(1, T0)).toEqual(finished);
		expect(crowd.lead(1, T0)).toEqual(finished);
		expect(crowd.lastStraight(1)).toEqual(finished);
	});

	it('une écurie inconnue (retirée au départ) ne change rien', () => {
		const crowd = createCrowdDirector('teams', [0, 1]);
		const before = crowd.scene();
		expect(crowd.stride(5, T0)).toEqual(before);
	});

	it('chaque bulle a un numéro nouveau, pour réapparaître même au même texte', () => {
		const crowd = createCrowdDirector('teams', [0, 1]);
		const a = crowd.lead(1, T0).bubble?.beat;
		const b = crowd.lead(1, T0 + OLA_GAP_MS).bubble?.beat;
		expect(b).not.toBe(a);
	});
});

describe('Grand Prix : la foule mêlée (solo)', () => {
	it('une seule foule, sans tribune par cavalier', () => {
		const crowd = createCrowdDirector('solo', [0, 1, 2, 3, 4, 5, 6, 7]);
		const scene = crowd.scene();
		expect(scene.layout).toBe('mixed');
		expect(scene.stands).toHaveLength(1);
		expect(scene.stands[0].teamIndex).toBeNull();
	});

	it('foulée : la foule sautille, au plus une fois par intervalle', () => {
		const crowd = createCrowdDirector('solo', [0, 1, 2]);
		const first = crowd.stride(0, T0).stands[0];
		expect(first.mood).toBe('hop');
		expect(crowd.stride(2, T0 + 10).stands[0].beat).toBe(first.beat);
		expect(crowd.stride(2, T0 + STAND_HOP_GAP_MS).stands[0].beat).toBe(first.beat + 1);
	});

	it('prise de tête : ola de toute la foule ; dernière ligne droite : ola en boucle', () => {
		const crowd = createCrowdDirector('solo', [0, 1, 2]);
		expect(moods(crowd.lead(1, T0))).toEqual(['ola']);
		expect(moods(crowd.lastStraight(1))).toEqual(['olaLoop']);
		expect(moods(crowd.stride(0, T0 + 5 * STAND_HOP_GAP_MS))).toEqual(['olaLoop']);
	});

	it('arrivée : toute la foule fait la fête, confettis partout', () => {
		const crowd = createCrowdDirector('solo', [0, 1, 2]);
		const scene = crowd.finish(2);
		expect(moods(scene)).toEqual(['party']);
		expect(scene.confetti).toBe(true);
		expect(scene.confettiTeam).toBeNull();
		expect(scene.bubble).toMatchObject({ text: 'Bravo C !', teamIndex: null });
	});

	it('les bulles ne visent aucune tribune', () => {
		const crowd = createCrowdDirector('solo', [0, 1, 2]);
		expect(crowd.lead(1, T0).bubble).toMatchObject({ text: 'Vas-y B !', teamIndex: null });
	});
});
