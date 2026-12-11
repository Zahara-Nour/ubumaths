import { expect, test } from '@playwright/test';
import { calc, cardAction, cardLocator, openAtelier } from './helpers/atelier';
import { nameColumn, openView, setConsole, typeColumn } from './helpers/grille';

/**
 * Les lois post-bac dans l'Atelier (chantier lois-post-bac, PR L1b)
 * ==================================================================
 *
 * `.poisson` dessine ses bâtons et son tableau, `.student` et `.khideux` leur
 * courbe ; χ²(1) coupée en haut, avec la mention ; une probabilité loin du
 * centre s'écrit « ≈ 6,2 × 10⁻¹⁶ », jamais « 0 ».
 */

test('.poisson, .student, .khideux : dessinées sous la ligne', async ({ page }, info) => {
	// Une fenêtre haute et une console sans plafond : chaque dessin se capture en entier
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const poisson = await calc(page, '.poisson X 3 P(X > 10)');
	expect(poisson.refused).toBe(false);
	await expect(poisson.line.locator('.reponse')).toContainText('X suit P(3)');
	const poissonFigure = poisson.line.locator('figure.stat-figure').first();
	await expect(poissonFigure.locator('table.stat-tableau').first()).toBeVisible();
	await expect(poissonFigure).toContainText('P(X > 10) ≈ 0,00029');
	await expect(poissonFigure).toContainText('valeurs suivantes non représentées');
	await poissonFigure.scrollIntoViewIfNeeded();
	await poissonFigure.screenshot({ path: info.outputPath('poisson.png') });

	const student = await calc(page, '.student T 10 P(T > 2)');
	expect(student.refused).toBe(false);
	const studentFigure = student.line.locator('figure.stat-figure').first();
	await expect(studentFigure).toContainText('V(T) = 5/4 = 1,25');
	await expect(studentFigure.locator('svg polyline').first()).toBeVisible();
	await studentFigure.scrollIntoViewIfNeeded();
	await studentFigure.screenshot({ path: info.outputPath('student.png') });

	const chi = await calc(page, '.khideux K 1 P(K ⩽ 3,841)');
	expect(chi.refused).toBe(false);
	const chiFigure = chi.line.locator('figure.stat-figure').first();
	await expect(chiFigure).toContainText('la courbe monte au-delà du cadre');
	await expect(chiFigure).toContainText('P(K ⩽ 3,841) ≈ 0,950');
	await chiFigure.scrollIntoViewIfNeeded();
	await chiFigure.screenshot({ path: info.outputPath('khideux.png') });

	await calc(page, '.normale Y 0 1');
	const far = await calc(page, 'P(Y > 8)');
	expect(far.text).toContain('P(Y > 8) ≈ 6,2 × 10⁻¹⁶');
	const near = await calc(page, 'P(Y ⩽ 8)');
	expect(near.text).toContain('≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)');
});

/**
 * Les quantiles (PR L1c) : `P(Y ⩽ ?) = 0,95` écrit avec la loi dessine l'aire
 * de 0,95 et la flèche vers a ; sur les bâtons, ceux de l'événement en couleur
 * et la flèche sur k ; tapé seul, la réponse sans dessin.
 */
test('quantiles : l’aire, la flèche vers a, les bâtons jusqu’à k', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const normal = await calc(page, '.normale Y 0 1 P(Y ⩽ ?) = 0,95');
	expect(normal.refused).toBe(false);
	const normalFigure = normal.line.locator('figure.stat-figure').first();
	await expect(normalFigure).toContainText('P(Y ⩽ a) = 0,95 pour a ≈ 1,645');
	await expect(normalFigure.locator('.stat-quantile text')).toContainText(['a ≈ 1,645', '0,95']);
	await expect(normalFigure.locator('polygon.stat-aire')).toBeVisible();
	await normalFigure.scrollIntoViewIfNeeded();
	await normalFigure.screenshot({ path: info.outputPath('quantile-normale.png') });

	const student = await calc(page, '.student T 10 P(? ⩽ T ⩽ ?) = 0,95');
	const studentFigure = student.line.locator('figure.stat-figure').first();
	await expect(studentFigure.locator('.stat-quantile line')).toHaveCount(2);
	await studentFigure.scrollIntoViewIfNeeded();
	await studentFigure.screenshot({ path: info.outputPath('quantile-student.png') });

	const poisson = await calc(page, '.poisson X 4 P(X ⩽ ?) = 0,95');
	const poissonFigure = poisson.line.locator('figure.stat-figure').first();
	await expect(poissonFigure).toContainText('k = 8 (P(X ⩽ 7) ≈ 0,949 < 0,95');
	await expect(poissonFigure.locator('.stat-quantile text')).toHaveText('k = 8');
	await expect(poissonFigure.locator('rect.stat-rectangle-hors')).toHaveCount(4);
	await poissonFigure.scrollIntoViewIfNeeded();
	await poissonFigure.screenshot({ path: info.outputPath('quantile-poisson.png') });

	const alone = await calc(page, 'P(Y > ?) = 0,05');
	expect(alone.text).toContain('P(Y > a) = 0,05 pour a ≈ 1,645');
});

/**
 * Les approximations (PR L1d) : `.approcher X par N` dessine les bâtons de la
 * loi autour de son espérance et la courbe par-dessus, avec la légende ; par P,
 * deux séries de bâtons ; une loi à densité, deux courbes. `P(X ⩽ 25)` tapé
 * seul répond sur trois lignes (exacte, sans et avec la correction de continuité).
 */
test('approximations : deux lois superposées, valeurs approchées', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, '.binomiale X 100 0,3');
	const normal = await calc(page, '.approcher X par N');
	expect(normal.refused).toBe(false);
	await expect(normal.line.locator('.reponse')).toContainText(
		'X suit B(100 ; 0,3), approchée par N(30 ; 21)'
	);
	const normalFigure = normal.line.locator('figure.stat-figure').first();
	await expect(normalFigure.locator('svg polyline.stat-polygone')).toBeVisible();
	await expect(normalFigure.locator('.stat-legende-series li')).toHaveText([
		'B(100 ; 0,3)',
		'N(30 ; 21)'
	]);
	await normalFigure.scrollIntoViewIfNeeded();
	await normalFigure.screenshot({ path: info.outputPath('approximation-normale.png') });

	const query = await calc(page, 'P(X ⩽ 25)');
	expect(query.text).toContain('avec N(30 ; 21) : ≈ 0,138, écart ≈ 0,026');
	expect(query.text).toContain('la correction de continuité : P(X ⩽ 25,5) ≈ 0,163');

	await calc(page, '.binomiale B 20 0,1');
	const poisson = await calc(page, '.approcher B par P');
	const poissonFigure = poisson.line.locator('figure.stat-figure').first();
	await expect(poissonFigure.locator('.stat-legende-series li')).toHaveText([
		'B(20 ; 0,1)',
		'P(2)'
	]);
	await poissonFigure.scrollIntoViewIfNeeded();
	await poissonFigure.screenshot({ path: info.outputPath('approximation-poisson.png') });

	await calc(page, '.student T 10');
	const student = await calc(page, '.approcher T par N');
	const studentFigure = student.line.locator('figure.stat-figure').first();
	await expect(studentFigure.locator('polyline.stat-polygone-second')).toBeVisible();
	await studentFigure.scrollIntoViewIfNeeded();
	await studentFigure.screenshot({ path: info.outputPath('approximation-student.png') });
});

/**
 * La mention du dessin d'approximation (PR L1d-bis) : G(0,2) coupée à μ + 4σ dit
 * ce qu'elle ne dessine pas ; B(200 ; 0,3) par P a trop de valeurs (63) : aucun
 * dessin, et la mention le dit.
 */
