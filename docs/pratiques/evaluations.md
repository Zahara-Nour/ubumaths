---
rubrique: claude
couvre:
  - 'scripts/evaluations/**'
verifie: 2026-12-08
---

# Créer une évaluation sur papier

> Rédigé le 2026-12-07, avec l'évaluation de probabilités conditionnelles de 1re spé
> (`data/evaluations/probabilites-1spe/`). Les fiches d'exercices suivent leur propre démarche :
> [fiches-exercices.md](fiches-exercices.md). Revérifiée en entier le 2026-12-08 (`verifie:`).

Une **évaluation** est écrite hors de l'application, comme une fiche : énoncés et corrigés en
ubumark, vérifiés, puis écrits en base par un script gardé. Avant décembre 2026, chaque évaluation
avait son script recopié du précédent (`scripts/create-evaluation-*.ts`) ; une évaluation écrite
à la main passe maintenant par le même script, et seul le dossier change. Une évaluation tirée des
modèles de questions, avec un cadre de réponse sous chaque question, a encore son propre script
(suites, 1re spé, 2026-12-16 : § 5).

## En clair

### Ce que ça fait

Une évaluation est un devoir sur table : une fiche de type « évaluation », imprimée, avec son
corrigé, parfois en deux sujets A et B pour que deux voisins n'aient pas les mêmes résultats.
Elle ne s'écrit pas dans l'application : Claude écrit les énoncés et les corrigés dans un dossier
du dépôt, les vérifie, et un script les met en base en brouillon, au nom de David.

Exemple : l'évaluation de probabilités conditionnelles de 1re spé (décembre 2026). Son dossier
contient un plan (niveau, durée de 55 minutes, calculatrice interdite, deux sujets), l'énoncé et
le corrigé de chaque exercice, en français et en anglais. Une commande fabrique les PDF à relire ;
une autre, lancée par David, crée les exercices et les deux fiches en brouillon.

### Comment s'en servir

**David** :

- relit les PDF d'aperçu (sujets et corrigés) que Claude lui donne ;
- lance lui-même la commande qui écrit en prod, une fois la PR du dossier fusionnée ;
- fixe le barème, ouvre la fiche et la distribue depuis l'application.

**Claude** : écrire le dossier (plan, énoncés, corrigés, traduction anglaise), vérifier les calculs
à part, lancer `pnpm evaluation:verifier` puis regarder chaque page, et faire une simulation de
`pnpm evaluation:creer`, qui lit la prod sans rien écrire.

### Les décisions et pourquoi

- **Un seul script pour toutes les évaluations écrites à la main** (décembre 2026) : avant, chaque
  évaluation recopiait le script de la précédente, avec ses défauts.
- **Les exercices et les fiches arrivent en brouillon, et c'est David qui écrit en prod** : rien
  n'est visible des élèves avant qu'il ait relu et distribué.
- **Pas de barème** : David le fixe lui-même dans la fiche.
- **Traduction anglaise obligatoire** (demandée par David le 2026-12-07) : le plan est refusé s'il
  en manque une seule.
- **Tout ou rien** : au moindre refus en cours d'écriture, tout ce qui a été créé est supprimé.
- **Une traduction anglaise déjà en base n'est jamais écrasée**, et la traduction s'arrête si le
  français a été retouché dans l'éditeur depuis.
- **Deux sujets, aucun résultat commun** : deux voisins ne peuvent pas recopier l'un sur l'autre.

### Ce qu'on pourrait améliorer

- **Une évaluation tirée des modèles de questions a encore son propre script** (suites, 1re spé) :
  le script commun ne sait faire que des exercices écrits à la main.
- **Les sources de deux anciennes évaluations sont perdues** (fonctions de 2de, « Le parc
  aquatique ») : elles vivaient dans un dossier temporaire.
- **L'aperçu PDF ne lit pas les lettres déclarées comme fonctions** : un `f(x)` peut y sortir comme
  un produit alors qu'il sera juste dans l'application.
