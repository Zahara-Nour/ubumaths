#!/usr/bin/env tsx

/**
 * « Terminale, possible aussi en 1re spé » sur six exercices déjà en base
 * =======================================================================
 *
 * Règle de David (2026-12-24) : une fiche de 1re ne contient que des exercices qu'un élève de 1re
 * peut faire seul. Un exercice qui fait découvrir une notion de Terminale l'explique entièrement ;
 * il porte ses points de Terminale et « possible aussi en 1re spé » (ADR 0058).
 *
 * - Les quatre « Vers la Terminale » du pilote « Suites » : la mention seule.
 * - « Dériver une fonction composée avec une fonction affine » et « Parité et périodicité » : la
 *   mention, leurs points de Terminale, et un début d'énoncé qui explique la notion (français et
 *   anglais). Le texte remplacé doit être présent tel quel : sinon, arrêt avant toute écriture.
 *
 * Les six ne sont que dans des fiches au brouillon : la version est modifiée sur place.
 * Rejouable : un exercice déjà conforme n'est pas réécrit.
 *
 * Usage :
 *   pnpm tsx scripts/classiques/marquer-possible-aussi-1spe.ts             # simulation (prod, lecture)
 *   pnpm tsx scripts/classiques/marquer-possible-aussi-1spe.ts --publier   # écrit en prod (David)
 */

import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { getExercise, updateExercise } from '#lib/server/exercises.ts';
import { updateExerciseSchema } from '#lib/server/validation/exercises.ts';
import type { Database } from '#lib/types/database.ts';

interface Retouche {
	id: string;
	titre: string;
	/** Points de Terminale à ajouter */
	points: string[];
	/** Remplacements dans l'énoncé guidé : [français, anglais], chacun [avant, après] */
	enonce?: [[string, string], [string, string]];
}

const PUBLIER = process.argv.includes('--publier');
const PROJET_PROD = 'cnevnzsvixxpnurautls.';
const NIVEAU = '1_SPE';

const RETOUCHES: Retouche[] = [
	{ id: '7c17fbb3', titre: 'Une première récurrence', points: [] },
	{ id: '42938f4e', titre: 'La méthode de Héron', points: [] },
	{ id: 'f922a356', titre: 'La série harmonique', points: [] },
	{ id: '5f3c557a', titre: 'Archimède encadre π', points: [] },
	{
		id: '4c1eea1a',
		titre: 'Dériver une fonction composée avec une fonction affine',
		points: ['TSPE-413', 'TCOMP-341'],
		enonce: [
			[
				"Rappel : si ~g~ est dérivable, la fonction $x\\mapsto g(ax+b)$ est dérivable là où ~ax+b~ appartient à l'ensemble de dérivabilité de ~g~, et sa dérivée est $x\\mapsto a\\,g'(ax+b)$.",
				"En Terminale, on démontre la propriété suivante, **admise** ici : si ~g~ est dérivable, la fonction $x\\mapsto g(ax+b)$ est dérivable là où ~ax+b~ appartient à l'ensemble de dérivabilité de ~g~, et sa dérivée est $x\\mapsto a\\,g'(ax+b)$.\n\nExemple : ~k(x)=(2x+1)^{3}~ s'écrit ~g(2x+1)~ avec ~g(X)=X^{3}~, donc ~a=2~ et ~b=1~. Comme ~g'(X)=3X^{2}~, la fonction ~k~ est dérivable sur $\\mathbb{R}$ et $k'(x)=2\\times 3(2x+1)^{2}=6(2x+1)^{2}$."
			],
			[
				"Reminder: if ~g~ is differentiable, the function $x\\mapsto g(ax+b)$ is differentiable wherever ~ax+b~ lies in the set on which ~g~ is differentiable, and its derivative is $x\\mapsto a\\,g'(ax+b)$.",
				"The following property is proved in the final year and **assumed** here: if ~g~ is differentiable, the function $x\\mapsto g(ax+b)$ is differentiable wherever ~ax+b~ lies in the set on which ~g~ is differentiable, and its derivative is $x\\mapsto a\\,g'(ax+b)$.\n\nExample: ~k(x)=(2x+1)^{3}~ can be written ~g(2x+1)~ with ~g(X)=X^{3}~, so ~a=2~ and ~b=1~. Since ~g'(X)=3X^{2}~, the function ~k~ is differentiable on $\\mathbb{R}$ and $k'(x)=2\\times 3(2x+1)^{2}=6(2x+1)^{2}$."
			]
		]
	},
	{
		id: 'e4ea47ab',
		titre: 'Parité et périodicité',
		points: ['TSPE-597', 'TSPE-598'],
		enonce: [
			[
				'Toutes les fonctions de cet exercice sont définies sur $\\mathbb{R}$.',
				"Toutes les fonctions de cet exercice sont définies sur $\\mathbb{R}$. On utilisera deux propriétés du cosinus et du sinus, qui se lisent sur le cercle trigonométrique.\n\n- **Parité** : les points associés à ~x~ et à ~-x~ sont symétriques par rapport à l'axe des abscisses. Donc, pour tout réel ~x~, ~cos(-x)=cos(x)~ et ~sin(-x)=-sin(x)~.\n- **Périodicité** : après un tour complet, on revient au même point. Donc, pour tout réel ~x~, ~cos(x+2\\pi)=cos(x)~ et ~sin(x+2\\pi)=sin(x)~.\n\nPlus généralement, une fonction ~f~ est **périodique de période ~T~**, où ~T>0~, si ~f(x+T)=f(x)~ pour tout réel ~x~ : sa courbe se répète à l'identique tous les ~T~."
			],
			[
				'All the functions in this exercise are defined on $\\mathbb{R}$.',
				'All the functions in this exercise are defined on $\\mathbb{R}$. We will use two properties of cosine and sine, which can be read from the unit circle.\n\n- **Parity**: the points associated with ~x~ and ~-x~ are symmetric about the horizontal axis. So, for every real number ~x~, ~cos(-x)=cos(x)~ and ~sin(-x)=-sin(x)~.\n- **Periodicity**: after a full turn, we are back at the same point. So, for every real number ~x~, ~cos(x+2\\pi)=cos(x)~ and ~sin(x+2\\pi)=sin(x)~.\n\nMore generally, a function ~f~ is **periodic with period ~T~**, where ~T>0~, if ~f(x+T)=f(x)~ for every real number ~x~: its graph repeats identically every ~T~.'
			]
		]
	}
];

