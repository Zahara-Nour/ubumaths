# Conventions — grands classiques de « Calcul intégral », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```courbe `, dont `aire:`, vers la ligne 1045) ; langage des figures :
`docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter : `data/fiches/classiques-tspe-logarithme/` et
`data/fiches/classiques-tspe-sinus-cosinus/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py, verif/figures.py). Les
mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Calcul intégral », lignes 548 à 588)

Huitième chapitre de l'année, après récurrence et limites de suites, limites de fonctions, continuité, convexité, logarithme, sinus et
cosinus, primitives et équations différentielles.

- Disponible : tout le programme de 1re spé ; les chapitres ci-dessus ; intégrale d'une fonction continue (aire, primitives, crochet), linéarité,
  positivité, intégration des inégalités, Chasles, valeur moyenne, aire entre deux courbes, intégration par parties, suites d'intégrales,
  méthode des rectangles ; Python.
- **Pas disponible** : changement de variable, intégrale sur un intervalle non borné (la **définir** par une limite), fonction tangente, arctan,
  volume par une intégrale, longueur d'arc, dérivation sous l'intégrale, intégrales doubles, coefficients binomiaux et factorielle (chapitre
  suivant : expliquer n! en une ligne), sommes de Riemann, dérivée n-ième. Notation Σ : écrire les sommes avec des points de suspension.
- **Volume par tranches** : la formule n'est pas au programme. Tout énoncé qui s'en sert (variante autonome comprise) l'explique en quelques lignes et
  la donne : couper le solide en tranches minces perpendiculaires à un axe ; une tranche d'épaisseur très petite Δz a pour volume à peu près S(z) × Δz, où S(z) est
  l'aire de la section ; comme pour les rectangles sous une courbe, on admet que le volume entre les hauteurs a et b est l'intégrale de S de a à b.
- « Grands classiques » : un élève de Terminale doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Suite définie par une intégrale » (xⁿ/(1 + x)), « La série harmonique » (divergence par doublement H(2n) − H(n) ≥ 1/2, livres empilés : ne pas reprendre),
« La constante d'Euler » (ne pas parler de γ, ni du nombre de termes pour dépasser 100), « La somme des inverses des carrés », « Encadrement à l'aide du calcul
intégral » (sin et cos), « Monte-Carlo : aire sous la parabole et π », « Une surface sans limite à droite, mais d'aire finie », « Le nombre e est
irrationnel », « La formule de Stirling », « La courbe en cloche de Gauss » (1re), « Approcher π comme Archimède » (polygones).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (integral, antiderivative, integration by parts, area under the curve,
  chord, cross-section, slice, solid of revolution, cap, cone, cylinder, squeeze theorem, mean value).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Seuls faits admis : ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Intégrales : `$\displaystyle\int_0^1 f(x)\,\mathrm{d}x$`, crochet `$\left[F(x)\right]_0^1$`. Exponentielle :
  `$\mathrm{e}^{-x^2}$`. Limites : `$\lim\limits_{x \to +\infty} f(x) = 0$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle :
  `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor` (ils cassent ou abîment le PDF). Un produit de deux termes indicés s'écrit avec
  `\times`. Dans un même exercice, une lettre n'a qu'un sens.
- Intégration par parties : poser u et v′, dire que u et v sont dérivables à dérivées continues. Intégrer une inégalité : dire « pour tout x de [a ; b], avec a ≤ b, fonctions continues ».
  Une primitive non évidente se vérifie en dérivant. Une limite dit d'où elle vient ; forme indéterminée nommée.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une ligne `description:`.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe. Coordonnées calculées, contrôlées dans `verif/`.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math`, intégration numérique de Simpson ; pas de sympy dans ce venv),
   programmes exécutés compris. `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et relire les pages PNG.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
