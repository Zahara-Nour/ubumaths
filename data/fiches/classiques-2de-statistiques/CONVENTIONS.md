# Conventions — grands classiques de « Comparer deux séries : moyenne, médiane, dispersion », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (§ Statistiques pour ` ```nuage `, ` ```barres `, ` ```boite-a-moustaches ` ; § Courbe ; ` ```figure `).
Disposition et style à imiter : `data/fiches/classiques-2de-information-chiffree/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 561 à 600)

**Douzième chapitre de l'année** : après les nombres, le calcul algébrique, les équations, toutes les fonctions, les tableaux de signes, les vecteurs, les droites et
l'information chiffrée ; **avant** les tableaux croisés et les probabilités conditionnelles.

- Disponible : tout le collège (moyenne, médiane, quartiles, étendue) ; en 2de : calcul littéral et identités remarquables, équations et inéquations du premier degré,
  distance entre deux nombres, intervalles, fonctions affines, variations et extrémums, pourcentages et évolutions ; **dans ce chapitre** : linéarité de la moyenne,
  écart type, effet d'une valeur ajoutée ou retirée sur la moyenne et la médiane, écart interquartile, moyenne pondérée ; Python : `if`, `for`, `while`, fonctions.
- **Écart type** : c'est la racine carrée de la moyenne des carrés des écarts à la moyenne (on divise par l'effectif N, jamais par N − 1). Le rappeler en mots dans l'énoncé
  où il se calcule à la main. Le mot « variance » n'est pas utilisé.
- **Quartiles** : Q1 est la plus petite valeur de la série telle qu'au moins un quart des valeurs lui soient inférieures ou égales ; Q3 avec trois quarts.
  **Médiane** : série rangée ; valeur du milieu, ou demi-somme des deux valeurs du milieu.
- **Pas encore vu** : ajustement affine, moindres carrés, corrélation, point moyen (Terminale), espérance, forme canonique et second degré (1re), symbole Σ, suites,
  **écrire des listes en Python** (lire une fonction qui reçoit une série est au programme). Ni ∀ ni ∃.
- « Nuage de points » : l'expliquer (un point par couple x ; y dans un repère).
- Rien d'autre que le disponible ; faisable seul, variantes autonomes comprises. Un énoncé ne renvoie jamais à un autre exercice.
- Une valeur approchée est annoncée comme telle, avec sa précision.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base ou réservé, à ne pas refaire

« Statistiques — séries 1 et 2 » (2de, automatismes) ; « La moyenne géométrique ne dépasse jamais la moyenne arithmétique » (2de) ; « Six personnes : trois amis ou trois inconnus »
(Terminale). Réservés : la courbe de Lorenz et l'indice de Gini (Terminale complémentaires), le paradoxe de Simpson (« tableaux croisés »), l'ajustement affine (Terminale, 1re générale).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (mean, median, quartile, interquartile range, standard deviation, range, data set, outlier, scatter graph, income, bus stop, straight road, friendship, network, stage of a disease). Monnaie : € dans les deux langues.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- **Données fictives** : aucune marque, aucun nom de personne privée. **Accords** : tournures neutres, sans genre imposé à l'élève.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; les intervalles
  entre `$` : `$[0\,;5[$`. Pas de crochets dans le texte brut. Grands nombres : $6\,371\,000$. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`,
  `\rfloor`, `\pmod` (font échouer le PDF). Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs (couper en deux tableaux au-delà).
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Ni liste, ni compréhension. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` ; courbe de fonction : bloc ` ```courbe ` (voir `docs/systeme/ubumark.md` § Courbe, et
  `data/fiches/classiques-1spe-derivation/`), `taille:` et `axes:` compris (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une
  `description:`. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français. Une lecture graphique se dit « on lit », un calcul se justifie.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune. `h(…)`, `f(…)` se lisent
comme des fonctions par défaut : écrire un produit `h \times (…)`.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
