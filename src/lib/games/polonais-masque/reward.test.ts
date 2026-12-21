import { describe, expect, it } from 'vitest';
import { duelEndRewards, duelRewardValue, rewardText, soloRewardValue } from './reward.ts';

describe('Cache-cache : valeur d’une partie gagnée (D42)', () => {
	it('solo : Galopin 1, Czar 3, +1 pour les fractions, les figures et les courbes', () => {
		expect(soloRewardValue('entiers-2-99', 'galopin')).toBe(1);
		expect(soloRewardValue('entiers-2-99', 'czar')).toBe(3);
		expect(soloRewardValue('fractions', 'galopin')).toBe(2);
		expect(soloRewardValue('figures', 'czar')).toBe(4);
		expect(soloRewardValue('courbes', 'galopin')).toBe(2);
		expect(soloRewardValue('courbes', 'czar')).toBe(4);
	});

	it('duel : 4, 5 pour les fractions et les figures ; jamais plus de 5', () => {
		expect(duelRewardValue('entiers-2-99')).toBe(4);
		expect(duelRewardValue('fractions')).toBe(5);
		expect(duelRewardValue('figures')).toBe(5);
	});
});

describe('Cache-cache : quelles fins de duel rapportent (D41)', () => {
	it('carte trouvée ou devinette fausse de l’autre : oui', () => {
		expect(duelEndRewards('found')).toBe(true);
		expect(duelEndRewards('wrong_guess')).toBe(true);
	});

	it('abandon ou délai dépassé : non', () => {
		expect(duelEndRewards('resigned')).toBe(false);
		expect(duelEndRewards('timeout')).toBe(false);
	});
});

describe('Cache-cache : la phrase de fin (D43)', () => {
	it('une phrase par cas', () => {
		expect(rewardText('versee')).toBe('+1 gidouille : ta première victoire du jour à Cache-cache.');
		expect(rewardText('deja_gagnee')).toBe('Ta gidouille du jour est déjà gagnée.');
		expect(rewardText('sans_ecole')).toMatch(/inscrit dans une école/);
		expect(rewardText('echec')).toMatch(/réessaie/);
	});
});
