# Conventions — grands classiques de « Choisir la bonne écriture : le calcul algébrique », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md` (§ 7 surtout ; `zone` pour une
surface bordée d'arcs, `ancre=` pour les étiquettes).
Disposition et style à imiter : `data/fiches/classiques-2de-multiples-diviseurs/classiques/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py) ; exemples de figure ` ```figure ` : `data/fiches/classiques-tspe-integration/classiques/md/C05-guided.md`,
`data/fiches/classiques-2de-nombres-reels/classiques/md/`.
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 322 à 356)

**Troisième chapitre de l'année, en Seconde** : après « nombres réels » et « multiples et diviseurs », avant « équations et inéquations ».

- Disponible : tout le collège (distributivité simple et double, identités remarquables et factorisation avec elles, Pythagore et sa réciproque, triangle rectangle et demi-cercle,
  aires, volumes, périmètre et aire du disque, équations du premier degré, x² = a, racine carrée) ; en 2de : intervalles, irrationnels, multiple, diviseur, pair, impair, nombres
  premiers, contre-exemple, équivalence, disjonction de cas, absurde ; règles sur les puissances et les racines carrées, √(ab) = √a √b, expressions fractionnaires, choisir la forme
  d'une expression ; comparer deux nombres par le signe de leur différence ; Python : variables, `if`, `for`, `while`, fonctions.
- **Pas encore vu** : tableau de signes, équation produit nul (« un produit est nul quand un de ses facteurs est nul » se rappelle en une phrase), sens de variation, vecteurs,
  suites, récurrence, limites, somme avec Σ, **listes en Python**, symboles ∀ et ∃, trinôme, trigonométrie au-delà du triangle rectangle.
- Fiche « Grands classiques » : rien d'autre que le disponible. Un élève de Seconde doit pouvoir tout faire seul, variantes autonomes comprises. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Une
  démonstration est découpée en pas courts. Pas de jargon (« sans perte de généralité », « trivial », « télescopique » sans explication).
- Une figure fait voir une égalité pour des longueurs positives ; le calcul la démontre pour tous les réels. Le dire là où c'est utile.

## Déjà en base ou réservé, à ne pas refaire

« Construire √a à la règle et au compas », « La spirale de Théodore », « Triangles rectangles presque isocèles » (2de), « L'inégalité des moyennes pour n nombres » (Tle),
« Sommes des carrés et des cubes » (1re). Réservés au chapitre « équations » : vitesse moyenne d'un aller-retour (60 puis 40), robinets, Diophante, trains et mouche.
Réservé à « fonctions de référence » : les géants de Galilée (le carré et le cube).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (expand, factorise, algebraic identity, difference of two squares, right-angled triangle, hypotenuse,
  trapezium, semicircle, lune, arithmetic mean, geometric mean, telescoping sum, composite number, prime number, equality holds if and only if).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation : seulement ceux du plan.
- **Données fictives** : aucune marque, aucun nom de personne privée.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; grands entiers
  `$6\,371\,000$`. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`,
  `\rfloor`, `\pmod`, `\cfrac` (font échouer ou déforment le PDF). Pas de formule dans un passage en gras. Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement, chaque ligne avec son « = ». Colonne étroite au PDF :
  couper les lignes longues. Longues sommes « 1/(1×2) + 1/(2×3) + … » : au plus trois termes, puis les points et le dernier.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs.
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Ni liste, ni compréhension. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), là où le plan le dit, avec une
  `description:` (traduite dans `en/`, comme les textes de la figure). Une figure d'énoncé ne donne aucune réponse. Pas d'image externe. Étiquettes `texte(…)` lisibles, sans chevauchement ; `²`, `³` en caractères Unicode.
  Points de construction `visible=faux` sauf les points nommés.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre, figure reprise si elle est utile. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune. Attention : `h(…)`, `f(…)`
se lisent comme des fonctions par défaut ; écrire un produit `h \times (…)` ou `2\pi(R+h)`.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement ; identités vérifiées sur des fractions au hasard), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
