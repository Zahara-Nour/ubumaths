# Conventions — grands classiques de « Équations différentielles », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-limites-fonctions/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py) et, pour les figures, `data/fiches/classiques-1spe-derivation/`. Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Primitives, équations différentielles »)

Septième chapitre de l'année, après récurrence et limites de suites, limites de fonctions, continuité, convexité, logarithme,
sinus et cosinus.

- Disponible : tout le programme de 1re spé ; les chapitres ci-dessus (dérivée d'une composée, dérivée seconde, croissances
  comparées, ln et ses propriétés, dérivées de sin et cos) ; primitives (deux primitives sur un intervalle diffèrent d'une
  constante ; primitives de référence ; forme (v′ ∘ u) × u′, dont u′/u et u′eᵘ) ; y′ = ay (solutions C e^(ax)) ; y′ = ay + b
  (solution constante, puis toutes les solutions) ; y′ = ay + f quand une solution particulière est **donnée**.
- **Pas encore vu** : intégrales (ni symbole, ni « aire sous la courbe »), intégration par parties, « séparation des variables »
  (jamais dy/dx = … « on intègre »), logarithme décimal, tangente (tan), arctan, cosh et sinh, notation Σ.
- **L'idée qui revient** : une équation nouvelle se ramène à une équation connue par une fonction auxiliaire (z = 1/y, z = √h,
  u = (7 − v)/(7 + v)). L'énoncé **donne** toujours la fonction auxiliaire. Bien séparer, au corrigé, « si y est solution,
  alors… » et la vérification réciproque ; dire à chaque fois sur quel intervalle, et pourquoi la fonction ne s'y annule pas.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises. Une loi de physique est donnée, avec le sens et l'unité de chaque lettre.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Une courbe en S et l'équation y′ = y − y²/6 » (équation logistique : ne pas la refaire), « Le freinage d'un chariot de manège »,
« Un bassin de truites pollué : deux modèles », « Refroidissement d'un objet en plastique moulé », « Concentration d'un
médicament dans le sang », « Population d'une réserve : deux équations différentielles », « Vitesse d'un parachutiste » (1re).
Réservés à d'autres chapitres : les oscillations amorties (sinus et cosinus), la désintégration radioactive (Terminale
complémentaires), la chaînette (1re).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (differential equation, general solution,
  particular solution, initial condition, antiderivative, rate of change, tends to).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Les seuls faits
  historiques admis sont ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Exponentielle : `$e^{-x/2}$` (laisser une espace entre
  une commande et `e` : `\geqslant e^{…}`). Limites : `$\lim\limits_{x \to +\infty} f(x) = 0$`. Décimaux avec un POINT, dans les
  deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`,
  `\varepsilon`, `\lfloor` (ils cassent le PDF). Un produit de deux termes indicés s'écrit avec `\times`.
  Dans un même exercice, une lettre n'a qu'un sens. Dérivées : `$y'$`, `$y''$`, jamais `\dot{y}` ni dy/dx.
- Une solution d'équation différentielle est une **fonction** : écrire « la fonction f », « pour tout réel t », et ne pas
  confondre f et f(t). Citer le théorème : « les solutions de y′ = ay sont les fonctions x ↦ C e^(ax), où C est un réel ».
- Une forme indéterminée est nommée ; chaque limite est justifiée ; jamais « 1/0 ».
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe. Toujours une ligne `description:` si le bloc l'accepte.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: A,B », les lettres qui nomment des fonctions dans l'exercice.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris. Chaque solution
   annoncée est dérivée et remplacée dans son équation. Depuis la racine du worktree :
   `scripts/fiches/.venv/bin/python -I <fichier>` (sympy y est installé).
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