test('approximations : dessin coupé ou absent, la mention dessous', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, '.geometrique G 0,2');
	const cut = await calc(page, '.approcher G par N');
	expect(cut.refused).toBe(false);
	await expect(cut.line.locator('.stat-mention')).toHaveText(
		'valeurs au-delà de 23 non représentées (P(G > 23) ≈ 0,006)'
	);
	await expect(cut.line.locator('figure.stat-figure svg polyline.stat-polygone')).toBeVisible();
	await cut.line.scrollIntoViewIfNeeded();
	await cut.line.screenshot({ path: info.outputPath('approximation-coupee.png') });

	await calc(page, '.binomiale Y 200 0,3');
	const none = await calc(page, '.approcher Y par P');
	expect(none.refused).toBe(false);
	await expect(none.line.locator('.stat-mention')).toHaveText(
		'trop de valeurs à dessiner (63) : seules les probabilités sont données'
	);
	await expect(none.line.locator('svg polyline, svg rect.stat-barre')).toHaveCount(0);
	await none.line.scrollIntoViewIfNeeded();
	await none.line.screenshot({ path: info.outputPath('approximation-sans-dessin.png') });
});

/**
 * La somme `S = X + Y` (PR L1e) : deux dés, le tableau de 2 à 12 en fractions et les
 * bâtons ; 16 valeurs, les bâtons sans tableau ; 71 valeurs, la mention seule.
 */
test('somme S = X + Y : tableau, bâtons, ou la mention', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, '.uniforme X 1 6');
	await calc(page, '.uniforme Y 1 6');
	const dice = await calc(page, 'S = X + Y');
	expect(dice.refused).toBe(false);
	await expect(dice.line.locator('.reponse')).toContainText(
		'S = X + Y, X et Y supposées indépendantes : S prend 11 valeurs, de 2 à 12'
	);
	const diceFigure = dice.line.locator('figure.stat-figure').first();
	await expect(diceFigure.locator('table.stat-tableau').first()).toContainText('1/36');
	await expect(diceFigure).toContainText('E(S) = E(X) + E(Y) = 7');
	await expect(diceFigure.locator('svg rect.stat-barre')).toHaveCount(11);
	await diceFigure.scrollIntoViewIfNeeded();
	await diceFigure.screenshot({ path: info.outputPath('somme-des.png') });

	await calc(page, '.binomiale A 10 0,3');
	await calc(page, '.binomiale B 5 0,5');
	const wide = await calc(page, 'T = A + B');
	expect(wide.refused).toBe(false);
	const wideFigure = wide.line.locator('figure.stat-figure').first();
	await expect(wideFigure.locator('table.stat-tableau')).toHaveCount(0);
	await expect(wideFigure.locator('svg rect.stat-barre')).toHaveCount(16);
	await wideFigure.scrollIntoViewIfNeeded();
	await wideFigure.screenshot({ path: info.outputPath('somme-16-valeurs.png') });

	await calc(page, '.binomiale C 40 0,3');
	await calc(page, '.binomiale D 30 0,5');
	const none = await calc(page, 'U = C + D');
	expect(none.refused).toBe(false);
	await expect(none.line.locator('.stat-mention')).toHaveText(
		'trop de valeurs à dessiner (71) : seules les probabilités sont données'
	);
	await none.line.scrollIntoViewIfNeeded();
	await none.line.screenshot({ path: info.outputPath('somme-sans-dessin.png') });
});

/**
 * `A = P(X ⩽ 1)` (après #3724) : la valeur rangée sans arrondi, la note dit
 * l'arrondi montré ; `1 − A` relit la valeur.
 */
test('ranger une probabilité : la note sous la ligne, A relu', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 1200 });
	await openAtelier(page);
	await calc(page, '.normale X 0 1');
	const stored = await calc(page, 'A = P(X <= 1)');
	expect(stored.refused).toBe(false);
	await expect(stored.line).toContainText('P(X ⩽ 1) ≈ 0,841, rangée sans arrondi');
	await stored.line.screenshot({ path: info.outputPath('ranger-normale.png') });
	const read = await calc(page, '1 - A');
	expect(read.text).toContain('0,1586552539');
	await calc(page, '.uniforme D 1 6');
	const exact = await calc(page, 'B = P(D <= 2)');
	expect(exact.refused).toBe(false);
	await exact.line.screenshot({ path: info.outputPath('ranger-uniforme.png') });
});

/**
 * La fonction de répartition (PR L1f-a) : `.uniforme` et `.exponentielle`
 * écrivent `répartition: oui` ; la courbe de la loi et F côte à côte sur une
 * page large, l'une sous l'autre sur un téléphone.
 */
test('répartition : la loi et F côte à côte, l’une sous l’autre sur téléphone', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const uniform = await calc(page, '.uniforme X [0 ; 10] P(2 ⩽ X ⩽ 5)');
	expect(uniform.refused).toBe(false);
	const pair = uniform.line.locator('.stat-cote-a-cote').first();
	const svgs = pair.locator('svg.stat-svg');
	await expect(svgs).toHaveCount(2);
	await expect(pair).toContainText('F(x)');
	const [law, cdf] = [await svgs.nth(0).boundingBox(), await svgs.nth(1).boundingBox()];
	expect(cdf!.x).toBeGreaterThanOrEqual(law!.x + law!.width - 1);
	await pair.scrollIntoViewIfNeeded();
	await uniform.line.screenshot({ path: info.outputPath('repartition-uniforme.png') });

	const exponential = await calc(page, '.exponentielle T 0,5 P(T ⩽ 2)');
	const expPair = exponential.line.locator('.stat-cote-a-cote').first();
	await expect(expPair.locator('svg.stat-svg')).toHaveCount(2);
	await expPair.scrollIntoViewIfNeeded();
	await exponential.line.screenshot({ path: info.outputPath('repartition-exponentielle.png') });

	// Téléphone : F passe sous la courbe
	await page.setViewportSize({ width: 390, height: 2400 });
	const [narrowLaw, narrowCdf] = [await svgs.nth(0).boundingBox(), await svgs.nth(1).boundingBox()];
	expect(narrowCdf!.y).toBeGreaterThanOrEqual(narrowLaw!.y + narrowLaw!.height - 1);
	await pair.scrollIntoViewIfNeeded();
	await pair.screenshot({ path: info.outputPath('repartition-telephone.png') });
});

/**
 * Le curseur et le bouton « Répartition » (PR L1f-b, phase 0 § 6f) : sous
 * `.normale`, le bouton montre F ; la réglette au clavier, la souris glissée sur
 * F ; « Revenir » quand un quantile était dessiné ; la réglette sur téléphone.
 */
