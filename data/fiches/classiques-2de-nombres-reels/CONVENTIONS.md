# Conventions — grands classiques de « Nombres réels », seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```figure ` compris) ; figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-1spe-geometrie-reperee/` et `data/fiches/classiques-1spe-suites/`. Les mathématiques sont
fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, « Arithmétique », « Nombres réels », « Algèbre »)

- Disponible : ensembles de nombres, nombres rationnels, décimaux, irrationnels ; multiple, diviseur, pair, impair ; fraction irréductible ; droite numérique,
  intervalles, distance entre deux réels, encadrement décimal, arrondi ; raisonnement par l'absurde, par disjonction des cas, contre-exemple ; puissances
  entières relatives ; racines carrées (√(ab) = √a√b) ; identités remarquables ; équations du premier degré, x² = a, produit nul ;
  collège : Pythagore et sa réciproque, Thalès, triangle inscrit dans un demi-cercle, cosinus, sinus, tangente dans le triangle rectangle, aires, agrandissement ;
  Python : affectation, fonction, `for`, `while`, `if`.
- **Pas disponible en 2de** : suites et notation u_n, récurrence, limites, « tend vers », second degré (discriminant), congruences, PGCD, lemme de
  Gauss, logarithme, radians, symbole Σ, symboles ∀ et ∃. Dire « aussi proche que l'on veut », « on recommence ».
- « Grands classiques » : rien d'autre que le disponible. Un élève de 2de doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la variante autonome), avec un
  exemple. Aucune connaissance de 1re supposée.
- Un énoncé ne renvoie jamais à un autre exercice de la fiche.

## Déjà en base ou réservé, à ne pas refaire

« Deux irrationnels de produit entier », « Deux irrationnels de produit irrationnel », « Le produit de deux irrationnels », « Un cercle de périmètre rationnel »,
« Le rectangle d'or ». Réservés à d'autres lots : inégalité entre moyennes géométrique et arithmétique, lunules d'Hippocrate, critères de divisibilité,
algorithme d'Euclide.

## Écriture

- Consignes à l'infinitif, phrases courtes, mots simples : le lecteur a 15 ans. Anglais britannique scolaire dans `en/` et `sol-en/` (rational, irrational, proof by contradiction,
  fraction in its lowest terms, recurring decimal, straightedge and compasses, right-angled triangle, hypotenuse, semicircle, paper size, remainder).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Seuls faits admis : ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; développement illimité : `$0.999\ldots$`. Pas de crochets dans le
  texte brut (segment, intervalle : `$[AB]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`, `\rfloor` (ils cassent ou abîment le PDF) : dire « partie
  entière » en mots. Dans un même exercice, une lettre n'a qu'un sens. Points à prime et segments : en `$…$`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une ligne `description:`. Une figure d'énoncé ne
  donne aucune réponse. Pas d'image externe. Unités égales sur les deux axes ; coordonnées calculées dans `verif/figures.py`.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer par une phrase qui dit
  l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` reste vide s'il n'y a aucune fonction.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy dans ce venv), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et relire les pages PNG.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
