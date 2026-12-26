# Conventions — grands classiques de l'ajustement, Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; bloc ` ```nuage ` : `src/lib/ubumark/__tests__/stat-chart/scatter.test.ts` et `scatter-change.test.ts` (options
`nom x:`, `nom y:`, `titre:`, `description:`, `taille:`, `ajustement: affine` ou `z = ln(y)`, `nuage: z`, `indicateurs:`, `arrondi:`, `origine:`). Disposition et style à imiter :
`data/fiches/classiques-tcomp-loi-binomiale/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Statistique à deux variables quantitatives » lignes 573 à 594, « Corrélation et causalité » 325 à 349)

Dernier chapitre de l'année : tout le programme est disponible. Public : élèves qui n'ont pas gardé la spécialité (économie, médecine, sciences sociales) :
phrases simples, calculs courts, chaque nombre interprété.

- Disponible : nuage de points, point moyen, droite des moindres carrés (à la calculatrice ou par calcul), coefficient de corrélation, changement de variable, interpolation,
  extrapolation ; suites, logarithme, exponentielle, second degré ; Python.
- **Pas disponible** : notation Σ (écrire la somme avec des points de suspension), covariance (rappeler la formule utile dans l'énoncé si elle sert), test statistique, p-valeur, régression à
  deux variables, r² comme « part expliquée », échelle logarithmique (parler du nuage de ln), raisonnement par récurrence.
- Un énoncé ne renvoie jamais à un autre exercice. Rien d'autre que le disponible, variantes autonomes comprises.
- Ne jamais écrire qu'un r proche de 1 « prouve » un modèle ou une cause.

## Déjà en base, à ne pas refaire

« Le quartet d'Anscombe » (Seconde). Réservés à la 1re générale : Challenger, les records du 100 mètres, le CO₂ et le niveau des océans.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (scatter plot, mean point, least squares line, correlation coefficient, interpolation, extrapolation).
  Deux ou trois phrases de contexte au plus ; **aucun autre fait que ceux du plan**.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`,
  `\varphi`, `\varepsilon`, `\lfloor`. Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens (r est réservé au coefficient de corrélation).
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues (colonne étroite au PDF).
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus ; préférer un tableau vertical.
- Dans un bloc ` ```nuage `, écrire les nombres sans espace de milliers, avec un point.
- Une figure d'énoncé ne donne aucune réponse (ni droite, ni équation, ni r si on les demande). 4 couleurs au plus. `description:` traduite dans `en/`.
- Tout résultat de calculatrice donne sa précision ; l'énoncé fixe les coefficients arrondis à utiliser ensuite, pour que toute la classe ait les mêmes nombres.
- Corrigé complet : commencer par une phrase qui dit l'idée ; conclusion en français (que veut dire le nombre trouvé ?). N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus, 14 sous-questions au plus. Version autonome : même problème, 3 à 5 questions ouvertes, corrigé propre.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md`. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont écrits : ne pas les modifier.
`generic.txt` : « CLÉ: f,g » (lettres déclarées comme fonctions ; déclarer une lettre annule la liste par défaut : les citer toutes).

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math` ; pas de sympy), programmes exécutés compris ; quelques secondes au plus.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"` : 0 débord ; relire les pages PNG.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
