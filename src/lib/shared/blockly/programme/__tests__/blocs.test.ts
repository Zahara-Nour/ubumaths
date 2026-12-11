/**
 * Page « Blocs » dans Blockly : chaque bloc de la boîte à outils est exécuté par le moteur
 * (ADR 0039), ce que Blockly enregistre est lu par `executerProgramme`, et l'aperçu Python
 * numérote les listes comme Python (à partir de 0).
 */
import * as Blockly from 'blockly';
import 'blockly/blocks';
import * as BlocklyFr from 'blockly/msg/fr';
import { pythonGenerator } from 'blockly/python';
import { afterEach, beforeAll, describe, expect, it } from 'vitest';

import { definirBlocsCalcul, francaiserBlocsCalcul } from '../../calcul/blocs';
import { definirBlocsTortue } from '../../tortue/blocs';
import { apercuPython, definirBlocsProgramme, MESSAGES_PROGRAMME } from '../blocs';
import { BLOCS_PROGRAMME, executerProgramme } from '../interpreteur';
import { PROGRAMME_TOOLBOX, PROGRAMME_TOOLBOX_EXERCICE } from '../toolbox';
import { BLOCS_PAR_NOM } from '../../exercices/formulaire';

// =============================================================================
// Outils
// =============================================================================

interface EntreeBoite {
	kind: string;
	type?: string;
	custom?: string;
	contents?: readonly EntreeBoite[];
	inputs?: Record<string, { block?: EntreeBoite; shadow?: EntreeBoite }>;
}

/** Types de blocs d'une boîte à outils, blocs posés dans les entrées compris. */
function typesDe(entrees: readonly EntreeBoite[]): string[] {
	const types: string[] = [];
	const bloc = (b: EntreeBoite): void => {
		if (b.type) types.push(b.type);
		for (const entree of Object.values(b.inputs ?? {})) {
			if (entree.block) bloc(entree.block);
			if (entree.shadow) bloc(entree.shadow);
		}
	};
	for (const entree of entrees) {
		if (entree.contents) types.push(...typesDe(entree.contents));
		else bloc(entree);
	}
	return types;
}

/** Blocs de la catégorie dynamique des variables de Blockly (« Créer une variable… »). */
const BLOCS_VARIABLES = ['variables_set', 'math_change', 'variables_get'];

let espace: Blockly.Workspace | null = null;

/** État d'espace de travail → Blockly → état enregistré par Blockly (ce que la page exécute). */
function charger(etat: object): Blockly.Workspace {
	espace = new Blockly.Workspace();
	Blockly.serialization.workspaces.load(etat, espace);
	return espace;
}

const n = (NUM: number) => ({ shadow: { type: 'math_number', fields: { NUM } } });
const t = (TEXT: string) => ({ shadow: { type: 'text', fields: { TEXT } } });
const lire = (id: string) => ({ block: { type: 'variables_get', fields: { VAR: { id } } } });

/**
 * l ← [] ; pour i de 1 à 3 : ajouter i × i à l ; afficher l ; afficher élément n° 2 de l ;
 * afficher joindre(« n = », longueur de l)
 */
const PROGRAMME_LISTES = {
	variables: [
		{ name: 'l', id: 'vl' },
		{ name: 'i', id: 'vi' }
	],
	blocks: {
		blocks: [
			{
				type: 'variables_set',
				x: 0,
				y: 0,
				fields: { VAR: { id: 'vl' } },
				inputs: { VALUE: { block: { type: 'lists_create_with', extraState: { itemCount: 0 } } } },
				next: {
					block: {
						type: 'controls_for',
						fields: { VAR: { id: 'vi' } },
						inputs: {
							FROM: n(1),
							TO: n(3),
							BY: n(1),
							DO: {
								block: {
									type: 'liste_ajouter',
									inputs: {
										ELEMENT: {
											block: {
												type: 'math_arithmetic',
												fields: { OP: 'MULTIPLY' },
												inputs: { A: lire('vi'), B: lire('vi') }
											}
										},
										LISTE: lire('vl')
									}
								}
							}
						},
						next: {
							block: {
								type: 'text_print',
								inputs: { TEXT: lire('vl') },
								next: {
									block: {
										type: 'text_print',
										inputs: {
											TEXT: {
												block: { type: 'liste_element', inputs: { RANG: n(2), LISTE: lire('vl') } }
											}
										},
										next: {
											block: {
												type: 'text_print',
												inputs: {
													TEXT: {
														block: {
															type: 'text_join',
															extraState: { itemCount: 2 },
															inputs: {
																ADD0: t('n = '),
																ADD1: {
																	block: { type: 'lists_length', inputs: { VALUE: lire('vl') } }
																}
															}
														}
													}
												}
											}
										}
									}
								}
							}
						}
					}
				}
			}
		]
	}
};

