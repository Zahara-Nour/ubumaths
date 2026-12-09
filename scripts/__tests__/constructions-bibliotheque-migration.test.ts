/**
 * Migration des constructions classiques : la migration commitée est bien celle que
 * génère `scripts/constructions-bibliotheque/migration-contenu.ts` depuis
 * `src/lib/constructions-library/classiques.ts` (un script corrigé sans régénérer la
 * migration partirait en prod dans son ancienne forme).
 */

import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { CLASSIC_CONSTRUCTIONS } from '#lib/constructions-library/classiques.ts';
import { buildMigration } from '../constructions-bibliotheque/migration-contenu';

// Constantes

const MIGRATIONS = join(process.cwd(), 'supabase/migrations');
const SUFFIXE = '_constructions_bibliotheque_classiques.sql';

describe('migration des constructions classiques', () => {
	const fichiers = readdirSync(MIGRATIONS).filter((f) => f.endsWith(SUFFIXE));

	it('existe une seule fois', () => {
		expect(fichiers).toHaveLength(1);
	});

	it('est celle que génère le script (régénérer après toute retouche)', () => {
		const commitee = readFileSync(join(MIGRATIONS, fichiers[0]), 'utf-8');
		expect(commitee).toBe(buildMigration(CLASSIC_CONSTRUCTIONS));
	});

	it('insère en brouillon, sans jamais écraser', () => {
		const sql = buildMigration(CLASSIC_CONSTRUCTIONS);
		expect(sql).toContain('on conflict (id) do nothing;');
		expect(sql).not.toMatch(/'\{\}'::jsonb, true,/);
		// Le rollback (en commentaire) supprime ; le SQL joué, jamais.
		const joue = sql
			.split('\n')
			.filter((l) => !l.startsWith('--'))
			.join('\n')
			.replace(/\$dsl\$[\s\S]*?\$dsl\$/g, '');
		expect(joue).not.toMatch(/\b(update|delete|drop|truncate)\b/i);
	});
});
