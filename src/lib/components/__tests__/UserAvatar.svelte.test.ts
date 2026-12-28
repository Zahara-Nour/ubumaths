/** UserAvatar : une photo Google n'est jamais chargée ; l'avatar de la boutique l'est. */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import UserAvatar from '../UserAvatar.svelte';
import UnifiedLeaderboardTable from '../game/leaderboard/UnifiedLeaderboardTable.svelte';
import { getAvatarFallback } from '#lib/utils/avatar.ts';

const PHOTO_GOOGLE = 'https://lh3.googleusercontent.com/a/exemple=s96-c';
const GALOPIN = getAvatarFallback('student');

function source(container: Element): string | null | undefined {
	return container.querySelector('img')?.getAttribute('src');
}

describe('UserAvatar', () => {
	it('photo Google : remplacée par l’avatar de l’élève', async () => {
		const { container } = await render(UserAvatar, { avatar_url: PHOTO_GOOGLE, role: 'student' });
		expect(source(container)).toBe(GALOPIN);
	});

	it('aucun avatar : celui de l’élève', async () => {
		const { container } = await render(UserAvatar, { avatar_url: null });
		expect(source(container)).toBe(GALOPIN);
	});

	it('avatar de la boutique : montré', async () => {
		const { container } = await render(UserAvatar, { avatar_url: GALOPIN + '?porte' });
		expect(source(container)).toBe(GALOPIN + '?porte');
	});
});

describe('classement des jeux', () => {
	it('photo Google d’un élève : jamais chargée', async () => {
		const { container } = await render(UnifiedLeaderboardTable, {
			rows: [{ student_id: 'e1', rank: 1, firstname: 'Zélie', avatar_url: PHOTO_GOOGLE, score: 10 }]
		} as never);
		expect(source(container)).toBe(GALOPIN);
	});
});
