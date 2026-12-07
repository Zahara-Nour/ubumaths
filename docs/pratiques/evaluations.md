---
couvre:
  - 'scripts/evaluations/**'
---

# Créer une évaluation — un dossier, deux commandes

> Rédigé le 2026-12-07, avec l'évaluation de probabilités conditionnelles de 1re spé
> (`data/evaluations/probabilites-1spe/`). Les fiches d'exercices suivent leur propre démarche :
> [fiches-exercices.md](fiches-exercices.md).

Une **évaluation** est écrite hors de l'application, comme une fiche : énoncés et corrigés en
ubumark, vérifiés, puis écrits en base par un script gardé. Avant décembre 2026, chaque évaluation
avait son script recopié du précédent (`scripts/create-evaluation-*.ts`) ; elles passent maintenant
toutes par le même script, et seul le dossier change.

## 1. Le dossier `data/evaluations/<nom>/`

```text
plan.json        niveau, thème, durée, consigne, calculatrice, sujets et exercices
md/<clé>.md      énoncé de chaque exercice (ubumark)
sol/<clé>.md     corrigé de chaque exercice
verif/           facultatif : vérification des calculs (assert_all.py en fractions exactes)
```

`data/` est ignoré par git : ajouter le dossier par `git add -f data/evaluations/<nom>`.

`plan.json` (toute clé inconnue est refusée) :

```json
{
	"grades": ["1_SPE"],
	"topic": "Probabilités",
	"duration_minutes": 55,
	"calculator": "forbidden",
	"description": "Calculatrice interdite. Rédiger les calculs et justifier les réponses sur la copie.",
	"subjects": [
		{
			"label": "A",
			"title": "Évaluation : probabilités conditionnelles (sujet A)",
			"exercises": [
				{
					"key": "A1",
					"title": "Probabilités conditionnelles : questions courtes (sujet A)",
					"category": "automatisme"
				}
			]
		}
	]
}
```

- **Un sujet = une fiche** de type `assessment`. Deux sujets (A, B) quand des élèves voisins ne
  doivent pas avoir le même : même structure, même difficulté, **aucun résultat commun**.
- `grades` et `topic` : ceux des fiches du thème (`topic` est le thème en base, par exemple
  `Probabilités`) ; `category` : une catégorie d'exercice de l'application (`automatisme`,
  `application`…).
- **Titres uniques** : un titre d'exercice ne doit exister ni dans le plan ni dans le thème en base ;
  suffixer par le sujet, « (sujet A) ».
- `generic_functions` (facultatif, par exercice) : lettres lues comme des fonctions (`f`, `g`).
  Inutile pour `P(A)` en probabilités, qui s'affiche bien sans. ⚠️ `evaluation:verifier` les passe
  au contrôle des formules à l'écran, **pas au PDF d'aperçu** (`rendu-fiche.ts` ne les lit qu'en
  disposition `plan.json`) : avec des lettres déclarées, un `f(x)` peut sortir en produit dans
  l'aperçu alors qu'il sera juste dans l'application.
- **Titres sans guillemet droit** (`"`), et lettres de sujet et clés en lettres, chiffres, `-` ou
  `_` : elles deviennent des noms de fichier. Deux clés ne peuvent différer que par la casse.
- **Pas de barème** : `show_points` est éteint ; David le fixe lui-même. Pas de version anglaise.

## 2. Vérifier : `pnpm evaluation:verifier <dossier>`

Dans l'ordre :

1. rendu écran de chaque formule des énoncés et des corrigés (`pnpm check:ubumark`) ;
2. pour chaque sujet, `pnpm fiche:verifier` : Typst du vrai générateur, compilateur de prod,
   débords de colonne, pages en PNG.

Les PDF (`sujet-A.pdf`, `corrige-A.pdf`…) sont rassemblés dans un dossier temporaire affiché à la
fin, ou dans celui de `--sortie <dossier>`. **Relire les pages** : les détecteurs ne voient pas les
défauts de sens. Les calculs se vérifient à part (`verif/assert_all.py`).

Dans un worktree, le Python des fiches (PyMuPDF) manque : le prendre dans le dépôt principal,
`PYTHON_FICHES=../ubumaths/scripts/fiches/.venv/bin/python pnpm evaluation:verifier …`.

## 3. Écrire : `pnpm evaluation:creer <dossier> [--publier]`

- **Sans `--publier` : simulation.** Lit la prod sans rien écrire : plan, contrôles Zod de
  l'application (exercices et fiches), titres déjà pris dans le thème, fiches de même titre. Affiche
  ce qui serait créé.
- **Avec `--publier` : écrit en prod — David seulement**, depuis le dépôt principal, après le merge
  de la PR qui apporte le dossier :
  ```bash
  ! pnpm evaluation:creer data/evaluations/<nom> --publier
  ```
  Exercices neufs (brouillons, privés, au nom de David, contenu en version 1 par `createExercise`),
  puis une fiche par sujet (brouillon, `assessment`, durée et calculatrice du plan, sans barème),
  chaque ligne de fiche pointant la version 1 de son exercice. Au moindre refus, tout ce qui a été
  créé est supprimé, et ce qui n'a pas pu l'être est nommé.

La base visée est lue dans `.env` (prod) ; le script s'arrête sur toute autre base.

## 4. Les évaluations déjà faites

| Évaluation                            | Dossier                                                              | Script                                                               |
| ------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Rattrapage second degré, 1re spé      | `data/fiches/eval-rattrapage-second-degre-1spe`                      | `scripts/create-evaluation-rattrapage-second-degre-1spe.ts` (ancien) |
| Fonctions affines, 2de                | `data/fiches/eval-fonctions-affines-2nde`                            | `scripts/create-evaluation-fonctions-affines-2nde.ts` (ancien)       |
| Probabilités conditionnelles, 1re spé | `data/evaluations/probabilites-1spe` (fiches `6e18088f`, `8c78c1d5`) | `pnpm evaluation:creer`                                              |
