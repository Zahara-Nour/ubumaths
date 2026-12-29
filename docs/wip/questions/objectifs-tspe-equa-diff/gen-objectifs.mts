// Jetable : fabrique T_SPE-equa-diff.json depuis les paquets validés, les fichiers O… et la prod (lecture seule).
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createScriptClient } from '../../../../scripts/relecture/common';
const [racine, sortie] = process.argv.slice(2);
const G: [string, [string, string, string?][]][] = [
	[
		'Trouver une primitive',
		[
			["Vérifier si une fonction est une primitive d'une autre", '4329e837'],
			["Trouver une primitive d'une fonction à partir d'une autre primitive", '3dbc5a7b'],
			["Trouver les variations d'une primitive de f à partir de la courbe de f", 'e6f2aed3 O3b'],
			["Trouver une primitive d'un polynôme", 'fe25be0a O4b'],
			[
				"Trouver une primitive d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x",
				'd0930e8c 9f47bf89 10c6d48e O5b O5d'
			],
			[
				"Trouver une primitive d'une fonction qui contient eˣ, sin x ou cos x",
				'b46ed512 31789847 e002fdd3 23402520'
			],
			['Trouver la primitive qui prend une valeur donnée', 'fe25be0a d0930e8c 23402520']
		]
	],
	[
		"Trouver une primitive d'une fonction composée",
		[
			['Choisir la forme à reconnaître pour trouver une primitive', '118082b2'],
			['Trouver une primitive de la forme u′uⁿ ou u′/u²', '5439aae4 0cbbbe91 e332140f'],
			['Trouver une primitive de la forme u′/u ou u′/√u', '11eac96b 194a7c10 O10b'],
			['Trouver une primitive de la forme u′eᵘ', 'f01270c2 2d480f3d'],
			['Trouver une primitive de la forme u′ cos u ou u′ sin u', '264b9c11 e332140f']
		]
	],
	[
		'Résoudre une équation différentielle',
		[
			["Vérifier si une fonction est solution d'une équation différentielle", 'efb12f4b 233f68c0'],
			['Résoudre une équation différentielle y′ = f', 'b822359e O14b'],
			['Résoudre une équation différentielle y′ = ay', '25638771 968f4295'],
			["Trouver la solution constante d'une équation différentielle y′ = ay + b", '32bb4b83'],
			['Résoudre une équation différentielle y′ = ay + b', 'c79a1c43 2a1413ff'],
			['Trouver la solution de y′ = ay + b qui vérifie une condition initiale', '91ec014d 2a1413ff']
		]
	],
	[
		'Résoudre une équation y′ = ay + f',
		[
			['Choisir la démarche pour résoudre une équation différentielle', '325e984a 7e2d43f5'],
			['Trouver une solution particulière de y′ = ay + f dont la forme est donnée', '87a4e46a'],
			[
				"Trouver toutes les solutions de y′ = ay + f à partir d'une solution particulière",
				'b562ee4f 7e2d43f5'
			],
			['Trouver la solution de y′ = ay + f qui vérifie une condition initiale', 'e02fb162 7e2d43f5']
		]
	],
	[
		'Courbes et problèmes',
		[
			[
				"Reconnaître l'allure de la courbe d'une solution de y′ = ay ou de y′ = ay + b",
				'16974687 624bf511'
			],
			[
				"Retrouver une équation différentielle à partir de la courbe d'une solution",
				'16974687 624bf511'
			],
			['Traduire une situation par une équation différentielle', 'O25a O25b O25c'],
			[
				'Exprimer en fonction du temps une grandeur qui vérifie une équation différentielle',
				'2595443d'
			],
			[
				'Trouver une durée ou une valeur limite dans une évolution décrite par une équation différentielle',
				'2595443d O27a'
			]
		]
	]
];
const neufs = new Map<string, { templateId: string; modele: string }>();
for (const g of ['primitives', 'composees', 'resoudre', 'ay-plus-f', 'problemes']) {
	const d = `${racine}/scripts/questions/tspe-objectifs-equa-diff-${g}`;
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
		const pre = `O${n}`;
		const tester = t
			? t.split(' ')
			: [...neufs.keys()].filter((k) => k.replace(/[a-z]$/, '') === pre).sort();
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
				titre:
					'Trouver une fonction à partir de sa vitesse de variation : les équations différentielles',
				id: '31099b4b-89cc-4bb6-af7d-657a3c614333'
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
