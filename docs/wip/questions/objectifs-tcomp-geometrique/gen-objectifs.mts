// Jetable : fabrique T_COMP-geometrique.json depuis le journal (libellés), les paquets validés, les fichiers O… et la prod
// (lecture seule). Usage : tsx gen-objectifs.mts <racine du dépôt> <sortie>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const [racine, sortie] = process.argv.slice(2);
const { createScriptClient } = await import(`${racine}/scripts/relecture/common.ts`);
// n° : M'entraîner / Me tester
const PAQUETS: Record<number, string> = {
	1: 'ea8d7ae6 b19062d4 / O01a O01b O01c',
	2: '9d72f1fa 30b597c3 / O02a O02b O02c',
	3: '592249c4 3bd19f82 9c04693a O03a / O03b O03c',
	4: '162adccd / O04',
	5: '162adccd / O05a O05b',
	6: '6ed30b1a 4fbb104d / O06',
	7: '6ed30b1a 13e2d419 / O07',
	8: '13e2d419 4fbb104d / O08a O08b',
	9: '13e2d419 4fbb104d / O09a O09b',
	10: 'O10a / O10b',
	11: 'f9c2527c 76b4061b / 76b4061b',
	12: 'f9c2527c / O12',
	13: 'O13a / O13b O13c',
	14: '9418b1ee / O14a O14b',
	15: '7d3632bb ccf9d5b4 / O15a O15b',
	16: 'c8e91340 / O16a O16b',
	17: 'O17a / O17b',
	18: '3f48b2c0 / O18a O18b'
};
type Modele = { templateId: string; modele: string };
const journal = readFileSync(`${racine}/docs/wip/objectifs-tcomp-geometrique-progress.md`, 'utf8');
const liste = journal.split('## Étape 1')[1].split('### Points du programme')[0];
const libelles: { n: number; group_name: string; content: string }[] = [];
let groupe = '';
for (const l of liste.split('\n')) {
	const g = l.match(/^\*\*(.+)\*\*$/);
	if (g) groupe = g[1];
	const o = l.match(/^(\d+)\. (.+)$/);
	if (o) libelles.push({ n: Number(o[1]), group_name: groupe, content: o[2] });
}
if (libelles.length !== 18) throw new Error(`${libelles.length} libellés`);
const neufs = new Map<string, Modele>();
for (const g of ['reconnaitre', 'calculer', 'esperance', 'memoire']) {
	const d = `${racine}/scripts/questions/tcomp-objectifs-geometrique-${g}`;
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
	readFileSync(`${racine}/scripts/series/chapitres/T_COMP-geometrique.json`, 'utf8')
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
				titre: "Prévoir l'attente du premier succès : la loi géométrique",
				id: 'd9e62784-857e-4fb6-b455-2aed529e2000'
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
