/**
 * GET /api/teacher/template-options — tous les modèles de questions, en léger
 * ===========================================================================
 *
 * De quoi choisir des modèles dans une liste (boîte de l'objectif, chantier
 * `objectifs-chapitre`) : titre, classes, niveau, notion et « brouillon ». Ni
 * énoncé ni réponse. Lu avec le client du prof : sa policy lui rend déjà les
 * brouillons, aucun accès nouveau. Sans paramètre.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { readAllRows } from '#lib/server/read-all-rows.ts';
import type { TemplateOption } from '#lib/questions/template-options.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/template-options');

export const GET: RequestHandler = async ({ locals, setHeaders }) => {
	await requireRole(locals, 'teacher');

	let templates: TemplateOption[];
	try {
		const [rows, nodes] = await Promise.all([
			readAllRows(
				(from, to) =>
					locals.supabase
						.from('question_templates')
						.select(
							'id, title, grades, level, status, classification_node_id, course_card:options->courseCard'
						)
						.order('id')
						.range(from, to),
				'des modèles de questions'
			),
			readAllRows(
				(from, to) =>
					locals.supabase
						.from('classification_nodes')
						.select('id, name')
						.order('id')
						.range(from, to),
				"de l'arbre des notions"
			)
		]);
		const nodeNames = new Map(nodes.map((n) => [n.id, n.name]));
		const collator = new Intl.Collator('fr', { sensitivity: 'base', numeric: true });
		templates = rows
			.map((r) => ({
				id: r.id,
				title: r.title,
				grades: r.grades ?? [],
				level: r.level,
				draft: r.status !== 'published',
				courseCard: r.course_card === true,
				notion: r.classification_node_id ? (nodeNames.get(r.classification_node_id) ?? null) : null
			}))
			.sort((a, b) => collator.compare(a.title, b.title) || (a.level ?? 0) - (b.level ?? 0));
	} catch (err) {
		logger.error('Modèles illisibles', err);
		throw error(500, 'Impossible de charger les modèles de questions');
	}

	// Brouillons compris : jamais dans un cache partagé
	setHeaders({ 'Cache-Control': 'private, no-store' });
	return Response.json({ templates });
};