/**
 * Fonctions telles que Blockly les crée : « dire » (sans résultat, touche « total »), « carré(n) »
 * (rend n × n) ; le programme met n à 5, affiche carré(7), appelle dire, affiche n.
 */
const PROGRAMME_FONCTIONS = {
	variables: [
		{ name: 'n', id: 'vn' },
		{ name: 'total', id: 'vt' }
	],
	blocks: {
		blocks: [
			{
				type: 'procedures_defnoreturn',
				x: 0,
				y: 0,
				fields: { NAME: 'dire' },
				inputs: {
					STACK: {
						block: {
							type: 'variables_set',
							fields: { VAR: { id: 'vt' } },
							inputs: { VALUE: n(1) },
							next: { block: { type: 'text_print', inputs: { TEXT: t('bonjour') } } }
						}
					}
				}
			},
			{
				type: 'procedures_defreturn',
				x: 0,
				y: 200,
				extraState: { params: [{ name: 'n', id: 'vn' }] },
				fields: { NAME: 'carré' },
				inputs: {
					RETURN: {
						block: {
							type: 'math_arithmetic',
							fields: { OP: 'MULTIPLY' },
							inputs: {
								A: { block: { type: 'variables_get', fields: { VAR: { id: 'vn' } } } },
								B: { block: { type: 'variables_get', fields: { VAR: { id: 'vn' } } } }
							}
						}
					}
				}
			},
			{
				type: 'variables_set',
				x: 0,
				y: 400,
				fields: { VAR: { id: 'vn' } },
				inputs: { VALUE: n(5) },
				next: {
					block: {
						type: 'procedures_callnoreturn',
						extraState: { name: 'dire' },
						next: {
							block: {
								type: 'text_print',
								inputs: {
									TEXT: {
										block: {
											type: 'procedures_callreturn',
											extraState: { name: 'carré', params: ['n'] },
											inputs: { ARG0: n(7) }
										}
									}
								},
								next: {
									block: {
										type: 'text_print',
										inputs: {
											TEXT: { block: { type: 'variables_get', fields: { VAR: { id: 'vn' } } } }
										}
									}
								}
							}
						}
					}
				}
			}
		]
	}
};

beforeAll(() => {
	Blockly.setLocale(
		Object.fromEntries(
			Object.entries(BlocklyFr).filter(
				(entree): entree is [string, string] => typeof entree[1] === 'string'
			)
		)
	);
	francaiserBlocsCalcul();
	definirBlocsCalcul();
	definirBlocsTortue();
	definirBlocsProgramme();
});

afterEach(() => {
	espace?.dispose();
	espace = null;
});

// =============================================================================
// Tests
// =============================================================================