const estObjet = (x: unknown): x is Record<string, unknown> =>
	typeof x === 'object' && x !== null && !Array.isArray(x);

/** Remplace une fois ; `null` si le nouveau texte est déjà là */
function remplacer(texte: unknown, [avant, apres]: [string, string], ou: string): string | null {
	if (typeof texte !== 'string') throw new Error(`${ou} : énoncé illisible`);
	if (texte.includes(apres)) return null;
	if (texte.split(avant).length !== 2) throw new Error(`${ou} : texte à remplacer introuvable`);
	return texte.replace(avant, () => apres);
}

/** Les variantes de l'exercice avec le nouvel énoncé guidé ; `null` : rien à changer */
function nouvellesVariantes(variations: unknown, r: Retouche): unknown[] | null {
	if (!r.enonce) return null;
	if (!Array.isArray(variations) || variations.length !== 1 || !estObjet(variations[0]))
		throw new Error(`« ${r.titre} » : une seule variante attendue`);
	const v = variations[0];
	const tr = estObjet(v.translations) ? v.translations : {};
	const en = estObjet(tr.en) ? tr.en : {};
	const fr = remplacer(v.statement_md, r.enonce[0], `« ${r.titre} », français`);
	const anglais = remplacer(en.statement_md, r.enonce[1], `« ${r.titre} », anglais`);
	if (fr === null && anglais === null) return null;
	return [
		{
			...v,
			statement_md: fr ?? v.statement_md,
			translations: { ...tr, en: { ...en, statement_md: anglais ?? en.statement_md } }
		}
	];
}

