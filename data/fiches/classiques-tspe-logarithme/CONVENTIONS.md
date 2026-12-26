# Conventions — grands classiques de « Fonction logarithme », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-convexite/` et `data/fiches/classiques-tspe-limites-fonctions/` (md, sol, en,
sol-en, generic.txt, verif/assert_all.py, blocs ` ```courbe `). Les mathématiques sont fixées par `PLAN-EXERCICES.md` :
rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Fonction logarithme », lignes 466 à 495)

Cinquième chapitre de l'année, après récurrence et limites de suites, limites de fonctions, continuité, convexité.

- Disponible : tout le programme de 1re spé (suites géométriques, variables aléatoires, espérance, indépendance, exponentielle) ;
  récurrence, limites de suites, convergence monotone ; limites de fonctions ; théorème des valeurs intermédiaires (cas strictement
  monotone) ; dérivée d'une composée, convexité ; ln : réciproque de exp, propriétés algébriques, dérivée (de ln u aussi), variations, limites, croissances
  comparées (ln x / xⁿ en +∞, xⁿ ln x en 0) ; Python.
- **Pas encore vu** : dérivées de sin et cos, primitives, intégrales, équations différentielles, dénombrement (la factorielle s'explique),
  loi binomiale, linéarité de l'espérance. Notation Σ : écrire les sommes avec des points de suspension.
- Logarithme décimal, logarithme en base 2, a^b avec b réel : définis dans l'énoncé qui s'en sert, variante autonome comprise.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises. Une formule de physique ou de chimie est donnée, avec le sens et l'unité de chaque lettre.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Approcher ln(2) par la méthode de Briggs », « Intérêts continus » (ne pas parler de placement à intérêts continus), « Le nombre e,
somme d'inverses de factorielles », « Le nombre e est irrationnel ». Réservés à d'autres chapitres : Neper et les tables, fusée de
Tsiolkovski, loi de Weber-Fechner (Terminale complémentaires) ; série harmonique encadrée par une intégrale, intégrales de Wallis (calcul intégral).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (natural logarithm, common logarithm / logarithm to base 10, semitone,
  equal temperament, slide rule, leading digit, compound growth, entropy).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Logarithmes : `\ln(x)`, `\log(x)`, `\log_2(x)`, toujours avec des parenthèses. Limites :
  `$\lim\limits_{x \to +\infty} f(x) = 0$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (font échouer tout le PDF), ni `\lfloor`, `\rfloor` (s'impriment en toutes lettres : dire « partie entière » en mots).
  Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens.
- Forme indéterminée nommée ; chaque limite dit d'où elle vient (opérations, comparaison, croissance comparée, composition « en posant X = … »).
  Équation ou inéquation avec ln : dire que ln est strictement croissante, vérifier la positivité. Diviser par ln a : dire son signe.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure `, ` ```courbe `, ` ```line ` ou ` ```barres ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus, sous-questions comprises dans des listes courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy dans ce venv), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