describe('boîte à outils de la page « Blocs »', () => {
	it('ne propose que des blocs que le moteur exécute (ADR 0039)', () => {
		const types = [
			...typesDe(PROGRAMME_TOOLBOX.contents as readonly EntreeBoite[]),
			...BLOCS_VARIABLES
		];
		expect(types.filter((type) => !BLOCS_PROGRAMME.has(type))).toEqual([]);
	});

	it('chaque bloc proposé est défini dans Blockly', () => {
		const types = typesDe(PROGRAMME_TOOLBOX.contents as readonly EntreeBoite[]);
		expect(types.filter((type) => !Blockly.Blocks[type])).toEqual([]);
	});

	it('propose la catégorie dynamique des fonctions ; elle ne donne que des blocs du moteur', () => {
		const custom = (PROGRAMME_TOOLBOX.contents as readonly EntreeBoite[]).map((c) => c.custom);
		expect(custom).toContain('PROCEDURE');
		// Avec une fonction de chaque sorte : « si … renvoyer » et les appels apparaissent
		const etat = charger(PROGRAMME_FONCTIONS);
		const offerts = Blockly.Procedures.flyoutCategory(etat as Blockly.WorkspaceSvg).map((item) =>
			'type' in item ? String(item.type) : ''
		);
		expect(offerts).toEqual(
			expect.arrayContaining([
				'procedures_defnoreturn',
				'procedures_defreturn',
				'procedures_ifreturn',
				'procedures_callnoreturn',
				'procedures_callreturn'
			])
		);
		expect(offerts.filter((type) => type && !BLOCS_PROGRAMME.has(type))).toEqual([]);
	});

	it('propose la catégorie dynamique des variables', () => {
		const custom = (PROGRAMME_TOOLBOX.contents as readonly EntreeBoite[]).map((c) => c.custom);
		expect(custom).toContain('VARIABLE');
	});
});

describe('programme enregistré par Blockly', () => {
	it('fonctions : carré(n) rendu, « dire » appelée, paramètre rendu à sa valeur', () => {
		const etat = Blockly.serialization.workspaces.save(charger(PROGRAMME_FONCTIONS));
		const resultat = executerProgramme(etat);
		expect(resultat).toMatchObject({ ok: true, sorties: ['bonjour', '49', '5'] });
	});

	it('nominal : listes numérotées à partir de 1, « joindre » écrit le nombre', () => {
		const etat = Blockly.serialization.workspaces.save(charger(PROGRAMME_LISTES));
		const resultat = executerProgramme(etat);
		expect(resultat.ok).toBe(true);
		expect(resultat.sorties).toEqual(['[1 ; 4 ; 9]', '4', 'n = 3']);
		expect(resultat.utiliseTortue).toBe(false);
	});

	it('« si … sinon » de la boîte à outils garde son « sinon » une fois enregistré', () => {
		const etat = Blockly.serialization.workspaces.save(
			charger({
				blocks: {
					blocks: [
						{
							type: 'controls_if',
							extraState: { hasElse: true },
							inputs: {
								IF0: { block: { type: 'logic_boolean', fields: { BOOL: 'FALSE' } } },
								DO0: { block: { type: 'text_print', inputs: { TEXT: t('oui') } } },
								ELSE: { block: { type: 'text_print', inputs: { TEXT: t('non') } } }
							}
						}
					]
				}
			})
		);
		expect(executerProgramme(etat).sorties).toEqual(['non']);
	});
});

