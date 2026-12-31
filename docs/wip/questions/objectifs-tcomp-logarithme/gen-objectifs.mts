// Jetable : fabrique T_COMP-logarithme.json depuis le journal (libellés), les paquets validés, les fichiers O… et la prod
// (lecture seule). Usage : tsx gen-objectifs.mts <racine du dépôt> <sortie>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const [racine, sortie] = process.argv.slice(2);
const { createScriptClient } = await import(`${racine}/scripts/relecture/common.ts`);
// n° : M'entraîner / Me tester
const PAQUETS: Record<number, string> = {
	1: '1a57c0a4 / 630a64b6 e2d18503',
	2: 'ffd5c051 d895cd63 / a262ac8c 8113cf87 ddfd1528',
	3: 'ffd5c051 8351767b 76b8d363 / 8351767b 76b8d363 841bba2a',
	4: '86c59a05 / a165b3c6 5e07e8ad',
	5: '66f033c1 / 6899f581 fd844501',
	6: 'd3301f2d 6db86c85 / 91e0d2ba 221032cf c8b5923d',
	7: 'f0a6ec4e 14036c68 / a8bcf0ce 44869432',
	8: '14036c68 80c48f6c / e87fcf36 08e981de',
	9: 'f1963ef2 a9e704c1 / 8f9dfa41 f2d8be1a',
	10: '4f1e938f / 91a6437f 245c57b7',
	11: '4ee9a359 O11 / O11',
	12: '28ede1b8 28359b03 / 582ace10 140e6b23',
	13: 'a6e58402 / 15d8787b 9c5767dd e1f204bc',
	14: '74b103a8 490df4cd 2a99fcc6 / 490df4cd 2a99fcc6',
	15: '9ad36217 / b0da9c6d 8fc6d049',
	16: '99326dee a6b6db45 e49adb14 / 5bb28134 74dd9b90 O16d',
	17: '9de80159 723779c8 / d69ee6e9 f8f3e84a 2b21ecee',
	18: 'ae42147e 00290647 / bfcb67fa f46fe41a',
	19: '8c7f5a60 4641a239 / 8c7f5a60 4641a239',
	20: '447167a7 / a3ea9303 4d583cfa 151fdfda',
	21: 'O21d O21e / O21d O21e',
	22: '2491dd75 O22c O22d / O22c O22d',
	23: '58845f60 / 4156508b 13c40343'
};
type Modele = { templateId: string; modele: string };
const journal = readFileSync(`${racine}/docs/wip/objectifs-tcomp-logarithme-progress.md`, 'utf8');
const liste = journal.split('## Étape 1')[1].split('### Points du programme')[0];
const libelles: { n: number; group_name: string; content: string }[] = [];
let groupe = '';
for (const l of liste.split('\n')) {
	const g = l.match(/^\*\*(.+)\*\*$/);
	if (g) groupe = g[1];
	const o = l.match(/^(\d+)\. (.+)$/);
	if (o) libelles.push({ n: Number(o[1]), group_name: groupe, content: o[2] });
}
if (libelles.length !== 23) throw new Error(`${libelles.length} libellés`);
const neufs = new Map<string, Modele>();
for (const g of ['seuils', 'limites', 'etudier']) {
	const d = `${racine}/scripts/questions/tcomp-objectifs-logarithme-${g}`;
	for (const f of readdirSync(d).filter((x) => x.endsWith('.json'))) {
		const j = JSON.parse(readFileSync(`${d}/${f}`, 'utf8'));
		if (!j.id) throw new Error(`${f} sans id`);
		neufs.set(f.split('-')[0], { templateId: j.id, modele: j.title });
	}
}
const { supabase } = createScriptClient(false);
const codes = [...new Set(Object.values(PAQUETS).flatMap((p) => p.split(/[ /]+/)))];
const base = new Map<string, Modele>();
await Promise.all(
	codes
		.filter((c) => !neufs.has(c))
		.map(async (c) => {
			const { data, error } = await supabase
				.from('question_templates')
				.select('id,title,status')
				.gte('id', `${c}-0000-0000-0000-000000000000`)
				.lte('id', `${c}-ffff-ffff-ffff-ffffffffffff`);
			if (error || data.length !== 1 || data[0].status !== 'published')
				throw new Error(`${c} : ${error?.message ?? JSON.stringify(data)}`);
			base.set(c, { templateId: data[0].id, modele: data[0].title });
		})
);
const prendre = (c: string): Modele => {
	const m = neufs.get(c) ?? base.get(c);
	if (!m) throw new Error(c);
	return m;
};
const objectifs = libelles.map(({ n, group_name, content }) => {
	const [e, t] = PAQUETS[n].split(' / ').map((p) => p.split(' ').map(prendre));
	return { content, group_name, entrainer: e, tester: t };
});
const utilises = new Set(
	objectifs.flatMap((o) => [...o.entrainer, ...o.tester].map((m) => m.templateId))
);
const series = JSON.parse(
	readFileSync(`${racine}/scripts/series/chapitres/T_COMP-logarithme.json`, 'utf8')
).series;
// Proposition : les séries Applications et Problèmes ; à faire valider par David (étape 5).
const seriesRemplacees = [];
for (const s of series) {
	const hors = (s.items ?? []).filter((i: Modele) => !utilises.has(i.templateId));
	console.log(
		String(s.series_type).padEnd(13),
		s.id.slice(0, 8),
		s.title,
		'| hors objectifs :',
		hors.map((i: Modele) => `${i.templateId.slice(0, 8)} ${i.modele}`).join(' ; ') || '-'
	);
	if (['applications', 'problems'].includes(s.series_type))
		seriesRemplacees.push({ id: s.id, titre: s.title });
}
writeFileSync(
	sortie,
	JSON.stringify(
		{
			modeleDeChapitre: {
				titre: "Résoudre quand l'inconnue est en exposant : le logarithme",
				id: '4d366932-a465-4c44-b969-b1fa00e60012'
			},
			section: 'Les exercices',
			seriesRemplacees,
			objectifs
		},
		null,
		'\t'
	) + '\n'
);
console.log(
	objectifs.length,
	'objectifs ;',
	neufs.size,
	'neufs ; oubliés :',
	[...neufs].filter(([, m]) => !utilises.has(m.templateId)).map(([k]) => k),
	'; existants :',
	base.size
);
