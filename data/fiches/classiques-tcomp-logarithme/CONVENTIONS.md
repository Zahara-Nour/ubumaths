# Conventions — grands classiques de « Logarithmes », Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`. Disposition et style à imiter : `data/fiches/classiques-tcomp-convexite/classiques/` et,
pour l'écriture des logarithmes, `data/fiches/classiques-tspe-logarithme/classiques/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py, blocs ` ```courbe `). Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md` : fonctions, lignes 408 à 441 ; « Approche historique de la fonction logarithme », lignes 178 à 201)

Quatrième chapitre de l'année, après les suites, « continuité et variations » et la convexité. Public : élèves qui n'ont pas gardé
la spécialité (économie, médecine, sciences sociales) : phrases simples, calculs courts, chaque nombre interprété.

- Disponible : tout le programme de 1re spé (suites arithmétiques et géométriques, dérivées, nombre dérivé comme limite d'un taux de variation, dérivée nulle sur un
  intervalle : fonction constante, exponentielle) ; limites (approche intuitive, opérations) ; théorème des valeurs intermédiaires ; dérivées de
  x ↦ f(ax + b), e^u, u², ln u ; convexité, concavité, dérivée seconde, position par rapport aux tangentes ; ln : réciproque de exp, propriétés
  algébriques, dérivée, variations, limites, seuils avec ln(qⁿ) = n ln q.
- **Pas encore vu** : primitives, équations différentielles, intégrales (ni aire sous l'hyperbole), ajustement affine, loi binomiale. Pas au programme :
  composée générale, récurrence, logarithme décimal, a^b avec b réel (le définir dans l'énoncé qui s'en sert, variante autonome comprise).
- Rien d'autre que le disponible : un élève doit pouvoir tout faire seul, variantes autonomes comprises. Une formule de physique est
  donnée, avec le sens et l'unité de chaque lettre.

## Déjà en base ou réservé, à ne pas refaire

« Approcher ln(2) par la méthode de Briggs », « Décibels, séismes et pH », « La gamme tempérée », « La règle à calcul », « La loi de Benford » (Terminale
spécialité). L'aire sous l'hyperbole est réservée au chapitre d'intégration. Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (natural logarithm, John Napier, exhaust velocity, payload, stage,
  propellant, stimulus, sensation, magnitude). Deux ou trois phrases de contexte au plus ; aucun autre fait historique que ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Logarithmes : `\ln(x)`, toujours avec des parenthèses. Primes sur une autre
  lettre que f, g, h, u, v, w : `$…$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle :
  `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le PDF). Un produit de deux termes
  indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : bloc natif ` ```courbe ` seulement là où le plan le dit (4 couleurs au plus, noms de la palette), avec une
  `description`. Une figure d'énoncé ne donne aucune réponse.
- Équation ou inéquation avec ln : dire que ln est strictement croissante, vérifier la positivité. Diviser par ln a : dire son signe.
- Corrigé complet : commencer par une phrase qui dit l'idée ; théorème nommé, hypothèses vérifiées ; conclusion en français
  (que veut dire le nombre trouvé ?). N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 à 5 questions ouvertes, corrigé propre). Mêmes noms dans
`sol/`, `en/`, `sol-en/`. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.
`plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