test('curseur : le bouton Répartition, la réglette, la souris, Revenir', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const normal = await calc(page, '.normale Y 0 1');
	expect(normal.refused).toBe(false);
	const toggle = normal.line.getByRole('button', { name: 'Répartition' });
	await expect(toggle).toHaveAttribute('aria-pressed', 'false');
	await expect(normal.line.locator('.stat-cote-a-cote')).toHaveCount(0);
	await toggle.click();
	await expect(toggle).toHaveAttribute('aria-pressed', 'true');
	const pair = normal.line.locator('.stat-cote-a-cote');
	await expect(pair.locator('svg.stat-svg')).toHaveCount(2);
	const sentence = normal.line.locator('.stat-curseur-texte');
	await expect(sentence).toHaveText('F(0) = P(Y ⩽ 0) ≈ 0,500');

	// Clavier : douze pas de 0,1 vers la droite
	const slider = normal.line.getByRole('slider');
	await slider.focus();
	for (let i = 0; i < 12; i++) await page.keyboard.press('ArrowRight');
	await expect(sentence).toHaveText('F(1,2) = P(Y ⩽ 1,2) ≈ 0,885');
	await expect(pair.locator('svg.stat-svg').nth(1)).toContainText('0,885');
	await normal.line.screenshot({ path: info.outputPath('curseur-clavier.png') });

	// Souris : glissée sur F jusque vers x = −1
	const cdf = pair.locator('svg.stat-svg').nth(1);
	const box = (await cdf.boundingBox())!;
	const view = await cdf.evaluate((svg) => (svg as SVGSVGElement).viewBox.baseVal.width);
	const at = (x: number) => box.x + ((44 + ((x + 4) / 8) * (view - 56)) * box.width) / view;
	await page.mouse.move(at(1), box.y + box.height / 2);
	await page.mouse.down();
	await page.mouse.move(at(-1.02), box.y + box.height / 2, { steps: 8 });
	await page.mouse.up();
	await expect(sentence).toHaveText('F(−1) = P(Y ⩽ −1) ≈ 0,159');
	await normal.line.screenshot({ path: info.outputPath('curseur-souris.png') });

	// Un quantile déjà dessiné : il reste jusqu'au premier geste, « Revenir » le remet
	const binomial = await calc(page, '.binomiale X 10 0,5 P(X ⩽ ?) = 0,95');
	await binomial.line.getByRole('button', { name: 'Répartition' }).click();
	const binomialSentence = binomial.line.locator('.stat-curseur-texte');
	await expect(binomialSentence).toHaveText('Fais glisser le curseur pour lire F(x).');
	await binomial.line.screenshot({ path: info.outputPath('curseur-quantile-avant.png') });
	await binomial.line.getByRole('slider').focus();
	await page.keyboard.press('ArrowLeft');
	await expect(binomialSentence).toHaveText('F(4) = P(X ⩽ 4) ≈ 0,377');
	await binomial.line.screenshot({ path: info.outputPath('curseur-batons.png') });
	await binomial.line.getByRole('button', { name: 'Revenir' }).click();
	await expect(binomialSentence).toHaveText('Fais glisser le curseur pour lire F(x).');

	// Téléphone : F sous la loi, la réglette dessous
	await page.setViewportSize({ width: 390, height: 2400 });
	await normal.line.scrollIntoViewIfNeeded();
	await normal.line.screenshot({ path: info.outputPath('curseur-telephone.png') });
});

/**
 * Les poignées de l'aire (PR L1g, phase 0 § 6g) : sous `.normale Y 0 1
 * P(1 ⩽ Y ⩽ 2)`, la poignée de 1 glissée à la souris jusque vers 1,25 ; la
 * probabilité sous le dessin, la ligne tapée inchangée ; « Écrire » ajoute la
 * probabilité en bas de l'historique ; les bâtons d'une binomiale ; téléphone.
 */
test('poignées : la souris, la probabilité, Écrire, les bâtons', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const normal = await calc(page, '.normale Y 0 1 P(1 ⩽ Y ⩽ 2)');
	expect(normal.refused).toBe(false);
	const handles = normal.line.locator('.stat-poignee');
	await expect(handles).toHaveCount(2);
	const phrase = normal.line.locator('.stat-poignees-texte');
	await expect(phrase).toHaveText(/Fais glisser les poignées/);
	await normal.line.screenshot({ path: info.outputPath('poignees-depart.png') });

	// La poignée de 1, glissée vers 1,25
	const svg = normal.line.locator('svg.stat-svg').first();
	const box = (await svg.boundingBox())!;
	const view = await svg.evaluate((s) => (s as SVGSVGElement).viewBox.baseVal.width);
	const at = (x: number) => box.x + ((44 + ((x + 4) / 8) * (view - 56)) * box.width) / view;
	const knob = (await handles.first().locator('circle').last().boundingBox())!;
	expect(Math.abs(knob.x + knob.width / 2 - at(1))).toBeLessThan(4);
	await page.mouse.move(at(1), knob.y + knob.height / 2);
	await page.mouse.down();
	await page.mouse.move(at(1.25), knob.y + knob.height / 2, { steps: 10 });
	await page.mouse.up();
	await expect(phrase).toHaveText(/^P\(1,2\d ⩽ Y ⩽ 2\) ≈ 0,0[89]\d$/);
	// La ligne tapée ne change pas (Q-G-1)
	await expect(normal.line).toContainText('P(1 ⩽ Y ⩽ 2) ≈ 0,136');
	await normal.line.screenshot({ path: info.outputPath('poignees-souris.png') });

	// « Écrire » : la probabilité en bas de l'historique, comme tapée
	const shown = (await phrase.innerText()).trim();
	const lines = page.locator('ol.historique > li');
	const before = await lines.count();
	await normal.line.getByRole('button', { name: 'Écrire' }).click();
	await expect(lines).toHaveCount(before + 1);
	await expect(lines.last()).toContainText(shown);

	// « Revenir » : l'événement écrit
	await normal.line.getByRole('button', { name: 'Revenir' }).click();
	await expect(phrase).toHaveText(/Fais glisser les poignées/);

	// Loi discrète : au clavier, d'un bâton à l'autre
	const binomial = await calc(page, '.binomiale X 10 0,5 P(2 ⩽ X ⩽ 5)');
	await binomial.line.getByRole('slider', { name: 'Poignée de l’aire : borne droite' }).focus();
	await page.keyboard.press('ArrowRight');
	await expect(binomial.line.locator('.stat-poignees-texte')).toHaveText('P(2 ⩽ X ⩽ 6) ≈ 0,817');
	await expect(binomial.line.locator('.stat-poignee-focus')).toHaveCount(1);
	await binomial.line.screenshot({ path: info.outputPath('poignees-batons.png') });

	// Avec F à côté : les poignées restent sur la loi, là où on les avait laissées
	await binomial.line.getByRole('button', { name: 'Répartition' }).click();
	await expect(binomial.line.locator('.stat-poignee')).toHaveCount(2);
	await expect(binomial.line.locator('.stat-poignees-texte')).toHaveText('P(2 ⩽ X ⩽ 6) ≈ 0,817');
	await binomial.line.screenshot({ path: info.outputPath('poignees-repartition.png') });

	// Téléphone : dessin réduit, la poignée se prend encore à 20 px à côté
	await page.setViewportSize({ width: 390, height: 2400 });
	await normal.line.scrollIntoViewIfNeeded();
	const small = (await normal.line
		.locator('.stat-poignee')
		.nth(1)
		.locator('circle')
		.last()
		.boundingBox())!;
	const y = small.y + small.height / 2;
	await page.mouse.move(small.x + small.width / 2 + 20, y);
	await page.mouse.down();
	await page.mouse.move(small.x + small.width / 2 + 60, y, { steps: 6 });
	await page.mouse.up();
	await expect(phrase).toHaveText(/^P\(1 ⩽ Y ⩽ \d,\d+\) ≈ 0,\d+$/);
	await normal.line.screenshot({ path: info.outputPath('poignees-telephone.png') });
});

/**
 * Les paramètres au curseur (PR L1h, phase 0 § 6h) : `.normale Y m s`, puis le
 * curseur de `m` → le dessin suit et dit « Avec m = … », la réponse de la ligne
 * reste (Q-H-1) ; pendant un glissé à la souris le cadre ne rétrécit pas ; une
 * valeur interdite montre le refus à la place du dessin ; `P(Y ⩽ 1)` tapé
 * ensuite lit la loi du moment (Q-H-2).
 */
