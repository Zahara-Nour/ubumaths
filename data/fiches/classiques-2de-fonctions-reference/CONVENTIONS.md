# Conventions — grands classiques de « Se faire un répertoire de courbes : les fonctions de référence », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-notion-fonction/classiques/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py, blocs ` ```figure ` et ` ```courbe `).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 465 à 549)

**Septième chapitre de l'année** : après nombres réels, multiples, calcul algébrique, équations, notion de fonction, variations ;
**avant** tableaux de signes, vecteurs, droites.

- Disponible : tout le collège (Pythagore, aires, volumes, agrandissement k, k², k³, proportionnalité, vitesse moyenne, notation scientifique, symétrie axiale,
  propriétés du carré, racine carrée) ; en 2de : intervalles, valeur absolue, puissances et racines carrées (√(ab) = √a √b, √(a²) = |a|), isoler une variable, équations et
  inéquations du premier degré, x² = a, comparer par différence ou par rapport, ensemble de définition, courbe d'équation y = f(x), f(x) = k, f(x) < k, croissante,
  décroissante, tableau de variations, maximum ; **dans ce chapitre** : fonctions carré, inverse, racine carrée, cube (courbe, variations, f(x) = k, f(x) < k),
  comparer f(a) et f(b), position relative de y = x et y = x² ; logique (équivalence, contre-exemple, disjonction de cas, absurde) ; Python : `if`, `for`, `while`, fonctions.
- **Pas encore vu** : **tableau de signes** (le signe d'un produit se justifie facteur par facteur), formule de la distance dans un repère, vecteurs, équations de droites
  (y = x est la courbe de la fonction linéaire x ↦ x), dérivée, vitesse instantanée, suites, limites, logarithme, exposant fractionnaire,
  **listes en Python**, symboles ∀ et ∃. La racine cubique n'a ni nom ni symbole : x³ = k se résout par un encadrement à la calculatrice, justifié par la croissance de la fonction cube.
- Rien d'autre que le disponible ; faisable seul, variantes autonomes comprises. Un énoncé ne renvoie jamais à un autre exercice.
- Les lois de physique sont **données** dans l'énoncé (« on admet que ») avec leurs unités : aucune connaissance de physique n'est demandée. Une approximation est
  annoncée comme telle, et sa précision contrôlée quand le plan le demande.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base ou réservé, à ne pas refaire

« Encadrer un carré », « Antécédents : carré, inverse, produit nul », « Équations et inéquations avec un carré » (2de), « Ératosthène mesure la Terre », « Le miroir parabolique » (1re).
Réservés au chapitre « variations » : la vitesse à un instant donné (Galilée et la bille), les problèmes d'optimisation. Au chapitre « tableaux de signes » : x + 1/x ≥ 2.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (graph, input/image, domain, increasing/decreasing on an interval, square, cube, reciprocal and square root functions, inversely proportional, scale factor,
  cross-section, horizon, line of sight, free fall, orbital period, astronomical unit, gauge, scuba diver, mirror image, line of symmetry, counterexample). Monnaie : € dans les deux langues.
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
