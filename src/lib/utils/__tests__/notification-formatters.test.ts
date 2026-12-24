import { describe, it, expect, vi, afterEach } from 'vitest';
import {
	formatDateForDisplay,
	formatDailySummaryFromMetadata,
	type DailySummaryMetadata
} from '#lib/utils/notification-formatters.ts';

const VIDE: DailySummaryMetadata = {
	class_name: '2de B',
	summary_date: '2026-12-18',
	gidouilles_gained: 0,
	gidouilles_lost: 0,
	bonus_gained: 0,
	bonus_used: 0,
	warnings_issued: 0,
	warnings_removed: 0,
	vip_cards_gained: 0,
	vip_cards_used: 0
};

describe('formatDateForDisplay', () => {
	afterEach(() => vi.unstubAllEnvs());

	it.each(['Europe/Paris', 'America/Martinique', 'Asia/Riyadh'])(
		'garde le jour du bilan quel que soit le fuseau de l’appareil (%s)',
		(tz) => {
			vi.stubEnv('TZ', tz);
			expect(formatDateForDisplay('2026-12-18')).toBe('18 décembre 2026');
		}
	);
});

describe('formatDailySummaryFromMetadata', () => {
	it('écrit la date, la classe et les seules lignes utiles', () => {
		expect(
			formatDailySummaryFromMetadata({ ...VIDE, gidouilles_gained: 3, warnings_issued: 1 })
		).toBe(
			'📊 Bilan du 18 décembre 2026 - 2de B\n\n🪙 Gidouilles : +3 gagnées\n⚠️ Avertissements : 1 reçu'
		);
	});

	it('écrit les gidouilles à virgule, total compris, sans erreur de flottant', () => {
		const texte = formatDailySummaryFromMetadata({
			...VIDE,
			gidouilles_gained: 0.3,
			gidouilles_lost: 0.1
		});
		expect(texte).toContain('🪙 Gidouilles : +0,3 gagnée, -0,1 perdue (Total : +0,2)');
	});

	it('accorde au singulier en dessous de 2', () => {
		expect(formatDailySummaryFromMetadata({ ...VIDE, gidouilles_gained: 1.5 })).toContain(
			'+1,5 gagnée'
		);
		expect(formatDailySummaryFromMetadata({ ...VIDE, gidouilles_gained: 1.5 })).not.toContain(
			'gagnées'
		);
	});

	it('écrit un total négatif', () => {
		expect(
			formatDailySummaryFromMetadata({ ...VIDE, gidouilles_gained: 1, gidouilles_lost: 2.5 })
		).toContain('(Total : -1,5)');
	});
});