test('paramètres au curseur : le dessin suit, le cadre tient, le refus, la loi du moment', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, 'm = 0');
	await calc(page, 's = 1');
	const law = await calc(page, '.normale Y m s P(1 ⩽ Y ⩽ 2)');
	expect(law.refused).toBe(false);
	await expect(law.line.locator('.reponse')).toContainText('Y suit N(0 ; 1)');
	// La zone annoncée est là, vide : un lecteur d'écran annoncera ce qui y change
	await expect(law.line.locator('.suivi')).toHaveText('');
	await law.line.screenshot({ path: info.outputPath('curseur-depart.png') });

	// Le curseur de chaque valeur citée s'affiche d'office (décision du 2026-12-07)
	const slider = page.getByRole('slider', { name: 'Curseur de m' });
	await expect(slider).toBeVisible();
	await expect(page.getByRole('slider', { name: 'Curseur de s' })).toBeVisible();
	await cardLocator(page, 'm').screenshot({ path: info.outputPath('curseur-d-office.png') });

	// Au clavier : m de 0 à 0,5
	await slider.focus();
	for (let press = 0; press < 5; press++) await slider.press('ArrowRight');
	await expect(slider).toHaveAttribute('aria-valuetext', 'm = 0,5');
	const sentence = law.line.locator('.suivi');
	await expect(sentence).toHaveText('Avec m = 0,5, s = 1 : Y suit N(0,5 ; 1)');
	await expect(law.line.locator('figure.stat-figure').first()).toContainText(
		'P(1 ⩽ Y ⩽ 2) ≈ 0,242'
	);
	// La ligne tapée ne change pas (Q-H-1)
	await expect(law.line.locator('.reponse')).toContainText('Y suit N(0 ; 1)');
	await law.line.screenshot({ path: info.outputPath('curseur-clavier.png') });

	// À la souris : le cadre ne rétrécit pas pendant le glissé, il rétrécit au relâchement
	const ticks = () =>
		law.line.locator('figure.stat-figure').first().locator('svg text').allTextContents();
	const before = await ticks();
	const thumb = (await slider.boundingBox())!;
	const y = thumb.y + thumb.height / 2;
	await page.mouse.move(thumb.x + thumb.width / 2, y);
	await page.mouse.down();
	await page.mouse.move(thumb.x + thumb.width / 2 - 60, y, { steps: 12 });
	const during = await ticks();
	await law.line.screenshot({ path: info.outputPath('curseur-pendant.png') });
	await page.mouse.up();
	await expect(sentence).toContainText('Avec m = −');
	const after = await ticks();
	await law.line.screenshot({ path: info.outputPath('curseur-relache.png') });
	// Pendant : le bord droit d'avant reste (le cadre s'est élargi vers la gauche)
	expect(during.at(-1)).toBe(before.at(-1));
	expect(after).not.toEqual(during);

	// Une valeur interdite : le refus à la place du dessin, puis le dessin revient
	await calc(page, 's = 0');
	await expect(law.line.locator('.suivi.refus')).toHaveText('σ est un nombre strictement positif');
	await expect(law.line.locator('figure.stat-figure')).toHaveCount(0);
	await law.line.screenshot({ path: info.outputPath('curseur-refus.png') });
	await calc(page, 's = 2');
	await expect(law.line.locator('.suivi.refus')).toHaveCount(0);
	await expect(law.line.locator('figure.stat-figure').first()).toBeVisible();

	// `P(Y ⩽ 1)` tapé ensuite : la loi du moment (Q-H-2)
	await calc(page, 'm = 0');
	const typed = await calc(page, 'P(Y ⩽ 1)');
	expect(typed.text).toContain('P(Y ⩽ 1) ≈ 0,691');
});

/**
 * Le dessin d'un test (PR L2d, phase 0 du lot 2 § 3) : sous la réponse de
 * `.test`, la loi sous H₀, t observée en trait plein, la p-valeur coloriée, la
 * région de rejet hachurée avec ses bornes ; t = 40 montrée au bord ; « Ouvrir la
 * loi » écrit la ligne de la loi, avec ses poignées (Q-L2-6).
 */
test('le dessin d’un test : t observée, p-valeur, région de rejet, Ouvrir la loi', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const student = await calc(page, '.test μ ≠ 12 ; moyenne 12,43 ; s 1,07 ; n 30 au seuil 5 %');
	expect(student.refused).toBe(false);
	const figure = student.line.locator('figure.stat-figure').first();
	await expect(figure.locator('.stat-test text')).toContainText(['−2,045', '2,045', 't ≈ 2,2']);
	await expect(figure.locator('polygon.stat-test-p')).toBeVisible();
	await expect(figure.locator('.stat-test-borne')).toHaveCount(2);
	await expect(figure).toContainText('p-valeur ≈ 0,036');
	await expect(figure).toContainText('Région de rejet au seuil 5 % : |t| > 2,045');
	await student.line.screenshot({ path: info.outputPath('test-student.png') });

	const proportion = await calc(page, '.test p > 0,5 ; 58 sur 100');
	const proportionFigure = proportion.line.locator('figure.stat-figure').first();
	await expect(proportionFigure.locator('.stat-test-borne')).toHaveCount(0);
	await expect(proportionFigure.locator('.stat-test text')).toHaveText(['z = 1,6']);
	await proportion.line.screenshot({ path: info.outputPath('test-proportion.png') });

	const far = await calc(page, '.test μ > 12 ; moyenne 20 ; s 1 ; n 25 au seuil 1 %');
	const farFigure = far.line.locator('figure.stat-figure').first();
	await expect(farFigure.locator('.stat-test text')).toContainText(['t = 40 →']);
	await far.line.screenshot({ path: info.outputPath('test-hors-cadre.png') });

	// « Ouvrir la loi » : la loi sous H₀ et l'aire de la p-valeur, avec ses poignées
	const lines = page.locator('ol.historique > li');
	const before = await lines.count();
	await student.line.getByRole('button', { name: 'Ouvrir la loi' }).click();
	await expect(lines).toHaveCount(before + 1);
	const opened = lines.nth(before);
	await expect(opened).toContainText('T suit T(29)');
	await expect(opened).toContainText('P(|T| ⩾ 2,2) ≈ 0,036');
	await opened.screenshot({ path: info.outputPath('test-ouvrir-la-loi.png') });

	// Téléphone : le dessin et sa légende tiennent dans la largeur
	await page.setViewportSize({ width: 390, height: 2400 });
	await student.line.scrollIntoViewIfNeeded();
	await student.line.screenshot({ path: info.outputPath('test-telephone.png') });
});

/**
 * Le test exact d'une proportion (PR L2d-bis, Q-L2d-1) : conditions non
 * remplies, les bâtons de B(n ; p₀), ceux de la p-valeur exacte en couleur
 * (bilatéral : X = 0 et X ⩾ 3, deux morceaux non symétriques), la flèche sur la
 * valeur observée ; « Ouvrir la loi » écrit la loi binomiale et ses probabilités.
 */
