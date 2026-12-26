# Conventions — grands classiques de « Résoudre en étudiant le signe : les tableaux de signes », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-equations/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 101 à 176, 326 à 365 et 495 à 550)

**Huitième chapitre de l'année, en Seconde** : après nombres réels, multiples et diviseurs, calcul algébrique, équations et
inéquations, notion de fonction, variations et extrémums, fonctions de référence.

- Disponible : intervalles et réunion d'intervalles ; identités remarquables, expressions fractionnaires ; équations et inéquations du
  premier degré, produit nul, équation quotient, x² = a ; comparer par la différence ; fonctions, courbes, variations, minimum et
  maximum ; fonctions affine, carré, inverse, racine carrée, cube, valeur absolue ; signe d'une fonction affine, **tableau de signes d'un produit
  et d'un quotient** (le chapitre) ; contre-exemple, équivalence, disjonction de cas ; Python : `if`, `for`, `while`, fonctions.
- **Pas encore vu** : vecteurs, équations de droites, statistiques, probabilités conditionnelles ; suites, limites, dérivée, second degré (forme
  canonique, discriminant, racines d'un trinôme), parabole d'équation générale, **listes en Python**, symboles ∀, ∃, Σ.
- Toute équation est **mise en équation proprement** : nommer l'inconnue et dire dans quel ensemble elle se trouve, traduire, résoudre,
  vérifier, conclure par une phrase. Quand on multiplie une inéquation par une quantité, dire pourquoi elle est positive.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Seconde doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : ce qui est nouveau est **entièrement** expliqué dans l'énoncé avant de servir, **y compris dans la variante
  autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base, à ne pas refaire

Exercices techniques de 2de : « Étudier le signe d'une expression », « Tableau de signes », « Fonction quotient », « Équations et inéquations avec un
carré », « Images et valeurs interdites ». « La moyenne géométrique ne dépasse jamais la moyenne arithmétique » (calcul algébrique) : ne pas y renvoyer.
Réservé à la 1re : « Al-Khwârizmî complète le carré » (x² + 10x = 39, méthode par les aires).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (inequality, sign table, reciprocal, forbidden value, solution set, union of intervals, counterexample, equivalent, factorised form, completed square form, quadratic).
- Deux ou trois phrases de contexte au plus ; aucun fait historique hors du plan, aucune citation inventée.
- **Données fictives** : aucun nom de personne privée, aucune ville réelle, aucune marque.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de crochets
  dans le texte brut ; intervalle entre `$`. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`, `\rfloor`, `\pmod` (font échouer le
  PDF). Dans un même exercice, une lettre n'a qu'un sens. Ne pas nommer une variable `e` ou `i` dans `~…~`. Unités en texte, hors des formules.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues. Une résolution d'équation s'écrit une équation par ligne, jamais une chaîne d'égalités.
- **Tableau de signes** : bloc natif ` ```variation ` sans ligne `variation:` (`docs/systeme/ubumark.md`, « Tableau de variations / de signes ») : une ligne
  `sign:` par facteur, puis celle du produit ou du quotient ; `z` pour un zéro, `||` pour une valeur interdite. Dans l'énoncé, au plus un tableau à
  compléter, avec ses cellules `?` ; sinon l'élève le construit et il est donné au corrigé. Toujours dire comment on trouve les signes.
- Ensembles de solutions : intervalles et réunions entre `$` ; dire à chaque fois pourquoi une borne est comprise ou non.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs.
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Ni liste, ni compréhension. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une
  `description:`. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : vide si aucune lettre n'est déclarée comme fonction.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
