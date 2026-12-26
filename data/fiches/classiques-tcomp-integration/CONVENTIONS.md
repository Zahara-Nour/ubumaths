# Conventions — grands classiques d'« Intégration », Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```courbe `, dont `aire:`, vers la ligne 1100) ; langage des figures :
`docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter : `data/fiches/classiques-tcomp-convexite/classiques/` et
`data/fiches/classiques-tcomp-logarithme/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py) ; figures de rectangles sous une
courbe : `data/fiches/classiques-tspe-integration/classiques/md/C05-guided.md`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas
choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Intégration » lignes 483 à 510, « Calculs d'aires » 203 à 235, « Répartition des richesses » 236 à 253)

Sixième chapitre de l'année, après suites, continuité, convexité, logarithme, primitives et équations différentielles. Public : élèves qui
n'ont pas gardé la spécialité (économie, médecine, sciences sociales) : phrases simples, calculs courts, chaque nombre interprété.

- Disponible : tout le programme de 1re spé ; les chapitres ci-dessus ; intégrale d'une fonction continue positive comme aire sous la courbe, Chasles,
  valeur moyenne, intégrale d'une fonction de signe quelconque, F(x) = ∫ de a à x de f dérivable de dérivée f, calcul par une primitive, aire entre deux
  courbes, méthode des rectangles et des trapèzes ; encadrer une intégrale en comparant des aires ; Python.
- **Pas disponible** : intégration par parties, changement de variable, raisonnement par récurrence (écrire « de proche en proche »), arctan, dérivée de √u ou d'une
  composée générale (seulement f(ax + b), e^u, ln u, u²), intégrale jusqu'à l'infini, volume par une intégrale, lois à densité, notation Σ (points de suspension).
  « Linéarité de l'intégrale » n'est pas un attendu nommé : passer par une primitive de l'expression entière, ou par des aires.
- « Grands classiques » : rien d'autre que le disponible, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir, dans la variante autonome aussi.
- Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« La courbe de Lorenz : qui possède quoi ? » (construction de la courbe, étude de x e^(x − 1), comparaison de x² et (x + x⁴)/2), « Archimède et l'aire sous la
parabole », « Le volume de la boule, tranche par tranche », « La série harmonique encadrée par le logarithme », « Monte-Carlo : aire sous la parabole et π »,
« Approcher π comme Archimède » (polygones), « Neper : changer les multiplications en additions », « L'intégrale de Gauss ».

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (integral, antiderivative, area under the curve, trapezium rule, midpoint,
  consumer surplus, demand, supply, cross-section, barrel, bung hole). Deux ou trois phrases d'histoire ou de contexte au plus ; aucun autre fait que ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Intégrales : `$\displaystyle\int_0^1 f(x)\,\mathrm{d}x$`, crochet `$\left[F(x)\right]_0^1$`.
  Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`,
  `\varphi`, `\varepsilon`, `\lfloor` (ils cassent ou abîment le PDF). Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une lettre
  n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues (colonne étroite au PDF).
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté dans `assert_all.py`.
- Figures : blocs natifs ` ```figure ` ou ` ```courbe ` seulement là où le plan le dit (4 couleurs au plus, noms de la palette), avec une ligne
  `description:` (traduite dans `en/`). Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée ; théorème nommé, hypothèses vérifiées ; une primitive non évidente se vérifie en
  dérivant ; conclusion en français (que veut dire le nombre trouvé ?). N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 à 5 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut
(f, g, h, u, v, w…) : les citer toutes.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math` ; pas de sympy), programmes exécutés compris ; quelques secondes au plus.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"` : 0 débord ; relire les pages PNG.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