test('le test exact d’une proportion : bâtons de B(n ; p₀), Ouvrir la loi', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const exact = await calc(page, '.test p ≠ 0,1 ; 3 sur 20');
	expect(exact.refused).toBe(false);
	const figure = exact.line.locator('figure.stat-figure').first();
	await expect(figure.locator('rect.stat-barre')).toHaveCount(9);
	await expect(figure.locator('rect.stat-rectangle-hors')).toHaveCount(2);
	await expect(figure.locator('.stat-quantile text')).toHaveText('k = 3');
	await expect(figure).toContainText('p-valeur exacte ≈ 0,445 : P(X ⩽ 0) + P(X ⩾ 3)');
	await expect(figure).toContainText('valeurs au-delà de 8 non représentées');
	await exact.line.screenshot({ path: info.outputPath('test-exact.png') });

	const lines = page.locator('ol.historique > li');
	const before = await lines.count();
	await exact.line.getByRole('button', { name: 'Ouvrir la loi' }).click();
	await expect(lines).toHaveCount(before + 1);
	const opened = lines.nth(before);
	await expect(opened).toContainText('X suit B(20 ; 0,1)');
	await expect(opened).toContainText('P(X ⩾ 3) ≈ 0,323');
	await expect(opened).toContainText('P(X ⩽ 0) ≈ 0,122');
	await opened.screenshot({ path: info.outputPath('test-exact-ouvrir-la-loi.png') });

	await page.setViewportSize({ width: 390, height: 2400 });
	await exact.line.scrollIntoViewIfNeeded();
	await exact.line.screenshot({ path: info.outputPath('test-exact-telephone.png') });
});

/**
 * Le khi-deux (PR L2e, phase 0 du lot 2 § 4) : sous `.croiser L M`, le bouton
 * « Tester l'indépendance » écrit et joue `.test indépendance ; L ; M` ; sous le
 * test, le tableau observé / attendu / contributions (plus grande contribution
 * en gras, astérisque sous 5), puis le dessin de χ²(1). Puis une adéquation à
 * des probabilités, au seuil 5 % (région de rejet).
 */
test('le khi-deux : Tester l’indépendance, tableau observé / attendu / contributions', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	// Des listes de mots : écrites dans la vue Données, comme un élève
	await openView(page, 'Données');
	await typeColumn(
		page,
		'A1',
		'fille ; garçon ; fille ; garçon ; fille ; fille ; garçon ; garçon ; fille ; garçon'.split(
			' ; '
		)
	);
	await typeColumn(
		page,
		'B1',
		'oui ; non ; oui ; oui ; non ; oui ; non ; non ; oui ; non'.split(' ; ')
	);
	await nameColumn(page, 'A', 'L');
	await nameColumn(page, 'B', 'M');
	await setConsole(page, true);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const cross = await calc(page, '.croiser L M');
	expect(cross.refused).toBe(false);

	const lines = page.locator('ol.historique > li');
	const before = await lines.count();
	await cross.line.getByRole('button', { name: 'Tester l’indépendance' }).click();
	await expect(lines).toHaveCount(before + 1);
	const test = lines.nth(before);
	await expect(test).toContainText('.test indépendance ; L ; M');
	await expect(test).toContainText('Test du khi-deux d’indépendance');
	const table = test.locator('table.khi-deux');
	await expect(table).toBeVisible();
	await expect(table.locator('tbody tr')).toHaveCount(2);
	await expect(table.locator('.plus-grande')).toHaveCount(1);
	await expect(table.locator('.asterisque')).toHaveCount(4);
	// Le dessin du test, puis la mosaïque (L2f)
	await expect(test.locator('figure.stat-figure').first()).toContainText('p-valeur ≈ 0,058');
	await expect(test.getByRole('button', { name: 'Ouvrir la loi' })).toHaveAttribute(
		'title',
		'.khideux K 1 P(K ⩾ 3,6)'
	);
	await test.screenshot({ path: info.outputPath('khi-deux-independance.png') });

	await calc(page, 'O = 30 ; 52 ; 18');
	const fit = await calc(page, '.test adéquation ; O ; 1/4 ; 1/2 ; 1/4 au seuil 5 %');
	expect(fit.refused).toBe(false);
	await expect(fit.line.locator('table.khi-deux tbody tr')).toHaveCount(3);
	await expect(fit.line.locator('figure.stat-figure')).toContainText(
		'Région de rejet au seuil 5 %'
	);
	await fit.line.screenshot({ path: info.outputPath('khi-deux-adequation.png') });

	await page.setViewportSize({ width: 390, height: 2400 });
	await test.scrollIntoViewIfNeeded();
	await test.screenshot({ path: info.outputPath('khi-deux-telephone.png') });
});

/**
 * La mosaïque (PR L2f, phase 0 du lot 2 § 5, Q-L2-7) : sous `.croiser L M`, le
 * bouton « Mosaïque » la montre et la replie ; sous un test d'indépendance, elle
 * est dessinée d'office, sous le dessin du test.
 */
test('la mosaïque : le bouton sous .croiser, d’office sous l’indépendance', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await openView(page, 'Données');
	await typeColumn(
		page,
		'A1',
		'fille ; garçon ; fille ; garçon ; fille ; fille ; garçon ; garçon ; fille ; garçon ; fille ; fille'.split(
			' ; '
		)
	);
	await typeColumn(
		page,
		'B1',
		'oui ; non ; oui ; oui ; non ; oui ; non ; non ; oui ; non ; oui ; oui'.split(' ; ')
	);
	await nameColumn(page, 'A', 'L');
	await nameColumn(page, 'B', 'M');
	await setConsole(page, true);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const cross = await calc(page, '.croiser L M');
	expect(cross.refused).toBe(false);
	const button = cross.line.getByRole('button', { name: 'Mosaïque' });
	await expect(button).toHaveAttribute('aria-pressed', 'false');
	await expect(cross.line.locator('.mosaique')).toHaveCount(0);
	await button.click();
	await expect(button).toHaveAttribute('aria-pressed', 'true');
	const mosaic = cross.line.locator('.mosaique');
	await expect(mosaic).toBeVisible();
	// oui : 7 individus (fille 6, garçon 1) ; non : 5 (fille 1, garçon 4)
	await expect(mosaic.locator('.stat-categories')).toContainText('oui (7)');
	await expect(mosaic.locator('.stat-categories')).toContainText('non (5)');
	await expect(mosaic.locator('.stat-legende-series')).toContainText('fille');
	await expect(mosaic).toContainText('les découpes seraient à la même hauteur');
	await expect(mosaic.locator('rect.stat-couche')).toHaveCount(4);
	await cross.line.screenshot({ path: info.outputPath('mosaique-croiser.png') });
	await button.click();
	await expect(cross.line.locator('.mosaique')).toHaveCount(0);

	const test = await calc(page, '.test indépendance ; L ; M');
	expect(test.refused).toBe(false);
	await expect(test.line.locator('.mosaique')).toBeVisible();
	await expect(test.line.locator('.mosaique rect.stat-couche')).toHaveCount(4);
	await test.line.screenshot({ path: info.outputPath('mosaique-test.png') });

	await page.setViewportSize({ width: 390, height: 2400 });
	await test.line.scrollIntoViewIfNeeded();
	await test.line.screenshot({ path: info.outputPath('mosaique-telephone.png') });
});

/**
 * `.confiance` (PR L2g, phase 0 du lot 2 § 2) : l’intervalle en texte seul, sans
 * dessin (les cent intervalles viennent en L2h) ; la borne ramenée dans [0 ; 1]
 * et l'avertissement en tête se lisent sur téléphone.
 */
test('.confiance : l’intervalle d’une proportion et d’une moyenne, en texte', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);

	const proportion = await calc(page, '.confiance p ; 58 sur 100 ; 95 %');
	expect(proportion.refused).toBe(false);
	expect(proportion.text).toContain('[0,483 ; 0,677]');
	expect(proportion.text).toContain(
		'Lecture : 95 % des intervalles construits ainsi contiennent p.'
	);
	await expect(proportion.line.locator('figure.stat-figure')).toHaveCount(0);
	await proportion.line.screenshot({ path: info.outputPath('confiance-proportion.png') });

	const mean = await calc(page, '.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30');
	expect(mean.text).toContain('t ≈ 2,045, quantile de T(29)');
	expect(mean.text).toContain('[11,18 ; 12,02]');

	const clamped = await calc(page, '.confiance p ; 3 sur 20 ; 99 %');
	expect(clamped.text).toContain('[0 ; 0,36] (borne ramenée dans [0 ; 1])');
	await page.setViewportSize({ width: 390, height: 1600 });
	await clamped.line.scrollIntoViewIfNeeded();
	await clamped.line.screenshot({ path: info.outputPath('confiance-telephone.png') });
});

