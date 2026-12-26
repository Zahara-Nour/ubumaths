import { describe, expect, it } from 'vitest';
import { PALOTIN_INFO, QUIZ_QUESTIONS } from '../buddy-quiz.ts';

// V347 : textes du quiz de choix du Palotin, accents compris
describe('buddy-quiz', () => {
	const texts = [
		...QUIZ_QUESTIONS.flatMap((q) => [q.question, ...q.answers.map((a) => a.text)]),
		...Object.values(PALOTIN_INFO).flatMap((info) => [info.subtitle, info.description])
	];

	it.each([
		'Un exercice te résiste. Tu fais quoi ?',
		"Je fonce, je teste des trucs jusqu'à ce que ça passe",
		"Je prends du recul, j'essaie de comprendre pourquoi ça coince",
		'Battre mon record ou aller plus vite que la dernière fois',
		'Tes potes diraient que tu es plutôt...',
		'Un défi à relever',
		'Un mystère à explorer',
		'Plus sympa quand on est bien accompagné',
		'Fonceur et enthousiaste, il voit les maths comme un défi !',
		'Chaleureux et motivant, il est toujours là pour toi !'
	])('« %s »', (expected) => {
		expect(texts).toContain(expected);
	});
});
