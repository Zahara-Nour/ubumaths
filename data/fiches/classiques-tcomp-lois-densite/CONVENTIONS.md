# Conventions — grands classiques des lois à densité, Terminale mathématiques complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(blocs ` ```figure `, ` ```courbe `, ` ```python `) ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter :
`data/fiches/classiques-tcomp-loi-geometrique/` (même niveau : md, sol, en, sol-en, generic.txt, verif/assert_all.py) ; intégrales rédigées et courbes :
`data/fiches/classiques-tcomp-integration/`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Temps d'attente » et « Lois à densité »)

Les élèves ont suivi la spécialité en 1re et l'ont arrêtée : futurs étudiants en médecine, biologie, économie, sciences sociales.

- Disponible : densité, probabilité comme aire, fonction de répartition F(x) = P(X ⩽ x), espérance (intégrale de t f(t)) et variance d'une loi à
  densité ; loi uniforme sur [0 ; 1] puis [a ; b], loi exponentielle (densité, répartition, espérance 1/λ, absence de mémoire) ; intégrales par
  primitives (référence, 2uu', u'e^u, u'/u), relation de Chasles, valeur moyenne ; F' = f ; exponentielle, logarithme, limites (approche intuitive),
  convexité ; y' = ay ; loi binomiale (espérance, écart type) ; loi géométrique ; probabilités conditionnelles, indépendance ; Python.
- **Interdit dans « Grands classiques »** : intégration par parties, dérivée de √u, intégrale double, loi normale, loi de Poisson nommée, notation Σ,
  raisonnement par récurrence. Une intégrale « jusqu'à l'infini » ne s'écrit pas : intégrer de 0 à x puis passer à la limite.
- **Rappelé ou admis dans l'énoncé** (et seulement ainsi) : « la probabilité que le point tombe dans une partie du carré est égale à l'aire de cette partie
  divisée par l'aire du carré » ; « on admet que la probabilité cherchée est l'intégrale de … ».
- « Grands classiques » : un élève de ce niveau doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir, variante autonome comprise.
  Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

Aucun exercice sur les lois à densité. Voisins : « La datation au carbone 14 » (1re spé, fonction exponentielle), « Désintégration du polonium » (T_SPE,
suites), « La crue centennale » (loi géométrique), « L'aiguille de Buffon » et Monte-Carlo (autres lots). Ni carbone 14, ni polonium, ni aiguille ici.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (probability density function, cumulative distribution function, uniform /
  exponential distribution, expected value, standard deviation, half-life, nucleus / nuclei, memoryless property, chord, stick).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Un modèle est annoncé comme un modèle.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). « ~T~ suit la loi exponentielle de paramètre $\lambda$ », « la loi uniforme sur
  $[0\,;60]$ » ; évènement : `$\{T > 8\}$` ; probabilité : `$P(T\leqslant 8)$` ; conditionnelle : `$P_{T>s}(T>s+8)$`. Intégrale :
  `$\displaystyle\int_0^{10} f(t)\,\mathrm{d}t$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut. Pas de `\quad`,
  `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`, `\sim`. Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une
  lettre n'a qu'un sens. Variable aléatoire : jamais P, E ou V ; aucune grandeur nommée `e`. En Python, `lambda` est réservé : `lam`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper.
- Python : lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté dans `assert_all.py`.
- Figure : bloc natif seulement, 4 couleurs au plus (noms de la palette). Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français dans le contexte. N'arrondir qu'à la
  fin ; distinguer `=` et `\approx`. Probabilités arrondies à 10⁻⁴ sauf mention contraire (le dire dans l'énoncé).
- Version guidée : 6 questions au plus, une quinzaine de sous-questions au plus.

## Fichiers

`md/<CLÉ>-guided.md` et `<CLÉ>-autonomous.md` pour les exercices marqués (A) : même problème, 2 à 4 questions ouvertes, corrigé
propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier. `generic.txt` :
« CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Vide sinon.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math`, intégrales contrôlées numériquement), programmes exécutés
   compris (graine fixée). `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