/**
 * Cent intervalles (PR L2h, phase 0 du lot 2 § 6) : sous `.confiance p = 0,3 ;
 * n 50 ; 100 fois`, les intervalles l'un sous l'autre, la vraie valeur en trait
 * vertical, ceux qui la manquent en rouge ; « Retirer » écrit la même ligne,
 * tirée avec une autre graine. Une moyenne tire dans la loi de X.
 */
test('cent intervalles de confiance : ceux qui ratent en rouge, « Retirer »', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const first = await calc(page, '.confiance p = 0,3 ; n 50 ; 95 % ; 100 fois');
	expect(first.refused).toBe(false);
	const figure = first.line.locator('figure.intervalles');
	await expect(figure.locator('.traits line')).toHaveCount(100);
	const red = await figure.locator('.traits line.rate').count();
	await expect(figure.locator('figcaption')).toHaveText(
		`${100 - red} intervalles sur 100 contiennent p = 0,3 (on en attend 95 % en moyenne).`
	);
	await expect(figure.locator('.etiquette')).toHaveText('p = 0,3');
	await figure.scrollIntoViewIfNeeded();
	await first.line.screenshot({ path: info.outputPath('cent-intervalles.png') });

	// « Retirer » : une nouvelle ligne, une autre graine
	const lines = page.locator('ol.historique > li');
	const before = await lines.count();
	await first.line.getByRole('button', { name: 'Retirer' }).click();
	await expect(lines).toHaveCount(before + 1);
	const again = lines.last();
	await expect(again.locator('figure.intervalles .traits line')).toHaveCount(100);
	const seedOf = (text: string) => /graine (\d+)/.exec(text)?.[1];
	expect(seedOf(await again.innerText())).not.toBe(seedOf(await first.line.innerText()));

	const dense = await calc(page, '.confiance p = 0,3 ; n 50 ; 1000 fois');
	await expect(dense.line.locator('figure.intervalles .traits line')).toHaveCount(1000);
	await dense.line.scrollIntoViewIfNeeded();
	await dense.line.screenshot({ path: info.outputPath('mille-intervalles.png') });

	await calc(page, '.binomiale X 20 0,3');
	const mean = await calc(page, '.confiance X ; n 50 ; 100 fois');
	expect(mean.text).toContain('μ = E(X) = 6');
	await expect(mean.line.locator('figure.intervalles .etiquette')).toHaveText('μ = 6');

	await page.setViewportSize({ width: 390, height: 1600 });
	await first.line.scrollIntoViewIfNeeded();
	await first.line.screenshot({ path: info.outputPath('cent-intervalles-telephone.png') });
});

/**
 * Indicateurs de D8 (PR L3a, phase 0 du lot 3 § 1 et § 2) : le mode après la
 * médiane, les quartiles des deux moitiés après Q3 quand ils diffèrent, le
 * coefficient de variation en dernier ; la covariance après r dans `.ajustement`.
 */
test('.stats et .ajustement : mode, deux moitiés, coefficient de variation, covariance', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);

	const stats = await calc(page, '.stats 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 ; 8');
	expect(stats.refused).toBe(false);
	expect(stats.text).toContain('Mode : 8 (2 fois)');
	expect(stats.text).toContain(
		'(méthode des deux moitiés, celle de certaines calculatrices : Q1 = 2,5 ; Q3 = 7,5)'
	);
	// Le texte lu rend l'espace insécable en espace ordinaire
	expect(stats.text).toMatch(/Coefficient de variation ≈ 49,59\s% \(σ \/ moyenne\)/);
	await stats.line.screenshot({ path: info.outputPath('stats-indicateurs.png') });

	const fit = await calc(page, '.ajustement 1 ; 2 ; 3 ; 4 ; 5 ; 6 : 12 ; 15 ; 19 ; 22 ; 27 ; 30');
	expect(fit.text).toContain('Covariance cov(x ; y) = 10,75 (division par n)');
	await fit.line.screenshot({ path: info.outputPath('ajustement-covariance.png') });

	await page.setViewportSize({ width: 390, height: 1600 });
	await stats.line.scrollIntoViewIfNeeded();
	await stats.line.screenshot({ path: info.outputPath('stats-telephone.png') });
});

/**
 * Regrouper en classes (PR L3b, phase 0 du lot 3 § 3, Q-L3-1 (a)) : `.classes`
 * écrit le tableau puis l'histogramme ; l'action « Histogramme » de la carte
 * dessine sous la grille, ses curseurs ne changent que le dessin, « Écrire »
 * pose la ligne dans la console.
 */
test('.classes et l’histogramme réglable de la carte', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(
		page,
		'T = 151 ; 152 ; 155 ; 156 ; 158 ; 159 ; 160 ; 160 ; 161 ; 162 ; 163 ; 164 ; 165 ; 165 ; 166 ; 167 ; 168 ; 168 ; 169 ; 170 ; 170 ; 171 ; 172 ; 173 ; 174 ; 175 ; 175 ; 176 ; 177 ; 178 ; 179 ; 180 ; 181 ; 182 ; 183 ; 184 ; 185 ; 186 ; 187 ; 188'
	);
	const step = await calc(page, '.classes T pas 5');
	expect(step.refused).toBe(false);
	expect(step.text).toContain('T regroupée en 8 classes de largeur 5, de 150 à 190 (40 valeurs)');
	await expect(step.line.locator('.stat-rectangle')).toHaveCount(8);
	await step.line.screenshot({ path: info.outputPath('classes-pas.png') });

	const bounds = await calc(page, '.classes T : 150 ; 160 ; 165 ; 170 ; 190');
	expect(bounds.text).toContain('densité');
	await bounds.line.screenshot({ path: info.outputPath('classes-bornes.png') });

	const many = await calc(page, '.classes T pas 1');
	await expect(many.line.locator('.stat-rectangle')).toHaveCount(37);
	await many.line.screenshot({ path: info.outputPath('classes-37.png') });

	await setConsole(page, false);
	await cardAction(page, 'T', 'Histogramme');
	const chart = page.locator('[data-diagramme="T"]');
	await expect(chart.locator('.stat-rectangle')).toHaveCount(8);
	await chart.screenshot({ path: info.outputPath('histogramme-carte.png') });

	const width = chart.getByRole('slider', { name: 'Largeur des classes de T' });
	await width.focus();
	await page.keyboard.press('ArrowLeft');
	await page.keyboard.press('ArrowLeft');
	await page.keyboard.press('ArrowLeft');
	await expect(width).toHaveAttribute('aria-valuetext', 'largeur 2');
	await expect(chart.locator('.stat-rectangle')).toHaveCount(19);
	await expect(chart.locator('code')).toHaveText('.classes T pas 2 de 150');
	await chart.screenshot({ path: info.outputPath('histogramme-largeur-2.png') });

	await chart.getByRole('button', { name: 'Écrire', exact: true }).click();
	await expect(chart.getByRole('status')).toHaveText('Écrit dans la console.');
	await setConsole(page, true);
	await expect(page.locator('ol.historique > li').last()).toContainText(
		'T regroupée en 19 classes de largeur 2, de 150 à 188'
	);

	await page.setViewportSize({ width: 390, height: 1600 });
	await setConsole(page, false);
	await openView(page, 'Données');
	await chart.scrollIntoViewIfNeeded();
	await chart.screenshot({ path: info.outputPath('histogramme-telephone.png') });
});

