// Jetable : fabrique T_COMP-equa-diff.json depuis le journal (libellés), les paquets validés, les fichiers O… et la prod
// (lecture seule). Usage : tsx gen-objectifs.mts <racine du dépôt> <sortie>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const [racine, sortie] = process.argv.slice(2);
const { createScriptClient } = await import(`${racine}/scripts/relecture/common.ts`);
// n° : M'entraîner / Me tester
const PAQUETS: Record<number, string> = {
	1: '4329e837 / O1a O1b',
	2: '3dbc5a7b / O2a',
	3: 'e6f2aed3 02ee0bb5 / 3204063a 02ee0bb5',
	4: 'fe25be0a e256f07a / b089cd0e e256f07a',
	5: 'd0930e8c 9f47bf89 10c6d48e bc577ba3 6d1ab405 / 15145b42 bc577ba3 8d9cbd05 6d1ab405',
	6: 'b46ed512 d0930e8c / 1a6ae53c',
	7: 'fe25be0a d0930e8c / 03d754b3 0865c8cb O7a',
	8: '9a165e2a / O8a O8b',
	9: '5439aae4 0cbbbe91 O9b / O9a O9b',
	10: '11eac96b 194a7c10 / cb5143f1',
	11: 'f01270c2 2d480f3d / f55cdb2a O11a',
	12: 'efb12f4b 233f68c0 / 6f54bf2f 375dac14',
	13: 'a2b397e0 O13a / O13a a2b397e0',
	14: '25638771 968f4295 / 57bd0ea4 78ae392e 6a1090fa',
	15: '32bb4b83 / 319fdd47 b6232594',
	16: 'c79a1c43 2a1413ff / 00bfe57e dfc50175',
	17: '91ec014d 2a1413ff / 0f8839f1 31480eb9',
	18: '325e984a / O18a O18b O18c',
	19: '16974687 624bf511 / 79d39de8 d9eef36d',
	20: '16974687 624bf511 / 0bc489c3 bc3d4dcb',
	21: '10b04a0e eca33a85 3ed2ef72 / 10b04a0e eca33a85 3ed2ef72',
	22: '2595443d / e508a83a 2b8b3b7d',
	23: '2595443d d34dbc36 / d34dbc36 5b840e33'
};
type Modele = { templateId: string; modele: string };
const journal = readFileSync(`${racine}/docs/wip/objectifs-tcomp-equa-diff-progress.md`, 'utf8');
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
for (const g of ['primitives', 'composees', 'resoudre']) {
	const d = `${racine}/scripts/questions/tcomp-objectifs-equa-diff-${g}`;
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
	readFileSync(`${racine}/scripts/series/chapitres/T_COMP-equa-diff.json`, 'utf8')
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
				titre:
					'Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles',
				id: '2032997d-e3e6-412d-a564-581999ba2dca'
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
