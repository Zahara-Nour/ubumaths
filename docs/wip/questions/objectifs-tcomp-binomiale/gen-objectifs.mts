// Jetable : fabrique T_COMP-binomiale.json depuis le journal (libellés), les paquets validés, les fichiers O… et la prod
// (lecture seule). Usage : tsx gen-objectifs.mts <racine du dépôt> <sortie>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const [racine, sortie] = process.argv.slice(2);
const { createScriptClient } = await import(`${racine}/scripts/relecture/common.ts`);
// n° : M'entraîner / Me tester
const PAQUETS: Record<number, string> = {
	1: '71a12f45 db8b5dc8 21822e75 / 2f7df238 0f524b2e O01',
	2: 'bd9b293f / 2568ec77 b6df13de dae1702b',
	3: '37ae6b00 / O03a O03b O03c',
	4: '3cb90b97 / O04a O04b',
	5: 'b71b4874 / O05',
	6: 'ef34cc66 77498f1b / O06 1978aebc',
	7: '4ccf75c2 1043c29e a5fd6528 / c5973dfb',
	8: 'c9413261 / 5c7519bf 4c370b7c b0d0ef53',
	9: '42bb2d66 4d0ee639 / 4c79583b',
	10: '7e357962 f2ed0ea0 / b278031a 991f71d7',
	11: 'd8c9cb60 d5780995 b535b8fd e82450c7 / cfa45942 22ed9bcd',
	12: '4d0ee639 07ebdcbe / 24c08ff5',
	13: '04e65a91 ef3c495c 98ce1795 / 55dc4adf O13',
	14: '4dcbae71 970dab52 / aeae81dd 4d7c07ba',
	15: '9fa1b0e9 50fec39e 30b597c3 4ff9d049 / a125d2bd 7284b1b3 7f589107',
	16: 'e56be9b5 a95a9c0d a3aa8f4a / 067df4b5 3c80bd46',
	17: 'd8c9cb60 a95a9c0d a3aa8f4a / fc407a50 3f020576',
	18: '3bd19f82 9c04693a / 45981bfb bb974bc5',
	19: '1220760b / bcaeb7a6 a5cf16f8',
	20: '796e5353 f7aa89d4 f0c8c1fc 1220760b / 8195c7ab c4f411f5',
	21: '4943ca05 7a58b19e 1220760b / 3740a4fb 76a86ffc',
	22: 'bacd052e / O22a O22b',
	23: 'dbee4649 38001c3f / 26989834 19c6f263',
	24: '480b58aa O24a / O24b O24c O24d',
	25: '9c6e9e04 6c80b4ec / e8694f14 0ceeb367',
	26: '9c6e9e04 6c80b4ec / 8d9d2c8f 0accc508',
	27: 'ac0b2c8f / 84edae7b 45d7126c 6c7e406a',
	28: '1317fe6f 6dd2f133 / 4bea8daf 73bd7b5d',
	29: 'ca014a7e 57847ca4 5ba712bc / d9644b58 556eba1f',
	30: '209861fb 69a05f98 / 3de32945 3443eeb2',
	31: 'a9c71276 2c116f4d 94b22887 201e64fd / 7273068d f0239d72 O31'
};
type Modele = { templateId: string; modele: string };
const journal = readFileSync(`${racine}/docs/wip/objectifs-tcomp-binomiale-progress.md`, 'utf8');
const liste = journal.split('## Étape 1')[1].split('### Points du programme')[0];
const libelles: { n: number; group_name: string; content: string }[] = [];
let groupe = '';
for (const l of liste.split('\n')) {
	const g = l.match(/^\*\*(.+)\*\*$/);
	if (g) groupe = g[1];
	const o = l.match(/^(\d+)\. (.+)$/);
	if (o) libelles.push({ n: Number(o[1]), group_name: groupe, content: o[2] });
}
if (libelles.length !== 31) throw new Error(`${libelles.length} libellés`);
const neufs = new Map<string, Modele>();
for (const g of ['uniforme', 'loi', 'decisions']) {
	const d = `${racine}/scripts/questions/tcomp-objectifs-binomiale-${g}`;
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
	readFileSync(`${racine}/scripts/series/chapitres/T_COMP-binomiale.json`, 'utf8')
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
				titre: 'Prévoir le nombre de succès sur plusieurs essais : la loi binomiale',
				id: '3d30a181-6516-4df1-b270-f18f78f6e98a'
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