- **Les PDF anglais gardent les titres français.**

## 1. Le dossier `data/evaluations/<nom>/`

```text
plan.json        niveau, thème, durée, consigne, calculatrice, sujets et exercices
md/<clé>.md      énoncé de chaque exercice (ubumark)
sol/<clé>.md     corrigé de chaque exercice
en/<clé>.md      énoncé en anglais (obligatoire)
sol-en/<clé>.md  corrigé en anglais (obligatoire)
verif/           facultatif : vérification des calculs (assert_all.py en fractions exactes)
```

`data/` est ignoré par git : ajouter le dossier par `git add -f data/evaluations/<nom>`.

`plan.json` (toute clé inconnue est refusée) :

```json
{
	"grades": ["1_SPE"],
	"duration_minutes": 55,
	"calculator": "forbidden",
	"description": "Calculatrice interdite. Rédiger les calculs et justifier les réponses sur la copie.",
	"description_en": "No calculator. Show your working and justify your answers on paper.",
	"subjects": [
		{
			"label": "A",
			"title": "Évaluation : probabilités conditionnelles (sujet A)",
			"title_en": "Test: conditional probability (version A)",
			"exercises": [
				{
					"key": "A1",
					"title": "Probabilités conditionnelles : questions courtes (sujet A)",
					"title_en": "Conditional probability: short questions (version A)",
					"category": "automatisme"
				}
			]
		}
	]
}
```

- **Un sujet = une fiche** de type `assessment`. Deux sujets (A, B) quand des élèves voisins ne
  doivent pas avoir le même : même structure, même difficulté, **aucun résultat commun**.
- `grades` : les niveaux de la fiche. Ceux d'un exercice se calculent, et ses thèmes se cochent après
  coup sur sa page ([ADR 0058](../adr/0058-classement-des-exercices.md)) ; `category` : une catégorie d'exercice de l'application (`automatisme`,
  `application`…).
- **Titres uniques** : un titre d'exercice ne doit exister ni dans le plan ni parmi les exercices du prof ;
  suffixer par le sujet, « (sujet A) ».
- `generic_functions` (facultatif, par exercice) : lettres lues comme des fonctions (`f`, `g`).
  Inutile pour `P(A)` en probabilités, qui s'affiche bien sans. ⚠️ `evaluation:verifier` les passe
  au contrôle des formules à l'écran, **pas au PDF d'aperçu** (`rendu-fiche.ts` ne les lit qu'en
  disposition `plan.json`) : avec des lettres déclarées, un `f(x)` peut sortir en produit dans
  l'aperçu alors qu'il sera juste dans l'application.
- **Titres sans guillemet droit** (`"`), et lettres de sujet et clés en lettres, chiffres, `-` ou
  `_` : elles deviennent des noms de fichier. Deux clés ne peuvent différer que par la casse.
- **Pas de barème** : `show_points` est éteint ; David le fixe lui-même.
- **Traduction anglaise obligatoire** (demandée par David le 2026-12-07) : `title_en` de chaque
  sujet et exercice, `description_en`, et `en/` + `sol-en/` pour chaque exercice. Mêmes formules
  que le français, décimales avec un point (`0.54`, pas `0{,}54`) ; « sujet A » devient
  « version A ». Le plan est refusé s'il en manque une seule.

_Vérifié le 2026-12-08._

## 2. Vérifier : `pnpm evaluation:verifier <dossier>`

Dans l'ordre :

1. rendu écran de chaque formule des énoncés et des corrigés, en français et en anglais
   (`pnpm check:ubumark`) ;
2. pour chaque sujet, `pnpm fiche:verifier` : Typst du vrai générateur, compilateur de prod,
   débords de colonne, pages en PNG, en français et en anglais.