/**
 * Diagramme en points (PR L3c, phase 0 du lot 3 § 4, Q-L3-4 (a)) : un point par
 * individu, empilé au-dessus de sa valeur ; moyenne et médiane sous l'axe. Au-delà
 * de 100 individus, la carte le dit et propose l'histogramme.
 */
test('le diagramme en points de la carte', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);

	await calc(
		page,
		'A = 12 ; 15 ; 9 ; 15 ; 20 ; 15 ; 9 ; 11 ; 14 ; 15 ; 13 ; 12 ; 10 ; 16 ; 8 ; 12'
	);
	await calc(page, 'B = 12,1 ; 12,15 ; 12,1 ; 12,3 ; 11,95');
	await setConsole(page, false);

	await cardAction(page, 'A', 'Diagramme en points');
	const chart = page.locator('[data-diagramme="A"]');
	await expect(chart.locator('circle.point')).toHaveCount(16);
	await expect(chart.locator('[data-repere="médiane"]')).toHaveText('médiane = 12,5');
	await chart.screenshot({ path: info.outputPath('points-carte.png') });

	await cardAction(page, 'B', 'Diagramme en points');
	const decimals = page.locator('[data-diagramme="B"]');
	await expect(decimals.locator('circle.point')).toHaveCount(5);
	await decimals.screenshot({ path: info.outputPath('points-decimales.png') });

	await page.setViewportSize({ width: 390, height: 1600 });
	await openView(page, 'Données');
	await chart.scrollIntoViewIfNeeded();
	await chart.screenshot({ path: info.outputPath('points-telephone.png') });

	await page.setViewportSize({ width: 1280, height: 1600 });
	await setConsole(page, true);
	const many = Array.from({ length: 120 }, (_, i) => 150 + (i % 30)).join(' ; ');
	await calc(page, `C = ${many}`);
	await setConsole(page, false);
	await cardAction(page, 'C', 'Diagramme en points');
	const refused = page.locator('[data-diagramme="C"]');
	await expect(refused).toContainText('Prends l’histogramme.');
	await refused.screenshot({ path: info.outputPath('points-trop.png') });
	await refused.getByRole('button', { name: 'Voir l’histogramme' }).click();
	await expect(refused.locator('.stat-rectangle').first()).toBeVisible();
});

/**
 * Boîtes côte à côte (PR L3d, phase 0 du lot 3 § 5) : `.comparer` garde son
 * tableau et ajoute dessous une boîte par liste, sur un même axe ; de 2 à 5
 * listes ; aucune phrase de conclusion (Q112).
 */
test('.comparer : le tableau, puis les boîtes sur un même axe', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, 'A = 12 ; 15 ; 9 ; 14 ; 10 ; 13 ; 11');
	await calc(page, 'B = 8 ; 17 ; 11 ; 13 ; 16 ; 7 ; 19 ; 5');
	await calc(page, 'C = 10 ; 10 ; 11 ; 12 ; 10');
	await calc(page, 'D = 14 ; 14 ; 14');
	await calc(page, 'E = 2,5 ; 6 ; 9,5 ; 12 ; 20');

	const two = await calc(page, '.comparer A B');
	expect(two.refused).toBe(false);
	expect(two.text).toContain('Comparaison de A (7 valeurs) et B (8 valeurs)');
	const twoFigure = two.line.locator('figure.stat-figure');
	await expect(twoFigure.locator('table.stat-tableau')).toBeVisible();
	await expect(twoFigure.locator('.stat-comparaison-boites svg')).toBeVisible();
	await twoFigure.scrollIntoViewIfNeeded();
	await twoFigure.screenshot({ path: info.outputPath('comparer-deux.png') });

	const five = await calc(page, '.comparer A B C D E');
	expect(five.refused).toBe(false);
	expect(five.text).toContain(
		'Comparaison de A (7 valeurs), B (8 valeurs), C (5 valeurs), D (3 valeurs) et E (5 valeurs)'
	);
	const fiveFigure = five.line.locator('figure.stat-figure');
	await expect(fiveFigure.locator('table.stat-tableau thead th')).toHaveCount(5);
	await fiveFigure.scrollIntoViewIfNeeded();
	await fiveFigure.screenshot({ path: info.outputPath('comparer-cinq.png') });

	const six = await calc(page, '.comparer A B C D E A');
	expect(six.refused).toBe(true);

	await page.setViewportSize({ width: 390, height: 1600 });
	await fiveFigure.scrollIntoViewIfNeeded();
	await fiveFigure.screenshot({ path: info.outputPath('comparer-telephone.png') });
});

/**
 * Le nuage aux points qu'on déplace (PR L3e, phase 0 du lot 3 § 6, Q-L3-5) : sous
 * `.ajustement L : M`, le nuage, sa droite et G ; un point glissé à la souris fait
 * suivre la droite, G et r ; « Revenir » remet les points, « Écrire » ajoute
 * `.ajustement` avec les valeurs du dessin. La ligne tapée ne change pas.
 */
test('.ajustement : le nuage aux points qu’on déplace', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, 'L = 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8');
	await calc(page, 'M = 2 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 15');

	const fit = await calc(page, '.ajustement L : M');
	expect(fit.refused).toBe(false);
	const answer = await fit.line.locator('.reponse').innerText();
	const figure = fit.line.locator('figure.stat-figure');
	await expect(figure.locator('line.stat-droite')).toBeVisible();
	await expect(fit.line).toContainText('Fais glisser un point : la droite, G et r suivent.');
	await figure.scrollIntoViewIfNeeded();
	await fit.line.screenshot({ path: info.outputPath('nuage-depart.png') });

	// Le point le plus haut (8 ; 15), glissé vers le bas
	const top = figure.locator('circle.stat-nuage-prise').nth(7);
	const box = (await top.boundingBox())!;
	await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
	await page.mouse.down();
	await page.mouse.move(box.x + box.width / 2, box.y + 200, { steps: 8 });
	await page.mouse.up();

	await expect(fit.line).toContainText('Droite des moindres carrés : y =');
	await expect(fit.line).toContainText('Coefficient de corrélation : r ≈ 0,');
	expect(await fit.line.locator('.reponse').innerText()).toBe(answer);
	await fit.line.screenshot({ path: info.outputPath('nuage-glisse.png') });

	// Au clavier : le bouton invisible du point 1, flèche vers le haut
	await fit.line.getByRole('button', { name: /^Point 1 : \(1 ; 2\)/ }).focus();
	await page.keyboard.press('ArrowUp');
	await expect(fit.line.getByRole('button', { name: /^Point 1 : \(1 ; 3\)/ })).toBeAttached();

	await fit.line.getByRole('button', { name: 'Écrire' }).click();
	const written = page.locator('ol.historique > li').last();
	await expect(written).toContainText('.ajustement 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 : 3 ; 4');
	await expect(written.locator('figure.stat-figure')).toBeVisible();

	await fit.line.getByRole('button', { name: 'Revenir' }).click();
	await expect(fit.line).toContainText('Fais glisser un point');

	await page.setViewportSize({ width: 390, height: 1600 });
	await figure.scrollIntoViewIfNeeded();
	await fit.line.screenshot({ path: info.outputPath('nuage-telephone.png') });
});

/**
 * Carrés des écarts et droite à la main (PR L3f, phase 0 du lot 3 § 6, Q-L3-6) ;
 * clavier du nuage d'un seul arrêt de Tab (décidé le 2026-12-08).
 */