async function main(): Promise<void> {
	config({ path: '.env', override: true, quiet: true });
	const url = process.env.PUBLIC_SUPABASE_URL ?? '';
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY ?? '';
	if (!url || !cle || !new URL(url).hostname.startsWith(PROJET_PROD))
		throw new Error(`Base inattendue : ${url}`);
	const supabase = createClient<Database>(url, cle, { auth: { persistSession: false } });
	console.log(`${PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}\n`);

	const { data: lus, error } = await supabase
		.from('exercises')
		.select('id, title')
		.in(
			'title',
			RETOUCHES.map((r) => r.titre)
		);
	if (error) throw new Error(`Lecture des exercices impossible : ${error.message}`);
	const { data: points, error: ep } = await supabase
		.from('curriculum_points')
		.select('id, code')
		.in(
			'code',
			RETOUCHES.flatMap((r) => r.points)
		)
		.is('archived_at', null);
	if (ep) throw new Error(`Lecture des points impossible : ${ep.message}`);

	// Tout préparer avant la première écriture
	const plans = [];
	for (const r of RETOUCHES) {
		const id = lus.find((e) => e.id.startsWith(r.id) && e.title === r.titre)?.id;
		if (!id) throw new Error(`« ${r.titre} » (${r.id}) introuvable`);
		const { data: exercice, error: ee } = await getExercise(supabase, id);
		if (ee || !exercice?.created_by) throw new Error(`« ${r.titre} » : lecture impossible`);
		const { data: brouillons, error: ew } = await supabase
			.from('worksheet_exercises')
			.select('worksheets!inner(title, status)')
			.eq('exercise_id', id);
		if (ew) throw new Error(`« ${r.titre} », fiches : ${ew.message}`);
		const publiee = brouillons.find((l) => l.worksheets.status !== 'draft');
		if (publiee)
			throw new Error(
				`« ${r.titre} » : la fiche « ${publiee.worksheets.title} » n'est plus au brouillon`
			);
		const { data: poses, error: eq } = await supabase
			.from('exercise_curriculum_points')
			.select('point_id')
			.eq('exercise_id', id);
		if (eq) throw new Error(`« ${r.titre} », points : ${eq.message}`);

		const ajouts = r.points.map((code) => {
			const point = points.find((p) => p.code === code);
			if (!point) throw new Error(`Point ${code} introuvable`);
			return point;
		});
		const variations = nouvellesVariantes(exercice.variations, r);
		const niveaux = exercice.extra_grades ?? [];
		const maj = {
			...(niveaux.includes(NIVEAU) ? {} : { extra_grades: [...niveaux, NIVEAU] }),
			...(variations ? { variations } : {})
		};
		const v = updateExerciseSchema.safeParse(maj);
		if (!v.success) {
			const i = v.error.issues[0];
			throw new Error(`« ${r.titre} » : Zod refuse — ${i.path.join('.')} ${i.message}`);
		}
		plans.push({
			id,
			titre: r.titre,
			auteur: exercice.created_by,
			maj,
			points: ajouts.filter((p) => !poses.some((x) => x.point_id === p.id))
		});
	}

	for (const p of plans) {
		const quoi = [
			'extra_grades' in p.maj && 'possible aussi en 1re spé',
			p.points.length > 0 && `points ${p.points.map((x) => x.code).join(' ')}`,
			'variations' in p.maj && 'énoncé complété (fr, en)'
		].filter(Boolean);
		console.log(`  ${p.titre} → ${quoi.join(' · ') || 'rien à faire'}`);
		if (!PUBLIER) continue;
		if (p.points.length > 0) {
			const { data, error: ei } = await supabase
				.from('exercise_curriculum_points')
				.insert(p.points.map((x) => ({ exercise_id: p.id, point_id: x.id })))
				.select('point_id');
			if (ei || data.length !== p.points.length)
				throw new Error(`« ${p.titre} », points : ${ei?.message ?? 'lignes manquantes'}`);
		}
		if (Object.keys(p.maj).length > 0) {
			const { data, error: eu } = await updateExercise(supabase, p.id, p.maj as never, p.auteur);
			if (eu || !data) throw new Error(`« ${p.titre} » : ${eu?.message ?? 'aucune ligne'}`);
		}
	}
	if (!PUBLIER) {
		console.log('\nSimulation terminée, rien n’a été écrit.');
		return;
	}

	const { data: niveaux, error: en } = await supabase
		.from('exercise_levels')
		.select('exercise_id, computed_grades, extra_grades')
		.in(
			'exercise_id',
			plans.map((p) => p.id)
		);
	if (en) throw new Error(`Relecture impossible : ${en.message}`);
	for (const p of plans) {
		const n = niveaux.find((x) => x.exercise_id === p.id);
		// Les points de 1re restent : la vue ne garde que les niveaux les plus tardifs
		const calcules = n?.computed_grades ?? [];
		if (
			!calcules.includes('T_SPE') ||
			calcules.includes(NIVEAU) ||
			!n?.extra_grades?.includes(NIVEAU)
		)
			throw new Error(`« ${p.titre} » : « ${n?.computed_grades} + ${n?.extra_grades} » lu`);
	}
	console.log('\n✅ Terminé : les six sont « Terminale, possible aussi en 1re spé ».');
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});
