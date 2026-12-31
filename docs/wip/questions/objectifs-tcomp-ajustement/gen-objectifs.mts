// Jetable : fabrique T_COMP-ajustement.json depuis le journal (libellés), les paquets validés, les fichiers O… et la prod
// (lecture seule). Usage : tsx gen-objectifs.mts <racine du dépôt> <sortie>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const [racine, sortie] = process.argv.slice(2);
const { createScriptClient } = await import(`${racine}/scripts/relecture/common.ts`);
// n° : M'entraîner / Me tester
const PAQUETS: Record<number, string> = {
	1: 'f3cb0c7a / f3cb0c7a',
	2: 'efd73064 a14338e2 / efd73064 a14338e2',
	3: '749d623c / 749d623c',
	4: '1c65d58e 811c984b / 1c65d58e 811c984b',
	5: 'O05 / O05',
	6: 'a6cc7712 O06 / O06',
	7: '860f59fc O07a O07b / O07a O07b',
	8: 'c8ab29ff O08 / O08',
	9: 'O09 / O09',
	10: 'O10 / O10',
	11: 'e65efb64 O11 / O11',
	12: 'b77b1738 4d16a1fa / b77b1738 4d16a1fa',
	13: '49fac266 / 6c84d34c 3f955032',
	14: 'aacc47ec 5bf714b2 / aacc47ec 5bf714b2',
	15: 'ffabe2ce 38e54400 f074d648 / 38e54400 f074d648',
	16: 'ef8ade24 d75c5a72 / d75c5a72',
	17: '6eda9168 / 6eda9168',
	18: 'a7b9e4c7 O18 / O18',
	19: 'O19a O19b / O19a O19b',
	20: 'O20 / O20',
	21: '86acff60 O21 / O21',
	22: 'O22a O22b / O22a O22b',
	23: 'O23a O23b / O23a O23b',
	24: 'O24 / O24'
};
type Modele = { templateId: string; modele: string };
const journal = readFileSync(`${racine}/docs/wip/objectifs-tcomp-ajustement-progress.md`, 'utf8');
const liste = journal.split('## Étape 1')[1].split('### Points du programme')[0];
const libelles: { n: number; group_name: string; content: string }[] = [];
let groupe = '';
for (const l of liste.split('\n')) {
	const g = l.match(/^\*\*(.+)\*\*$/);
	if (g) groupe = g[1].replace(/^[A-E]\. /, '');
	const o = l.match(/^(\d+)\. (.+)$/);
	if (o) libelles.push({ n: Number(o[1]), group_name: groupe, content: o[2] });
}
if (libelles.length !== 24) throw new Error(`${libelles.length} libellés`);
const neufs = new Map<string, Modele>();
for (const g of ['correlation', 'droite', 'variable']) {
	const d = `${racine}/scripts/questions/tcomp-objectifs-ajustement-${g}`;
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
	readFileSync(`${racine}/scripts/series/chapitres/T_COMP-ajustement.json`, 'utf8')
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
	// Déciles et rapport interdécile : approfondissements sans objectif, leurs séries restent.
	if (['applications', 'problems'].includes(s.series_type) && !/[Dd]écile/.test(s.title))
		seriesRemplacees.push({ id: s.id, titre: s.title });
}
writeFileSync(
	sortie,
	JSON.stringify(
		{
			modeleDeChapitre: {
				titre: "Chercher une loi dans un nuage de points : l'ajustement",
				id: '032b7a56-c274-4140-8dec-555f481c11e1'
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
