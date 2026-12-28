// Jetable : fabrique T_SPE-binomiale.json depuis les paquets validés, les fichiers O… et la prod (lecture seule).
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createScriptClient } from '../../../../scripts/relecture/common';
const [racine, sortie] = process.argv.slice(2);
const G: [string, [string, string, string?][]][] = [
	[
		"Successions d'épreuves indépendantes",
		[
			["Reconnaître une succession d'épreuves indépendantes", '303aeac2 eb12ac14 d5491ef9'],
			[
				"Écrire une issue d'une succession d'épreuves et compter toutes les issues",
				'bd9b293f 21822e75'
			],
			["Compléter l'arbre d'une succession d'épreuves indépendantes", '4c79583b 42bb2d66 O03'],
			[
				"Calculer la probabilité d'une issue dans une succession d'épreuves indépendantes",
				'7e357962 f2ed0ea0'
			],
			[
				"Calculer la probabilité d'un évènement formé de plusieurs issues, comme « exactement un » ou « au moins un »",
				'e82450c7 b535b8fd d5780995'
			]
		]
	],
	[
		'Deux ou trois épreuves quelconques',
		[
			[
				'Représenter par un arbre deux ou trois épreuves dont les probabilités changent',
				'1317fe6f 6dd2f133 883c9922'
			],
			[
				"Calculer la probabilité d'une issue quand les épreuves ne sont pas indépendantes (tirages sans remise)",
				'8513366b ea48f760 5925e666'
			],
			[
				"Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre",
				'3dd0575e ca014a7e 57847ca4 5ba712bc ecf4d46b'
			],
			[
				"Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A",
				'69a05f98 2c116f4d a9c71276'
			]
		]
	],
	[
		'Loi de Bernoulli et loi binomiale',
		[
			["Donner la loi d'une variable aléatoire de Bernoulli", 'ef34cc66 77498f1b'],
			['Dire si une expérience est un schéma de Bernoulli', 'c9413261'],
			[
				'Dire si une variable aléatoire suit une loi binomiale, et donner n et p',
				'9fa1b0e9 50fec39e 30b597c3 4ff9d049'
			],
			['Compter les chemins qui donnent k succès dans un arbre', '4d0ee639 07ebdcbe'],
			[
				"Calculer la probabilité d'obtenir exactement k succès",
				'e56be9b5 d8c9cb60 a95a9c0d a3aa8f4a bacd052e'
			],
			["Calculer la probabilité d'obtenir au moins un succès", 'd8c9cb60 a95a9c0d a3aa8f4a']
		]
	],
	[
		'Probabilités cumulées',
		[
			[
				'Traduire une phrase comme « plus de 3 succès » par une notation comme P(X > 3)',
				'3bd19f82 9c04693a',
				'45981bfb bb974bc5'
			],
			['Calculer P(X ≤ k) avec une loi binomiale', '1220760b'],
			[
				'Calculer P(X > k) ou P(X ≥ k) avec une loi binomiale',
				'796e5353 f7aa89d4 f0c8c1fc 1220760b'
			],
			['Calculer P(a ≤ X ≤ b) avec une loi binomiale', '4943ca05 7a58b19e 1220760b']
		]
	],
	[
		'Seuils, comparaisons et problèmes',
		[
			[
				'Trouver le plus petit k pour lequel P(X ≤ k) atteint une valeur donnée',
				'9c6e9e04 72bd0a54 6c80b4ec'
			],
			[
				'Trouver un intervalle qui contient X avec une probabilité donnée',
				'9c6e9e04 72bd0a54 6c80b4ec'
			],
			[
				"Trouver combien d'épreuves il faut pour avoir au moins un succès avec une probabilité donnée",
				'72bd0a54 4ee9a359'
			],
			['Comparer les chances de réussite dans deux situations', '4ee9a359 6167c3f3'],
			['Trouver la valeur qui rend une probabilité la plus grande possible', 'O24a'],
			[
				"Résoudre un problème concret avec une loi binomiale (stock, places d'avion, test d'une pièce)",
				'ac0b2c8f'
			]
		]
	]
];
const neufs = new Map<string, { templateId: string; modele: string }>();
for (const g of ['independantes', 'quelconques', 'loi', 'cumulees', 'problemes']) {
	const d = `${racine}/scripts/questions/tspe-objectifs-binomiale-${g}`;
	for (const f of readdirSync(d).filter((x) => x.endsWith('.json'))) {
		const j = JSON.parse(readFileSync(`${d}/${f}`, 'utf8'));
		neufs.set(f.split('-')[0], { templateId: j.id, modele: j.title });
	}
}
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
		const pre = `O${String(n).padStart(2, '0')}`;
		const tester = t
			? t.split(' ')
			: [...neufs.keys()].filter((k) => k.replace(/[a-z]$/, '') === pre && k !== 'O24a').sort();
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
				titre: 'Prévoir le nombre de succès sur plusieurs essais : la loi binomiale',
				id: '9af1f828-c0f4-4127-b89d-5efc607403e6'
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
