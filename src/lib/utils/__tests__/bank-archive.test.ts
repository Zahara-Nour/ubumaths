/**
 * Archive d'une banque : aller-retour, refus d'un fichier abîmé ou d'une autre banque, découpage
 * des modèles en lots.
 *
 * @vitest-environment node
 */
import { describe, it, expect } from 'vitest';
import JSZip from 'jszip';
import {
	buildBankArchive,
	mergeQuestionResults,
	questionBackupDefect,
	questionRecords,
	readBankArchive,
	splitQuestionBackup
} from '#lib/utils/bank-archive.ts';
import { emptyQuestionRestoreResult } from '#lib/utils/question-backup-format.ts';

const PNG = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 1, 2, 3]);

function backupOf(count: number, padding = '') {
	return {
		format: 'chiphre-backup-modeles',
		version: '1.0',
		data: {
			question_templates: Array.from({ length: count }, (_, i) => ({
				id: `id-${i}`,
				title: `Modèle ${i}`,
				padding
			}))
		}
	};
}

async function bytesOf(blob: Blob): Promise<Uint8Array> {
	return new Uint8Array(await blob.arrayBuffer());
}

describe('archive d’une banque', () => {
	it('rend les données et les images telles qu’elles y sont entrées', async () => {
		const data = backupOf(3);
		const blob = await buildBankArchive('questions', data, 3, [
			{ path: 'entiers/reperage/droite.png', bytes: PNG },
			{ path: 'racine.png', bytes: PNG }
		]);

		const archive = await readBankArchive(await bytesOf(blob), 'questions');

		expect(archive.data).toEqual(data);
		expect(archive.manifest.counts).toEqual({ records: 3, images: 2 });
		expect(archive.images.map((i) => i.path).sort()).toEqual([
			'entiers/reperage/droite.png',
			'racine.png'
		]);
		expect([...archive.images[0].bytes]).toEqual([...PNG]);
	});

	it('refuse l’archive d’une autre banque', async () => {
		const blob = await buildBankArchive('exercises', {}, 0, []);
		await expect(readBankArchive(await bytesOf(blob), 'questions')).rejects.toThrow(
			'n’est pas celle des modèles de questions'
		);
	});

	it('refuse un fichier qui n’est pas une archive', async () => {
		await expect(readBankArchive(new Uint8Array([1, 2, 3, 4]), 'questions')).rejects.toThrow(
			'Fichier illisible'
		);
	});

	it('refuse un zip sans fiche de sauvegarde', async () => {
		const zip = new JSZip();
		zip.file('autre.txt', 'rien');
		const bytes = await zip.generateAsync({ type: 'uint8array' });
		await expect(readBankArchive(bytes, 'questions')).rejects.toThrow('Archive incomplète');
	});

	it('refuse une archive à qui il manque une image annoncée', async () => {
		const blob = await buildBankArchive('questions', backupOf(1), 1, [
			{ path: 'a.png', bytes: PNG },
			{ path: 'b.png', bytes: PNG }
		]);
		const zip = await JSZip.loadAsync(await bytesOf(blob));
		zip.remove('images/b.png');
		const bytes = await zip.generateAsync({ type: 'uint8array' });

		await expect(readBankArchive(bytes, 'questions')).rejects.toThrow('1 images sur les 2');
	});

	it('refuse une archive dont les données ne se lisent pas', async () => {
		const blob = await buildBankArchive('questions', backupOf(1), 1, []);
		const zip = await JSZip.loadAsync(await bytesOf(blob));
		zip.file('donnees.json', '{ coupé');
		const bytes = await zip.generateAsync({ type: 'uint8array' });

		await expect(readBankArchive(bytes, 'questions')).rejects.toThrow('Archive abîmée');
	});
});

describe('découpage des modèles en lots', () => {
	it('ne perd ni ne double aucun modèle, et garde l’ordre', () => {
		const backup = backupOf(250);
		const batches = splitQuestionBackup(backup, 3_000_000, 100);

		expect(batches).toHaveLength(3);
		const ids = batches.flatMap((b) => (questionRecords(b) ?? []).map((r) => r.id));
		expect(ids).toEqual(backup.data.question_templates.map((r) => r.id));
		// Chaque lot est une sauvegarde complète
		expect(batches[0]).toMatchObject({ format: 'chiphre-backup-modeles', version: '1.0' });
	});

	it('coupe aussi sur la taille, un modèle trop gros partant seul', () => {
		const batches = splitQuestionBackup(backupOf(3, 'x'.repeat(600)), 1000, 100);
		expect(batches).toHaveLength(3);
	});

	it('rend tel quel un fichier d’une autre forme : le serveur le refusera', () => {
		const other = { format: 'autre', data: { exercises: [] } };
		expect(splitQuestionBackup(other)).toEqual([other]);
	});

	it('rend un lot vide pour une banque vide', () => {
		expect(splitQuestionBackup(backupOf(0))).toHaveLength(1);
	});
});

describe('bilan de plusieurs envois', () => {
	it('additionne les comptes et garde tous les messages', () => {
		const a = emptyQuestionRestoreResult();
		a.stats.question_templates.imported = 2;
		a.stats.points.restored = 3;
		a.warnings.push({ record_id: '1', title: 'A', message: 'm' });
		const b = emptyQuestionRestoreResult();
		b.success = false;
		b.stats.question_templates.failed = 1;
		b.stats.question_templates.imported = 1;
		b.errors.push({ record_id: '2', title: 'B', error: 'e' });

		const merged = mergeQuestionResults([a, b]);

		expect(merged.success).toBe(false);
		expect(merged.stats.question_templates).toEqual({
			imported: 3,
			skipped: 0,
			replaced: 0,
			failed: 1
		});
		expect(merged.stats.points.restored).toBe(3);
		expect(merged.warnings).toHaveLength(1);
		expect(merged.errors).toHaveLength(1);
	});
});

describe('fichier vérifié en entier avant le premier envoi', () => {
	const record = (id: string, extra: Record<string, unknown> = {}) => ({
		id,
		type: 'fill_in_blanks',
		title: 'Modèle',
		status: 'published',
		grades: ['6e'],
		level: 1,
		variations: [{ statement: 'Énoncé' }],
		...extra
	});
	const file = (...records: unknown[]) => ({
		format: 'chiphre-backup-modeles',
		version: '1.0',
		data: { question_templates: records }
	});
	const ID_A = '11111111-1111-4111-8111-111111111111';
	const ID_B = '22222222-2222-4222-8222-222222222222';
	const ID_C = '33333333-3333-4333-8333-333333333333';

	it('accepte un fichier sain', () => {
		expect(questionBackupDefect(file(record(ID_A), record(ID_B)))).toBeNull();
	});

	it('nomme le modèle abîmé, même au milieu du fichier', () => {
		const defect = questionBackupDefect(
			file(record(ID_A), record(ID_B, { title: 'Sans variation', variations: [] }), record(ID_C))
		);
		expect(defect).toContain('modèle n° 2 « Sans variation » abîmé');
	});

	it('refuse un identifiant en double', () => {
		expect(questionBackupDefect(file(record(ID_A), record(ID_A)))).toContain('en double');
	});

	it('refuse la sauvegarde d’une autre banque', () => {
		expect(questionBackupDefect({ format: 'chiphre-backup', version: '1.0', data: {} })).toBe(
			'les modèles ne s’y lisent pas'
		);
		expect(questionBackupDefect({ ...file(record(ID_A)), format: 'chiphre-backup' })).toContain(
			'pas une sauvegarde de modèles'
		);
	});
});
