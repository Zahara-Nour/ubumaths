// Jetable : fabrique T_COMP-densite.json depuis le journal (libellés), les paquets validés, les fichiers O… et la prod
// (lecture seule). Usage : tsx gen-objectifs.mts <racine du dépôt> <sortie>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const [racine, sortie] = process.argv.slice(2);
const { createScriptClient } = await import(`${racine}/scripts/relecture/common.ts`);
// n° : M'entraîner / Me tester
const PAQUETS: Record<number, string> = {
	1: 'd0082259 O01a / O01b',
	2: 'd0082259 2e344d57 O02a / O02b O02c O02d',
	3: '2e344d57 O03a / 3cfcc718 O03b',
	4: 'O04a / 6b26aba3 O04b',
	5: '720d9824 2e344d57 / O05a O05b O05c',
	6: '402235c3 / O06a O06b',
	7: 'O07a / O07b O07c',
	8: '00363538 85cdeead / O08a O08b',
	9: 'df88eea9 O09a / O09b',
	10: 'dcb2ce9c / O10',
	11: '46865530 d9ac0141 O11a / O11b',
	12: '46865530 89e16891 / O12a O12b',
	13: '46865530 O13a / 441d7ed2',
	14: '7e7533e9 / O14a O14b',
	15: '3d3327df / O15a O15b',
	16: 'ee932813 / O16a O16b',
	17: 'ee932813 970c2469 / O17a O17b',
	18: '970c2469 c6b5894c / O18',
	19: '970c2469 c6b5894c / O19',
	20: 'c6b5894c O20a / O20b',
	21: 'b49baba0 O21a / 63ee5d66',
	22: '01a856f8 O21a / O22',
	23: '01a856f8 / O23a O23b',
	24: '01a856f8 O24a / O24b O24c',
	25: 'b49baba0 88202a40 O25a / O25b',
	26: 'O26a / O26b O26c O26d',
	27: '01a856f8 / O27a O27b'
};
type Modele = { templateId: string; modele: string };
const journal = readFileSync(`${racine}/docs/wip/objectifs-tcomp-densite-progress.md`, 'utf8');
const liste = journal.split('## Étape 1')[1].split('### Points du programme')[0];
const libelles: { n: number; group_name: string; content: string }[] = [];
let groupe = '';
for (const l of liste.split('\n')) {
	const g = l.match(/^\*\*(.+)\*\*$/);
	if (g) groupe = g[1];
	const o = l.match(/^(\d+)\. (.+)$/);
	if (o) libelles.push({ n: Number(o[1]), group_name: groupe, content: o[2] });
}
if (libelles.length !== 27) throw new Error(`${libelles.length} libellés`);
const neufs = new Map<string, Modele>();
for (const g of ['probabilites', 'repartition', 'uniforme', 'exponentielle', 'durees']) {
	const d = `${racine}/scripts/questions/tcomp-objectifs-densite-${g}`;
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
	readFileSync(`${racine}/scripts/series/chapitres/T_COMP-densite.json`, 'utf8')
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
				titre: 'Modéliser une durée aléatoire : les lois à densité',
				id: 'f8f6c2af-766d-4805-ac63-9feb46d737a5'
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