describe('aperçu Python', () => {
	it('fonctions : def, return, appel ; « global » pour les variables communes, pas pour le paramètre', () => {
		const python = apercuPython(charger(PROGRAMME_FONCTIONS));
		expect(python).toBe(
			[
				'def dire():',
				'  global n, total',
				'  total = 1',
				"  print('bonjour')",
				'',
				'def carré(n):',
				'  global total',
				'  return n * n',
				'',
				'n = 5',
				'dire()',
				'print(carré(7))',
				'print(n)'
			].join('\n')
		);
	});

	it('listes : rang 2 → indice 1, append, len, sans déclaration « = None »', () => {
		const python = apercuPython(charger(PROGRAMME_LISTES));
		expect(python).toContain('l = []');
		expect(python).toContain('for i in range(1, 4):');
		expect(python).toContain('l.append(i * i)');
		expect(python).toContain('print(l[1])');
		expect(python).toContain('len(l)');
		expect(python).not.toMatch(/= None/);
	});

	it('« ajouter 1 à x » s’écrit x = x + 1', () => {
		const python = apercuPython(
			charger({
				variables: [{ name: 'x', id: 'vx' }],
				blocks: {
					blocks: [
						{
							type: 'variables_set',
							fields: { VAR: { id: 'vx' } },
							inputs: { VALUE: n(0) },
							next: {
								block: {
									type: 'math_change',
									fields: { VAR: { id: 'vx' } },
									inputs: { DELTA: n(1) }
								}
							}
						}
					]
				}
			})
		);
		expect(python).toBe('x = 0\nx = x + 1');
	});

	it('nom accentué gardé tel quel (Python 3 l’accepte)', () => {
		const python = apercuPython(
			charger({
				variables: [{ name: 'carrés', id: 'vc' }],
				blocks: {
					blocks: [
						{ type: 'variables_set', fields: { VAR: { id: 'vc' } }, inputs: { VALUE: n(4) } }
					]
				}
			})
		);
		expect(python).toBe('carrés = 4');
	});

	it('nom et texte à soulignés gardés (`x_10`, « a_41 »)', () => {
		const python = apercuPython(
			charger({
				variables: [{ name: 'x_10', id: 'vx' }],
				blocks: {
					blocks: [
						{
							type: 'variables_set',
							fields: { VAR: { id: 'vx' } },
							inputs: { VALUE: t('a_41') }
						}
					]
				}
			})
		);
		expect(python).toBe("x_10 = 'a_41'");
	});

	it('l’aperçu de la page ne change pas « ajouter 1 à x » pour les autres', () => {
		const espaceTortue = charger({
			variables: [{ name: 'x', id: 'vx' }],
			blocks: {
				blocks: [{ type: 'math_change', fields: { VAR: { id: 'vx' } }, inputs: { DELTA: n(1) } }]
			}
		});
		apercuPython(espaceTortue);
		expect(pythonGenerator.workspaceToCode(espaceTortue)).toContain('isinstance');
	});

	it('rang calculé : « - 1 » ajouté', () => {
		const python = apercuPython(
			charger({
				variables: [
					{ name: 'l', id: 'vl' },
					{ name: 'k', id: 'vk' }
				],
				blocks: {
					blocks: [
						{
							type: 'text_print',
							inputs: {
								TEXT: {
									block: { type: 'liste_element', inputs: { RANG: lire('vk'), LISTE: lire('vl') } }
								}
							}
						}
					]
				}
			})
		);
		expect(python).toContain('print(l[k - 1])');
	});
});

describe('« demander un nombre » et « renvoyer »', () => {
	it('dans la boîte de la page, pas dans celle des exercices (ni dans les blocs à interdire)', () => {
		expect(typesDe(PROGRAMME_TOOLBOX.contents as readonly EntreeBoite[])).toContain(
			'demander_nombre'
		);
		const exercice = typesDe(PROGRAMME_TOOLBOX_EXERCICE.contents as readonly EntreeBoite[]);
		expect(exercice).not.toContain('demander_nombre');
		// Le reste est identique
		expect(PROGRAMME_TOOLBOX_EXERCICE.contents.slice(1)).toEqual(
			PROGRAMME_TOOLBOX.contents.slice(1)
		);
		expect(BLOCS_PAR_NOM.flatMap((b) => b.types)).not.toContain('demander_nombre');
	});

	it('enregistré par Blockly : la question est posée, puis la réponse sert', () => {
		const etat = Blockly.serialization.workspaces.save(
			charger({
				blocks: {
					languageVersion: 0,
					blocks: [
						{
							type: 'text_print',
							inputs: {
								TEXT: {
									block: {
										type: 'math_arithmetic',
										fields: { OP: 'MULTIPLY' },
										inputs: {
											A: { block: { type: 'demander_nombre', inputs: { QUESTION: t('n ?') } } },
											B: n(2)
										}
									}
								}
							}
						}
					]
				}
			})
		);
		expect(executerProgramme(etat, { demander: true })).toMatchObject({
			ok: false,
			erreur: { type: 'question', question: 'n ?' }
		});
		expect(executerProgramme(etat, { demander: true, reponses: [4] })).toMatchObject({
			ok: true,
			sorties: ['n ? 4', '8']
		});
	});

	it('aperçu Python : float(input(…))', () => {
		const python = apercuPython(
			charger({
				blocks: {
					languageVersion: 0,
					blocks: [
						{
							type: 'text_print',
							inputs: {
								TEXT: { block: { type: 'demander_nombre', inputs: { QUESTION: t('n ?') } } }
							}
						}
					]
				}
			})
		);
		expect(python).toBe("print(float(input('n ? ')))");
	});

	it('« renvoyer » à la place de « retourner » (décision de David, 2026-12-10)', () => {
		expect(MESSAGES_PROGRAMME.PROCEDURES_DEFRETURN_RETURN).toBe('renvoyer');
	});
});