test('.ajustement : carrés des écarts, droite à la main, clavier du nuage', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, 'L = 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8');
	await calc(page, 'M = 2 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 15');
	const fit = await calc(page, '.ajustement L : M');
	const figure = fit.line.locator('figure.stat-figure');

	await fit.line.getByRole('button', { name: 'Carrés des écarts' }).click();
	await expect(figure.locator('rect.stat-carre')).toHaveCount(8);
	await expect(fit.line).toContainText('Somme des carrés des écarts : S ≈ 1,619');
	await figure.scrollIntoViewIfNeeded();
	await fit.line.screenshot({ path: info.outputPath('carres-moindres-carres.png') });

	await fit.line.getByRole('button', { name: 'Droite à la main' }).click();
	await expect(figure.locator('line.stat-droite-main')).toHaveCount(1);
	await expect(fit.line).toContainText('Somme des carrés, ta droite : S = 132');
	await fit.line.screenshot({ path: info.outputPath('carres-droite-a-la-main.png') });

	// La seconde poignée, glissée vers le haut à la souris
	const handle = figure.locator('g.stat-poignee-main circle:not(.stat-poignee-halo)').nth(1);
	const box = (await handle.boundingBox())!;
	await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
	await page.mouse.down();
	await page.mouse.move(box.x + box.width / 2, box.y - 150, { steps: 8 });
	await page.mouse.up();
	await expect(fit.line).toContainText(/Ta droite : y = \d/);
	await fit.line.screenshot({ path: info.outputPath('carres-poignee-glissee.png') });

	// Clavier : un seul arrêt ; Tab passe au point suivant sans quitter le nuage
	const stop = fit.line.locator('[data-nuage-points]');
	await stop.focus();
	await expect(stop).toHaveAttribute('aria-label', /^Point 1 : \(1 ; 2\)/);
	await page.keyboard.press('Tab');
	await expect(stop).toBeFocused();
	await expect(stop).toHaveAttribute('aria-label', /^Point 2 : \(2 ; 4\)/);
	await page.keyboard.press('ArrowUp');
	await expect(fit.line.locator('[data-nuage-annonce]')).toContainText(
		'Coefficient de corrélation'
	);
	await page.keyboard.press('Escape');
	await expect(page.locator('#atelier-console')).toBeVisible();
	await page.keyboard.press('Tab');
	await expect(stop).not.toBeFocused();

	await page.setViewportSize({ width: 390, height: 1600 });
	await figure.scrollIntoViewIfNeeded();
	await fit.line.screenshot({ path: info.outputPath('carres-telephone.png') });
});

/**
 * Théorème central limite (PR L3g, phase 0 du lot 3 § 7, Q-L3-7) :
 * `.échantillons X 1000 30` tire la loi retenue de X ; la courbe N(μ ; σ²/n)
 * par-dessus l'histogramme (axe « Densité ») ; le curseur n retire les
 * échantillons (n = 1 : l'exponentielle, très dissymétrique) ; « Revenir »,
 * « Écrire ».
 */
test('.échantillons X : courbe N(μ ; σ²/n), curseur n, Revenir, Écrire', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, '.exponentielle X 0,5');
	const line = await calc(page, '.échantillons X 1000 30');
	expect(line.refused).toBe(false);
	expect(line.text).toContain('μ = E(X) = 2 ; σ ≈ 2 ; 2σ/√n ≈ 0,73');
	const rects = line.line.locator('rect.stat-rectangle');
	expect(await rects.count()).toBeGreaterThan(3);
	await expect(line.line.locator('polyline.stat-densite')).toHaveCount(0);

	// La courbe : l'axe passe en densité
	const curve = line.line.getByRole('button', { name: 'Courbe N(μ ; σ²/n)' });
	await curve.click();
	await expect(curve).toHaveAttribute('aria-pressed', 'true');
	await expect(line.line.locator('polyline.stat-densite')).toHaveCount(1);
	await expect(line.line.getByText('Densité', { exact: true })).toBeVisible();
	await line.line.scrollIntoViewIfNeeded();
	await line.line.screenshot({ path: info.outputPath('tcl-n30-courbe.png') });

	// Le curseur à n = 1 : l'exponentielle, la phrase suit
	const thumb = line.line.getByRole('slider', { name: 'Taille n des échantillons' });
	await thumb.focus();
	await page.keyboard.press('Home');
	await expect(thumb).toHaveAttribute('aria-valuetext', 'n = 1');
	await expect(line.line.locator('[data-moyennes-echantillons] p')).toContainText(
		/^n = 1 : \d+ échantillons sur 1000/
	);
	await line.line.screenshot({ path: info.outputPath('tcl-n1-courbe.png') });

	// n = 100
	await page.keyboard.press('End');
	await expect(thumb).toHaveAttribute('aria-valuetext', 'n = 100');
	await line.line.screenshot({ path: info.outputPath('tcl-n100-courbe.png') });

	// « Écrire » : une nouvelle ligne au n du curseur ; la ligne tapée reste
	const lines = page.locator('ol.historique > li');
	const before = await lines.count();
	await line.line.getByRole('button', { name: 'Écrire' }).click();
	await expect(lines).toHaveCount(before + 1);
	await expect(lines.last()).toContainText('.échantillons X 1000 100');
	expect(line.text).toContain('1000 échantillons de 30 tirages de X');

	// « Revenir » : le n tapé
	await line.line.getByRole('button', { name: 'Revenir' }).click();
	await expect(thumb).toHaveAttribute('aria-valuetext', 'n = 30');
	await expect(line.line.getByRole('button', { name: 'Revenir' })).toHaveCount(0);

	// Les deux listes ont le même curseur
	await calc(page, 'L = 1 ; 2 ; 3 ; 4 ; 5 ; 6');
	await calc(page, 'M = 1/6 ; 1/6 ; 1/6 ; 1/6 ; 1/6 ; 1/6');
	const die = await calc(page, '.échantillons L M 50 100');
	await expect(die.line.getByRole('slider', { name: 'Taille n des échantillons' })).toHaveCount(1);

	await page.setViewportSize({ width: 390, height: 1600 });
	await line.line.scrollIntoViewIfNeeded();
	await line.line.screenshot({ path: info.outputPath('tcl-telephone.png') });
});

/**
 * Centrer-réduire et tirer (PR L3h, phase 0 du lot 3 § 8) : `.centrer T` crée la
 * carte Z et dit la moyenne et l'écart type ; `.tirer T 3` crée une liste de trois
 * individus, la graine dans le texte ; trop d'individus sans remise : le refus.
 */
test('.centrer et .tirer : deux listes créées, leurs cartes', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 1600 });
	await openAtelier(page);

	await calc(page, 'T = 2 ; 4 ; 4 ; 4 ; 5 ; 5 ; 7 ; 9');
	const centered = await calc(page, '.centrer T');
	expect(centered.refused).toBe(false);
	expect(centered.text).toContain('T centrée réduite → Z : z = (x − x̄) / σ, au millième');
	expect(centered.text).toContain('moyenne x̄ = 5 ; écart type σ = 2 (division par n)');
	await expect(cardLocator(page, 'Z')).toHaveCount(1);
	await centered.line.screenshot({ path: info.outputPath('centrer.png') });

	const drawn = await calc(page, '.tirer T 3');
	expect(drawn.refused).toBe(false);
	expect(drawn.text).toMatch(/3 individus tirés au hasard sans remise dans T \(graine \d+\) → L/);
	await expect(cardLocator(page, 'L')).toHaveCount(1);

	const refused = await calc(page, '.tirer T 9');
	expect(refused.refused).toBe(true);
	await cardLocator(page, 'Z').screenshot({ path: info.outputPath('carte-z.png') });
});