Les PDF (`sujet-A.pdf`, `corrige-A.pdf`, `sujet-A-en.pdf`…) sont rassemblés dans un dossier temporaire affiché à la
fin, ou dans celui de `--sortie <dossier>`. **Relire les pages** : les détecteurs ne voient pas les
défauts de sens. Les calculs se vérifient à part (`verif/assert_all.py`). Les PDF anglais gardent
les titres français : seul le contenu y est à relire.

Dans un worktree, le Python des fiches (PyMuPDF) manque : le prendre dans le dépôt principal,
`PYTHON_FICHES=../ubumaths/scripts/fiches/.venv/bin/python pnpm evaluation:verifier …`.

_Vérifié le 2026-12-08._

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
  chaque ligne de fiche pointant la version 1 de son exercice ; traduction anglaise comprise (titre
  et consigne de la fiche, titre de l'exercice, énoncé et corrigé de sa variation). Au moindre refus, tout ce qui a été
  créé est supprimé, et ce qui n'a pas pu l'être est nommé.

La base visée est lue dans `.env` (prod) ; le script s'arrête sur toute autre base.

_Vérifié le 2026-12-08._

## 4. Traduire une évaluation déjà en base : `pnpm evaluation:traduire <dossier> [--publier]`

Pour une évaluation créée sans anglais : après avoir ajouté au dossier `en/`, `sol-en/` et les clés
`_en` du plan, pose la traduction que `evaluation:creer` aurait écrite (même code, `contenu.ts`).
Simulation par défaut ; `--publier` par David seulement, comme pour `creer`.

- Chaque sujet est retrouvé par son **titre exact** (une seule fiche `assessment`), ses exercices
  dans l'ordre du plan ; la traduction du contenu va dans la **version que pointe la ligne de
  fiche**, écrite en place.
- **Arrêt** si le français en base (énoncé, corrigé) n'est plus celui du dossier (l'exercice a été
  retouché dans l'éditeur), ou si une traduction anglaise différente est déjà en base : elle n'est
  jamais écrasée. Une traduction identique est laissée : relancer ne fait rien.
- Au moindre refus, tout ce qui a été écrit est remis comme avant.
- **Ne pas retoucher l'évaluation dans l'éditeur pendant le script** : il écrit ce qu'il a lu au
  départ, sans relire au moment d'écrire, et son retour arrière remettrait l'état lu.

_Vérifié le 2026-12-08._

## 5. Les évaluations déjà faites

| Évaluation                                                            | Dossier                                                                                                  | Script                                                                                                  |
| --------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Rattrapage second degré, 1re spé                                      | `data/fiches/eval-rattrapage-second-degre-1spe`                                                          | `scripts/create-evaluation-rattrapage-second-degre-1spe.ts` (ancien)                                    |
| Fonctions affines, 2de                                                | `data/evaluations/fonctions-affines-2nde` (français repris de `data/fiches/eval-fonctions-affines-2nde`) | `scripts/create-evaluation-fonctions-affines-2nde.ts` (ancien) ; anglais par `pnpm evaluation:traduire` |
| Fonctions, 2de (sujets A et B)                                        | — (sources dans un dossier temporaire, non conservé)                                                     | `scripts/create-evaluation-fonctions-2nde.ts` (ancien)                                                  |
| « Le parc aquatique », second degré, 1re spé                          | — (sources dans un dossier temporaire, non conservé)                                                     | `scripts/create-evaluation-second-degre-1spe.ts` (ancien, 2026-10-14)                                   |
| Suites, 1re spé (sujets A et B), tirée des modèles, cadres de réponse | — (questions tirées des modèles, graines figées) ; Typst d'essai dans `data/fiches/eval-suites-1spe/`    | `scripts/create-evaluation-suites-1spe.ts` (2026-12-16 : le script commun ne tire pas de modèles)       |
| Probabilités conditionnelles, 1re spé                                 | `data/evaluations/probabilites-1spe` (fiches `6e18088f`, `8c78c1d5`)                                     | `pnpm evaluation:creer`                                                                                 |

_Vérifié le 2026-12-08._
