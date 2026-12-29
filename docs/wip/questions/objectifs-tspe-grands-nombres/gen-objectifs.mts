// Jetable : fabrique T_SPE-grands-nombres.json depuis les paquets validés, les fichiers O… et la prod (lecture seule).
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createScriptClient } from '../../../../scripts/relecture/common';
const [racine, sortie] = process.argv.slice(2);
const G: [string, [string, string, string?][]][] = [
	[
		'Somme de deux variables aléatoires',
		[
			[
				'Trouver les valeurs que peut prendre la somme de deux variables aléatoires',
				'c413489d 4643b941'
			],
			[
				'Calculer la probabilité que la somme de deux variables aléatoires indépendantes prenne une valeur donnée',
				'c413489d'
			],
			["Calculer l'espérance de X + Y ou de aX + bY", '7974722d'],
			["Calculer la variance et l'écart type de aX + b", '32bf80ae'],
			[
				"Calculer la variance et l'écart type d'une somme de deux variables aléatoires indépendantes",
				'71cb8ab7'
			],
			["Choisir la propriété à utiliser pour l'espérance ou la variance d'une somme", '02e88f5b']
		]
	],
	[
		'Décomposer une variable aléatoire en somme',
		[
			['Écrire une variable aléatoire comme somme de variables plus simples', 'O7a'],
			[
				"Calculer l'espérance d'une variable aléatoire qui est une somme de plusieurs autres",
				'O8a'
			],
			[
				"Calculer la variance d'une variable aléatoire qui est une somme de plusieurs variables indépendantes",
				'O9a'
			],
			[
				'Résoudre un problème sur un total : gain de plusieurs parties, durée de plusieurs trajets',
				'067236d7'
			]
		]
	],
	[
		'Espérance et variance de la loi binomiale',
		[
			[
				"Calculer l'espérance, la variance et l'écart type d'une variable de Bernoulli",
				'4ccf75c2 1043c29e a5fd6528'
			],
			["Calculer l'espérance d'une variable qui suit une loi binomiale", 'dbee4649'],
			[
				"Calculer la variance et l'écart type d'une variable qui suit une loi binomiale",
				'38001c3f'
			],
			["Retrouver n et p à partir de l'espérance et de la variance d'une loi binomiale", 'O14a'],
			[
				"Calculer l'espérance et l'écart type d'un gain ou d'un coût qui dépend d'une loi binomiale",
				'6f6edeac'
			]
		]
	],
	[
		"Somme et moyenne d'un échantillon",
		[
			["Calculer l'espérance de la somme et de la moyenne d'un échantillon", 'de8fa591 O16a'],
			["Calculer la variance et l'écart type de la somme d'un échantillon", 'O17a'],
			["Calculer la variance et l'écart type de la moyenne d'un échantillon", 'O18a'],
			["Trouver la taille d'échantillon qui donne à la moyenne un écart type assez petit", 'O19a']
		]
	],
	[
		'Inégalité de Bienaymé-Tchebychev',
		[
			[
				"Traduire « X est entre 40 et 60 » par une inégalité sur l'écart entre X et son espérance",
				'O20a'
			],
			["Majorer la probabilité que X s'éloigne de son espérance", 'O21a'],
			['Minorer la probabilité que X soit dans un intervalle centré sur son espérance', 'O22a'],
			[
				"Majorer la probabilité d'un écart quand il faut d'abord calculer l'espérance et la variance",
				'O23a'
			]
		]
	],
	[
		"Moyenne d'un échantillon et loi des grands nombres",
		[
			[
				"Majorer la probabilité que la moyenne d'un échantillon s'éloigne de l'espérance",
				'95f73515'
			],
			[
				"Choisir la démarche : une seule variable, une moyenne, ou une taille d'échantillon à trouver",
				'b5fdf7c5'
			],
			[
				"Trouver la taille d'échantillon qui garantit une précision et un risque donnés",
				'91db0034 5d1fe092'
			],
			["Trouver la précision garantie par une taille d'échantillon et un risque donnés", 'O27a'],
			[
				"Dire ce que la loi des grands nombres permet d'affirmer, ou non, dans une situation concrète",
				'O28a'
			]
		]
	]
];
const neufs = new Map<string, { templateId: string; modele: string }>();
for (const g of ['sommes', 'decomposer', 'binomiale', 'echantillon', 'bienayme', 'moyenne']) {
	const d = `${racine}/scripts/questions/tspe-objectifs-grands-nombres-${g}`;
	for (const f of readdirSync(d).filter((x) => x.endsWith('.json'))) {
		const j = JSON.parse(readFileSync(`${d}/${f}`, 'utf8'));
		neufs.set(f.split('-')[0], { templateId: j.id, modele: j.title });
	}
}
// Un modèle neuf cité dans « M'entraîner » (il a un coup de pouce) n'est pas dans « Me tester »
const entrainement = new Set(G.flatMap(([, l]) => l.flatMap(([, e]) => e.split(' '))));
const { supabase } = createScriptClient(false);
const courts = [
	...new Set(
		G.flatMap(([, l]) => l.flatMap(([, e, t]) => `${e} ${t ?? ''}`.split(' '))).filter((x) =>
			/^[0-9a-f]{8}$/.test(x)
		)
	)
];
const base = new Map<string, { templateId: string; modele: string }>();
for (const c of courts) {
	const { data, error } = await supabase
		.from('question_templates')
		.select('id,title,status')
		.gte('id', `${c}-0000-0000-0000-000000000000`)
		.lte('id', `${c}-ffff-ffff-ffff-ffffffffffff`);
	if (error || data.length !== 1 || data[0].status !== 'published')
		throw new Error(`${c} : ${error?.message ?? JSON.stringify(data)}`);
	base.set(c, { templateId: data[0].id, modele: data[0].title });
}
const prendre = (c: string) => {
	const m = neufs.get(c) ?? base.get(c);
	if (!m) throw new Error(c);
	return m;
};
const utilises = new Set<string>();
let n = 0;
const objectifs = G.flatMap(([group_name, l]) =>
	l.map(([content, e, t]) => {
		n++;
		const pre = `O${n}`;
		const tester = t
			? t.split(' ')
			: [...neufs.keys()]
					.filter((k) => k.replace(/[a-z]$/, '') === pre && !entrainement.has(k))
					.sort();
		const entrainer = e.split(' ');
		[...tester, ...entrainer].forEach((c) => utilises.add(c));
		return { content, group_name, entrainer: entrainer.map(prendre), tester: tester.map(prendre) };
	})
);
const oublies = [...neufs.keys()].filter((k) => !utilises.has(k));
const seriesRemplacees = JSON.parse(readFileSync(`${import.meta.dirname}/series.json`, 'utf8'));
writeFileSync(
	sortie,
	JSON.stringify(
		{
			modeleDeChapitre: {
				titre: 'Dompter le hasard à grande échelle : la loi des grands nombres',
				id: 'ca3db65f-d553-4971-af74-0c343696abc3'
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
	oublies,
	'; existants :',
	base.size,
	'; tester :',
	objectifs.map((o) => o.tester.length).join(' ')
);
